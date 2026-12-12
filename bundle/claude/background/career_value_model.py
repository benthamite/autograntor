#!/usr/bin/env python3
"""Value of one career entry into AI-safety research, in Autograntor utility units.

Usage:  python3 career_value_model.py [--n 200000] [--seed 0]

Structure (per entrant, conditional on entering a sustained safety research role):

  value = sum over destinations d of share_d * E_tier[ per-year net value ] * effective years

  per-year net value, for an entrant of quality q (in units of a "good" researcher-year G):
     not displaced (prob 1 - r_d):  q*G*dest_mult_d  -  pay_cost_d  -  mentor_cost_d
     displaced     (prob r_d):      max(q - q_next, 0)*G*dest_mult_d     (only the quality gap counts)

Units: 1 utility = $20,000 of the platform's money (50 utility per $1M, CL-4/CL-91).
Every parameter is drawn from a range; ranges and their sources are in PARAMS below.
"S" = sourced figure, "R" = the user's existing rule, "J" = judgment (no good source found).
"""
import argparse, json
import numpy as np

BAR = 50.0  # utility per $1M of platform money

# ---- anchors for G, the value of one good researcher-year --------------------------------
# salary:  S  METR research scientist $158K-$365K; Apollo $150K-$270K; user's working figure $250K
# loaded:  S  total expenses / salaries on Form 990: METR 2024 $8.23M / $4.08M = 2.0; ARC 2023 $6.27M / $3.14M = 2.0
# canon:   R  generic "researcher-year" = 50 on the milestone list
def draw_G(anchor, rng, n):
    salary = rng.lognormal(np.log(250e3), 0.30, n)          # 80% interval about $170K-$365K
    overhead = rng.uniform(1.6, 2.4, n)
    if anchor == "salary":
        return salary / 1e6 * BAR
    if anchor == "loaded":
        return salary * overhead / 1e6 * BAR
    if anchor == "canonical":
        return np.full(n, 50.0)
    raise ValueError(anchor)

# ---- quality tiers, relative to a good researcher (= 1) -----------------------------------
# marginal: S  LTFF: people well above its marginal grantee are worth ~10x; marginal stipend ~$100K vs $250K-$500K
# exceptional: S  LTFF: 100x the marginal researcher is "rare" -> ~10x good; drawn lower on average
# tier probabilities: J, loosely anchored (MATS mentors: 41% of scholars could get a safety-team offer;
#   LTFF acceptance 19%; AISC conversion 5-10%)
TYPES = {
    #                 P(good) beta(a,b)   P(exceptional) beta(a,b)
    "unproven":   dict(good=(4, 16),  exc=(1.5, 98.5)),   # mean 0.20, 0.015
    "fellowship": dict(good=(8, 12),  exc=(4, 96)),       # mean 0.40, 0.04
    "proven":     dict(good=(13, 7),  exc=(6, 44)),       # mean 0.65, 0.12
}

# ---- destinations ---------------------------------------------------------------------------
# shares: S  MATS alumni in AI safety (Kidd, Aug 2025, n=292): non-profit 34%, for-profit 27%,
#            independent 18%, academic 15%, government 6%
# mult:   J  value of the same person's year there relative to a safety non-profit
# r:      J/S displacement share. Hired research roles draw "dozens of qualified applicants";
#            fellowships accept <3%; orgs say they cannot absorb juniors. Independent/academic lower.
# pay:    S/R loaded cost ($M) x the funder-tier price of whoever pays (R: Coefficient 10, SFF/Manifund 33,
#            top AI-safety funders 50, non-AI funders 4, corporate ~0-4 per $1M)
DEST = {
    #              share  mult range   r range      cost $M range   tier price range
    "nonprofit":   (0.34, (1.0, 1.0), (0.5, 0.9),  (0.35, 0.65),   (10, 30)),
    "for_profit":  (0.27, (0.6, 1.2), (0.6, 0.95), (0.40, 0.90),   (0, 4)),
    "independent": (0.18, (0.4, 1.0), (0.2, 0.6),  (0.08, 0.12),   (33, 50)),
    "academic":    (0.15, (0.3, 0.9), (0.2, 0.6),  (0.05, 0.12),   (0, 10)),
    "government":  (0.06, (0.5, 1.2), (0.4, 0.8),  (0.15, 0.30),   (0, 4)),
}
MENTORED = {"nonprofit", "for_profit", "academic", "government"}

def simulate(apptype, anchor, n=200_000, seed=0, switches=None):
    """Returns dict of arrays (one value per parameter draw): total and components."""
    sw = dict(horizon=True, tiers=True, dest=True, replace=True, costs=True)
    sw.update(switches or {})
    rng = np.random.default_rng(seed)
    G = draw_G(anchor, rng, n)

    # horizon. R: 2.5 pre-2030 years at full price + 3 post-2030 years x 0.4 TAI discount x 0.7 retention.
    post = 3 * 0.4 * 0.7
    if sw["horizon"]:
        y_pre = rng.uniform(2.0, 3.0, n)
        ramp = rng.uniform(0.3, 0.8, n)          # J: productive years lost while getting up to speed
        attr = rng.uniform(0.05, 0.15, n)        # S/J: ~80% of pre-2025 MATS alumni still in safety
        keep = (1 - attr) ** (y_pre / 2)         # average retention over the pre-2030 stretch
        years_value = (y_pre - ramp) * keep + post
        years_cost = y_pre * keep + post
        ramp_years = np.minimum(1.0, y_pre)
    else:
        years_value = years_cost = np.full(n, 2.5 + post)
        ramp_years = np.zeros(n)

    # quality tiers
    if sw["tiers"]:
        t = TYPES[apptype]
        p_good = rng.beta(*t["good"], n)
        p_exc = np.minimum(rng.beta(*t["exc"], n), 1 - p_good)
        p_marg = 1 - p_good - p_exc
        q_marg = rng.uniform(0.10, 0.30, n)
        q_exc = rng.lognormal(np.log(5.0), 0.45, n)
        tiers = [(p_marg, q_marg), (p_good, np.ones(n)), (p_exc, q_exc)]
    else:
        q_marg = np.full(n, 0.85)
        tiers = [(np.ones(n), np.full(n, 0.85))]   # R: the single 0.85 quality factor
    q_next = q_marg * rng.uniform(0.7, 1.0, n)     # the person at the end of the displacement chain

    total = np.zeros(n)
    by_dest = {}
    for name, (share, mult_rg, r_rg, cost_rg, tier_rg) in DEST.items():
        mult = rng.uniform(*mult_rg, n) if sw["dest"] else np.ones(n)
        r = rng.uniform(*r_rg, n) if sw["replace"] else np.zeros(n)
        if sw["costs"]:
            pay = rng.uniform(*cost_rg, n) * rng.uniform(*tier_rg, n)          # utility per year
            mentor_share = rng.uniform(0.05, 0.15, n) if name in MENTORED else np.zeros(n)
            mentor = mentor_share * 1.6 * G                                    # R: senior year ~ 80 vs 50
        else:
            pay = mentor = np.zeros(n)
        v = np.zeros(n)
        for p, q in tiers:
            kept = q * G * mult * years_value - pay * years_cost - mentor * ramp_years
            disp = np.maximum(q - q_next, 0) * G * mult * years_value
            v += p * ((1 - r) * kept + r * disp)
        by_dest[name] = v
        total += share * v
    return dict(total=total, G=G, years=years_value, by_dest=by_dest)

def summ(x):
    return dict(mean=float(np.mean(x)), p10=float(np.percentile(x, 10)),
                p50=float(np.percentile(x, 50)), p90=float(np.percentile(x, 90)))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=200_000)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    out = {}
    print("Value of one career entry (utility; $ = utility x $20,000). mean [10th-90th pct of parameter draws]")
    print(f"{'anchor':10s} {'G/yr':>6s} | " + " | ".join(f"{t:^22s}" for t in TYPES))
    for anchor in ("salary", "loaded", "canonical"):
        row = []
        for t in TYPES:
            s = simulate(t, anchor, a.n, a.seed)
            st = summ(s["total"]); out[f"{anchor}/{t}"] = st
            row.append(f"{st['mean']:6.1f} [{st['p10']:5.1f}-{st['p90']:5.1f}]")
        g = float(np.mean(draw_G(anchor, np.random.default_rng(a.seed), a.n)))
        print(f"{anchor:10s} {g:6.1f} | " + " | ".join(f"{r:^22s}" for r in row))

    print("\nBridge from the current price (unproven applicant), one change at a time, mean:")
    for anchor in ("canonical", "loaded", "salary"):
        steps = [("current rule: G x 3.34 years x 0.85", dict(horizon=False, tiers=False, dest=False, replace=False, costs=False)),
                 ("+ ramp-up and attrition", dict(tiers=False, dest=False, replace=False, costs=False)),
                 ("+ quality tiers in place of 0.85", dict(dest=False, replace=False, costs=False)),
                 ("+ destination mix", dict(replace=False, costs=False)),
                 ("+ replaceability (quality gap only)", dict(costs=False)),
                 ("+ pay and mentoring costs", dict())]
        print(f"  G anchor = {anchor}")
        for label, sw in steps:
            m = float(np.mean(simulate("unproven", anchor, a.n, a.seed, sw)["total"]))
            out[f"bridge/{anchor}/{label}"] = m
            print(f"    {label:42s} {m:7.1f}")

    print("\nBy destination (unproven, loaded anchor), mean value per entrant who ends up there:")
    s = simulate("unproven", "loaded", a.n, a.seed)
    for k, v in s["by_dest"].items():
        print(f"    {k:12s} {np.mean(v):6.1f}")
    json.dump(out, open("career_value_results.json", "w"), indent=1)

if __name__ == "__main__":
    main()

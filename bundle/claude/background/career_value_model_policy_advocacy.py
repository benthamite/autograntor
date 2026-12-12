#!/usr/bin/env python3
"""Value of one career entry into AI-safety POLICY or ADVOCACY work, in Autograntor utility units.

Usage:  python3 career_value_model_policy_advocacy.py [--n 200000] [--seed 0]

Same structure as claude/career_value_model.py (research entrants), with a "research" profile kept
here so the engine can be checked against that file's results (29 / 61 / 128).

Per entrant, conditional on entering a sustained role:

  value = sum over destinations d of share_d * E_tier[ per-year net value ] * effective years

  per-year net value, for an entrant of quality q (in units of a "good" person-year G for that track):
     not displaced (prob 1 - r_d):  q*G*dest_mult_d  -  pay_cost_d  -  mentor_cost_d
     displaced     (prob r_d):      (q - q_next)*G*dest_mult_d, floored at zero unless the entrant is harmful

  q_next is the person who would otherwise hold the seat:
     "chain"    a safety-field slot: the marginal candidate at the end of the displacement chain
     "outsider" a government, Congress or mainstream seat: someone who is not working on AI risk

Units: 1 utility = $20,000 of the platform's money (50 utility per $1M, CL-4/CL-91).
"S" = sourced figure, "R" = the user's existing rule, "J" = judgment (no good source found).
"""
import argparse, json
import numpy as np

G_RESEARCH = 50.0   # R: Canonical "researcher-year"; the user chose this (about twice loaded cost) on 2026-11-21
POST = 3 * 0.4 * 0.7  # R: 3 post-2030 years x 0.4 TAI discount x 0.7 retention

# destination tuple: share, mult range, r range, loaded cost $M range, payer's tier price range, q_next, mentored
CHAIN = "chain"
PROFILES = {
    # ---- research: copied from career_value_model.py -------------------------------------------------
    "research": dict(
        g_ratio=(1.0, 1.0), fte=(1.0, 1.0),
        tiers={"none": ((4, 16), (1.5, 98.5)), "fellowship": ((8, 12), (4, 96)), "vetted": ((13, 7), (6, 44))},
        q_exc=(5.0, 0.45), harm_p=(0.0, 0.0), harm_q=(0.0, 0.0),
        ramp=(0.3, 0.8), attr=(0.05, 0.15), mentor=(0.05, 0.15),
        dest={
            "nonprofit":   (0.34, (1.0, 1.0), (0.5, 0.9),  (0.35, 0.65), (10, 30), CHAIN, True),
            "for_profit":  (0.27, (0.6, 1.2), (0.6, 0.95), (0.40, 0.90), (0, 4),   CHAIN, True),
            "independent": (0.18, (0.4, 1.0), (0.2, 0.6),  (0.08, 0.12), (33, 50), CHAIN, False),
            "academic":    (0.15, (0.3, 0.9), (0.2, 0.6),  (0.05, 0.12), (0, 10),  CHAIN, True),
            "government":  (0.06, (0.5, 1.2), (0.4, 0.8),  (0.15, 0.30), (0, 4),   CHAIN, True),
        }),
    # ---- policy ---------------------------------------------------------------------------------------
    # g_ratio: value of a good policy-person-year / good researcher-year.
    #   S  pay ratio: Horizon fellow $113K-$130K, ControlAI policy advisor $90K-$160K, House legislative
    #      director $123K, Senate legislative assistant $93K, against the $250K research figure -> about 0.5
    #   S  informal AI-grantmaking survey (61 respondents): typical AI journalist = 1.2 typical technical
    #      researchers = 1.7 typical policy people -> policy person about 0.7 of a researcher
    #   R  the governance role factor already used in reports: 0.75
    # tiers: J, kept equal to the research tiers so the comparison isolates structure
    #   (fellowships of this kind accept 1-5%; Horizon reports 100% placement, >90% staying in policy)
    # q_exc: S/J the survey puts an extraordinary policy person at about 21 typical ones (93 / 4.33);
    #   drawn at a median of 6 good ones, a little heavier than research (5)
    # harm: S/J 80,000 Hours lists "higher risk of inadvertently doing harm than most other governance paths"
    # ramp: J longer than research ("the path to influence is long")
    # attr: S/J Horizon >90% retained; no congressional position has a median tenure above four years,
    #   but leavers mostly stay in policy
    # dest shares: J (Horizon's three tracks are executive branch, Congress, think tank; no census found)
    "policy": dict(
        g_ratio=(0.5, 0.75), fte=(1.0, 1.0),
        tiers={"none": ((4, 16), (1.5, 98.5)), "fellowship": ((8, 12), (4, 96)), "vetted": ((13, 7), (6, 44))},
        q_exc=(6.0, 0.50), harm_p=(0.03, 0.10), harm_q=(-1.0, -0.2),
        ramp=(0.5, 1.2), attr=(0.05, 0.15), mentor=(0.05, 0.15),
        dest={
            "executive":      (0.20, (0.8, 1.5), (0.8, 1.0),  (0.12, 0.25), (0, 4),   (0.0, 0.2), True),
            "congress":       (0.15, (0.6, 1.3), (0.8, 1.0),  (0.10, 0.20), (0, 4),   (0.0, 0.2), True),
            "think_tank":     (0.25, (0.5, 1.0), (0.5, 0.9),  (0.20, 0.35), (4, 20),  (0.05, 0.3), True),
            "safety_org":     (0.30, (1.0, 1.0), (0.5, 0.9),  (0.20, 0.35), (10, 40), CHAIN, True),
            "industry_other": (0.10, (0.2, 0.8), (0.6, 0.95), (0.20, 0.40), (0, 4),   (0.0, 0.2), True),
        }),
    # ---- advocacy and communications ----------------------------------------------------------------
    # g_ratio: S pay ratio: PauseAI organising manager $65K-$85K, PauseAI US executive director $90K
    #            against $250K -> about 0.3;  R the existing 0.4 per advocate-year
    #          (the survey values a professional journalist above a researcher; not used for organisers)
    # fte: R the milestone counts anyone at roughly half-time or more
    # q_exc: J reach is heavy-tailed (a few communicators reach millions); median 8 good ones
    # harm: J/R attention-seeking tactics can backfire (CL-82)
    # attr: J volunteer and organiser churn
    # dest: S PauseAI: thousands of volunteers on under $600K in total since 2023 -> most entrants are
    #         unpaid or on small stipends; shares themselves are J
    "advocacy": dict(
        g_ratio=(0.25, 0.45), fte=(0.5, 1.0),
        tiers={"none": ((4, 16), (1.5, 98.5)), "fellowship": ((8, 12), (4, 96)), "vetted": ((13, 7), (6, 44))},
        q_exc=(8.0, 0.60), harm_p=(0.05, 0.20), harm_q=(-1.0, -0.2),
        ramp=(0.2, 0.5), attr=(0.15, 0.35), mentor=(0.03, 0.10),
        dest={
            "grassroots":   (0.45, (1.0, 1.0), (0.0, 0.2), (0.03, 0.09), (20, 50), CHAIN, True),
            "org_staff":    (0.25, (1.0, 1.5), (0.5, 0.9), (0.15, 0.30), (10, 40), CHAIN, True),
            "independent":  (0.25, (0.5, 1.5), (0.0, 0.1), (0.00, 0.05), (0, 33),  CHAIN, False),
            "mainstream":   (0.05, (0.3, 1.0), (0.7, 1.0), (0.10, 0.20), (0, 4),   (0.0, 0.2), False),
        }),
}
TIER_LABEL = {"none": "no record", "fellowship": "fellowship-level / proven organiser", "vetted": "established"}


def simulate(track, tier, n=200_000, seed=0, switches=None, override=None):
    sw = dict(own_g=True, horizon=True, tiers=True, dest=True, replace=True, costs=True)
    sw.update(switches or {})
    P = dict(PROFILES[track]); P.update(override or {})
    rng = np.random.default_rng(seed)

    old_ratio = {"research": 1.0, "policy": 0.75, "advocacy": 0.4}[track]   # R: ratios in the current prices
    if sw["own_g"]:
        G = G_RESEARCH * rng.uniform(*P["g_ratio"], n) * rng.uniform(*P["fte"], n)
    else:
        G = np.full(n, G_RESEARCH * old_ratio)

    if sw["horizon"]:
        y_pre = rng.uniform(2.0, 3.0, n)
        ramp = rng.uniform(*P["ramp"], n)
        attr = rng.uniform(*P["attr"], n)
        keep = (1 - attr) ** (y_pre / 2)
        years_value = (y_pre - ramp) * keep + POST
        years_cost = y_pre * keep + POST
        ramp_years = np.minimum(1.0, y_pre)
    else:
        years_value = years_cost = np.full(n, 2.5 + POST)
        ramp_years = np.zeros(n)

    q_marg = rng.uniform(0.10, 0.30, n)
    if sw["tiers"]:
        (ga, gb), (ea, eb) = P["tiers"][tier]
        p_good = rng.beta(ga, gb, n)
        p_exc = np.minimum(rng.beta(ea, eb, n), 1 - p_good)
        p_harm = np.minimum(rng.uniform(*P["harm_p"], n), 1 - p_good - p_exc)
        p_marg = 1 - p_good - p_exc - p_harm
        q_exc = rng.lognormal(np.log(P["q_exc"][0]), P["q_exc"][1], n)
        q_harm = rng.uniform(*P["harm_q"], n) if P["harm_p"][1] > 0 else np.zeros(n)
        tiers = [(p_marg, q_marg, False), (p_good, np.ones(n), False), (p_exc, q_exc, False), (p_harm, q_harm, True)]
    else:
        tiers = [(np.ones(n), np.full(n, 0.85), False)]      # R: the single 0.85 quality factor
    q_chain = q_marg * rng.uniform(0.7, 1.0, n)

    total = np.zeros(n); by_dest = {}
    for name, (share, mult_rg, r_rg, cost_rg, tier_rg, nxt, mentored) in P["dest"].items():
        mult = rng.uniform(*mult_rg, n) if sw["dest"] else np.ones(n)
        r = rng.uniform(*r_rg, n) if sw["replace"] else np.zeros(n)
        q_next = q_chain if nxt == CHAIN else rng.uniform(*nxt, n)
        if sw["costs"]:
            pay = rng.uniform(*cost_rg, n) * rng.uniform(*tier_rg, n)
            mentor = (rng.uniform(*P["mentor"], n) if mentored else np.zeros(n)) * 1.6 * G
        else:
            pay = mentor = np.zeros(n)
        v = np.zeros(n)
        for p, q, harmful in tiers:
            kept = q * G * mult * years_value - pay * years_cost - mentor * ramp_years
            gap = (q - q_next) if harmful else np.maximum(q - q_next, 0)
            v += p * ((1 - r) * kept + r * gap * G * mult * years_value)
        by_dest[name] = v
        total += share * v
    return dict(total=total, G=G, by_dest=by_dest)


def summ(x):
    return dict(mean=float(np.mean(x)), p10=float(np.percentile(x, 10)), p90=float(np.percentile(x, 90)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=200_000)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    out = {}
    m = lambda *args, **kw: float(np.mean(simulate(*args, n=a.n, seed=a.seed, **kw)["total"]))

    print("Value of one career entry (utility). mean [10th-90th pct of parameter draws]")
    for track in PROFILES:
        g = float(np.mean(simulate(track, "none", a.n, a.seed)["G"]))
        row = []
        for tier in ("none", "fellowship", "vetted"):
            st = summ(simulate(track, tier, a.n, a.seed)["total"]); out[f"{track}/{tier}"] = st
            row.append(f"{st['mean']:6.1f} [{st['p10']:5.1f}-{st['p90']:5.1f}]")
        out[f"{track}/G"] = g
        print(f"  {track:9s} G/yr {g:5.1f} | " + " | ".join(row))

    print("\nRatio to the research price at the same tier (model), and prices at fixed ratios:")
    for track in ("policy", "advocacy"):
        r = [out[f"{track}/{t}"]["mean"] / out[f"research/{t}"]["mean"] for t in ("none", "fellowship", "vetted")]
        print(f"  {track:9s} " + "  ".join(f"{x:.2f}" for x in r))
    for ratio in (0.4, 0.75):
        print(f"  research x {ratio}: " + "  ".join(f"{out[f'research/{t}']['mean'] * ratio:5.1f}" for t in ("none", "fellowship", "vetted")))

    print("\nBridge from the current price (no-record entrant), one change at a time, mean:")
    steps = [("current rule: old ratio x 50 x 3.34 years x 0.85", dict(own_g=False, horizon=False, tiers=False, dest=False, replace=False, costs=False)),
             ("+ this track's own person-year value", dict(horizon=False, tiers=False, dest=False, replace=False, costs=False)),
             ("+ ramp-up and attrition", dict(tiers=False, dest=False, replace=False, costs=False)),
             ("+ quality tiers (with harm) in place of 0.85", dict(dest=False, replace=False, costs=False)),
             ("+ destination mix", dict(replace=False, costs=False)),
             ("+ replaceability", dict(costs=False)),
             ("+ pay and mentoring costs", dict())]
    for track in ("policy", "advocacy"):
        print(f"  {track}")
        for label, sw in steps:
            v = m(track, "none", switches=sw); out[f"bridge/{track}/{label}"] = v
            print(f"    {label:50s} {v:7.1f}")

    print("\nBy destination (no-record entrant), mean value per entrant who ends up there:")
    for track in ("policy", "advocacy"):
        s = simulate(track, "none", a.n, a.seed)
        print(f"  {track}: " + ", ".join(f"{k} {np.mean(v):.1f}" for k, v in s["by_dest"].items()))
        out[f"by_dest/{track}"] = {k: float(np.mean(v)) for k, v in s["by_dest"].items()}

    print("\nSensitivity (no-record entrant; low case, high case):")
    def sens(track, label, lo, hi):
        a_, b_ = m(track, "none", override=lo), m(track, "none", override=hi)
        out[f"sens/{track}/{label}"] = (a_, b_); print(f"  {track:9s} {label:58s} {a_:6.1f} {b_:6.1f}")
    T = lambda g, e: {"none": (g, e), "fellowship": (g, e), "vetted": (g, e)}
    for track in ("policy", "advocacy"):
        P = PROFILES[track]
        sens(track, "person-year value: bottom vs top of its range", dict(g_ratio=(P["g_ratio"][0],) * 2), dict(g_ratio=(P["g_ratio"][1],) * 2))
        sens(track, "chance of being good: 10% vs 35%", dict(tiers=T((2, 18), (1.5, 98.5))), dict(tiers=T((7, 13), (1.5, 98.5))))
        sens(track, "exceptional person: 3x vs 15x a good one", dict(q_exc=(3.0, P["q_exc"][1])), dict(q_exc=(15.0, P["q_exc"][1])))
        sens(track, "harmful entrants: double the share vs none", dict(harm_p=(P["harm_p"][0] * 2, P["harm_p"][1] * 2)), dict(harm_p=(0.0, 0.0)))
    pol = PROFILES["policy"]["dest"]
    insider = dict(pol); insider["executive"] = (0.40,) + pol["executive"][1:]; insider["congress"] = (0.30,) + pol["congress"][1:]
    insider["think_tank"] = (0.10,) + pol["think_tank"][1:]; insider["safety_org"] = (0.15,) + pol["safety_org"][1:]; insider["industry_other"] = (0.05,) + pol["industry_other"][1:]
    outsider = dict(pol); outsider["executive"] = (0.05,) + pol["executive"][1:]; outsider["congress"] = (0.05,) + pol["congress"][1:]
    outsider["think_tank"] = (0.30,) + pol["think_tank"][1:]; outsider["safety_org"] = (0.50,) + pol["safety_org"][1:]; outsider["industry_other"] = (0.10,) + pol["industry_other"][1:]
    sens("policy", "destinations: mostly safety orgs vs mostly government", dict(dest=outsider), dict(dest=insider))
    seat = dict(pol)
    for k in ("executive", "congress", "industry_other"):
        seat[k] = pol[k][:5] + ((0.3, 0.6),) + pol[k][6:]
    sens("policy", "government seat otherwise held by someone 30-60% as useful", dict(dest=seat), dict())

    # ---- what the policy price claims about the field ------------------------------------------------
    # S about 500 non-technical AI-safety FTEs (field growth analysis, 2025)
    # the unachieved political rows on the Canonical list sum to 1,890,000
    g_good = out["policy/G"]
    avg_q = 0.45                      # J: average person's value relative to a good one, across the tier mix
    field = 500 * g_good * avg_q      # utility per year
    out["implied"] = dict(field_per_year=field, four_years=4 * field, share_of_unachieved_rows=4 * field / 1_890_000,
                          pause_points=4 * field / 1_000_000)
    print(f"\nImplied claim: 500 FTEs x {g_good:.0f} x {avg_q} = {field:,.0f} a year; over four years {4 * field:,.0f}, "
          f"which is {4 * field / 1_890_000:.1%} of the unachieved political rows (or {4 * field / 1e6:.1%} on the pause treaty alone)")
    json.dump(out, open("career_value_policy_advocacy_results.json", "w"), indent=1)


if __name__ == "__main__":
    main()

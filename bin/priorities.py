#!/usr/bin/env python3
"""Reference scorer for Priorities -- the Kin Score as you weigh it.

Applies a Priorities file to one or more published Kin Score blocks and prints
each provider's priority score, the published composite beside it, why they differ,
and whether a floor excludes it. Read-only: it writes nothing anywhere.

    bin/priorities.py priorities/examples/agent-builder.yml block.yml [block.yml ...]
    bin/priorities.py --check            # every example + fixture; kin-score.yml must reproduce

A block is the provider record's `score:` + `agent_readiness:` (YAML or JSON), plus -- for
`checks.must_have` (priorities 0.2) -- the provider's `kin_checks:` (all/<slug>/kin/checks-*.yml).

The arithmetic is the scorer's own (api-search/signals/score.rb, composite):

    composite = base + sum(w_c * (x_c - against_c)),  clamped to 0-100

where against_c is the conditional facet's peer mean when the rubric re-centres it,
otherwise base. Priorities change exactly two things: the weights inside `base`
(and may add agent_readiness to it), and a multiplier on each w_c. Which conditional
facets APPLY is read from the block's composite_breakdown, never decided here.
"""
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
BASE = ["discoverability", "contract_quality", "contract_governance",
        "operational_transparency", "developer_ergonomics", "access_clarity"]
POOL = BASE + ["agent_readiness"]
CONDITIONAL_CAP = 0.5


def load(path):
    text = Path(path).read_text()
    return json.loads(text) if str(path).endswith(".json") else yaml.safe_load(text)


def rubric(version):
    path = ROOT / "rubric" / f"scoring-{version}.yml"
    if not path.exists():
        sys.exit(f"no rubric snapshot for {version}: {path}")
    return load(path)


def base_weights(k, rub):
    """Relative weights -> normalized weights over the pool.

    Facets the file leaves out keep the rubric's proportion, scaled into the file's
    own units: missing_f = rubric_f * (sum of given weights / sum of their rubric
    weights). agent_readiness has no rubric weight, so leaving it out means 0.
    """
    rw = {f: float(rub["facets"][f]["weight"]) for f in BASE}
    rw["agent_readiness"] = 0.0
    given = {f: float(v) for f, v in (k.get("weights") or {}).items()}
    scale_from = sum(rw[f] for f in given if rw[f] > 0)
    scale = (sum(v for f, v in given.items() if rw[f] > 0) / scale_from) if scale_from else 1.0
    raw = {f: given.get(f, rw[f] * scale) for f in POOL}
    total = sum(raw.values())
    if total <= 0:
        sys.exit("every weight is 0: a Priorities file has to care about something")
    return {f: v / total for f, v in raw.items()}


def facet_values(block, rub):
    """Base facets under their current names, accepting the emits_as aliases."""
    alias = {cfg["emits_as"]: name for name, cfg in rub["facets"].items() if cfg.get("emits_as")}
    raw = (block.get("score") or {}).get("facets") or {}
    vals = {}
    for name, v in raw.items():
        vals.setdefault(alias.get(name, name), float(v))
    missing = [f for f in BASE if f not in vals]
    if missing:
        raise ValueError(f"score block is missing facets {missing}")
    ar = (block.get("agent_readiness") or {}).get("score")
    vals["agent_readiness"] = float(ar) if ar is not None else 0.0
    return vals


def newest_groups():
    """The newest rubric snapshot that has Agent Readiness groups (0.44.1+): its agent_readiness block and
    authorship credits. Older snapshots have the same dimensions and no groups."""
    def ver(p):
        return tuple(int(x) for x in p.stem.split("-")[1].split("."))
    for path in sorted((ROOT / "rubric").glob("scoring-*.yml"), key=ver, reverse=True):
        rub = load(path)
        if (rub.get("agent_readiness") or {}).get("groups"):
            return rub["agent_readiness"], {**rub["provenance"]["credit"], "unknown": 0.9}
    sys.exit("no rubric snapshot with agent_readiness.groups")


def credit_of(dim, value, authorship):
    """The share of a dimension's points a published grade earned; None when it does not apply."""
    if value is None or value == "na":
        return None
    if value is True:
        return 1.0
    if not value:
        return 0.0
    return float((dim.get("credit") or {}).get(value, authorship.get(value, 0.0)))


def agent_readiness_as_weighed(k, block):
    """-> (value, failed must-haves, notes). All multipliers 1 returns the published score itself."""
    ar = block.get("agent_readiness") or {}
    published = float(ar["score"]) if ar.get("score") is not None else 0.0
    mine = k.get("agent_readiness") or {}
    mult, must = mine.get("groups") or {}, mine.get("must_have") or []
    if all(float(v) == 1 for v in mult.values()) and not must:
        return published, [], []
    layer, authorship = newest_groups()
    dims = {d["id"]: d for d in layer["dimensions"]}
    unknown = [g for g in mult if g not in {x["id"] for x in layer["groups"]}] + [m for m in must if m not in dims]
    if unknown:
        sys.exit(f"unknown Agent Readiness group or check: {', '.join(unknown)}")
    grades = ar.get("dimensions") or {}
    credit = {i: credit_of(d, grades.get(i), authorship) for i, d in dims.items()}

    rule, failed = layer["must_have"], []
    for m in must:
        met = m in rule["na_is_met"] if grades.get(m) == "na" else (credit[m] or 0) >= rule["min_credit"]
        if not met:
            failed.append(f"must have {m}")

    def rebuilt(weigh):
        earned = possible = 0.0
        for g in layer["groups"]:
            # The scorer publishes each group's score with the block (roadmap#1378): exact, so it wins.
            scored = (ar.get("groups") or {}).get(g["id"])
            if scored is not None:
                pts = sum(dims[i]["points"] for i in g["dimensions"] if credit[i] is not None)
                earned += weigh(g["id"]) * pts * float(scored) / 100
                possible += weigh(g["id"]) * pts
                continue
            for i in g["dimensions"]:
                if credit[i] is not None:
                    earned += weigh(g["id"]) * dims[i]["points"] * credit[i]
                    possible += weigh(g["id"]) * dims[i]["points"]
        return earned / possible if possible else 0.0

    plain = rebuilt(lambda g: 1.0)
    if all(float(v) == 1 for v in mult.values()) or not plain:
        return published, failed, []
    value = published * rebuilt(lambda g: float(mult.get(g, 1))) / plain
    return max(0.0, min(100.0, value)), failed, [f"agent readiness {published:.1f} as you weigh it: {value:.1f}"]


def normalize_block(block):
    """Accept both published shapes.

    provider record (0.28+):  {score: {facets, composite_breakdown, ...}, agent_readiness: {...}}
    kin/ artifact (older):    {kin_score: {facets, agent_readiness, regulatory, ...}}
    """
    if "kin_score" in block:
        ks = block["kin_score"]
        return {"score": ks, "agent_readiness": ks.get("agent_readiness") or {}}, ks.get("slug")
    return block, (block.get("score") or {}).get("slug")


def legacy_adjustments(score, rub):
    """Blocks without composite_breakdown disclose only the regulatory facet."""
    reg = score.get("regulatory") or {}
    if not reg.get("applies") or reg.get("score") is None:
        return []
    means = rub.get("regime_means") or {}
    mean = means.get(reg.get("regime_id"), means.get("_default"))
    return [{"facet": "regulatory", "weight": rub["facets"]["regulatory"]["weight"],
             "score": reg["score"], "mean": mean}]


def priority_score(k, block):
    block, _ = normalize_block(block)
    score = block.get("score") or {}
    notes = []
    scored_under = str(score.get("schema_version", "") or k["rubric"])
    if scored_under != str(k["rubric"]):
        notes.append(f"block scored under rubric {scored_under}, Priorities written for {k['rubric']}")
    try:
        rub = rubric(scored_under)        # the block's own rubric: its weights reproduce its composite
    except SystemExit:
        rub = rubric(k["rubric"])
        notes.append(f"no snapshot for rubric {scored_under}; using {k['rubric']}")

    x = facet_values(block, rub)
    x["agent_readiness"], missing, ar_notes = agent_readiness_as_weighed(k, block)
    notes += ar_notes
    n = base_weights(k, rub)
    rw = {f: float(rub["facets"][f]["weight"]) for f in BASE}
    base = sum(n[f] * x[f] for f in POOL)
    rubric_base = sum(rw[f] * x[f] for f in BASE)

    mult = k.get("conditional") or {}
    breakdown = score.get("composite_breakdown")
    adjustments = (breakdown or {}).get("adjustments") or []
    if breakdown is None:
        adjustments = legacy_adjustments(score, rub)
    active = []
    for a in adjustments:
        w = float(a["weight"]) * float(mult.get(a["facet"], 1))
        active.append({"facet": a["facet"], "w": w, "rubric_w": float(a["weight"]),
                       "x": float(a["score"]), "mean": a.get("mean")})
    total_w = sum(a["w"] for a in active)
    if total_w > CONDITIONAL_CAP:
        notes.append(f"conditional share {total_w:.2f} capped at {CONDITIONAL_CAP}")
        for a in active:
            a["w"] *= CONDITIONAL_CAP / total_w

    def contrib(a, b, key="w"):
        against = float(a["mean"]) if a["mean"] is not None else b
        return a[key] * (a["x"] - against)

    uncapped = rubric_base + sum(contrib(a, rubric_base, "rubric_w") for a in active)
    # An older block hides some conditional facets (upsert at 0 is the usual one). Whatever
    # the disclosed arithmetic cannot account for is carried forward UNCHANGED -- it is the
    # provider's, not ours to re-weight. A block with a breakdown has no residual.
    residual = 0.0
    if breakdown is None and score.get("composite") is not None:
        residual = float(score["composite"]) - max(0.0, min(100.0, uncapped))
        if abs(residual) >= 0.05:
            notes.append(f"{residual:+.1f} from conditional facets this block does not disclose, carried as-is")
    mine = max(0.0, min(100.0, base + sum(contrib(a, base) for a in active) + residual))
    reproduced = max(0.0, min(100.0, uncapped + residual))
    if breakdown is not None and abs(float(breakdown.get("uncapped", uncapped)) - uncapped) > 0.1:
        notes.append(f"breakdown says uncapped {breakdown['uncapped']}, arithmetic gives {uncapped:.2f}")

    # Why it moved: each facet's share of the base difference, largest first.
    why = sorted(((f, (n[f] - (rw.get(f, 0.0))) * x[f]) for f in POOL), key=lambda t: -abs(t[1]))
    why += [(a["facet"], contrib(a, base) - contrib(a, rubric_base, "rubric_w")) for a in active]
    why = [(f, round(d, 1)) for f, d in why if abs(d) >= 0.5]

    floors = k.get("floors") or {}
    act = {a["facet"]: a["x"] for a in active}
    failed = list(missing)
    for f, floor in floors.items():
        v = mine if f == "composite" else x.get(f, act.get(f))
        if v is not None and v < floor:          # a conditional floor binds only where it applies
            failed.append(f"{f} {v:.1f} < {floor}")

    failed += check_must_haves(k, block)

    return {"priority_score": round(mine, 1), "kin_score": score.get("composite"),
            "reproduced": round(reproduced, 1), "excluded": failed, "why": why, "notes": notes}


def check_must_haves(k, block):
    """priorities 0.2: Kin Score checks a provider has to have EARNED. Read from the provider's kin_checks
    file, which lists every missed or partial check and, since roadmap#348, the ids that did not apply.
    Earned = none of those. A file without the N/A ids cannot tell earned from not-applicable, and a
    block without the file cannot tell anything: either way the check is not shown to be earned, so it
    does not pass."""
    want = ((k.get("checks") or {}).get("must_have")) or []
    if not want:
        return []
    kc = block.get("kin_checks") or {}
    na = kc.get("na")
    not_earned = {r.get("id") for r in kc.get("checks") or [] if r.get("status") in ("missed", "partial")}
    out = []
    for cid in want:
        if not isinstance(na, list):
            out.append(f"check {cid}: not known (no checks file with N/A ids)")
        elif cid in not_earned or cid in na:
            out.append(f"check {cid}: not earned")
    return out


def report(name, r):
    delta = r["priority_score"] - float(r["kin_score"]) if r["kin_score"] is not None else 0
    line = f"{name:28} priority_score {r['priority_score']:5.1f}  kin score {r['kin_score']}  ({delta:+.1f})"
    if r["excluded"]:
        line += "  EXCLUDED: " + "; ".join(r["excluded"])
    print(line)
    for f, d in r["why"][:4]:
        print(f"{'':30}{d:+.1f}  {f}")
    for note in r["notes"]:
        print(f"{'':30}note: {note}")


def check():
    fixtures = sorted((ROOT / "priorities" / "fixtures").glob("*.yml"))
    examples = sorted((ROOT / "priorities" / "examples").glob("*.yml"))
    bad = 0
    for ex in examples:
        k = load(ex)
        print(f"\n== {k.get('name', ex.stem)}")
        for fx in fixtures:
            r = priority_score(k, load(fx))
            report(fx.stem, r)
            if r["kin_score"] is not None and abs(r["reproduced"] - float(r["kin_score"])) > 0.1:
                print(f"  FAIL: rubric arithmetic gives {r['reproduced']}, block says {r['kin_score']}")
                bad += 1
            if ex.stem == "kin-score" and abs(r["priority_score"] - float(r["kin_score"])) > 0.1:
                print(f"  FAIL: the default Priorities must reproduce the Kin Score")
                bad += 1
    print(f"\n{'FAIL' if bad else 'ok'}: {len(examples)} priorities x {len(fixtures)} blocks, {bad} failures")
    return 1 if bad else 0


def main(argv):
    if argv[:1] == ["--check"]:
        return check()
    if len(argv) < 2:
        print(__doc__)
        return 2
    k = load(argv[0])
    for path in argv[1:]:
        report(Path(path).stem, priority_score(k, load(path)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

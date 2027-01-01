# Priorities

**The Kin Score, weighed by what you care about.**

The Kin Score answers one question the same way for everyone: *how ready is this API to be
discovered, understood, adopted and operated?* Its weights are fixed by the rubric, because a public
rating has to mean the same thing to every reader.

The people choosing an API don't all care about the same things. An agent builder cares most about
access and Agent Readiness. A regulated fintech cares most about governance and regulatory posture.
A weekend developer cares most about pricing clarity and docs. A **Priorities** file writes those
down: one small open file that re-weights the Kin Score's own facets. Applied to a provider, it gives
that provider's **priority score**: the Kin Score as you weigh it.

A Priority score is never the Kin Score. It is computed from the same published facets with your weights,
and shown *beside* the Kin Score, never in place of it. Each provider still has one Kin Score.
Each reader gets their own priority score.

## The file

```yaml
priorities: "0.2"
name: Agent builder
rubric: "0.30.0"
weights:                 # relative -- any non-negative numbers, renormalized to 1
  agent_readiness: 30
  access_clarity: 25
  contract_quality: 20
  discoverability: 10
  developer_ergonomics: 10
  operational_transparency: 5
  contract_governance: 0  # 0 = ignore
conditional:             # multipliers on the rubric's conditional weights
  regulatory: 1          # 1 = as the rubric, 0 = ignore, 2 = double
  open_source: 0
floors:                  # hard minimums -- below one, the provider is excluded
  agent_readiness: 30
agent_readiness:         # inside Agent Readiness
  groups:                # multipliers, 1 = as the rubric
    act_safely: 2
  must_have: [mcp_server]  # a provider without it is excluded
checks:                  # Kin Score checks (0.2)
  must_have: [change_log_present]  # excluded unless earned
dimensions:              # your part of the catalog: -2 to 2, changes order only
  country: { germany: 2 }
  access: { enterprise: -1 }
```

Schema: [`schema/priorities.schema.json`](../schema/priorities.schema.json).
Presets: [`examples/`](examples/). [`kin-score.yml`](examples/kin-score.yml) is the Kin Score
itself written as Priorities, and it must reproduce every published composite exactly.

### Rules

- **Weights are relative.** Write `3` and `1`, not `0.75` and `0.25`. The scorer renormalizes, so
  no file is invalid just because its numbers don't add up.
- **Agent Readiness sits beside the facets.** In the Kin Score, Agent Readiness is a separate score
  and is never blended in. A Priority score may blend it in, because it is your number and not the rating.
- **Agent Readiness has parts.** Its checks fall into six groups: `understand`, `act_safely`, `agent_tools`, `onboard`,
  `run_and_pay` and `find`. A multiplier from 0 to 3 changes how much a group counts inside Agent Readiness. With every
  group at 1 the scorer uses the published Agent Readiness score as it is.
- **Must-haves exclude, like floors.** `must_have` names single Agent Readiness checks. A provider meets one by earning at
  least 40% of its points, so a file somebody else derived for it does not count. A read-only API meets
  `idempotency`, `reversibility_documented` and `dry_run_mode`, because it has nothing to retry or undo.
- **Kin Score checks can be must-haves too (0.2).** `checks.must_have` names checks by the rubric's own ids
  (`/v1/ratings/rubric` lists them). A provider meets one only by EARNING it: partial credit does not count,
  and neither does a check that does not apply to it. A provider whose checks file cannot tell earned from
  not-applicable is not shown to meet it, so it does not pass. There are no per-check weights: a check
  either matters enough to require or it counts through its facet.
- **Facets you leave out keep the rubric's proportions,** scaled to the units of the facets you did
  write. A file that only mentions three facets still scores the other three, in the same ratio the
  rubric uses. To ignore a facet, write `0`.
- **Conditional facets apply where the rubric says they do, and nowhere else.** `regulatory`,
  `open_source` and `upsert` only count for providers they apply to. A multiplier changes how much
  one counts, never whether it applies. Peer-mean re-centring is kept, so a regulated provider
  at its regime mean still gains or loses nothing from the regulatory facet. The combined conditional
  share is capped at 0.5.
- **Floors exclude, weights rank.** "Never show me anything under 40 on operational transparency" is
  a filter, not a preference. A floor on a conditional facet only applies where that facet applies.
- **Dimensions change order, not the score.** Facets say how good an API has to be for you. Dimensions
  (`industry`, `capability`, `area`, `tag`, `country`, `region`, `artifact`, `access`) say which part of the
  catalog is yours. A ranking adds 10 points per level to its quality term. Within one dimension only the
  strongest raise and the strongest lower count, and the total is capped at 40 either way. The priority
  score ignores them, so the reference scorer does too.
- **Pin it to a rubric.** The rubric changes, so `rubric:` records the version the file was written
  against. Facet renames are mapped through the rubric's `emits_as` aliases. A facet added later takes
  its rubric proportion until you give it a weight.

## The arithmetic

Exactly the scorer's own (`api-search/signals/score.rb`), with two things changed:

```
kin score  = base   + Σ wc  · (xc − againstc)       base   = Σ rubric_wf · xf   (6 facets)
priority_score  = base'  + Σ wc' · (xc − againstc')      base'  = Σ yours_f   · xf   (6 facets + agent_readiness)

wc'      = rubric_wc × your multiplier   (Σ capped at 0.5)
againstc = the peer mean where the rubric re-centres the facet, otherwise base
```

When a file changes the group multipliers `m`, `xf` for agent_readiness becomes:

```
rebuilt(m) = 100 · Σ m_g · earned_g / Σ m_g · possible_g      (checks marked n/a are left out)
x          = published score · rebuilt(m) / rebuilt(all 1)
```

Points earned come from the grades a score block publishes. A few authorship discounts are not in those grades, so the
result is scaled by the provider's own published score. That keeps the default exact.

Both are clamped to 0–100. Which conditional facets apply is read from the block's
`composite_breakdown`. Older blocks don't have one: the reader rebuilds the regulatory adjustment
from the block's own rubric (`regime_means`) and carries any remaining difference forward unchanged
(usually `upsert` or `open_source`, which older blocks don't disclose). The scorer prints a note
whenever it does this.

## Reference scorer

```bash
bin/priorities.py priorities/examples/agent-builder.yml path/to/score.yml [...]
bin/priorities.py --check     # every preset × every fixture; the default must reproduce
```

For each provider it prints the priority score, the Kin Score, the difference, the facets that caused it,
and any floor that excludes the provider. It is read-only and writes nothing.

## Priorities on APIs.io

The format, the math and the reference scorer are open, and anyone can compute a priority score. APIs.io
does the same calculation for you, live, across the whole catalog:

- **[Your Priorities](https://apis.io/priorities/) and [your stack](https://apis.io/stack/) are saved to your
  account,** free on the Learn plan. Both are **private**, because a stack shows your dependencies.
- **Your priority score takes the Kin Score's place in the ranking.** APIs.io search blends how well a result
  matches with the provider's Kin Score. With saved Priorities it uses your priority score there, plus
  your dimensions. Nothing else in the ranking changes, so **the default Priorities give exactly the public order.**
- **Your stack leads.** A result from your stack that properly matches the query comes first: the exact API,
  then other APIs from a provider in your stack. One that does not match gets no lift.
- **Floors remove providers** below your minimum, except a company you searched for by name.
- **Every moved result says why:** "in your stack", "strong on access clarity (your priority)", "safe for agents
  to retry and undo (your priority)", "Germany (your priority)".
- **Agents get the same ranking.** REST and MCP search use your saved profile; `stack=none` and
  `priorities=none` turn it off for a request. A one-off file or stack on a request, and the numeric priority
  score, are part of the Access plan. A one-off file is never stored.

You can see your priority score for any single provider by running the reference scorer yourself.

## Status

`priorities: "0.2"`: draft, adding `checks.must_have` (roadmap#1372). A 0.1 file is still valid and means
the same thing. The format may change before 1.0. The `--check` fixtures are five real
provider records (Stripe, Twilio, GitHub, Plaid, Arena AI under rubric 0.28.1, taken from
`api-search/providers/_providers/`, each with a `composite_breakdown`) and one block marked
synthetic in the 0.30.0 shape. The default preset reproduces all six composites exactly.

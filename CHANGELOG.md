# Kin Score — Changelog

The Kin Score rubric is versioned (`schema_version`). Each entry records what changed and why.
Published rubric snapshots live in [`rubric/`](rubric/). The operational rubric and scorer are
maintained in the `api-search` repository (`signals/_data/scoring.yml` + `signals/score.rb`); this
changelog and the snapshots here are the canonical public record.

> **Backfilled 2026-08-12.** Entries 0.9.4 through 0.11.0 were written after the fact, from the
> commits in `api-search/signals`. The record had fallen seven versions behind while the work
> itself was well documented in commit messages — and 0.11.0 in particular shipped inside an
> unrelated delist commit (`a324bf8`) whose message never names it. The rule that every rubric
> change is visible here and in the ROADMAP exists precisely so a published score can be traced
> to a published rubric; these are reconstructed to close that gap.
>
> **All eight versions shipped 2026-08-11 and went live in one rebuild**, which took published
> scores straight from 0.9.1 to 0.11.0. Anything scored or quoted before that date is on the
> older rubric.


## Market layer — design signed off, 2026-10-29

Not a rubric version: the Market layer is a standalone, unweighted block ([`MARKET-LAYER.md`](MARKET-LAYER.md)).
Kin signed off draft 1 as a design, with three edits:
- **Position labels are provisional,** `undeclared` included, on the same terms as the depth number.
- **The network-directory weight is settled at 0.9.** The two overlapping rows are merged into one.
- **Section 9 names the live correction path:** apis.io `report_correction` and `dispute_finding`.

No provider number moves; the layer carries no weight until it has been stable across several weekly releases.

## 0.47.0 — 2027-01-01

Five new Agent Readiness checks for operational APIs: the calls an agent needs to keep running an integration after
it has been set up (roadmap#1417 to #1422, epic #1423). All are additive. A provider whose first-party contracts do not
show the operation is marked not applicable, not failed. No composite weights, facet checks or band cuts change.

- **Health API** (`health_api`, 2 points): a health or status endpoint an agent can poll.
- **Credential and Identity API** (`credential_identity_api`, 2 points): an endpoint that tells the caller which
  credential (1.0) or which account (0.5, a whoami) it is using.
- **Self-served OpenAPI** (`openapi_self_served`, 2 points): the API serves its own contract from one of its own paths
  (`documented`, 0.5; `verified` is reserved for a later live probe).
- **Key Lifecycle API** (`key_lifecycle_api`, 3 points): the caller's API keys can be created, revoked and rotated
  through the API. All three earns full credit, two earns most (0.67), and revoke or rotate alone earns partial (0.33).
  Creating a key on its own is not graded here. Keys under a project count, except on localization APIs, where a
  project's keys are translation strings.
- **Webhook Operations** (`webhook_operations`, 2 points): a webhook can be tested, its deliveries listed and a
  delivery replayed. Graded the same way.
- **Rate Limit Signal** gains a `configured` grade (0.75) for an endpoint that reports the caller's live limits.

**What moves** (candidate scorer against the 0.46.3 run, 64,086 providers): 2,701 earn Health API; 287 credential
and 1,766 identity; 573 Self-served OpenAPI; Key Lifecycle 118 full, 683 most, 80 partial; Webhook Operations 157 full,
241 most, 484 partial. Agent Readiness rises for 3,939 providers. It falls slightly for 700, because a partial grade
counts the new check at part credit (the largest fall is 1.2 points). 103 agent bands move up (88 aware to ready, 15
ready to native), and none move down. Composite Kin Scores do not change. The new code was also run on the 0.46.3
rubric, and every difference from the baseline traced to data written during the run.

## 0.46.3 — 2026-12-31

A correction to one Agent Readiness check. No new checks, no weight, credit or cut changes, and no Kin Score composite
moves.

- **Machine-Readable Auth grades the strongest scheme, not the first.** When a provider's contracts declared both a
  fixed secret (an API key or bearer token) and OAuth or OpenID Connect, `auth_clarity` was decided by whichever was
  listed first: `bearer` (0.35) or `negotiable` (0.75). Now OAuth or OpenID Connect counts wherever it is listed.
  Mutual TLS and signed requests still grade `bound`, a served discovery document still outranks a declared scheme, and
  OAuth with only the implicit or password flow still doesn't count as `negotiable`.

**What moves** (scorer run on 1,198 providers whose contracts declare OAuth or OpenID Connect and another method): 214
go from `bearer` to `negotiable`, each up 2.3 to 3.1 Agent Readiness points. Seventeen agent bands change, all up: 14 to
agent-ready and 3 to agent-native. The 214 were scored again on top of 0.46.2 with the same result. 214 is a minimum:
143 more candidates had no provider page to score.

## 0.46.2 — 2026-12-31

A correction to one Agent Readiness check. No new checks, no weight, credit or cut changes, and no Kin Score composite
moves.

- **Usage API reads paths behind an `/api` prefix (roadmap#1416).** `usage_api` (2 points) matched `/v1/usage` but not
  `/api/v1/usage`. Whether `/api` sits in the server URL or in the path is a drafting choice, not a difference in what
  the provider publishes. Both now count. Everything else about the check is unchanged: the OpenAPI must be the
  provider's own, the operation must be a GET, `/balance` stays out, and absence is N/A.

**What moves** (scorer run on 441 providers, 0.46.0 against 0.46.2): 273 providers go from N/A to full credit, among
them LaunchDarkly, Prefect and Datadog. 272 Agent Readiness scores rise, by 0.7 on average and 1.2 at most, and none
fall. Seven agent bands change, all agent-aware to agent-ready. None of the 161 comparison providers moved.

**Known limit, not changed here.** The check accepts one path segment after the usage word, so a few price lists
(`/credits/packs`, `/credits/rates`) earn it as well. That was true before this release.

There is no 0.46.1. That number was held by the Machine-Readable Auth change, which shipped as 0.46.3.

## 0.46.0 — 2026-12-30

One new Agent Readiness check. No facet weight, band cut or regime mean changes, and no Kin Score composite moves.

- **Account Access for Automation** (`account_automation`, 12 points, graded, slot 36, group *Get in without a person*).
  Can a customer's own automation reach the pages where accounts and keys are managed? Wherever a provider has no API
  for it, creating, rotating and revoking keys happens there. The provider's sign-in page is loaded in a stock browser,
  with no sign-in, no stealth and no CAPTCHA solving. Twelve points puts it level with the MCP server, second only to a
  machine-readable contract.
  - **`open` (1.00):** the sign-in page loads in an ordinary automated browser.
  - **`limited` (0.50):** it loads only in a normal browser window, or it is blocked and an agent can register for a
    credential by API.
  - **Nothing:** it is blocked and there is no such route. A technical block counts only after two runs on different
    days agree. Reviewed terms that prohibit automation count the same as a technical block.
  - **N/A:** not probed, inconclusive, blocked in one run only, or last probed more than 45 days ago.
  - **Also N/A without a machine-readable contract.** A sign-in page that loads does not make a company with no API
    description usable by an agent. Without this rule about 2,400 providers would have left human-only on that alone.
- **A confirmed block caps the band.** A provider that earns nothing here cannot band agent-ready or agent-native,
  because an agent there needs a person at the first step. It bands agent-aware at most, and `band_gated_from` names
  the band its score alone would have earned. The agent-native and agent-ready gates now chain. N/A and `limited` pass.

**Limits of the evidence.** The probe runs from one network location. Of 120 random providers with a sign-in link, 82
were open, 3 loaded only in a normal window, 3 were blocked in both, and 32 were inconclusive, mostly because the link
was not a sign-in page.

**What is expected to move** (an estimate from the 2026-12-16 catalog, not a scorer run): about 6,100 Agent Readiness
scores, +4.4 on average, between -3.3 and +7.6. About 1,040 agent bands change: 720 agent-aware to agent-ready, 322
agent-ready to agent-native, and one down. If a second day confirms every technical block, 51 go down instead of one:
44 from agent-ready and 7 from agent-native, all to agent-aware. Cuts unchanged.

**Update 2027-01-02: the second-day check has run.** The rubric is unchanged. The probe now asks for more evidence:

- **A refusal needs proof.** An error status alone no longer counts as a block, because paused, offline and private
  sites return the same codes. The page or its headers must show an anti-bot system or a human check.
- **Result.** Of 227 providers rechecked, 149 are confirmed blocked, 75 are inconclusive and stay N/A, 2 loaded only in
  a normal window, and 1 loaded normally.
- **What the 149 earn.** 50 have no machine-readable contract, so they stay N/A. 35 let an agent register for a
  credential by API, so they earn half. 64 earn nothing.
- **Bands.** 38 of those 64 go down to agent-aware: 31 from agent-ready and 7 from agent-native. This replaces the 51
  above. It is an estimate from provider pages scored on 0.42.1, not a scorer run.
- **Still one network location.** Both runs came from the same one, so a block may be specific to it.

## 0.45.0 — 2026-12-29

One new Agent Readiness check, one tightened, and API pages that say which contract checks their own document passes
(roadmap#1302, #1304, #1231). Kin approved all three on 2026-12-29. No facet weight, band cut or regime mean changes,
and no Kin Score composite moves.

- **Self-Serve Billing API** (`billing_self_service_api`, 2 points, graded, slot 35, group *Run and pay*, roadmap#1302).
  Can an agent read and set its own spend by API? Asked only of usage-priced providers: a plans file whose
  `pricing_basis` is `per-call` or `usage-other`. Read from the billing-api file derived from the provider's own
  OpenAPI (`harvest-billing-api.py`, with the managed-object guard that keeps campaign, card and tenant budgets out).
  Full credit for a write that sets a spend limit plus a read of cost, balance, usage or the limit itself; partial for
  one of the two; nothing for a file with neither. **N/A** without a billing-api file, because there absence means
  "not derived yet", not "measured empty". 37 full (OpenAI, Telnyx, Cloudflare, Google Cloud, Oracle, Koyeb and
  about 20 agent-era providers), 336 partial, 703 with a file and neither.
- **`billing_declared` is held.** It would read the plans `billing:` block, which only 69 providers carry while the
  `--billing` harvest (roadmap#1303) is opt-in. It ships once that harvest is the default.
- **Agentic Commerce: a document is a declaration** (roadmap#1304). A UCP/ACP discovery document on the provider's own
  domain with no live payment challenge now grades `documented` (0.50) instead of `self` (1.00). `self` needs the live
  x402 or MPP challenge itself, on the provider's own domain. 182 providers move, Telnyx among them: its ACP document
  names `api.telnyx.com`, and every probed route answers 401 with no challenge. A Shopify storefront's UCP still
  earns `platform` (0.25); the capability is real, and it is the platform's.
- **Per-API contract checks** (roadmap#1231). The scorer already ran every per-document contract check on every API
  page's document and kept only "N of M documents pass". It now keeps each document's result, and the API page shows
  it: "this API's document passes 15 of 18 contract checks" (18 for an OpenAPI page, 5 for AsyncAPI; fewer when a
  per-operation check does not apply to a document with no operations), with the misses listed. Evidence only:
  nothing here is a per-API score, and the provider's score does not change.

**What moved** (0.44.1 vs 0.45.0, over the 6,952 providers holding any evidence these changes read; every other
provider is unchanged by construction): 1,189 Agent Readiness scores, 983 down and 206 up, between -2.5 and +1.0.
30 agent bands change: 13 agent-ready to agent-aware, 6 agent-native to agent-ready, 6 agent-aware to human-only
(all six on a document-only `documented` grade), 5 agent-aware to agent-ready (billing partial credit). The downs are
mostly the 703 usage-priced providers whose billing-api file shows no self-serve control: the dimension now applies to
them and they earn nothing (-0.2 to -1.1). Cuts unchanged.

## 0.44.1 — 2026-12-29

The scorer publishes each provider's six group scores in its `agent_readiness` block, as `groups`: 0 to 100 each,
`null` when nothing in the group applies. They are computed from the points the score is built from, so they carry
every authorship discount, and the reference scorer uses them when they are there. No score changes.

The Agent Readiness checks get six named groups (roadmap#1375). No check, point, credit, weight or band changes, and no
score moves.

- **The groups,** each answering one question about an agent using the API: Understand it (37 points), Act safely (37),
  Agent tools (35), Get in without a person (32), Run and pay (23), Find it (19). Every dimension is in exactly one.
- **`must_have`** says when a provider meets a check a reader requires: it earns at least 40% of the points. On a read-only
  API the three write-safety checks are met, because there is nothing to retry or undo.
- **Why now.** 34 checks and one number is too coarse to act on. [Priorities](priorities/) can now weigh each group and
  require single checks. Agent Readiness stays a separate score and is still never part of the Kin Score.

## 0.44.0 — 2026-12-28

Three corrections to how existing checks read their evidence (roadmap#1354, #1340, #1332). No new checks and no facet
weight, band cut or regime mean changes.

- **Machine-Readable Auth decides `bound` first, on the resource's evidence** (`auth_clarity`, roadmap#1354). Before
  0.44.0 any provider serving a discovery document graded `served` before the `bound` test ran, so a provider offering
  DPoP the usual way could never reach `bound`. Now `bound` is decided first, and it needs the API's own evidence: a
  `mutualTLS`, `http`/`dpop` or `http`/`signature` scheme in a first-party contract, or RFC 9728 protected-resource
  metadata listing `dpop_signing_alg_values_supported`, `dpop_bound_access_tokens_required: true` or
  `tls_client_certificate_bound_access_tokens: true`. An authorization server advertising those fields is **not**
  enough: Keycloak, Okta, Auth0 and Entra publish them by default, and a bound token the API never checks binds
  nothing. Measured 2026-12-28 over the 13,362 providers graded `served`: counting authorization-server
  advertisement would have moved 907 (894 on advertisement alone); the resource rule moves 163. Agent readiness
  +0.6 to +0.8 each; composite unchanged.
- **An open wallet sign-in is registration without a human** (roadmap#1340). A password login needs an account a
  person already made; a wallet sign-in needs only a keypair the agent generates, so the first sign-in is the
  sign-up. A POST that declares `security: []` on a path with an `/auth/` segment and a `wallet`, `web3`, `siwe` or
  `siws` segment is graded `documented`, like the existing credential-issuing rule. Measured over 46,759
  provider-published OpenAPIs: 8 providers gain it; 655 unsecured login-style routes stay out.
- **Sign-up POSTs are onboarding, not writes** (`write_classification.lookup_posts.onboarding`, roadmap#1332). A
  POST that creates the *caller's own* account (signup; register under auth, account, user or agent; and their
  verify / confirm steps) no longer makes a read-only API count as accepting writes, so it is not docked on
  create-or-update and idempotency. 13 providers move to read-only, once the data step re-derives the upsert
  surface; a bare word list would have flipped 27, 10 of them wrongly.

## 0.43.0 — 2026-12-21

Two additive Agent Readiness dimensions and one open-source portfolio check: per-operation cost (roadmap#1238),
standard rate-limit headers (#1239) and registry-matches-release (#1281). No facet weight, band cut or regime mean
changes. Neither new dimension can lower a provider's Agent Readiness: a provider without the signal is na.

- **Per-Operation Cost** (`per_operation_cost_declared`, 2 points, graded, slot 33). The provider's own OpenAPI
  (not one API Evangelist authored) carries a cost, price, credit, quota or x402 payment extension *with a value*
  on at least half its operations (`full`), or, failing that, declares a per-call charge response header such as
  `X-Credits-Charged` on at least half (`partial`). A key name alone is not a price. An AI gateway can meter per
  call only from cost the contract publishes. Measured 2026-12-18 over the 13,063 providers with a first-party
  OpenAPI: 636 carry a cost extension (480 of them x402 offers) and 204 a charge header.
- **Standard Rate-Limit Headers** (`ratelimit_headers_declared`, 2 points, graded, slot 34). The provider's own
  OpenAPI declares the IETF `RateLimit` or `RateLimit-Policy` response header on at least one operation (`full`),
  or only the earlier draft's `RateLimit-Limit` / `-Remaining` / `-Reset` (`partial`). Vendor `X-RateLimit-*`
  earns nothing here: a gateway needs a per-vendor parser to read it, and `rate_limit_signal` already credits
  having limits at all. Measured 2026-12-18: 329 providers declare the current fields (2.5%), 181 only the draft
  names (1.4%), 602 vendor headers (4.6%).
- **Registry matches release** (`os_registry_release_agree`, open_source facet, 6 points, a share). Of the
  provider's compared consumer-repo packages, the share whose latest registry version equals the repo's latest
  stable GitHub release (`verify.py` writes `version_drift: false`). A pair whose major versions differ by more
  than one is a mismatched pairing and leaves the denominator; na without a current assessment stamped
  `version_drift_checked` and at least one compared package. Scored per provider, so one large portfolio
  (Gravitee's 64 drifts) cannot decide a cohort. Measured 2026-12-19: 613 packages compared across 71 providers,
  128 drifting once the mismatched pairs are set aside.
- **Effect,** from full-catalog snapshots of 0.42.1 and 0.43.0 (57,899 providers each). 420 providers earn the
  cost check (346 full, 74 partial) and 495 the header check (315 full, 180 partial). 59 providers' open-source
  facet moves on the registry check. No provider changes composite band: 49 composites move, by at most 0.7.
  Agent readiness moves for 847 providers, 747 up and 100 down (at most +1.6 / -0.5; a partial grade adds the
  check's points to the denominator). 10 providers move up an agent band (8 agent-aware to agent-ready,
  2 agent-ready to agent-native), none down. Band cuts are unchanged.

## 0.42.1 — 2026-12-18

Band cuts re-cut; nothing else changes (roadmap#1300).

- 0.41.0's `reg_domain_security_posture` is a graded check almost every provider partly passes (SPF alone is at
  90%), so composites drifted up: at the unchanged cuts, 832 providers changed band against 0.40.0, 820 of them up.
- Each cut now sits where it keeps the population at or above it as it was under 0.40.0: exemplar 66.5 -> 66.6,
  strong 54.3 -> 54.4, developing 39.3 -> 39.4, thin 26.2 -> 26.4, emerging 11.0 -> 11.2.
- Against 0.40.0, 470 providers change band, 360 up and 110 down: the ones whose measured posture differs from
  their peers', not a catalog-wide lift.
- Calibrated on full-catalog snapshots of 0.40.0 and 0.42.0 (54,499 providers each, `score.rb --snapshot`).
  No checks, points, weights or regime means change.

## 0.42.0 — 2026-12-17

Two additive Agent Readiness dimensions: an MCP Registry listing and model metadata (roadmap#1279, #1241). No
facet weight, check, band cut or regime mean changes, so no composite moves because of this release.

- **MCP Registry Listing** (`mcp_registry_listing`, 2 points, graded). The provider's MCP server is listed in the
  official MCP Registry (registry.modelcontextprotocol.io) under the provider's OWN namespace: a reverse-DNS name on
  its website domain, or `io.github.<owner>` on one of its GitHub organisations. The registry verifies both at
  publish. `hosted` (full credit): that entry's remotes include the provider's own MCP endpoint. `listed` (half):
  a first-party entry pointing elsewhere. Read from the weekly registry probe (`engine/mcp-registry/`); a run older
  than 21 days is not read. A listing only under another namespace earns nothing: the registry cannot tell a
  founder's own account from a republisher, so neither can the score. Measured over 7,892 providers with an MCP
  server: 4,331 first-party (3,375 pointing at their own endpoint), 841 only under another namespace, 2,720 not
  listed. Graded at 0.42.0: 3,158 hosted, 919 listed.
- **Model Metadata** (`model_metadata`, 2 points, graded). For an AI provider, its own OpenAPI (not one API
  Evangelist authored) lists models at `GET /models` and the response schema names a context window and a price
  (`full`) or one of them (`partial`), with property names followed through `$ref`s and composition. That is what
  an AI gateway routes and meters by. "AI provider" means an AI-surface tag, or the same contract serves an
  inference path (`/chat/completions`, `/completions`, `/embeddings`, `/messages`, `/responses`,
  `:generateContent`); `/models` elsewhere means 3D or data models. A bare model list is N/A. Graded: 43 full,
  41 partial.

Measured over the full catalog against 0.41.0: 4,145 providers carry one of the two signals (16 carry both).
Their agent readiness rose for 3,892 and fell for 133, median +0.8. A half-credit grade lowers a provider already
above 50%, as with every graded dimension; 126 of the 133 are `listed`. 172 changed agent band, 170 of them up
(84 human-only to agent-aware, 72 agent-aware to agent-ready, 14 agent-ready to agent-native). Slots 31 and 32;
not drawn in the glyph.

**A correction to 0.41.0's measurement.** The domain-security records were re-probed on 2026-12-17 and gained
`dnssec_validated`; the re-probed files reached the scoring host between 16:00 and 18:00, while 0.41.0's
full-catalog run was in progress, so that run read a mix of old and new records. With every record re-probed,
`reg_domain_security_posture` grades DNSSEC for nearly every provider, and most domains fail it: the regulatory
facet sits about 0.5 lower for some 48,000 providers than 0.41.0's figures imply, roughly 0.1 off the composite.
That movement comes from the probe data, not from either release; the 0.41.0 scorer and the 0.42.0 scorer give
identical composites on today's records.

## 0.41.0 — 2026-12-17

Domain security is graded, and two additive Agent Readiness dimensions (roadmap#1300, #1280, #1240).

- **Domain security, graded** (`reg_domain_security_posture`, 6 points, regulatory facet). Since 0.28 the pipeline
  has probed every provider's domains (SPF, DMARC, CAA, DNSSEC, HSTS) and nothing read the values. The check is
  now the share of measured signals that pass: SPF; DMARC at `quarantine` or `reject` (`p=none` does not enforce);
  CAA; HSTS on every reachable host; DNSSEC only where a validating resolver confirmed the chain. The row graded
  is the provider's own website domain, so a docs domain listed first does not stand in for the company's. A
  probe older than 180 days, a hand-written record, or none is N/A, and a signal the probe did not measure is
  left out rather than failed. `reg_security_disclosure`'s rule text no longer claims DomainSecurity counts for
  it (it never did).
- **Agent-Facing Licence Coverage** (`oss_license_coverage`, 2 points, graded, additive). Every SDK, CLI, agent
  skill, agent kit, GitHub Action and Terraform provider carries a licence a machine can read (full), or three
  quarters do (half). Read from the open-source portfolio assessment for every assessed provider, not only
  open-source-delivery ones.
- **Usage API** (`usage_api`, 2 points, additive). The provider's own OpenAPI (not one we authored) GETs the
  caller's usage, credits, quota or consumption, top level or under the account. `/balance` is out: on a bank it
  is the product, not the meter.
- **Measured** on the full catalog (54,359 providers), same data, 0.40.0 vs 0.41.0: the composite moves for 47,273 providers,
  45,996 up and 1,277 down, median +0.3, range -0.5 to +0.9. It reaches that far because every provider carries a
  regime (38,176 of them `horizontal`) and 52,546 have a current probe; the drops are providers already strong on
  the regulatory facet whose domains fail the new check (Slack 80.9 -> 80.5: the website on record, slack.dev,
  publishes no SPF, DMARC or CAA). Agent Readiness moves for 949 (909 up), median +0.7, at most +1.6; 18 move up a
  band. Licence coverage grades 105 full and 111 most of 216 assessed providers with agent-facing repos; 765
  providers publish a usage API in their own contract.
- No weights, band cuts or regime means change. Bands were checked and not re-cut: 1,046 composite band changes (1.9%), 1,033 up and
  13 down, almost all at the margins of the minimal / emerging cut (533). Band populations move by under 4% each
  (minimal 22,037 -> 21,505; exemplar 1,233 -> 1,275), so the cuts still sit at the same points in the distribution.

## 0.40.0 — 2026-12-17

The install-string check can fail again (roadmap#1228).

- **What was wrong.** `os_install_verified_share` (8 points, Open Source Surface) is registry-confirmed install
  strings over confirmed plus NOT-FOUND. The NOT-FOUND names are withheld from the public artifact
  (roadmap#1272), and the per-repo count that replaced them was on none of the 354 current assessments, so the
  share was verified over verified: 1.00 for every provider it applied to. A check nobody can fail is not a
  measurement.
- **The rule now.** The check is N/A until the assessment states its NOT-FOUND count: an integer
  `rollup.invocations_not_found`, a per-repo `invocations_not_found_count` on a consumer repo, or an inline
  NOT-FOUND entry. Older artifacts carry `invocations_not_found` as an emptied list of names, and an empty list
  is not a zero. The open-source skill writes the count on every re-assessment, so the check returns provider by
  provider.
- **And a source label is not a registry.** `source-git`, `source-only`, a bare `github` and `n/a` were counted
  as verified (554 install strings). They are now neither verified nor NOT-FOUND, here and in Open-Source Agent
  Tooling.
- **Measured** on the 354 current assessments: the check applies to 1 (was 351), and to none of the 36 providers
  whose product is open source. Their facet is scored on the other seven checks until re-assessed; the composite
  moves at most 1.2 points, and not at all for a provider already perfect on the facet. No provider loses
  Open-Source Agent Tooling. No weights, points, band cuts or regime means change.

## 0.39.0 — 2026-12-16

AI standards follow inference, not industry (api-search/signals#43).

- **What was wrong.** AI & Biometrics yields to a sector regime, so a bank's credit-decision model or a clinic's
  ambient scribe was scored only against banking or health standards. ISO/IEC 42001, NIST AI RMF and C2PA earned
  it nothing on `reg_named_standard_conformance`.
- **The rule now.** `ai_biometrics.standards_follow_tags: true`. When a provider's whole normalised tags hit the
  AI & Biometrics tag set and it is matched to another regime, the AI standards are added to its regime's list for
  that check. Whole tags only; the sector still owns the regime and the regime mean.
- **Why.** 140 AI bills watched across US federal and state, UK, Canada and the EU ask for AI-specific posture
  whatever the industry: disclosure (5 jurisdictions), minors (8), impact assessment (6). 13,178 providers expose
  inference; 1,157 were scored as AI.
- **Measured** on the full catalog, same code with and without the flag: 2 of 54,313 providers move, both up
  (waniwani +1.0, agentifai +0.9); no band changes. No weights, points, band cuts or regime means change.

## 0.38.0 — 2026-12-16

A stored external id is not a match key (roadmap#1276).

- **What was wrong.** `upsert_alternate_key` ("the caller declares the key to match on", 10 points) credited any
  `external_id` / `externalId` / `external_key` field in a request body. A plain create that stores the caller's
  id on the record ("Create Category", "Create a new patient") earned the same points as an operation that matches
  on it. Across 269,347 specs, 761 of the 1,163 providers credited earned it that way.
- **The rule now.** An external id counts as a path, query or header parameter, or in the body of an operation that
  is otherwise a create-or-update, or whose own words say it matches, upserts, syncs, replaces or is keyed on it.
  Selector keys (`idProperty`, `match_on`, `on_conflict`, `id_type`) count anywhere; the alternate-key path shape is
  unchanged. Detection lives in the engine scan (`upsert_scan.py`) and its stamp `upsert-surface.json`.

Measured on the full catalog against 0.37.0: 730 providers fall on the upsert facet, the median by 2.8 composite
points (10 of 36 facet points at weight 0.1). 147 drop a band: 55 exemplar to strong, 54 strong to developing,
34 developing to thin, 4 thin to emerging. No weights, points or band cuts change.

## 0.37.0 — 2026-12-15

Regulatory checks read what a provider's evidence says, not which words it contains (roadmap#1255-#1275).

- **Conformance is read as entries.** Every file in `conformance/` is read (it was the first three), any top-level
  list of entries carrying an `id`, and only `conforms: true` counts. A sentence that says a standard "could not
  be verified" no longer earns the check it denies (#1255, #1258).
- **Standard ids are normalised** through `conformance_id_aliases` and `conformance_id_prefixes`, published in the
  rubric: `tmforum-open-api`, `oidc-ciba`, `fapi-1.0-advanced`, `camara-*`, `us-core-*`, `obie-*` (#1257).
- **CAMARA** credits a conforming entry or `x-camara-commonalities` declared in the provider's own specs, not a
  mention (#1255, #1256).
- **Consent model** needs a consent pointer, consent or purpose scopes, a conforming consent entry, or a FHIR
  `Consent` resource in the provider's OpenAPI. Plain OAuth scopes (already credited by `reg_oauth_scopes`) and a
  scopes file declaring zero scopes earn nothing; the word "consent" in negated prose earns nothing (#1260-#1263).
- **Certification** needs an independent issuer: an off-domain register or certificate URL, an Attestations row
  naming an issuer, or a conforming entry citing an off-domain URL. Self-declared and negated claims no longer
  count (#1264-#1266).
- **FHIR.** CapabilityStatements are parsed (JSON or YAML, `resourceType: CapabilityStatement`) and distinct
  `rest[].resource[].type` counted, so a minified `/metadata` counts every resource (#1267). SMART configuration is
  found under `well-known/` or `fhir/` at any depth.
- **FAPI and mandate checks** read affirmative statements only (negations and URLs stripped) and require the
  regime's standards to conform with resolvable servers.
- **Telecommunications regime** gains a `not_within` guard (multi-carrier, low cost carrier, motor carrier, sim
  racing, life sim, subscriber management, ...): 32 providers leave the regime (#1259).
- **Contract quality.** Example detection walks `allOf`/`oneOf`/`anyOf`/`items`/`properties`; rate-limit headers
  count only when a header `$ref` resolves.
- **Open source.** Install-share counts consumer repos only, with the skill's per-repo NOT-FOUND count as the
  denominator (#1272, #1273).

Measured on the full catalog (54,186 rows) before release: 2,578 composites move, 1,695 up and 883 down, by at
most 2.5 points. 84 change band (32 up, 52 down). The regulatory facet moves for 1,113 providers (895 down: the
false credits removed); contract quality rises for 2,285; agent readiness rises for 719, 102 of them
agent-aware to agent-ready and 19 agent-ready to agent-native. No dimension, weight, point value or band cut
changed, so the bands were not re-cut.

## 0.36.0 — 2026-12-15

An operation that says it is a read is scored as a read (roadmap#1288).

- **Declared reads.** The upsert and idempotency checks apply to providers that write, and a POST counted as a
  write unless its path or summary looked like a search or lookup. A POST operation now also counts as a lookup when
  the operation itself declares it: `x-read-only: true` (also `x-readonly`, `x-readOnly`), `x-side-effect: none`
  (or `false`), or an MCP `readOnlyHint: true` under `x-mcp` or `x-annotations`. A declaration outranks the
  summary guess, so a "Create scan" that stores nothing can say so. New key:
  `write_classification.lookup_posts.declared_read_markers`.
- **Operation only.** The same flags on a schema property mean a server-set field, not a safe request, and never
  count. A string `"true"` does not count.
- **Rejected: inferring reads from response shape.** "200 is the only 2xx, no `Location`, no PUT/PATCH/DELETE"
  was measured over all 15,041 providers with specs and would have made 2,982 of 12,858 scored providers read-only,
  Slack, Telegram, DynamoDB and EC2 among them: RPC APIs document their writes that way.

Measured 2026-12-15 over the catalog's contracts: 10 providers mark operations this way, every marked operation a
plain read (`quote-credits`, `GetRiskScoreAddressBatch`, `list_projects`, `check_uniqueness`). Their marked POSTs
leave the write count; one provider (all four of its writes marked) becomes read-only, so upsert and idempotency
become not applicable for it. No points, weights or bands change. A provider moves only when its contract carries a
mark and its write surface is re-derived on re-profile.

## 0.35.0 — 2026-12-10

Agent skills are graded by shape, the way MCP servers are.

- **The Agent Skills agent-readiness dimension is graded, not binary.** It used to pay its points for any skills
  artifact. The 2026-12-10 Agent Skills market sweep read every SKILL.md providers publish: in the catalog, at
  `/.well-known/agent-skills/index.json` on 61,028 of their own hosts, and in their own GitHub organizations.
  4,385 providers carry a grade from it.
- **Credit:** `verified` 1.0 (own skills, at least 90% clean against the spec's required checks and at least half
  saying when to use them); `partial` 0.6 (own skills that miss either bar); `documented` 0.4 (a catalog skills
  artifact the sweep did not read); `platform` 0.25 (only skills a docs platform or shared template generated --
  ReadMe generates one identical skill for 131 providers' docs sites). Skills API Evangelist wrote still earn nothing.
- **Family organizations** (apache, microsoft, azure) credit a repository only to the listing it belongs to.

Whole catalog (39,260 providers, scorer calibration snapshot, 0.34.0 vs 0.35.0): no composite score and no composite
band moves -- the dimension lives only in the standalone Agent Readiness layer. Agent readiness changes for 7,912
providers (1,904 up, 6,008 down; range -2.6 to +3.2, mean -0.01). 496 change agent band, in both directions
(176 agent-ready -> agent-aware, 133 agent-aware -> agent-ready, 101 human-only -> agent-aware, 62 the reverse,
19 agent-native -> agent-ready, 5 the reverse). Agent bands are not re-cut.

## 0.34.0 — 2026-12-08

A card is not always a payment card (roadmap#1249).

- **Regime word matching gains `not_within`.** The strong tier splits a provider's tags into words so `Credit Cards`
  matches the Payments tag `card` (0.10.0). `card` is a bare head noun, the same trap 0.10.4 closed for the weak
  tier: `Trading Card Games`, `Card Games`, `Greeting Cards`, `Business Cards` and `Green Cards` put providers that
  move no money under PCI-DSS and card-network rules. A regime may now list compounds; a provider tag containing one
  (whole words, singularised) does not lend its words to that regime. Whole-tag matches and every other regime are
  unchanged.
- **Payments lists** trading card, card game, greeting card, business card, green card, sports card, handwritten card,
  christmas card, playing card, card database, card search, card price, card recognition -- every non-payment compound
  among the catalog's word-only `card` matches. Gift, credit, corporate, prepaid, virtual and debit cards still match.

Whole catalog (46,905 built pages, regime assignment by the scorer's own `regulatory_regime_for`, 0.33.0 vs 0.34.0):
43 providers change regime -- 42 Payments -> horizontal, 1 (ellis, immigration HR) -> employment/payroll. Their
Regulatory Posture is re-scored against the right regime; no other provider and no other facet moves, so the bands
are not re-cut. Reported by ValoTCG (a trading-card price-data API) on api-evangelist/valotcg#1.

## 0.33.0 — 2026-12-07

The command line is an agent surface.

- **New agent readiness dimension, Agent-Drivable CLI** (8 points, glyph slot 28, graded by quarters). Read from the
  provider's captured `cli/` artifact: installable from a package manager (2), non-interactive auth (2),
  machine-readable output (2), a documented command surface (1), an MCP or agent mode (1). Structured capture fields
  (`install_verified`, `auth.non_interactive`/`env_vars`, `output_formats`/`json_flag`, `agent.*`) are read first,
  text second. A CLI known only from an `apis.yml` pointer earns the quarter floor. A capture recording that no CLI
  exists is a miss; no capture and no pointer is N/A. The open-source portfolio is not read: Open-Source Agent
  Tooling (0.32.0) already credits a registry-confirmed CLI repo.
- **Weight:** below MCP Server (12), because a CLI needs a shell sandbox and a local install; above Agent Skills (5),
  because a CLI executes where a skill only instructs.
- **`cli_present` 3 -> 4 points**, level with `mcp_server_present`, also earned from a real `cli/` capture.

Whole catalog vs 0.32.0 (39,078 rows): composite 2,394 up / 18,909 down (at most +1.9 / -0.4; the extra
Developer Ergonomics point lands in every denominator); agent readiness 1,637 up / 1,535 down (+5.2 / -3.9; the
downs are providers whose capture records no CLI); 272 composite and 151 agent band moves, all at band edges.

## 0.32.0 — 2026-12-06

Every artifact counts, payment challenges are measured weekly, keyless registration is read from the contract, and the
open-source portfolio is scored (roadmap#1204, #1206, #1207, #1214, #1224-#1228, #1232).

- **Every plan and rate-limit file counts** (roadmap#1204, kin-score#8). The largest count is read, not the first file's.
  15 providers gain Access Clarity, 7 gain Operational Transparency; Xquik 83.1 -> 87.7.
- **Payment challenges, x402 and MPP, measured weekly** (roadmap#1206, #1214, kin-score#10). Agentic Commerce reads the
  newest weekly `probe-payment-challenges.py` run: the operations a provider's own OpenAPI marks as paid, every provider
  whose spec names x402 / `x-payment-info` / MPP, and an MPP `WWW-Authenticate: Payment` challenge beside x402. Negative
  control kept; nothing paid. 377 providers answered on 2026-12-06 (42 the week before); 350 gain the credit.
- **Keyless registration from the contract** (roadmap#1207). A credential-issuing POST declaring `security: []` in the
  provider's own OpenAPI earns Registration Without a Human at `documented` (0.5). 150 providers.
- **The open-source portfolio** (roadmap#1224-#1228, #1232). Four `open_source` checks read the portfolio artifact:
  install strings that resolve (8), consumer repos current (8), machine-readable licences (6), usable without the
  platform (4). N/A without an assessment from the last 90 days; the delivery gate is unchanged. New additive agent
  dimension **Open-Source Agent Tooling** (2 points, glyph slot 27): 26 providers.
- **#1205 / kin-score#9** needed no change: 0.29.0 already made the OpenAPI version checks a ladder.

Whole catalog vs 0.31.0 (52,406 rows, 9 data-drift providers excluded): composite 28 up / 5 down (at most +5.1 / -0.9);
agent readiness 503 up / 0 down (at most +5.6); 45 agent-band promotions.

## 0.31.0 — 2026-12-06

Three agent readiness dimensions read what providers already publish (roadmap#1215, #1216, #1217). No facet, check or
composite weight changes, and no composite score moves.

- **Pagination reads composed schemas** (roadmap#1215). A collection response or its cursor fields written as `allOf`
  (a base envelope plus a page wrapper, each by `$ref`) was invisible to Pagination Ratio. `allOf` parts are now merged,
  nested ones included, before the check. 103 providers with no visible collection GET now have one, and 60 of them
  paginate at least part of it; of those already measured, 75 move up and 15 move down, because some of the newly
  visible collections are not paginated. A boolean JSON schema (`true`) no longer raises.
- **Declared no-auth is an answer** (roadmap#1216). A provider whose `authentication/` profile declares only
  `type: none` was graded as if it had said nothing. Auth Clarity now grades it `open`, at full credit. Mixed schemes
  keep the grade the other scheme earns. 116 providers move to `open`.
- **A served `/.well-known/apis.json` counts** (roadmap#1217). Well-Known Catalog credited only RFC 9727 `api-catalog`.
  A 200 from a host that is not a catch-all, whose body parses as an APIs.json index, now counts too. 22 providers gain it.

Whole catalog, 0.30.0 vs 0.31.0 (52,406 rows): 331 providers move on agent readiness, 273 up (at most +7.7) and 58 down
(at most -2.1, all pagination). 36 change agent band; 33 of them move up.

## 0.30.0 — 2026-11-26

Which OAuth discovery document decides, where it may come from, and one new agent readiness dimension
(roadmap#1185-#1188). No facet, check or composite weight changes: every number that moves is agent readiness.

- **The document that protects the API decides** (roadmap#1187). Dynamic Client Registration, Delegated Identity and
  Auth Clarity read the first saved discovery document in file order. They now read a selection, best tier first: an
  issuer the API's own Protected Resource Metadata names in `authorization_servers`; a document on an API host; one on
  the provider's own domain; any other. Salesforce Experience Cloud portals (`/services/oauth2/`) are never selected --
  portal sign-up is not API onboarding. 157 providers whose only discovery document was such a portal lose the credit;
  8 more whose only registering document was one lose Dynamic Client Registration (Xero, Databricks). Amazon's
  workforce SSO (`midway-auth.amazon.com`) is not API onboarding either: 131 AWS providers whose profiles saved it lose
  the Delegated Identity and Auth Clarity credit it gave them.
- **The documents the census found count** (roadmap#1185, #1186 part 1). The weekly standards census finds PRM, RFC
  8414 and OIDC documents the provider's profile never saved (47% of PRM servers). `network/_qc/onboarding_documents.json`
  keeps the rubric's fields and the scorer reads them beside the profile under the same own-domain rule. A PRM's
  `authorization_servers` are followed, and the issuer's metadata is kept only when it names itself (RFC 8414 s3.3).
  1,235 providers gain Protected Resource Metadata. Following the 401 `resource_metadata` pointer is deferred.
- **Unattended Agent Grants** (roadmap#1188, new, 2 points). Device authorization, CIBA, token exchange or an ID-JAG
  grant profile in a selected document is `served`; an OpenAPI `deviceAuthorization` flow is `documented` (0.5).
  Additive: absent is n/a, so nobody is rescaled. Only a document the provider operates counts (PRM-named, API host
  or own domain), so a profile that saved Google's IdP does not inherit Google's grants. 973 providers serve one.
- **Measured, not scored** (roadmap#1189, recommended; Kin's call): Auth.md (a draft served in five or more shapes)
  and Poppy (mostly Wix and Shopify templates, not providers). See `parity/external-checklists.yml`.

Modelled on 43,905 providers, same pages and onboarding documents under both rubrics. Composite: no provider moves.
Agent readiness: 3,012 move, 2,713 up and 299 down (168 portal, 131 Midway), median mover +7.7, at most +21.2 / -14.8;
mean 13.20 -> 13.72; 1,334 agent band changes, 1,133 upward; agent-native 1,364 -> 1,331. No band re-cut.

## 0.29.0 — 2026-11-23

Seven scorer defects, each a place where the code credited something other than what the rubric says
(roadmap#1166-#1172). Two of them were also rubric decisions, and are stated as such.

- **Examples are keys, not words** (roadmap#1166). Request/Response Examples (agent readiness, 7 pts) and Examples
  present (contract quality, 4 pts) counted an operation whenever the text of its request or responses contained
  "example": "for example" in a description counted, and an example on a shared component schema did not. Both now
  count an `example`/`examples` key on a media type, a parameter, or the schema it references, after one level of
  local `$ref` (components/examples included). 2,390 providers' examples grade rises and 863 fall.
- **Typed Event Surface is graded** (roadmap#1167, decided). A Webhooks docs link earned the same 6 points as an
  AsyncAPI document. A contract (AsyncAPI, or webhooks/callbacks in the as-published OpenAPI) is now `verified`; a
  docs link alone is `documented` at 0.25, the same credit Request/Response Examples gives a docs link. 341
  providers move to `documented`. Authorship still applies, published as `score.provenance.events`.
- **OpenAPI versions are a ladder** (roadmap#1169, decided). openapi_3_0 / 3_1 / 3_2 were exclusive, so moving
  from 3.1 to 3.2 earned nothing while keeping a stale 3.1 copy beside the 3.2 one earned both. Each check now asks
  "at or above", read from the version the provider published.
- **AsyncAPI 3.0 read correctly** (roadmap#1171). `channels.<x>.messages` is a map in 3.0, and every message failed
  the payload test, so a correct 3.0 document scored about half. A server's own `security` now counts for Server
  security schemes. Publishes an AsyncAPI spec (12 pts) is n/a for a provider with no event surface, as the
  section always said; it had stayed in every denominator.
- **Contact-us is not published pricing** (roadmap#1168). Pricing published (4 pts) no longer credits a pointer to a
  contact, demo or quote page, nor a provider whose structured plans all read contact-for-price; 338 providers move.
  plan_count is unchanged.
- **An idempotency key is not a match key** (roadmap#1170). The caller declares the key to match on (upsert, 10 pts)
  no longer credits `idempotency_key`, and now detects the alternate-key path shape (Salesforce's
  `/sobjects/{OBJECT}/{FIELD}/{value}`) when the operation names the key. 218 providers lose it, 1 gains it.
- **A self-hosted APIs.json must be served** (roadmap#1172). Self-hosts the APIs.json index (4 pts) read only the
  host of apis.yml's url and fetched nothing. It now needs a parsing index at /apis.json or /.well-known/apis.json on
  the provider's own host, probe-verified behind a negative control. 1,606 providers lose it, 160 gain it.

**Modelled 2026-11-23 on 43,788 providers**, the same pages and the same upsert scan under both rubrics. Composite:
15,616 move, 13,899 up and 1,717 down, at most +4.0 and -3.4; mean 22.08 -> 22.41, mostly the AsyncAPI presence
check leaving the denominator of providers with no events. 1,275 band changes, 1,215 of them upward; exemplar 1,004
-> 1,132. Agent readiness: 3,663 move, 2,412 up and 1,251 down; mean 13.19 -> 13.27; 545 band changes, 429 upward.
**No band re-cut**: no band empties or swells, and the largest share move is exemplar 2.29% -> 2.59%.

## 0.28.1 — 2026-11-20

Restores what the 0.28.0 candidate carried and the 0.28.0 release dropped, and settles the measured-standards
and agent-discovery questions in one release (roadmap#1155, #1160, #1161, #1162, #1163, #1164).

**Why a point release carries this much.** 0.28.0 shipped as the business-building-blocks release, built from
the live rubric rather than the 0.28.0 candidate, so the candidate's yml-defined entries -- the onboarding
descriptor dimension and the POST-lookup vocabulary -- never reached the catalog, while its `R28` code paths
did. The scorer read `lookup_posts` only when present, so that fix was silently off.

- **Onboarding Descriptor Published** (agent readiness, 3 pts) is back (roadmap#987). 39 providers publish one.
- **A POST lookup is not a write** again: `write_classification.lookup_posts` (api-evangelist/ipgeolocation#1).
- **Well-Known Catalog** also credits a served AI Catalog (`/.well-known/ai-catalog.json` with entries) or MCP
  Server Card, by the same served-document rule as everything else (roadmap#1050, #721). 2,034 -> 3,172.
- **Consent & Bot Identity is graded on deployment** (roadmap#1051): a served Web Bot Auth key directory earns
  full credit, a robots.txt Content-Signal / Content-Usage line half, an `apis.yml` type claim nothing. 109
  claim-credited providers before; 207 deployed and 2,996 signal now.
- **DNS-AID** (`dns_aid_index`, 2 pts) and **markdown content negotiation** (`markdown_negotiation`, 1 pt) are
  scored ADDITIVE ONLY: absence is `na`, so nobody is rescaled down by a dimension that did not exist yesterday
  (roadmap#1161, #1163). 259 and 4,376 providers.
- **llms.txt and Content-Signal are re-probed per provider** on every profiling wave and dated, instead of only by
  an occasional census -- a provider that shipped one after 2026-10-31 scored 0 (roadmap#1162).
- **Stable Error Semantics follows a shared error response** (`components/responses`); valid, arguably better
  OpenAPI that scored zero (roadmap#1160). Verified 4,291 -> 6,154.
- **External-checklist parity** (roadmap#1164): [`parity/external-checklists.yml`](parity/external-checklists.yml)
  maps all 22 isitagentready checks to a decision; `sync-rubric-docs.py --check` fails on an unmapped one.

**Modelled 2026-11-20**, 41,636 providers, same pages under both rubrics: composite 8,561 up, none down, 438 band
changes all upward; agent readiness 7,181 up and 14,661 down (median -0.3, worst -3.2 -- the onboarding
denominator), 1,088 band changes, 870 upward. No band re-cut.

Not in it: the #1061 aggregator rule, which needs its own measurement.

## 0.28.0 — 2026-11-13

Eight new checks, all of them the same idea: the facts as DATA, not as a page. Most of the catalog
goes down, because the denominator grew.

Access clarity and operational transparency were scored almost entirely on whether a provider
published a *page* — terms, privacy, an SLA, a deprecation notice. A page is for a person. An agent
that has to agree to terms, plan around a retirement, or know whether it may train on a response
cannot read one. These eight score the same facts as API Commons documents.

- **Deprecation policy as data** (operational transparency, 2 pts). Notice period, support window and
  channels, quoted from the provider's own page. An agent can plan around a retirement only if it can
  read the schedule.
- **Service levels as data** (operational transparency, 2 pts). An SLA4OAI document read from the
  provider's own SLA or status page. Synthetic documents never count (roadmap#1086).
- **Terms as data** (access clarity, 2 pts). An ODRL profile: permitted and prohibited use, caching,
  redistribution, notice periods. The page alone remains `terms_of_service`; this rewards what an
  agent can read *before* it agrees.
- **Data processing as data** (access clarity, 2 pts). A W3C DPV profile: data categories, retention,
  residency, subprocessors, DPA.
- **Compliance attestations as data** (access clarity, 2 pts). Framework, scope, period and how to get
  the report, quoted from the trust or compliance page.
- **Eligibility as data** (access clarity, 1 pt). Countries served and excluded, entity types,
  verification required.
- **AI usage preferences as data** (access clarity, 1 pt). The provider's stated position on AI
  training, inference and agent use, aligned with IETF AIPREF.
- **Data license as data** (access clarity, 1 pt). The license on what the API returns, SPDX where the
  page names one.

**The denominator grew and that is why scores fall**: access clarity 38 → 47 points, operational
transparency 38 → 42. Nothing was removed and no weight was re-cut, so a provider publishing none of
these scores lower today on exactly the artifacts it had yesterday. `access_clarity` moved by a factor
of 0.810 catalog-wide against a predicted 38/47 = 0.809 — the facet was diluted, not re-judged. The
`regulatory` facet moves with it because the composite scores it against the regime mean, not the
catalog (`composite = base + 0.15 * (reg - regime_mean)`), so a catalog-wide shift moves the reference
point.

Modelled 2026-11-13 on the full catalog of 39,537 providers, same pages under both rubrics. Composite:
36,422 move — 691 up, 35,731 down — median −1.6, at most −9.1 and +2.6; mean 21.95 → 20.34, median
15.60 → 13.80. 4,562 band changes, 4,553 of them downward: exemplar 901 → 533, strong 2,269 → 1,912,
emerging 10,058 → 9,070, minimal 15,487 → 17,338. Agent readiness: 2,563 move — 493 up, 2,070 down —
median −2.9, at most −10.5 and +5.0; 354 band changes, including 196 from agent-aware to human-only.
No band is re-cut: the ladder measures the same thing and the catalog has moved down it.

**What actually shipped is higher than that, because the catalog also moved.** The figures above
isolate the rubric: same pages, both rubrics, nothing else varying. The 2026-11-13 build that
published 0.28.0 also hydrated the store, re-split 58 providers, canonicalised tags at rest and
picked up providers the model did not hold (41,125 scored against the model's 39,537). Those gains
more than offset the denominator: the published distribution is exemplar 980, strong 2,186,
developing 4,732, emerging 11,246, thin 6,514, minimal 15,467 — exemplar ABOVE where 0.27.0 had it.
So a provider's published `delta` compares two different catalogs under two different rubrics and
will not match the rubric-only movement quoted here. Both numbers are real; they answer different
questions.

Adoption is real but thin, which is the argument for scoring these rather than tracking them as
observed signals: 1,984 providers earn at least one of the new access-clarity checks and 2,870 at
least one of the new operational-transparency checks.

## 0.27.0 — 2026-11-06

Three changes. No provider goes down.

- **First-party share of an OpenAPI corpus** (contract quality). A spec stamped `method: harvested` against the
  provider's own source was credited like an unmarked one, and a corpus with a few derived specs slid down from
  0.90. The first-party share now lifts the credit from 0.90 toward 1.00. Derived, scaffold and platform-generated
  corpora are unchanged.
- **`overlay_published` becomes graded** (contract governance, roadmap#809). A hosted OpenAPI Overlay still earns
  the full 4 points. No Overlay, but public evidence of a CI-enforced bundling pipeline (a Redocly, Fern or Speakeasy
  config run by a `pull_request` workflow in the provider's own GitHub org), earns half. Spectral and SDK generators
  do not count. 27 providers carry the evidence, probed read-only 2026-10-27.
- **x402 counts as agentic commerce** (agent readiness). A live x402 payment challenge earns `agentic_commerce`,
  graded like UCP and ACP: `self` on the provider's own domain, `platform` on a vendor's. The probe requires a 402
  with protocol evidence, refuses catch-all hosts, and pays nothing. 9 adopters of 132 tagged x402, 2026-10-28.

Modelled 2026-11-04 on the full catalog of 37,880 providers, same pages under both rubrics. Composite: 2,213 move,
all up, median +1.1, at most +2.2; 155 band changes, all upward. Agent readiness: 8 move, all up, at most +3.9; no
agent band changes. No re-cut.

## 0.26.0 — 2026-10-31

> **Snapshot re-frozen 2026-11-01.** Four aliases added to the rule ruleset pointer type: `OpenLint`, `OpenLint Rules`, `OpenLintRules`, `OpenLintRuleset` all count as `SpectralRules`. No check, weight or band changed, and the version does not move.

One change, to agent readiness only: **MCP Tool Quality** becomes a 6-point graded dimension (roadmap#994),
after one release as an observed signal. Annotations 2, parameter descriptions 2, hazard hints 1, weight 1;
credit rounded to the nearest quarter. Not applicable, and out of the denominator, with no live `tools/list`
capture or for a platform-authored server. Reads 641 live captures from 2026-10-27 (initialize and tools/list
only, anonymous, no tool called).

Modelled 2026-10-27 on 31,237 providers: composite unchanged; agent readiness 561 move (523 up, 38 down, median
+2.2, range -1.4 to +4.0); 42 agent-band changes, all upward; no re-cut. The catalog has grown to about 36,400
since, so the numbers at the first write will differ.

## 0.25.0 — 2026-10-22

**Reader fix 2026-10-24 — no rubric change (roadmap#1002).** `dry_run_mode` now also reads a BOOLEAN
`test` / `test_mode` / `is_test` / `sandbox` field on a mutating operation, as a parameter or a request-body
property. Stannp's Letters contract documents `test: true` ("Produce sample PDF without dispatch or charges")
and the check read false. Boolean only, so AWS Device Farm's `test` (a test-run definition) does not count.
Measured: providers credited 301 -> 386 (85 gain; Stannp, Clover, DocRaptor, DocSpring...), upward only,
about +2.7 agent readiness each (Stannp 40.2 -> 43.0, Clover 33.8 -> 36.5).

**Two graded agent-readiness dimensions, five credit corrections, no weight or band-cut changes.**
Measured against 0.24.0 on the full catalog (31,234 providers, same pages): 2,318 composites move
(2,315 up, 3 down, median +1.4, range -1.4..+4.5), 247 band changes. Agent readiness moves for
7,889 (6,449 up, median +1.4, range -4.1..+9.9), 468 agent band changes. No re-cut.

- **Pagination** (`pagination_ratio`, 5 pts, graded; roadmap#982). Share of collection GETs that
  declare paging (page/limit/offset/cursor, a Link header or a next/cursor field). Not applicable
  without collection GETs.
- **Distinct Operations** (`operation_distinctiveness`, 3 pts, graded; roadmap#983). Share of
  operations whose summary is unique within the document.
- **Operationless documents** are skipped by the per-operation contract checks (roadmap#986).
- **Security disclosure** credits a Security / VulnerabilityDisclosure / SecurityTxt pointer or a
  served security.txt, not a Security link to an auth page (roadmap#524). Done in code, not through
  aliases: aliasing the types cost 4,908 providers their regulatory points in the first model.
- **Agentic access from the served contract** (roadmap#981): `x-agentic-*` in a fetched original
  earns full credit.
- **MCP served by another record** (roadmap#958): inherits a parent's live-probed verified grade.
- **Authorship, both directions**: our Arazzo and vocabularies credited as ours (roadmap#527);
  contracts split from a fetch-verified provider original credited as theirs (roadmap#793).
- **Observed, not scored**: `mcp_tool_quality` (roadmap#994), graded from 596 live tools/list
  captures; proposed as a 6-point dimension for 0.26.0.

## 0.24.0 — 2026-10-15

**Classifier fix 2026-10-18 — no rubric change (roadmap#956).** The OpenAPI provenance reader treated any
`x-provenance` block as API Evangelist's authorship, so a provider's own claim inside it — GatiFlow's
`{method: published, publisher: GatiFlow, source: https://gatiflow.io/openapi.json}`, carried verbatim into
refine's per-API splits — paid the 0.25 `derived` floor on every contract check (Contract Quality 56 -> 33).
The reader now applies the rubric's existing `provenance.author_markers` rule (since 0.23.0) inside the block,
with the same guard: a `publisher` and an http(s) `source` beside the marker. Measured catalog-wide, two
providers move: gatiflow (4 specs) and smklog-com (3). Separately, refine's standardize step no longer cuts a
document description to its first sentence (GatiFlow's 2,049 characters had become 42). Proposed for 0.25.0
and not shipped: excluding an operationless (webhooks-only) document from per-operation checks.

**Re-frozen 2026-10-18 — planned list only, no score change.** The *Planned — deeper, spec-level checks* list
was three months old and had no roadmap behind it. `auth_scheme_strength` is removed: it shipped in 0.13.0 as
the graded `auth_clarity` (roadmap#97). `artifact_liveness` is narrowed to the half that does not exist —
type-matching and freshness on the pointer-liveness grader that already ships (roadmap#16). Every remaining
entry now carries a `status` (in build / parked) and the roadmap issue that owns it: #981
extensions_in_served_contract, #982 pagination_ratio, #983 operation_distinctiveness, #984 artifact_liveness,
#985 the two parked identity dimensions with their unpark thresholds. Same precedent as the 0.23.0 re-freeze
of 2026-10-03: nothing scored changed, so the version does not move.

**The first weekly release.** Conference-pinned releases are retired; the rubric now ships on one
day a week. 0.24.0 was built for 2026-10-09 and published 2026-10-15. No weight or band-cut changes.

**Against the scores published 2026-10-11**, full catalog (28,952 providers): 7,232 composites move
by more than 0.1 (7,044 down, 188 up, median -1.6); 1,949 band changes (1,845 down, 104 up). No band
share moved more than 1.3 points, so no re-cut. Agent readiness is not touched by this release.

- **A plans file we generated is credited as ours (roadmap#943).** A correction to our own credit,
  not a penalty on providers. Since 2026-10-07 the pipeline stamps the plans, rate-limit, schema and
  ruleset files it writes `method: generated`; 0.24.0 reads the stamp. 5,460 providers whose plans
  file we generated now earn derived credit (0.25) rather than full credit. Purdue, the worked
  example: `plans_present` 7.2 -> 2.0.
- **`finops_mapped` needs a stated unit (roadmap#942).** The 3-point check awarded for any FinOps
  artifact; nearly all 6,680 restate the FinOps framework. It now needs a billing unit, a source and
  a non-template artifact: 96 providers keep it. The network builder was corrected the same day to
  read `billingModel.primaryUnit`, where 99 of the 101 unit-stating artifacts put it.
- **Rulesets graded by the one the score uses (roadmap#795, #791).** An unmarked ruleset reads as
  derived. 174 composites fall (median -3.8), 45 band changes. Our own record rises: apis.io's
  ruleset is marked authored by apis.io.
- **Nested authorship markers count (roadmap#794).** `method:` under `x-provenance`, `x-apievangelist*`
  or `info` is read. 89 providers; 75 composites fall, median -0.9.
- **AI & Biometrics regime (roadmap#797).** EU AI Act Art. 5 / Annex III / Art. 50 / Art. 53-55, GDPR
  Art. 9, BIPA, Texas CUBI + TRAIGA, Washington RCW 19.375 + My Health My Data. Yields to every
  sectoral regime, so it only moves providers off the horizontal fallback: 763 do. New check
  `reg_biometric_retention_policy` (4 pts, BIPA s.15(a)), N/A without a biometric surface.
- **Every regime mean re-measured** (defunct excluded, 27,830 providers): horizontal 15.6 -> 15.1,
  health 12.1, payments 19.5, energy & utilities 13.2, education 18.4, government 13.3, insurance
  16.6, banking & open finance 20.4, securities & market data 20.6, employment & payroll 18.8,
  telecommunications 20.4, AI & biometrics 17.9. The re-centring alone moves composites by at most 0.1.

## 0.23.0 — 2026-09-25

**Rule text corrected 2026-09-28 — no score changed.** `multiple_apis` and `overlay_published` still
described pre-0.16/0.17 behaviour. The wording now says what the scorer has measured since then:
`api_count` counts the OpenAPI documents a provider publishes (not index entries we split from
them), and only a provider-hosted http(s) Overlay counts. The snapshot was re-frozen to match.

**The London release, published five days ahead of API Days London (30 September).** The rubric
was frozen at 0.22.0 from 2026-09-13 with this release pinned to the 30th; it went live on the
25th instead, deliberately, so the re-score would not be the last thing done before travelling.

**Most of the catalog moves.** Against the 2026-09-24 scores, defunct companies excluded: 25,659 of
26,192 composites move (7,456 up, 18,203 down, median −0.8, range −12.7..+12.5); 2,078 band
changes (1,638 down, 440 up); 3,040 agent-readiness scores move and 515 agent bands change.
**No band re-cut** — no band share moved more than 1.4 points (minimal 37.9% → 39.3%, developing
14.6% → 13.4%), and this rubric re-cuts only when a band empties or swells. Our own record moves:
apis.io 88.8 → 90.9 (#318, #323).

### The regulatory layer reaches everyone

- **A horizontal regime (roadmap#442).** The regulatory facet applied only where a sector matched,
  so 67% of the catalog was scored as if no law reached it. A `fallback: true` regime — GDPR, EU AI
  Act, Cyber Resilience Act, European Accessibility Act, DSA, Online Safety Act, US state privacy
  law, BIPA, the DOJ bulk-data rule, CASL — now applies wherever no sector matches. 16,589
  providers gain a regulatory facet. Sectoral matching is untouched.
- **Fourteen regulatory-posture checks (roadmap#444)**, 4 points each: the facet goes 108 → 164
  points. Adoption is near zero (`Subprocessors` on 9 repos, the other thirteen on none) and that
  is accepted: a rubric that never asks can never drive adoption, and the 0% rows are the work list.
- **Every regime mean re-measured.** The composite re-centres the regulatory facet on the regime's
  mean, and the 0.12.0 means were measured against a 108-point facet. Re-centring against them would
  have docked every regulated provider for checks nobody can pass yet. Measured 2026-09-25 on the
  final candidate, defunct excluded: horizontal 15.6 (n=16,589), health 12.4, payments 19.7,
  energy 13.3, education 18.6, government 13.1, insurance 16.7, banking 20.6, securities 20.9,
  employment/payroll 18.8, telecommunications 20.2; `_default` 16.0. They fall by about a third,
  which is the arithmetic of the larger facet (32.5 × 108/164 ≈ 21.4), not a change in providers.
- **Employment and payroll is a regime (roadmap#427)** — payroll, EOR, PEO, HRIS, HCM; a bare
  `lms` tag no longer places a provider in education. **`policy` no longer means insurance
  (roadmap#431)**: 48 policy-as-code and network-policy companies leave the insurance regime.

### Discoverability

- **Can an agent address your MCP server? (roadmap#318)** `mcp_endpoint_discoverable`, 4 points,
  graded by endpoint shape: addressable 1.0, documented 0.5, templated 0.0; N/A without a server.
- **Newsroom and Leadership (roadmap#452)** are canonical pointer types, 1 point each.
- **Self-hosting on a catalog host (roadmap#323).** `apis_json_self_hosted` recognises the
  provider's own domain even when it is also a catalog host.
- **A pointer has to lead somewhere (roadmap#376).** A repo-relative pointer earns credit only if
  the file exists.

### Provenance: who made it

- **Mark your own work, and it pays (roadmap#285).** `method: declared | authored | published |
  self-reported`, beside a `publisher:` and a resolvable `source:`, resolves first-party. An
  unmarked artifact drops from full credit to **0.90**, so marking authorship is worth 10% on every
  provenance-graded check. This is the change that moves most scores down; the remedy is published
  on `/rating/#provenance`. 0.75 was modelled and rejected (2,155 band changes, exemplar halved).
- **A WordPress plugin is not an MCP product (roadmap#485).** `/wp-json/mcp/...` is the
  `site-plugin` provenance class (0.25, graded `platform`); manifests whose status says someone
  else runs the server are `third-party`. 108 + 17 providers; `mcp_server` across the 112 plugin
  URLs 913 → 348 points.
- **A website or store platform's built-in endpoints are not the company's API (roadmap#676,
  #680).** Wix `/_api/mcp`, Shopify Storefront GraphQL / UCP / customer-account, WordPress
  `/wp-json` are one class, `platform-generated`, credited 0.25. Marked in the data from
  response-header evidence, never the path alone.
- **Our derivation is not your documentation (roadmap#787).** `idempotency`, `error_semantics`
  and `rate_limit_signal` earn `documented` (0.5) from a provider-level artifact. When every such
  artifact is one API Evangelist derived — its own `method:` says derived/generated/modeled — the
  grade is `derived` at 0.125 (0.5 × the derived credit 0.25), and the agent-native gate does not
  accept it. A `searched` transcription of the provider's own prose stays documented. Moves 77
  idempotency, 1,435 error-semantics and 354 rate-limit records; 120 providers leave agent-native.
- **A platform-served agent card (roadmap#461)** — fetched from a host outside the provider's own
  domains, as Microsoft Foundry does for hosted agents and Mintlify for docs sites — is credited at
  0.6 of its conformance grade: the operator's identity and content, the platform's host.

### Unrated

- **An acquisition that left nothing behind (roadmap#501).** `x-status: acquired` with no website
  and no APIs carries no rating: 220 records. An acquired company with a website or an API keeps
  its rating.

### Shipping in the same pass, not rubric changes

- A defunct company scores zero (roadmap#593).
- Protected-resource metadata and dynamic client registration re-probed live on 656 MCP hosts
  (roadmap#321, #337): PRM 360 → 891, DCR 340 → 745.
- Marketing-site base URLs removed from 3,035 API records on 1,583 providers (roadmap#569, #628),
  which lowers `base_url_per_api` where a provider's only base URL was its homepage.

## 0.22.0 — 2026-09-12

**MCP servers are graded by who built them, not only by whether they answered.**

0.6 fixed *reachability* — it stopped paying twelve points for servers nobody could connect to. It
left *authorship* alone, and authorship turns out to be most of the cohort.

| shape | providers | credit before | credit now |
|---|---:|---:|---:|
| public endpoint that answered | ~1,060 | 1.0 | 1.0 |
| **tool surface shared with other providers** | **292** | **1.0** | **0.25** |
| real server at a URL an agent cannot construct | 47 | 1.0 / 0.4 | 0.6 |
| claimed, never probed | 517 | 0.4 | 0.4 |

### What the measurement found

Clustering tool-name shapes across every MCP server that enumerates — 451 of the 472 live — finds
**292 providers (64.7%) serving a surface shared with other providers**. Eleven distinct shapes
account for all of them:

```
n=129   cancel_*, complete_checkout, create_*        one commerce fingerprint
n=62    call_wix_site_*, execute_wix_*               Wix
n=37    query_docs_filesystem_*, submit_feedback     Mintlify
n=35    search_shop_policies_and_faqs                Shopify
```

51 answer at `/wp-json/mcp/mcp-oauth-server` — one WordPress plugin installed on a company
marketing site, not 51 separate product decisions.

Every one of those 292 held the full twelve points. **That is 2,628 points paid for other people's
engineering**, inside the layer whose entire purpose is to say whether *this* provider is ready for
an agent.

### The rubric had already decided the harder half

`agentic_commerce` grades `{self: 1.0, platform: 0.25}` — the same question about a different
protocol. Answering it differently for MCP was the inconsistency; `platform` at 0.25 removes it
rather than inventing a number.

`templated` at 0.6 is new: a real server whose URL an agent cannot construct
(`https://{tenant}.mcp.example.com/mcp`). Positive evidence, so above `documented`; no self-service
path, so below `verified`.

### `templated` moves in both directions, deliberately

The proposal assumed it was a downgrade. Measured, the population is mostly the other way:

```
templated endpoints            63
  currently `verified`          5   ->  0.6   lowered: an agent cannot get in
  currently `claimed`          42   ->  0.6   RAISED: a documented template is evidence
                                              of a real server, more than a bare claim
  currently `derived`          16   ->  0     unchanged; inferred, not published
```

Net for `templated`: **+77**. Net across both grades: **−2,551**. This release mostly removes
credit.

No provider is both platform-authored and templated, so the two grades never compete.

### What this deliberately does not do

Authorship is knowable only where a server enumerates its tools. **1,055 gate `tools/list` behind
auth and are never classified** — they keep `verified`, and absent authorship is never read as
platform authorship. That is roadmap#125's rule pointed the other way: unknown is not a finding.
The correction reaches the 292 measured and no further, which is the honest reach of the evidence.

**90% of the platform verdicts rest on clusters of ten or more.** Six rest on a cluster of exactly
two, which is the weak end — a small platform and a naming coincidence look alike at that size. The
stamp records each verdict's cluster size and a `confident` flag rather than hiding the distinction.

### Mechanics

`all/0-working/derive-mcp-authorship.py` writes the verdict as a stamp, because `score.rb` cannot
run a clustering pass mid-scoring. It is **offline** — it classifies the cached enumeration probe
and never touches the network; re-probing is `audit_mcp_authorship.py --probe` on its own cadence.
Registered in `check-stamp-freshness.py`, so it heals nightly like every other derived input.

The ceiling does not move — `mcp_server` stays 12 points and the layer stays 139 — so nothing is
rescaled and no denominator changes. Only the credit earned within it.

## 0.21.0 — 2026-09-11

**The facet rename is finished.** Two facets have been emitted under two names since 0.12; the
score block now carries one name each.

| was | is | why |
|---|---|---|
| `governance` | `contract_governance` | It scores rulesets, vocabularies, conformance and overlays — **artifacts describing a contract**. It says nothing about how an organisation governs itself. |
| `commercial_clarity` | `access_clarity` | For a statutory interface or an open-data API there are no commercial terms, and that is a third of the catalog. The questions the facet asks — what does it cost, what may you do, how do you get in — still apply. |

0.12 shipped both spellings deliberately so consumers could migrate without a hard cut, and
recorded the intent to drop the old pair at 1.0, "the stable release that resets every `kin/score`
artifact anyway."

### Why it comes forward

Because the dual-emit turned out to be a live defect rather than a harmless kindness.
`/rating/facets` served **eight names for six facets**, measured on three providers:

```
access_clarity       76.3  ==  commercial_clarity   76.3
contract_governance  33.3  ==  governance           33.3
```

Anyone summing that object double-counted two of nine. The published `FacetName` enum listed
neither alias, so there was no way to learn it from the contract either. A migration aid that
silently corrupts a sum is not an aid, and the 1.0 boundary is far enough away that leaving it
meant leaving a wrong number reachable.

The 0.12 note also weighed the cost of a hard cut at ~27,300 files, "669 report bundle data files
across 118 **sold** reports" among them. That cost has largely expired: the reports were retired
on 2026-08-21 and now answer **410 Gone**, the 26,574 provider pages are regenerated by the scorer,
and the badge renderer turned out to be one file rather than 38. Measured, the real consumer count
was **15 files across 4 repos**.

### No score moves

Verified on three providers spanning the range, before and after:

```
stripe    composite 79.7 -> 79.7   band exemplar    facets identical under the rename
up-bank   composite 46.8 -> 46.8   band developing  facets identical under the rename
apis-io   composite 88.1 -> 88.1   band exemplar    facets identical under the rename
```

The keys changed; nothing measured changed. **No band re-cut**, and the weights still sum to 1.0.

### The old names still work as INPUT

`?sort=governance` behaves exactly as before. Dropping a value callers already send breaks them for
no benefit — the defect was the duplicated **output**, not the accepted input. The old spellings are
normalised at the point of use, so a request sorting by a retired key sorts correctly rather than
silently ordering every provider by `-1`.

Reading surfaces — the three glyph renderers, both provider layouts, the listing include — fall
back to the pre-0.21.0 key when a page has not been rescored yet, so nothing renders a zero in the
window between the scoring pass and the deploys that follow it.

### Also: the standalone layer versions are strings

`agent_readiness.schema_version` and `accountability.schema_version` were unquoted two-part numbers,
which YAML and JSON both read as **floats**:

```ruby
0.2 == 0.20                 # => true
YAML.load("v: 0.20")["v"]   # => 0.2
```

So the agent-readiness layer could never have reached a version `0.20` — it would have been silently
identical to the `0.2` it already carried. It was also served as a **number** on `/agent-readiness`
and a **string** on its sibling endpoints, which no typed client can model. Both are quoted now;
nothing compares them arithmetically.

## 0.20.1 — 2026-09-11

**The idempotency check stops crediting prose, and starts seeing the fields it was always meant
to read.** `idempotency_key_param` — the verified arm of the 9-point Idempotency dimension, and
half of the agent-native band gate — had a second arm nobody re-measured:

```ruby
op["requestBody"].to_s =~ /idempoten/i
```

A substring over the stringified request body. Any operation whose body *mentioned* the word
earned a capability check: in a description, in an example, in an enum value. An operation
documented as "this endpoint is **not** idempotent" earned the check it denied.

`score.rb` already knew. A sibling helper written to avoid exactly this names it in its own
docstring — *"rather than stringifying the whole requestBody the way `idempotency_key_param`
does. That shortcut fires on a DESCRIPTION mentioning the word, which credits prose instead of a
field."* The helper was written, used elsewhere, and never wired into the check it was named
after.

**Measured before changing anything, over all 133,932 contracts in the catalog.** 70 of the 337
providers earning the check rested on that arm alone — and deleting it would have been wrong for
41 of them:

| what the 70 actually are | count |
|---|---:|
| declare a real `idempotency_key`, missed only because the reader would not resolve one `$ref` | 11 |
| ship the capability under the industry's other name (`clientToken`, `dedupe_key`) | 29 |
| the word describes some unrelated property | 19 |
| pure prose — attached to no property at all | 11 |

**Square, Block, Moneris, Stigg and Insforge were in the first group.** They declare
`idempotency_key` as a request-body property; their body `$ref`s a component schema, and the
reader resolved nothing, so the only thing crediting them was the substring arm it was about to
lose.

### What 0.20.1 changes

The verified arm is now three arms, and every one reads a **declared field**:

1. a header parameter named `/idempoten/i` — unchanged, and still the strongest signal
2. a request-body **property** named `/idempoten/i`, with one level of local `$ref` resolved on
   the schema, on each property, and through one nested envelope
3. a property whose name is a known de-duplication token **and whose own description, example or
   default says it prevents duplicate execution**

Arm 3 exists because AWS ships idempotency as `ClientToken` across hundreds of APIs — *"Unique,
case-sensitive identifier that you provide to ensure the idempotency of the request"* — and the
check would otherwise miss every one. It reads **that property's own words**, not the operation's:
the difference between "this field is documented as an idempotency token" and "the word appears
somewhere nearby". `clientToken` is never taken on the name alone, because elsewhere it means an
auth token.

**The vocabulary lives in `scoring.yml`, not in a regex in `score.rb`**, under the dimension's new
`key_names` block — so widening it later is a rubric decision with a version behind it.

`unique_token` is in the vocabulary and `unique_id` / `uniqueId` deliberately are not: measured,
the latter are ordinary identifiers — 10web's sitemap id, akamai's network-list id.

### Movement

```
providers with the verified arm    337  ->  387      +79, -29
  header parameter                 233
  declared body property           116
  de-dup name + confirming text     47
```

**The dominant effect is under-crediting, not over-crediting** — the opposite of how the defect
was reported. 79 providers gain a capability they had published all along and the reader could not
see, against 29 who lose credit they never evidenced.

The 29 losses are real prose-only cases. Shopify is one, and its request schema is literally
`schema: {}` with the token appearing only inside an example payload — no declared field for an
agent to find.

Of those 29, 14 keep half credit from a documented conventions artifact. **4 providers are demoted
from agent-native** by the band gate — fenergo, gamesight, kibana, scorecard — each of which holds
the band today on a substring match and declares no idempotency field anywhere.

**No band re-cut.** 108 providers move on one 9-point dimension of the standalone Agent Readiness
layer, against ~8,000 holding a parseable contract — ~1.3%, which neither empties nor swells a
band. The composite is untouched: this dimension never fed it.

### Deliberately not in this release

`dry_run_mode` reads the same helper and still passes no spec, so it resolves no `$ref` and has the
identical blind spot. That is a second scoring change with its own movement to measure, and it is
not riding along on this one.

## 0.20.0 — 2026-09-07

**A seventh facet, conditional, for write ergonomics — the one thing no existing facet reaches.**
The contract facets ask whether an API is described and callable. None of them asks whether it is
safe to call twice.

`upsert` (weight 0.10, conditional) scores whether a provider's write surface lets a caller
create-or-update in one call, keyed on an identifier the caller already holds, and whether the
response says which branch ran. Measured directly from the 109,940 OpenAPIs in the catalog, never
from anything we wired — the same rule `open_source` follows for the same reason.

**It applies only to providers that ACCEPT WRITES, and that is the whole design.** 7,955 providers
hold a parseable first-party contract; 1,125 of them accept no writes at all. A weather or reference API cannot
upsert, and scoring it 0 would dock it for a capability it has no business having. Three states,
two of which are N/A rather than zero:

| state | meaning | providers |
|---|---|---:|
| `ok` | a contract parsed AND carried write operations — **scorable**, and a zero here is real | 6,803 |
| `read_only` | a contract parsed, no write operations — **N/A** | 1,125 |
| `no_specs` | nothing parseable to read — **N/A** | 27 + the ~19,800 holding no OpenAPI |

**Four checks, 36 points.** Priced against how rare each signal is and how much it changes what an
integrator can build:

| check | points | coverage of scorable |
|---|---:|---:|
| the response says which branch ran (boolean discriminator) | 14 | **1.4%** |
| the caller declares the key to match on (`idProperty`, `external_id`, `match_on`…) | 10 | 9.8% |
| a named create-or-update operation | 8 | 12.3% |
| duplicate handling stated at all (conflict flag, or prose only) | 4 | 9.2% |

Naming an operation `upsert` is a claim; accepting the caller's key is a commitment; telling the
caller which branch ran is the only one they can reconcile against afterwards. The pricing follows
that order, not the coverage order. 20 providers earn the full set. HubSpot's
`POST /crm/objects/{version}/contacts/batch/upsert` is the reference implementation and now scores
its own facet — it did not before the re-harvest that preceded this release, because its
`openapi/_original/` set had been reconstructed rather than harvested.

**A documented 200-vs-201 split is deliberately NOT an outcome discriminator.** The scanner detects
it and the original specification invited counting it. It is not one: a 200/201 pair is documented
for many unrelated reasons and says nothing about which branch actually ran. It matches 569
providers against 94 for a real discriminator field. Counting it would have made the top of this
facet six times commoner than the measurement that justifies the facet's existence, and would have
contradicted the figure APIs.io has already published. It stays in the evidence file, worth zero
points.

**RE-CENTRED, and `regulatory`'s 0.12 re-centring is generalised to make it possible.** Uncentred
at weight 0.10, a provider with no upsert loses a tenth of its composite — 5,635 providers docked
around six points each for lacking something 0.3% of the catalog has. That is not a measurement.
The facet is scored against the observed mean of 7.06 instead: a provider at the mean is unchanged,
above it gains, below it loses a little. The branch that did this for `regulatory` was hardcoded to
that facet name; it now reads a `recentre_mean` off the facet config, so `regulatory` keeps its
per-REGIME mean and any future conditional facet can re-centre without a third branch.

**Two traps the scanner avoids, both found by getting them wrong first.** Component titles are not
the contract — Pipedrive names its *response schemas* `UpsertPersonResponse` and
`UpsertOrganizationResponse` on plain `addPerson` and `updatePerson`, so a naive grep credits it
with an upsert it does not have; matching is restricted to path, operationId, summary and
description. And alternate-key lookup is not upsert — HubSpot's `/batch/read` also takes
`idProperty`, so read/search/query/list/export/archive/delete/merge/validate/preview/clone/revert/
publish paths are excluded along with every non-write method.

roadmap#270.

## 0.19.0 — 2026-09-06

**Structural only. No weight change, no new check, no band re-cut, and no score moves.** This
version makes a join possible; it does not yet use it.

`industry_regulatory.*.regime_jurisdictions` gives every one of the 42 regimes a jurisdiction as a
**field**. Until now it existed only as prose inside the regime label, where nothing could read it:
extracting a trailing parenthetical finds 20 of 42, misses the prefix forms (`UK Open Banking`,
`Green Button / ESPI`) and false-positives on `CPNI`, which is not a jurisdiction at all.

**32 of 42 name one. 10 are stated-empty rather than unfilled** — FDX and ISO 20022 are industry
bodies, PCI-DSS and card-network rules are contractual, ITU is a treaty organisation. An empty list
is a decision, and recording it as one matters: an absent field and a jurisdiction-free regime are
different facts, and collapsing them is the defect class this catalog keeps paying for.

Slugs use the same vocabulary as `provider_countries.json` and `provider_regions.json`, so the two
sides can actually be joined. ISO codes would join nothing.

**Why this is not the fix for roadmap#85.** The regulatory facet is conditional on industry and its
regime set still falls out of the industry tag alone, so a provider operating in two jurisdictions
is measured against one. 8,263 providers match a regulated regime, 3,210 now carry a jurisdiction
signal, and 839 of those are multi-region. Making the facet evaluate the **union** of applicable
regimes moves those scores and needs a band model, so it belongs to a later version. This is the
precondition, shipped alone so that change can be attributed when it lands.

## 0.18.3 — 2026-09-04

Three provenance corrections. **No weight changes, no new dimensions, no band re-cut** — each one
stops a score crediting work the provider did not do, or penalising a provider for the only
correct answer available to them.

**An operator-supplied host is not an uncallable one (roadmap#184, #249).** Self-hosted software
cannot publish a callable host, because there is not one until somebody installs it. Matomo
declares `https://{matomo_host}/index.php`, Elasticsearch `https://{elasticsearch_endpoint}`,
Grafana `http://localhost:3000/api` — the only correct values any of them could write — and all
three were scored as though they had failed to fill in a blank. `server_url_kind` gains an
`operator` class, and `servers_resolvable` treats it as N/A: out of the numerator **and** the
denominator, the same treatment `inbound` has had since 0.18.0, because in both cases somebody
other than the vendor is the host. Measured on #249, a naive reconciliation of `callable` with
`baseURL` would have demoted 758 providers, of which **439 are this case against 137 publishing a
genuine placeholder** — and would have taken elk-stack, matomo and qliksense out of `exemplar` for
documenting themselves properly. The line is instruction versus blank: `{host}`, `localhost` and
`your-<product>-host` all say "you supply this"; `example.com`, `<host>`, `TODO` and `changeme` are
an unfilled blank. Crediting the operator case in the numerator was the other option and is wrong —
it would rank Matomo's callability equal to Stripe's.

**A Postman collection we generated is not the provider's (roadmap#208).** `postman_present` pays 2
points of developer_ergonomics for "the fastest path from reading about the API to calling it" —
a claim about what the **provider** published. **1,623 providers were satisfying it with a
collection API Evangelist authored** — 656 pointing at a file inside their own repo, and 1,080 at
`postman.com/kinlaneapi/...`, which is our own Postman workspace. Our per-repo provenance manifest
records every one as `derived`. The check is now provenance-graded against a new `collections`
class, exactly as `agent_skill_present` has been since 0.6 for the identical situation. Authorship
is read from the manifest rather than from the files: 201,094 of the 201,100 artifacts under
`collections/` are JSON a Postman importer validates, so a marker cannot go inside them — which is
why Kin chose a per-repo manifest for this class on 2026-08-29.

**The pointer decides, not the directory.** Grading by the collections class alone also docked 301
providers who publish their own collection, because their repo happens to hold ones we derived;
they keep full credit. The test is the workspace OWNER and never the scheme — `postman.com/
kinlaneapi/...` is an https URL and it is ours, so treating "remote" as "theirs" would have handed
the 1,080 their points straight back, which is the exact inversion this release exists to fix. The
pointer is resolved through `all_pointers` + `canon`, the same readers the check uses, because 73
of those 301 declare their collection on an API rather than on the provider and a `common[]`-only
read left them penalised.

**Movement, modelled before writing anything:** 166 providers up, 1,816 down (1,623 postman, 174
scaffold, 19 other), **191 band changes out of 27,471 — 0.70%**. Every band moves by at most 41
places on populations in the thousands (Exemplar 261 → 242, Strong 1,109 → 1,096), so **the cuts
are not re-cut**.

**A self-confessed scaffold is 0% coverage (roadmap#251, Kin's ruling 2026-09-03).** A spec whose
own `info.description` says "modeled from the published documentation", "reconstructed from" or
"endpoint scaffold" is stating that nobody exercised the API. Those documents shared a bucket and a
0.25 credit with `derived`, so a contract mechanically derived from something the provider
published and a document admitting it was never tested counted the same — and a scaffold-tier repo
could read 100% covered. `scaffold` is now its own authorship tier at **0.00**, split out of
`derived` in the OpenAPI corpus, so a scaffold-backed check contributes its full points to
`catalog_gap` instead of reducing it. A mixed corpus interpolates toward whichever tier it actually
contains more of.

**Not a rubric change, shipped in the same pass: the `domain_standards` signal was orphaned.**
`domain_standard_conformance` (contract_quality, 4 pts) reads `applicability(slug).domain_standards`.
164 providers carried that key and **no committed code produced it** — while
`derive-applicability.py`, which owns the file, rebuilds it from an empty dict and would have
silently zeroed the check for all 164 on its next routine run. The derivation is rebuilt and now
covers **230 providers**, including **18 OGC providers** whose `/conformance` endpoints declare
`opengis.net` conformance classes (roadmap#81 — OGC is the one domain standard that declares its
own conformance, machine-readably and anonymously). It also drops 18 entries credited on a bare
substring — "Microdata" contains "odata", and `crystal-reports` was credited for the phrase "data
retrieval via OData" in a description, against this check's own evidence-not-claim rule — plus one
credited by a conformance artifact that says `conforms: false`.

## 0.18.2 — 2026-09-03

Four honesty fixes in one release: two band gates, one facet-applicability rule, one emission
shape. **No weight changes, no new dimensions, no band re-cut** — the cuts are untouched and the
movement is confined to the specific providers each rule names.

**The agent-native gate reads idempotency COVERAGE, not presence (roadmap#243).** A `documented`
idempotency credit — `common[].type` matching `/idempoten/i` — satisfied the gate while the
provider's own conventions artifact said the mechanism covers 2 of 99 mutating operations
(leadping, which crossed a band boundary on it). The gate now also consults that artifact,
structurally and never by prose: `idempotency.coverage: partial|none` fails the gate, an
enumerated `scope:` list of ≤5 operations reads as partial where no coverage field exists, and
`coverage: full` or a prose-only artifact passes unchanged. Stripe-safe by construction — its
artifact states a header across all writes and enumerates nothing. Demotes 1–2 providers today;
the enrichment recipe now emits the coverage field, so the gate tightens as artifacts are
re-touched. Disclosed via `band_gated_from` like every gate demotion.

**A reachability cap below the gate (roadmap#245).** gutendex serves no request to any
programmatic client — host-wide 403 including an invented control path, wildcard robots
`Disallow` on its only API endpoint, named agent bans, `Content-Signal: ai-train=no` — and kept
band agent-ready, because nothing read reachability or operator consent. The enrichment probe's
own verdict (`x_coverage.state`, lifted to the provider record by the build) now caps the agent
band at agent-aware for `probed-unreachable` and `parked` surfaces, disclosed via
`band_gated_from`. `blocked` and `unreadable` deliberately do NOT cap — they are statements
about the probe run, not the operator. Two providers move today.

**The open-source facet requires an open-source product (roadmap#219).** The facet's own
description said "for providers whose product is itself open source ONLY"; the gate required
only a live read of *some* repository, so Apigee scored 85.0 on a CLI for a closed Google Cloud
platform and Azure API Management 100.0 on a gateway component of a closed SaaS — four
adjacent-repo providers moved the API Management cohort's facet average from 44.7 to 47.0,
reversing roadmap#39's sign. The facet now applies only where the published delivery model
(roadmap#41's stricter deriver) says `open_source: true` — one answer to one question. ~698
providers keep the facet; ~446 go N/A (not zero: the facet is excluded from their composite
denominator, never scored against them).

**`undetermined` regulatory stops rendering a confident negative (roadmap#191).** The block
emitted `applies: false` alongside `undetermined: true`, so every consumer reading `applies`
saw "not regulated" on providers we never determined — the distinction roadmap#34 added
`undetermined` to preserve, destroyed at the point of rendering. `applies` is now omitted when
undetermined; it appears exactly when a determination exists. The false "provider carries no
tags" note was corrected separately just before this release. Schema updated
(`score-block.schema.json`): `applies` is conditionally required on determination.

**And one label rename, no scoring change (roadmap#188).** `agentic_commerce` is now labeled
"Agentic Commerce Well-Known Document" — the old "Agentic Commerce Surface" invited the reading
roadmap#185 published (98.3% false = "nobody has built for agents"), when the check measures
exactly one thing: a UCP/ACP well-known document on the provider's own domain. It correctly
reads false on both ACP co-authors, because neither is a storefront. The label now says what is
measured.

## 0.18.1 — 2026-09-03

A tracked signal, not a scored one — the 0.15.1 shape. No new dimensions, no weight changes, no
change to the agent-readiness denominator, and **no band re-cut**: nothing about any provider's
score moves, and scores stamped 0.18.0 remain correct under 0.18.1.

**`webmcp` joins `observed_signals`.** WebMCP is the W3C Web Machine Learning CG draft that lets a
web page register typed, callable tools with the browser (`document.modelContext.registerTool()`;
Chrome ships it as an origin trial, 149–156, having deprecated the original `navigator` surface in
Chrome 150). It is the browser-side counterpart of the MCP server the layer already scores:
`mcp_server` asks whether the API is agent-drivable out-of-band; this asks whether the provider's
*site* is agent-drivable in the session the user is already in — auth, state and all.

**A new prober, and the first probe-backed observed signal.** `signals/probe_webmcp.py` fetches a
provider's Website / DeveloperPortal / Documentation pages plus their scripts, and detects the
registration API — the `modelContext` object AND a registration call in the *same script*, so an
article about WebMCP can never score as shipping it. Results freeze into
`all/0-working/webmcp-deployment.json` under the `mcp-deployment.json` contract: every probed slug
carries a verdict, so absent means unprobed, never "has nothing" (roadmap#125's lesson, inherited
on day one). The scorer reads it through a new `probe:` key on observed signals, alongside the
existing `spec_check:` path.

**The baseline is the finding, and it is not the zero we expected.** Probing the 730-provider
hosted-MCP cohort (the likeliest adopters — they already run a live MCP endpoint):

| | |
|---|---:|
| providers probed | 730 |
| WebMCP registration detected | **81** |
| …via one script: ReadMe.io's docs-hub bundle | 72 |
| distinct, provider-engineered deployments | **9** |
| shipping only the deprecated `navigator` surface | 6 |

ReadMe.io's hub bundle registers a `search_docs` tool on every docs site it hosts — verified in the
bundle itself (`document.modelContext ?? navigator.modelContext`, then `registerTool`). A
documentation platform quietly made seventy-two providers' docs agent-drivable, and it is unlikely
most of them know. The distinct deployments are Cloudflare (two properties), Zapier, Nylas, Render,
and four self-hosted — two of them a shared `/.webmcp/bridge.js` pattern worth watching as a
possible framework fingerprint.

**Why the promotion line is cleared and promotion is deferred anyway.** The raw 81 already beats
the 25-provider line, but 72 of the 81 are one platform's engineering. Promoting on the raw count
would credit providers for ReadMe's work — precisely the false credit `contract_self_operated`
removed one release ago, and the same shape as the live-MCP cohort finding before it. The count
that has to clear the line is providers whose own engineering shipped the tools: **9 today**. When
it promotes, it promotes graded — runtime-verified 1.0 / statically-detected 0.4, with
platform-shipped graded down the way tenant contracts are — with points and the band re-cut a
denominator change requires.

One name collision is already recorded: at least one provider markets a server-side MCP endpoint as
its "WebMCP Server", which is why the probe keys on the registration API and never on the word.

## 0.18.0 — 2026-09-01

Two new checks, and both are about not crediting the wrong party.

**`inbound_contract_published`** (contract_quality, 2 points) credits a provider for publishing a
standalone machine-readable contract for the events it *sends* — the webhook envelope, not the API
you call. Until roadmap#175 those documents were scored as broken APIs: `callable` grades a spec on
whether its `servers[]` host resolves, and for a webhook envelope that question has no answer,
because the consumer is the one who stands up the endpoint.

The penalty landed on exactly the wrong providers. LINE publishes a document defining the whole
`CallbackRequest` schema tree, whose `servers[]` reads `https://example.com` — the only honest value
available — and lost a ninth of its callable share for it. A provider who documented nothing paid
nothing. 0.18.0 fixes both halves: inbound documents leave the `callable` ratio entirely, numerator
*and* denominator, the way `reversibility_documented` and `idempotency` already do, and publishing
one now earns points.

**Who gains.** 132 providers publish at least one inbound contract, 208 documents between them, at
most 9 for any one. They gain on two counts — the callable share they were losing, and the new
points. LINE's `callable` goes 88.9% → 100%.

**Who loses, because this is not a free release.** The check opens for every provider with an event
surface — 2,689 of them — and only 128 have an inbound contract. **The other 2,561 now score 0 on a
check that did not exist before**: two points added to their `contract_quality` denominator with
nothing earned against it. That is the check working as designed, and "you advertise webhooks and
published no contract for them" is a real finding, but it is a cost and it is paid by twenty times
more providers than the gain.

This entry originally read *"Nobody loses anything."* That was written from the gain measurement
without measuring the other side of the gate, and it was wrong. Correcting it here rather than
quietly is the point of a changelog: 0.18.0 moved scores in both directions, and a provider reading
this to understand why theirs fell deserves to find the reason.

**A provider with no event surface is not asked.** The check is `na` when there are no advertised
webhooks, no AsyncAPI and no inbound document — so the ~19,000 records with nothing to document are
not scored down on a question that does not apply. Same posture as `contract_self_operated` below,
and the same reason: a rubric must not dock a provider for a category it is not in. That exemption
is real; it is just not the same claim as nobody losing anything.

**Distinct from `webhooks_or_callbacks`.** That check asks whether an *outbound* spec declares a
`webhooks`/`callbacks` block. This asks whether the inbound surface has a contract of its own.
LINE's has no `webhooks:` key at all — it is a paths-based envelope, which is why the older check
never saw it, and why a filename test would have missed it too: harvesting renamed the file to
`line-dummy-api-openapi.yml`, leaving the word only in its own `info.title`.

**`contract_self_operated`** (contract_quality, 6 points, graded) settles **who operates** the thing
each registered contract describes *before* awarding contract credit.

The failure it fixes was measured, not theorised. Twenty-five universities were credited for one
Figshare contract, saved under their own slugs and titled "&lt;University&gt; articles API". The eight
highest-scoring universities in the whole catalog were scoring that same document, and all eight
returned an identical agent readiness of **38.9** — because it literally was the same document. The
shape recurs wherever a platform is popular: 193 Shopify merchants, 11 Elsevier Pure deployments,
23 Instructure tenancies. A rating that cannot tell "this organisation built an API" from "this
organisation bought a product that has one" is not rating the organisation.

This generalises the rule 0.13 already applied to a single `.well-known` document. Attribution is
settled from evidence the pipeline gathers anyway — IP ownership, DNS CNAME chains, and the
contract's own `info.title` / `info.contact` — and recorded as `x-operator` on each `apis[]` entry.

| grade | meaning | credit |
|---|---|---|
| `self` | every operated surface is institution- or federation-run | 1.00 |
| `mixed` | runs some of its own alongside vendor tenancies | 0.60 |
| `tenant` | every registered surface is somebody else's platform | 0.25 |

A vendor tenancy is graded **down, not zeroed**, the same posture `agentic_commerce` takes for
`platform`: a university running Figshare really does give its community a repository with an API;
it just did not engineer the contract. Registry memberships (DataCite, Crossref, ROR) are excluded
from both sides — a DataCite account is a true fact about the organisation but is not a contract it
operates.

**It is a no-op unless the axis is declared.** A provider whose `apis.yml` carries no `x-operator`
scores the check `na` and its composite does not move — the points leave the denominator entirely,
as they do for a missing spec kind. This required N/A semantics for graded checks, which did not
previously exist: the graded branch credited `max_eval` *before* evaluating, so a nil return would
have scored 0 and docked all ~25k providers that carry no annotation. Opt-in per check via
`GRADED_NA_ON_NIL`, so the three graded checks that predate this are untouched.

The field is populated today on the 254-institution university cohort (2,569 entries) and nowhere
else, so nothing outside that cohort shifts, and the check sharpens as the annotation spreads. It
must never dock a provider for catalog work *we* have not done — the rule the `open_source` facet
already states.

## 0.17.2

**AAuth is a recognised well-known surface. No score moves.**

`well_known_published` now accepts a served `/.well-known/aauth-resource.json` alongside
api-catalog, security.txt and RFC 9728 protected-resource metadata. `score.rb` gains
`aauth_resource_doc`, which body-reads the document and requires both `issuer` and `jwks_uri` —
never a status probe, for the reason already recorded on `protected_resource_doc`.

**Why add a rule nobody satisfies.** Measured 2026-08-30: zero providers serve one. The probe ran
across the 1,486 hosts in the catalog that serve a *real* OAuth/OIDC discovery document — 1,304
providers, 513 of them serving a real RFC 9728 protected-resource doc, the most AAuth-adjacent
cohort that exists — at all four AAuth well-known paths, 5,944 requests. No hits; 269 hosts
answered 200 with something that was not a document. Naming the path before anyone serves one is
roadmap#123's lesson applied in advance: the first provider to publish one is credited instead of
scoring as though they published nothing.

**A scored AAuth dimension is parked, not added.** `aauth_resource_metadata` joins
`agent_identity_declared` in the agent-auth cluster under the same rule — a dimension nobody can
earn measures the market, not the provider. AAuth does pass the observability test this cluster
applies to AP2 and x402: it defines four well-known paths, three JWT `typ` values and three HTTP
headers, so there is something to fetch. It is the population, not the protocol, that parks it.

**A probe discipline change that outlives AAuth.** The single apparent hit, `data.nasdaq.com`, was
a host echoing the requested path back into the document's own required field — so a
required-field test credited it. A negative control at a path that cannot exist returned the
identical body. **Any probe for a new well-known path must now carry a negative control and
discard the host on a 2xx.** A control sweep of all 1,486 hosts found exactly one host behaving
this way, so this is a guard against a future false positive rather than a repair of a present
one. `nasdaq-data-link`'s `protected_resource_metadata` credit stands: that document is genuine
and served at its own correct path.

Standards catalogued: [`/store/aauth/`](https://standards.apievangelist.com/store/aauth/) and
[`/store/aauth-r3/`](https://standards.apievangelist.com/store/aauth-r3/).

## 0.17.1 — 2026-08-30

**A disclosure, not a scored change.** No new check, no weight change, no facet denominator moved,
and no band re-cut. **Nothing about any provider's composite moves, and scores stamped 0.17.0 remain
correct under 0.17.1.** This is the 0.15.1 shape: something the pass now reports that it did not
report before.

### `coverage:` — how deeply we have enriched this provider, printed beside its score

roadmap#35 measured that cross-cohort score comparisons measure our own coverage as much as the
market. Three published cohorts were enriched by different generations of the pipeline: API
Management carries `plans/` at **100%** against a catalog-wide **32.3%**, because it is the
population the pipeline was tuned on. Catalog-wide, only **12.8%** of providers hold both the
scaffold and probe tiers, **46%** hold exactly one, and the two single-tier states differ by **17.8
composite points** — for providers that differ only in which enrichment wave reached them.

Every score block now carries:

```yaml
  coverage:
    artifact_dirs: 14
    catalog_gap: 69.5
    catalog_max: 115.0
```

**`catalog_gap` is the honest unit, and the rubric already defined it.** `scoring.yml`'s
`attribution:` block says of the `catalog` class, in its own words: *"API Evangelist can satisfy this
alone. No provider action is required, and an unearned check here is our backlog, not their gap."*
Summing those unearned points per provider gives the first number that separates *this provider
published little* from *we have not looked*. The composite alone cannot tell those apart. Measured
on four providers: `stripe` **69.5**, `twilio` 57.5, `shopify` 43.5, `xquik-api` 17.0 — which is
most of why the small provider outranks the platforms (roadmap#13).

**Never folded into the composite**, exactly like `needs_work:`. Disclosure is the whole point: a low
score with a high `catalog_gap` is a statement about us.

### `kin/` is excluded from `artifact_dirs`, and that is not a detail

It holds the score artifacts this scorer writes, so it is present on **98.9%** of providers.
Counting it would add a near-constant and make a measure of enrichment depth partly a measure of our
own output — the same trap as crediting `llms_txt_published` for an llms.txt we generated (0.16.0),
and as the operation-`tags` check rejected in PROPOSAL-0.18.0 because our own splitter guarantees
it. Caught while measuring, before it shipped.

Excluding it, artifact-directory depth across 27,765 providers reads: **median 5, p10 1, p90 19, max
43**; 6.5% hold none and 33.1% hold ten or more. A provider at p90 carries nineteen artifact types
and one at p10 carries one, and both are scored on the same rubric and ranked in the same list.

### The score-block schema was rewritten too, because it did not describe the catalog

Adding `coverage` to `schema/score-block.schema.json` meant validating it, and it had never been
validated against real data. **It rejected roughly one published score block in twelve.** Six
defects, each the scorer moving while the contract stayed put — `schema_version` typed `number` when
a three-part version parses as a string, `auth_clarity` typed `boolean` when roadmap#97 made it a
scheme class (rejecting the 9,919 providers that *earn* it), four dimensions unable to be `na`,
`education` missing from the regime enum, and `regulatory.applies` still `const: true` from before
roadmap#34 made the block always present.

Now **27,459 valid, 0 invalid.** `regime_id` reads its enum from `scoring.yml` so it cannot drift
again. Same class as roadmap#213: a published contract that nothing checks against the thing it
describes.

## 0.17.0 — 2026-08-30

**Scores move, and further than 0.16.0. Two checks stop crediting a provider for the catalog's own
processing.**

### Multiple APIs means the provider published several, not that we split one

`multiple_apis` read a count of **post-split spec files**. `refine-openapis` emits one OpenAPI per
tag, so Chimoney published **one** contract, we split it into nine, and it earned a check for
shipping multiple APIs. IXON published one and read as **359**.

| | providers |
|---|---:|
| lose the check | **5,247** |
| keep it | 1,173 |
| unaffected — no archive, count falls back to split files | 303 |

### An agent card about a documentation site is not an agent card about an API

`agent_card` is an 8-point **frontier** dimension, worth that much because only a provider is
supposed to be able to produce one — which is why the Area Market Reports lean on it.

A documentation platform emits one for every customer. `docs.ghost.org` serves a card reading
*"Ghost Developer Docs"* whose `url` is the docs site. It is not lying; it accurately describes what
serves it. It is just not the provider's API.

Of **195** providers holding a card: **49** point at a host the provider registers as an API base
URL, **79** at a documentation host, **67** at neither. The 79 lose the dimension.

### Neither change invents a penalty

Both **remove a credit** that was measuring API Evangelist rather than the provider — the same
correction as 0.16.0, which stopped crediting providers for `llms.txt`, `.well-known` and overlay
files we generated ourselves.

### The 67 cards on neither kind of host are left alone

A card on a marketing host may well be the provider's own. 0.16.0 is the standing lesson on what a
confident guess costs: the same reasoning would have zeroed **8,621 providers whose `llms.txt` we
had ourselves harvested**, and had to be corrected within hours of being written.

### The band re-cut: the curve did not need one

The pass has landed and the curve was re-measured against it. **The bands were left where they are.**

| band | opens at | share at 0.17.0 | documented (fitted pre-0.16) |
|---|---:|---:|---:|
| exemplar | 66.5 | 0.9% | 1.0% |
| strong | 54.3 | 4.1% | 3.8% |
| developing | 39.3 | 14.3% | 13.3% |
| thin | 26.2 | 15.6% | 15.9% |
| emerging | 11.0 | 24.0% | 24.0% |
| minimal | 0 | 41.0% | 41.9% |

Four checks stopped crediting the catalog's own processing and **no band moved by more than one
point.** `multiple_apis` alone took a check away from 5,247 providers, and the distribution absorbed
it. The reason is in the deciles: the median composite is **14.3** and p30 is **7.6**, so most of the
catalog sits inside `minimal` and `emerging`, where a check or two is not enough to cross a boundary.
The providers who lost points were largely not near a cut.

The two bands that grew — `strong` and `developing` — grew because `minimal` shrank, not because
anyone rose. This snapshot has 27,459 scored providers against the earlier fit's smaller set; the
share is a share of a larger denominator.

**Moving the cuts would have been the wrong call.** Re-fitting to restore the documented percentages
would have reshuffled the published band of thousands of providers to preserve a number that is
descriptive, not a target — a provider's band would have changed with no change in what it publishes.
The `share:` fields in `scoring.yml` are updated to the observation instead; that is what they are
for. The band minimums have now survived a deliberate re-fit, which is worth more than never having
been questioned.

The observed ceiling is **90.4**, with 23.9 points of occupied range above where `exemplar` opens.
That is the open question the next version inherits: `exemplar` is one band covering a quarter of
the usable scale, and 237 providers are not obviously one population.

### The agent-readiness bands were re-fitted at the same time, and also held

0.15.0 left a standing item: `consent_identity` dropping `SecurityTxt` took 3 points from 1,015
providers, the largest population shift of any recent release, and the agent bands were to be re-cut
once that pass ran. 0.17.0 then moved an 8-point frontier dimension on top of it. Both have now
landed and been measured together.

| band | opens at | share at 0.17.0 | documented |
|---|---:|---:|---:|
| agent-native | 38.7 | 1.3% | 1.1% |
| agent-ready | 28.6 | 10.3% | 9.6% |
| agent-aware | 5.1 | 26.5% | 26.1% |
| human-only | 0 | 61.9% | 63.1% |

Maximum drift **1.2 points**, and the cuts stay. These cuts were placed at named valleys in the
distribution — 6 at the floor's shoulder, 34 above the enrichment baseline plateau, 46 at a >50%
drop — and a re-fit to percentages would move them off the features they were chosen for. The
`share:` values are documentation of where the catalog sits; the cuts are the measurement.

The band gate is doing more work than the cuts are: **935 providers score above the agent-native
floor and 572 are demoted** for having no idempotency and no stable error envelope. More than three
in five providers that clear the top cut on points do not clear it on safety.


## 0.16.0 — 2026-08-29

**Scores move. 0.15.x scores are not comparable to 0.16.0.**

### We were scoring our own files

`llms_txt_published`, `well_known_published` and `overlay_published` were satisfied by a pointer at
a file inside the provider's own mirror — a file API Evangelist generated during enrichment. Of the
providers earning each check, measured across 27,657 records:

| check | pts | providers | pointed at a LOCAL file |
|---|---:|---:|---:|
| `llms_txt_published` | 4 | 8,710 | 98.5% |
| `well_known_published` | 6 | 3,904 | 99.6% |
| `overlay_published` | 4 | 3,094 | 100.0% |

**79,540 rubric points were awarded for artifacts nobody outside this network wrote.** The tell was
that roadmap#16's pointer-liveness grader covers `change_log` and `status_page` and not these three
— liveness was wired wherever there was something remote to fetch, and the checks with nothing to
fetch kept full marks by default.

### With one correction made the same day

`harvest-llms.py` fetches a provider's **real** llms.txt into their mirror so the artifact carries
the credit rather than a pointer that might be wrong. It writes the body unmarked, so a harvested
file looks exactly like a generated one. The blanket rule would have zeroed **8,621 providers whose
own document we had fetched and re-verified** — Gymshark's support index, Solaris Developer Hub,
Infoway's Chinese docs. `llms_txt_published` now credits a harvested artifact and not a generated
one, read from `all/0-working/llms-provenance.json`.

### A declaration ceiling was tried and removed — and the reason is the finding

The proposal was that no facet reaches 100 unless a check that PARSED a document contributed.

Implemented broadly, it capped almost every facet — because **seven of eight facets have no parsed
checks at all**. Only `contract_quality` has any, 23 of 40. Narrowed to facets that have them, it
capped **nobody**, because reaching 100 on `contract_quality` means you earned it with a parsed
document. Over-caps or no-ops, with nothing in between.

So the reason 401 of 556 points are satisfiable by writing text about yourself is **not five loose
checks**. It is that the rubric has almost no parsed evidence outside `contract_quality`, and no
ceiling can fix that. `xquik-api` still holds four perfect facets — `discoverability`,
`developer_ergonomics`, `commercial_clarity`, `access_clarity` — every one declaration-only because
the rubric offers no parsed check in any of them.

Tracked on roadmap#13.

### What this does not do

**No band re-cut.** Three staged changes are still pending — agent cards emitted by documentation
platforms, `api_count` counting split files as products, and the provenance reader — and all three
push down. A re-cut fitted before they land would be wrong by the time it shipped.


## 0.15.1 — 2026-08-27

A tracked signal, not a scored one. No new dimensions, no weight changes, no change to the
139-point agent-readiness denominator, and **no band re-cut** — nothing about any provider's score
moves, and scores stamped 0.15.0 remain correct under 0.15.1.

**A third list in the agent-readiness layer.** `dimensions` are scored. `planned_dimensions` are
things we cannot measure yet, each blocked on a capability we do not have — a probe, a parser, a
collection. `observed_signals` is neither: fully implemented, running on every pass, and finding
nobody. The detector works; the catalog is empty. That is a different reason for waiting and it was
worth its own name.

**The first two entries are RFC 10008** — the HTTP QUERY method, published as a Proposed Standard in
June 2026 out of `draft-ietf-httpbis-safe-method-w-body-14`. QUERY is safe and idempotent like GET
but carries a request body like POST, and the RFC registers `Accept-Query` as the response header
through which a resource advertises that it accepts QUERY and which query media types it
understands. Both are tracked:

| Signal | What it reads |
|---|---|
| `accept_query` | An OpenAPI response declares an `Accept-Query` header (RFC 10008 §3) |
| `query_method` | An OpenAPI 3.2 path declares `additionalOperations.QUERY` |

**Why this signal.** Every other machine-readable declaration this rubric reads is a document
somewhere else — a spec file, a well-known linkset, an MCP manifest. `Accept-Query` is served *by
the resource, at the resource, at request time*. An agent asking whether a search endpoint speaks a
structured query language, and which one, asks the endpoint. No documentation site, no catalog, no
out-of-band artifact. That is a different class of discovery from anything currently scored here.

**Why zero points.** A dimension no provider can earn is not a measurement, it is a rescale. Adding
a four-point dimension with zero earners divides every provider by 143 instead of 139 and moves
roughly 1,900 of them across a band cut without anyone having gotten worse at anything. That is the
0.5.1 `agent_card` failure exactly — a raised denominator produced 3,726 demotions that were pure
arithmetic — and the standing rule that a denominator change ships with a band re-cut is what makes
the trade not worth paying to distinguish nobody from nobody.

**The zero is the point.** Zero of 26,641 providers declare `Accept-Query` as of 2026-08-27, per the
headers catalog (whose `assemble.py` reads declared headers out of every published specification
file in the network) and confirmed independently by the new spec detector. The method is three months
old, and OpenAPI could not describe it at all until 3.2 added `additionalOperations` — 3.1's Path
Item Object has a fixed set of method fields with no room for QUERY — so the tooling gate only just
lifted. Recording the zero now makes it a baseline rather than a discovery later. `Accept-Query`
adoption is the cleanest single measure of whether QUERY is landing in production or living in
specification documents, and that curve is worth having from t=0.

**Promotion.** `score.rb` prints each signal's count in the run summary under "Observed signals
(tracked, unscored)". At **25 distinct providers** — the headers catalog's own promotion line,
reused so both catalogs mean the same thing by "in use" — a signal becomes a scored dimension in the
next rubric version, with points and a band re-cut.

**One ceiling recorded with the number:** `query_method` can only ever fire on an OpenAPI 3.2
document, because 3.1 cannot express the method. A 3.1 provider serving QUERY registers as a miss,
and that is a property of the description format, not of the provider.

Also in the standards catalog: [`http-query-method`](https://standards.apievangelist.com/store/http-query-method/)
and [`json-query-language`](https://standards.apievangelist.com/store/json-query-language/).

## 0.15.0 — 2026-08-26

Two checks that were not measuring what they claimed. No new dimensions, no weight changes, and the
139-point agent-readiness denominator is unmoved.

**The band re-cut was modelled and is not needed** — stated explicitly because the standing rule is
that a re-cut ships *with* the change. Replaying the 2026-08-25 history, three points on a 139-point
denominator is 2.16 on the 0–100 scale and **109 providers (0.41%) cross a cut** (agent-native
849 → 806, agent-ready 2,071 → 2,064). The 0.5.1 precedent that forced a re-cut was different in
kind: `agent_card` *raised* the denominator, rescaling every score, so its 3,726 demotions were
arithmetic artifacts. Here the denominator is fixed and only providers who lose a credit move —
and those 109 genuinely publish no AI-usage preference, so the demotion is the correction.

### `servers_resolvable` finally resolves servers (roadmap#159)

The check's label has read "Servers resolve to a real host" since 0.6, and it never resolved
anything. `server_url_kind` was a denylist of obvious placeholders followed by "has a dot and an
alphabetic TLD" — so any host an author invented that missed the denylist was counted as a callable
contract. Its own docstring asserted the thing it did not test.

`oracle.api.com` was Oracle Hospitality's **entire** callable score, 1 spec of 59, and returns no
DNS answer.

Resolving all 14,061 literal hosts the classifier graded `real`:

| verdict | hosts |
|---|---|
| resolves | 13,220 (94.0%) |
| **no address** | **829 (5.9%)** |
| cluster-internal | 12 |

That moves **3,822 specs across 392 providers** out of the callable count — and into the
denominator. Leaving them out would have raised every affected provider's callable share, which is
the opposite of the finding.

Four classes turn up and only one is lexical: invented placeholders the denylist missed
(`merchant-defined-url.com`), cluster-internal names (`kubernetes.default.svc` — real, but not
callable by a consumer), retired sandboxes (`sandbox.sendle.com`), and **dead or renamed hosts**
(`api.revert.dev`). The last class is why a longer denylist could never work: a host that was live
when harvested is indistinguishable from a working one by pattern matching, and the population only
grows. One of the dead ones is ours — `search-api.apis.io`.

Two deliberate limits, both in the generous direction:

- **Only an authoritative negative answer removes credit.** A timeout or resolver error is our
  failure to observe, not the provider's failure to exist, and keeps full credit — the same call
  made for pointer liveness, where `refused` and `js_challenge` score full.
- **Templated hosts are never resolved.** `https://{region}.api.acme.com` is callable by a consumer
  who fills the variable in; stripping the variable and resolving the residue asks a different
  question and gets a wrong answer two ways — `vpc-lattice.{region}.amazonaws.com` becomes a
  double-dot name that can never resolve, and `{region}.api.acme.com` becomes the *parent* domain.

Verdicts come from `signals/resolve_spec_hosts.py` into `_data/host_resolution.json`, which carries
a `resolved_at` stamp because class 3 is contract rot: the artifact goes stale by nature and should
be re-run, never silently trusted. Absent the artifact nothing is graded down.

### `consent_identity` stops crediting security.txt (roadmap#160)

The dimension's stated job is to reward "the providers defining the frontier": machine-readable AI
usage preferences (AIPREF, Content-Signals) and cryptographically identified agent traffic (Web Bot
Auth, RFC 9421 HTTP Message Signatures). It also accepted `SecurityTxt`.

Measured across all 27,500 catalog repos rather than a sample: **1,089 providers earned the three
points and 1,015 of them — 93.2% — earned it on `security.txt` alone.** An RFC 9116
vulnerability-disclosure contact is an email address for reporting bugs. It expresses no AI usage
preference and identifies no agent.

The cost was never the points. It was the finding. A dimension that exists to reveal how rare these
signals are reported 1,089 providers with an agent-consent posture when **74** have one:

| signal | providers |
|---|---|
| ContentSignal | 72 |
| HTTPMessageSignatures | 1 |
| AIPREF | 1 |
| **WebBotAuth** | **0**, across the entire catalog |

Folding in a common file converted a sharp negative signal into a soft positive one.

This is the third time the rubric has paid for an artifact adjacent to the thing being measured
rather than the thing itself — after `mcp_server` in 0.6 (roadmap#59) and `llms_txt_published` in
0.14.0 (roadmap#128). Same family, same fix: stop accepting the weak signal in the strong
dimension.

**Nobody loses the signal.** `security.txt` still scores under `well_known_published`, which is
where a `/.well-known/` document belongs. This removes double credit in the wrong dimension, not
credit as such.

**Known and not fixed here:** the dimension reads `common[].type` pointers, so a provider serving a
live `Content-Signal:` response header without declaring a pointer still scores false — Gutendex
does exactly that (roadmap#143). This release makes the dimension honest about what it measures;
making it read responses is separate work.

## 0.14.0 — 2026-08-25

Three checks that were measuring the wrong thing. No new dimensions and no weight changes, so the
denominator is unmoved — but two of them shift real populations, which makes this a release rather
than a patch.

### `llms_txt_published` stops paying providers for a file WE wrote (roadmap#128)

The check asked existence and size: any `.txt` in `llms/` over 50 bytes earned all four points. The
enrichment pipeline *generates* those files into `all/<slug>/llms/`, and **2,755 of the 8,976
providers holding one carry a marker saying so** — a `method: generated` line, an explicit
generation sentence, or a section heading only we emit. A provider's own llms.txt does not contain a
section called "API Evangelist artifacts".

This is the same defect as crediting a `raw.githubusercontent` apis.json to the provider whose repo
we authored, which `CATALOG_HOSTS` already guards against. Four points of discoverability for a
document the "publisher" has never seen.

**The limit is stated rather than hidden.** Detection is marker-based, so 2,755 is a FLOOR. 6,221
providers hold an unmarked file and keep the credit, and an unknown share of those are also ours,
written before the pipeline stamped provenance. That is the same posture the rubric already takes on
OpenAPI provenance, where `unknown` is credited in full by design and marker coverage — not the rule
— is the binding constraint. Raising coverage moves this number without the check changing again.

### `mcp_server` no longer scores zero for being catalogued too late (roadmap#125)

`mcp_grade` looked the slug up in `all/0-working/mcp-deployment.json` and returned nil when it was
absent. The dimension recorded that as plain `false` — indistinguishable from running no MCP server
at all, on **twelve points, the third-largest award in the model**. That file is a frozen probe
result of 4,163 entries and no scoring pass regenerates it, so every provider harvested afterwards
forfeited the award for a reason that had nothing to do with them. **119 providers with a non-empty
`mcp/` artifact are missing from it.**

Absent from the snapshot now falls back to what IS known — authorship:

| state | credit |
|---|---|
| in the snapshot | unchanged: `verified` 1.0 / `documented` 0.4 / derived nothing |
| absent, `mcp/` authored first-party or unknown | `documented` (0.4) |
| absent, `mcp/` derived | nothing, exactly as a derived snapshot entry |

**61 providers move**, all to the partial tier. Deliberately never `verified`: nobody probed these,
and claiming a running server for an unprobed slug is precisely the false credit 0.6 introduced this
grading to stop — across four national banking markets exactly one institution ran a genuinely
hosted MCP. An empty `mcp/` directory still earns nothing; 16 of them exist and `repo_has?` was
already right about that.

### The specs that confess in their own prose (roadmap#82)

`build_provenance.py` read five extension markers and nothing else, so a document could state in
`info.description` that we modelled it and still be credited to the provider at full first-party
weight — against all 132 provenance-graded points in `contract_quality`. **This was found from the
outside**: a provider read our public artifact, diagnosed it, and told us (api-evangelist/nylas#1).

Two recoverable signals, neither needing a re-harvest:

- **Our own extension namespace.** 906 specs carry `x-apievangelist:` and none of the five markers,
  so the block recording that we touched the document was invisible to the reader of that record.
- **The prose.** 957 specs say it outright — "the request/response schemas here are modeled from the
  published documentation and blog descriptions rather than exercised", "Reconstructed from
  per-operation OpenAPI blocks published on docs.sfcompute.com". That is our authoring voice. A
  provider describing their own API does not explain which public pages they reverse-engineered it
  from.

| | before | after |
|---|---|---|
| derived | 2,991 | **4,548** |
| unknown | 91,479 | 89,923 |
| first_party | 1,659 | **1,659** |
| marker coverage | 4.8% | **6.5%** |
| providers with a derived spec | 426 | **714** |

**`first_party` is unchanged to the document**, which is the safety property that mattered. Both new
signals sit behind the same first-party override added on 2026-08-04, when `x-provenance` turned out
to be a blunt instrument: Oracle's 161 and Palo Alto's 314 harvested contracts carry our stamp AND
`method: harvested`, and were briefly read as our own work. Presence of our marker means "we handled
this", never "we authored this" — the block's own claim decides which, and it still does.

This is the same correction as `llms_txt_published` above, one artifact class over, and it moves that
issue's floor: coverage rather than the rule has always been the binding constraint here.

### Retired providers stop carrying a rating (roadmap#124)

`score.rb --write` wrote a `score:` block onto redirect stubs, so a tombstone published
`composite: 0.0, band: minimal`. Composite 0.0 is not a measurement — the stub has no artifacts to
read — and `minimal` is a real band asserting the worst 16% of the catalog, applied to a page whose
own header says it exists only to forward. `zus-health`, merged into `zus` on 2026-08-14, was
carrying `scored_at: 2026-08-24`.

Tombstones are now skipped at load and any block a previous pass wrote is stripped, the same
treatment delisted companies already get. Stripping matters because `build_tombstones()` re-emits
these pages only on a full build, so a score written between builds otherwise ships.

## 0.13.0 — 2026-08-24

**Batched with 0.12.2, one band re-cut for both.** A rubric edit is inert until a rescore, so
0.12.2's changes ride here rather than publishing separately — one re-cut instead of two. 0.12.2's
entry below stands as the record of what it changed; nothing in it was reverted.

### `auth_clarity` gains a `served` tier — the OIDC discovery document, finally read (roadmap#102)

The enrichment pipeline probes `/.well-known/openid-configuration` on **5,881 providers** and
`/.well-known/oauth-authorization-server` on 5,714, saving the body on 889 and 1,009. **Nothing in
the rubric read the result as OIDC.** Those paths fed exactly one check — `well_known_published` —
where they were OR'd into a five-way list, so a provider serving a complete, valid discovery
document earned precisely what a provider serving only a `security.txt` earned.

| grade | credit | evidence |
|---|---|---|
| `bound` | 1.00 | `mutualTLS`, or an `http` scheme naming DPoP / Signature |
| **`served`** | **0.90** | **a served `openid-configuration` / `oauth-authorization-server` carrying `issuer`** |
| `negotiable` | 0.75 | `oauth2` with `authorizationCode`/`clientCredentials`, or `openIdConnect` declared |
| `bearer` | 0.35 | `http` bearer, `apiKey` |

A served document sits above a declared scheme and below a bound credential. Declaring
`openIdConnect` in a spec says the provider intends OIDC; serving the document is the thing an agent
reads to authenticate with no human in the loop, and only the provider can produce it.

**Presence of JSON is not evidence.** Two sampled providers return `application/json` at that path
with no `issuer` at all. `issuer` is REQUIRED by OpenID Connect Discovery and RFC 8414, so the check
tests for the required field rather than the media type — the same lesson as the well-known
soft-200 filter in 0.12.2.

**The grade is `served`, not `verified`.** `verified` already means 1.00 in five other dimensions
(`mcp_server`, `idempotency`, `error_semantics`, `openapi_examples`, `rate_limit_signal`,
`reversibility_documented`) and the glyph's `rayState()` hardcodes it as full. Reusing it at 0.90
would make one grade string mean two different credits depending which dimension you read it in,
and would draw a full ray for nine-tenths credit.

### `reg_authentication_documented` reads the same document

The third pointer-only blind spot. It sits inside the conditional `regulatory` facet — where a
served discovery document is exactly the evidence a regulated provider would be expected to
publish — and it read a hand-maintained `apis.yml` pointer list instead. A regulated provider
serving real OIDC discovery earned nothing there unless somebody had also declared the pointer.

### New dimension: `delegated_identity` — 6 points (roadmap#99)

Can a caller obtain a token scoped to the **human** it is acting for, or only a credential
belonging to the integration itself? Section 10.3 of the same draft splits exactly this way, and
nothing in the rubric distinguished them. It is the difference between an audit log that can name
a delegated subject and one that cannot — which Section 11 makes a MUST.

| grade | credit | evidence |
|---|---|---|
| `served` | 1.00 | a discovery document listing `authorization_code` in `grant_types_supported` |
| `documented` | 0.50 | an `oauth2` `authorizationCode` flow, or `openIdConnect`, declared in an OpenAPI |

**Distinct from `auth_clarity` on purpose.** A provider can hold strong bound credentials and still
offer no delegation path; the reverse is equally possible. Scoring them as one dimension would let
a strong answer to one question hide a missing answer to the other.

**Measured before it was built.** 768 providers declare `authorizationCode` — ~67% of the 1,142
declaring any `oauth2`, and 20× the `openIdConnect` population. That discriminating power is what
separates it from `agent_identity_declared`, which stays parked at 13 providers.

Appended at **slot 16**. Dimension order is positional in `DIM_ORDER` and in the glyph; appending
shifts nothing, inserting would shift every slot after it.

### Two more dimensions, from documents already on disk (roadmap#98)

Neither needs a sweep. Both read bodies the pipeline already fetches and saves.

**`protected_resource_metadata` — 5 points, graded.** RFC 9728, Section 10.9.2 of the draft: an
agent discovers HOW a resource is protected and WHICH authorization server protects it, at runtime,
instead of being configured by a human. It is the **only** part of that draft's composition that is
a fetchable artifact at the provider's own domain — WIMSE identifiers, attestation and Transaction
Tokens all live inside provider infrastructure and cannot be observed from outside.
`resource` is the required field; `authorization_servers` is what makes the document actionable, so
it grades `documented` 0.50 / `verified` 1.00. Probed on 1,467 providers, saved on 473.

**`dynamic_client_registration` — 6 points.** RFC 7591, Section 10.9.3: if every new agent needs a
developer to fill in a portal form and paste a key, the provider has no agent onboarding path
regardless of what its docs claim. `console_or_sandbox` and `sign_up_present` measure the HUMAN
path only. It costs **one JSON key** — `registration_endpoint` in the discovery document already
being saved on 889 providers.

**Never probed by status code.** `api.slack.com` answers `200 text/html` to all three OAuth
well-known paths — a docs-site catch-all — so a status probe would award full credit three times
over to a provider serving none of them. Every one of these checks reads the saved BODY and tests a
required field.

The two discriminate against each other, which is the point: Stripe serves RFC 9728 with named
authorization servers (`verified`, 5.0) and advertises no registration endpoint (0.0); 1komma5 is
exactly the reverse.

### `agentic_commerce` — and the operator problem (roadmap#123)

**5 points, graded `self` 1.00 / `platform` 0.25.** 197 providers hold a real, parsing
`/.well-known/ucp.json` and **every one scored zero**: `well_known_catalog` credits only
api-catalog, security.txt and protected-resource, and not one of the 197 holds any of those. A
provider standing up a conformant agentic-commerce document was indistinguishable from one serving
no `.well-known` at all.

**193 of the 197 point at `<store>.myshopify.com`.** That is not 193 merchants shipping an
agentic-commerce surface — it is one platform shipping one, 193 times, under its merchants' names.
The same operator-attribution failure that ranked universities for Figshare's contract. So
attribution is settled **before** the award, from the document's own service endpoints:

| endpoint domain | count | grade |
|---|---:|---|
| `myshopify.com` | 193 | `platform` |
| `firmly.online` | 2 | `platform` |
| `curie.app`, `taskfolk.ai` | 2 | **`self`** |

`platform` is graded down rather than zeroed, because the capability genuinely exists — a buyer's
agent can transact there — it is simply the vendor's, not the provider's.

Matching uses **every domain the provider publishes**, not just its Website pointer. The first
implementation used Website alone and produced a false negative: `curie` publishes `curie.co` and
serves its endpoint on `curie.app`, the same company on a different TLD. It also publishes
`chat.curie.app` in its own pointer list, so the wider read settles it without guessing at brand
similarity.

A parsing document is not enough — a version and at least one declared service are required, or it
is a stub at the right path.

**No AP2 check and no x402 check, deliberately.** AP2 defines no well-known path and no pointer; its
artifacts are SD-JWT mandate chains presented in-band at transaction time, under authentication, so
nothing anonymous is ever fetchable — and 0 of the 197 UCP documents reference it. x402 is a `402`
plus a response header and needs a live request to a paid endpoint. Scoring either would claim a
measurement the surface does not permit, which is the rule the rubric already applies to
`draft-klrc-aiagent-auth`.

### Two wired pointer types that nothing read (roadmap#71)

Found by **Ahmet Soormally at WunderGraph**, who wired nine `common[]` pointers to his own record
unprompted after seeing the Kin Score. Two of the nine were read by **no check in the rubric**, and
nothing in the build would ever have told him — or us.

- **`examples_published`, 4 points, contract_quality.** A published corpus of worked examples,
  separate from the contract. Distinct from `examples_present`, which reads examples *inside* the
  OpenAPI document — a provider can reasonably have either or both. **595 providers** declare the
  pointer and it earned nothing. The catalog already treats examples as first-class: there is an
  `examples/` artifact class and an `api-search/examples` site. The rubric was the only part that
  could not see them.
- **`github_org_present` widened to accept `GitHubRepository`.** **600 providers** declare it, so a
  provider pointing at their actual code repository scored below one pointing at an org page. Not
  aliased in the table: an org and a repo are different things elsewhere in the catalog, and
  collapsing them there would be wrong. They are the same answer only to the question this check
  asks — is the code findable.

The Examples family — `CodeExamples` (168), `Samples` (27), `CodeSamples` (5), `Demos` (2) — is
handled in the `aliases:` table rather than in the lambda, per the standing rule that a vocabulary
in code is where drift starts.

### Bands — the re-cut is not optional this time

Six changes pull in different directions, four of them rescale every agent score, and one moves the composite:

- 0.12.2 **reduces** credit for most of the catalog (auth regrade + withdrawn well-known credit)
- the `served` tier **restores** some of it for the 889 providers serving discovery
- four new dimensions raise **`max` from 117 to 139**, so every agent score is multiplied by
  **0.8417 before any provider earns a single new point**

That last one is the 0.5.1 case again: `agent_card` at 8 points took max 104 → 112 and would have
demoted 3,726 providers (14.6%) for publishing nothing different. A provider that changes nothing
must not change band, so the ladder is cut against the first full rescore carrying 0.13.0 — before
those numbers are published, not after.

## 0.12.2 — 2026-08-24

**THE FIRST 0.12.x THAT MOVES POINTS.** 0.12.0 and 0.12.1 shipped inert — planning surface only,
no check or credit table touched. This one changes what providers earn, in two places, and both
reduce credit.

Published scores now carry the `0.12.1` stamp (the 2026-08-24 full refresh rescored the catalog),
but the VALUES are unchanged from 0.11.0, because neither 0.12.0 nor 0.12.1 moved a point. So the
movement a provider sees when 0.12.2 lands is measured from 0.11.0-era numbers wearing a 0.12.1
label. That distinction matters when reading a score history: the stamp moved twice without the
number moving at all.

### `auth_clarity` is graded by scheme class instead of crediting presence (roadmap#97)

The dimension paid its full ten points for `apiKey` at the same rate as OIDC.
[`draft-klrc-aiagent-auth-00`](https://datatracker.ietf.org/doc/draft-klrc-aiagent-auth/) calls
that artifact an antipattern for agent identity — "bearer artifacts that are not
cryptographically bound, do not convey identity, are typically long-lived and are operationally
difficult to rotate, making them unsuitable for secure agent authentication or authorization". A
dimension named **Machine-Readable Auth** was paying top price for the thing the field is
converging on calling unsuitable.

| grade | credit | qualifies |
|---|---|---|
| `bound` | 1.00 | `mutualTLS`, or an `http` scheme naming DPoP / Signature |
| `negotiable` | 0.75 | `oauth2` with an `authorizationCode` or `clientCredentials` flow, or `openIdConnect` |
| `bearer` | 0.35 | `http` bearer, `apiKey` |

**The floor is 0.35 and not zero, deliberately.** A documented API key is still machine-readable
auth. Zeroing it would measure the market rather than the provider.

Read from the refined per-tag OpenAPIs, which already carry `securitySchemes` — no probe and no
new artifact. The `apis.yml` pointer remains a fallback grading `bearer`, so a provider whose
specs are not indexed is not zeroed for a gap that is ours.

**The dimension id stays `auth_clarity`.** `auth_scheme_strength` in `planned_dimensions`
describes this change, but a dimension id is positional — `DIM_ORDER` in `build_listings.py` and
`DIMENSIONS` in the glyph both encode by slot — so renaming is a coordinated four-place change
that re-encodes every badge. The regrade is the value; the rename is cosmetic.

### The well-known soft-200 filter reads every miss the harvest recorded (roadmap#101, step 1)

`well_known_docs` rejected a soft 200 by substring-matching the `note:` prose. The enrichment
pipeline records that judgement **seven** ways across its generations — `real_document: false`,
`real: false`, `document: false`, `result: html-catchall|spa-shell|miss|absent`,
`reason: html-spa-shell`, `content_type`/`type: text/html`, and the note — and the scorer read
one. An entry the harvest had already marked an SPA shell earned full credit anywhere it used a
different key.

Both affected checks are **frontier** checks — the ones only a provider can satisfy — which is
the worst place in the rubric to credit a catch-all. Measured across 7,226 providers and 79,681
document entries:

| target | credited before | after | lost |
|---|---:|---:|---:|
| `api-catalog` | 641 | 290 | −351 |
| `security.txt` | 1,530 | 1,144 | −386 |
| `openid-configuration` | 1,427 | 1,064 | −363 |
| `oauth-authorization-server` | 1,481 | 1,172 | −309 |
| `oauth-protected-resource` | 550 | 438 | −112 |

Every rejection is a verdict the pipeline wrote down, never an inference from a missing field.
That distinction is load-bearing: 70% of `method: probed` artifacts saved no body at all, so
requiring a saved `file:` would score our own harvest convention rather than the provider. Steps
2 and 3 of #101 — a re-probe, then a positive required-field test — are a later release for
exactly that reason.

### Also

`agent_readiness.planned_dimensions.protected_resource_metadata` corrected from
`blocked_on: probe` to `blocked_on: rubric`. The document is already probed and saved on 1,467
providers; only a check that reads it was missing. That value was wrong in the published
0.12.1 snapshot.

### Bands

Not re-cut in this snapshot. Both changes reduce credit and the Agent Readiness distribution
moves, so the ladder is re-cut against the first full rescore that carries 0.12.2 — before those
numbers are published, not after.

## 0.12.1 — 2026-08-23

**ROADMAP ONLY. NO SCORING CHANGE.** No check, weight, band, credit table or applicability rule
moved. `score.rb` never reads `planned_dimensions`, so **no provider's points change**; the only
value a rescore rewrites is the `schema_version` stamp in the score block. `agent_readiness`
stays at its own `schema_version: 0.2`. This release exists so the rubric's own planning surface
carries the work, and so that work is traceable to the document that prompted it.

**NOT YET APPLIED TO PUBLISHED SCORES.** Like 0.12.0, this ships inert — published scores are
still 0.11.0, and both versions go live together at the next APIs.io rebuild.

### Five planned dimensions, from an IETF draft

[`draft-klrc-aiagent-auth-00`](https://datatracker.ietf.org/doc/draft-klrc-aiagent-auth/) —
"AI Agent Authentication and Authorization", by Pieter Kasselman (Defakto Security),
Jean-François Lombardo (AWS), Yaroslav Rosomakho (Zscaler) and Brian Campbell (Ping Identity).
Informational, filed 2 March 2026, expires 3 September 2026, **not working-group adopted**.

The draft defines no new protocol, no header, no claim and no well-known path. It argues a
composition: an agent is a workload, so it gets one WIMSE identifier (which MAY be a SPIFFE ID),
a short-lived credential cryptographically bound to it and issued off attestation, mTLS or WIMSE
Proof Tokens / HTTP Message Signatures for authentication, and OAuth 2.0 for delegation.

**There is therefore nothing to scan for named "draft-klrc-aiagent-auth", and no dimension in
this rubric will ever claim to measure conformance to it.** Each entry below measures one
constituent the draft names, from evidence that already exists or a probe already understood.

| planned dimension | measures | blocked on |
|---|---|---|
| `auth_scheme_strength` | bound vs bearer authentication; regrades `auth_clarity` | rubric |
| `delegated_identity` | can a token carry the user the agent acts for | parser |
| `protected_resource_metadata` | RFC 9728 served at the API host | probe |
| `dynamic_client_registration` | RFC 7591 / Client ID Metadata Documents | probe |
| `agent_identity_declared` | WIMSE/SPIFFE identity at a public API edge | collection |

### The pressure it puts on an existing dimension

The draft's sharpest sentence for this rubric is that static API keys are an antipattern for
agent identity — bearer artifacts, not cryptographically bound, conveying no identity, typically
long-lived, hard to rotate. `auth_clarity` pays its full 10 points when `common[].type` includes
API Keys, which means **the antipattern scores identically to OIDC discovery**. Fixing that is a
regrade of an existing dimension, not a new one, which is why `auth_scheme_strength` is filed as
`supersedes: auth_clarity`.

### Baseline, measured 2026-08-23

Across `all/*/openapi` — 96,612 specs, 6,265 providers declaring any `securityScheme`:

| declared | providers | share |
|---|---|---|
| `apiKey` **only** | 2,209 | 35.3% |
| any `oauth2` | 1,142 | 18.2% |
| any `openIdConnect` | 37 | 0.6% |
| any `mutualTLS` | 13 | 0.2% |

That distribution is why the cluster stays **out of the composite** for now, why
`auth_scheme_strength` proposes a 0.35 floor rather than a zero — zeroing 2,209 providers would
measure the market rather than them — and why `agent_identity_declared` is parked pending
re-measurement rather than built.

### A probe note paid for in advance

`protected_resource_metadata` MUST parse the response body, never the status code. Sampled
2026-08-23: `api.slack.com` returns **HTTP 200 `text/html`** for
`/.well-known/oauth-protected-resource`, `/.well-known/oauth-authorization-server` **and**
`/.well-known/openid-configuration` — a docs-site catch-all that would earn full credit three
times over from a status-code probe. Credit only `application/json` parsing to an object
carrying `resource` and a non-empty `authorization_servers`.

## 0.12.0 — 2026-08-18

**NOT YET APPLIED TO PUBLISHED SCORES.** Engine is 0.12.0; published scores are 0.11.0.
The `--write` rescore is held for the band re-cut and the next APIs.io rebuild.

The release that stopped the rubric answering questions the provider's own contract had
already answered — and stopped it crediting our work to them.

### Renamed, dual-emitted for one release

- `governance` -> **`contract_governance`**. It scores rulesets, vocabulary, conformance and
  overlays: artifacts describing a CONTRACT. It never measured how an organisation governs
  itself, and the new standalone `accountability` layer does — one word could not carry both.
- `commercial_clarity` -> **`access_clarity`**. For a free statutory interface or a provider
  whose own OpenAPI says "No authentication, no registration, no rate limit, no quota", the
  word *commercial* describes nothing. 14 of the facet's 38 points were never commercial.

Both keys are emitted **side by side** for 0.12.x. These names are schema, not labels: they
appear in ~27,300 files including 669 data-bundle files across 118 SOLD reports. Old keys drop
at 1.0, which resets every `kin/score` artifact anyway.

### Applicability — `na`, and it leaves the denominator

Derived per provider into `all/0-working/applicability.json`.

- **`write_surface`** — 1,008 of 7,579 providers with a contract are entirely read-only
  (13.3%, independently reproducing roadmap#63's 12.9%). `dry_run_mode` and `idempotency` are
  now `na` for them: every request to a read API already IS a dry run, and a GET is idempotent
  by definition. **`event_surface_described` is deliberately NOT gated** — a read API can
  publish webhooks, 5.4% already do, and excusing it would be the blanket excuse #63 warned
  its own proposal could become.
- **`commercial_surface`** — 212 providers have none by design. Five signals, all required.
  Keyed on evidence, never on sector: i6eal is a German UG, not a public body.

**Our own artifacts were suppressing this detector 2.75x.** Of 1,008 read-only providers, 142
failed only on `plans/` or `rate-limits/` — and 135 of those artifacts are marked `generated`.
An artifact we wrote cannot be evidence that the provider has a commercial model.

### Regulatory — regime-relative (roadmap#34 pt 4)

    0.11:  composite = base + w*(reg - base)          <- drags every regulated provider down
    0.12:  composite = base + w*(reg - regime_mean)   <- zero at the peer mean

Being correctly identified as regulated was a PENALTY (mean -1.06; Plaid -4.9) and thin tagging
was a reward. Regime means are frozen per rubric version in `regime_means:`, measured over 8,327
providers — not computed live, because a live percentile would move a provider's score when
someone else joined the catalog.

**Composite is now clamped to [0, 100].** Re-centring subtracts a constant, so a near-zero base
in a regime with a mean of 30.8 could go NEGATIVE. The full-catalog run crashed on exactly that;
a 250-provider model never saw it.

### Checks and dimensions

- **`contract_governance` 48 -> 33 pts.** Dropped `zero_errors` and `low_error_density`: both read
  DECLARED severities while promising lint outcomes, and contradicted each other — the
  scoring-optimal ruleset was one that could never fail a build. `rules_substantial` now counts
  `extends:`, so a ruleset extending `spectral:oas` is measured on what it ENFORCES.
- **`lifecycle_documented`** (+5, capped 0.33, reward-only) — of the resources you can create,
  the share documenting read, update and delete. 15.5% catalog-wide, **median 0.0%**.
- **`domain_standard_conformance`** (+4, reward-only) — 164 providers ship a detectable domain
  standard. Proposed as a conditional facet and REJECTED: a facet triggered by conformance can
  only ever be passed, which is the `zero_errors` pathology under a new name.
- **`reversibility_documented`** (+6, graded, gated on writes) — the 15th agent dimension.
- **`mcp_server`** now reads `deployment.mode` + probe verdict, not the pointer. **2,503 derived
  candidates lose it; the dimension sheds 72.6% of the points it awarded.** `claimed` scores 0.4
  rather than zero — unprobed is not absent.
- **Protobuf/gRPC and WSDL now count as contracts.** 45 providers were scored as publishing
  nothing while holding 5,526 RPCs or 1,363 SOAP operations.

### Recorded, not scored

`operator` (578 vendor-produced OpenAPIs, ReadMe alone 211) · `interface_styles` (442 rpc-http vs
5,551 rest) · `needs_work` (3,659 records, **every one owner=catalog**) · `disclosure_states`
(published / refused / authwalled / language / js_challenge / unpublished — four of them OURS) ·
`accountability` (schema only, `scored: false`).

### New regime

`education`, specificity 3 so it beats `government` on a multi-tag match. 119 of 300 universities
were being scored against Government & Public Sector because a tag brushed it.

### Defects found in the engine while building this

- **`CONFORMANCE_CACHE` served two types.** A boolean cache and a hash cache shared one key, so
  whichever ran first won — and `conformance_doc(slug)[:text]` raised on `false`, was rescued, and
  silently scored regime checks FALSE for health and payments providers.
- **Truncated `source_yaml`** produced nil entries; `json_schema_present` raised, was rescued, and
  silently scored false for providers with long pages.
- **`YAML.load_file` without `permitted_classes`** discarded any well-known or conformance artifact
  carrying a bare date literal.
- **`components_reuse` could never fire — not once, for any provider, ever.** The check tested
  `s.to_yaml.scan('$ref:')`, and Psych quotes any key beginning with `$`, so `to_yaml` emits
  `"$ref": "#/…"`. A quote character sits between the `f` and the colon, and the scan matched
  zero occurrences in every document ever scored. Measured over a random 400-spec sample: **144
  eligible (>= 5 schemas), 0 passing, and 144 passing once the colon is dropped.** Every eligible
  provider was losing the full 3 points in `contract_quality`. Found while a provider's refined
  specs reported `0 of 12 openapi documents pass` against documents plainly carrying 11-69 refs
  each; the same provider now reads `7 of 12`.

The first three were **rescued into a plausible-looking zero** — no crash, no log a human reads,
just a lower score that looked like a finding. The fourth needed no rescue at all: it was a string
that could not match, returning a legitimate-looking `false` on a healthy document.

**The tell, and it generalises:** a spec-scoped check reporting `0 of N pass` against documents you
can see satisfy it by eye is a serialization bug, not a data finding. Same family as reading the
built page instead of the source — the scorer was looking at a different rendering of the thing
than the one being inspected.

### Pointers are now graded by whether they resolve (roadmap#16, #37)

**33 checks were satisfied by the PRESENCE of a pointer.** The scorer never fetched the URL, so a
pointer to a deleted page scored exactly the same as one that works.

Probed all **117,876 distinct scored pointer URLs** across 38,195 hosts:

| verdict | n | share |
|---|---:|---:|
| published | 92,816 | 78.7% |
| **soft-404** | **9,039** | **7.7%** |
| **dead** | **5,055** | **4.3%** |
| error-429 (host throttles) | 4,484 | 3.8% |
| unreachable | 1,947 | 1.7% |
| **refused** | **1,885** | **1.6%** |
| js_challenge | 1,385 | 1.2% |

Graded **live 1.00 / unverified 0.50 / confirmed dead 0.00**. At instance level: **74.5% live, 20.0%
unverified, 5.5% dead — 73,343 pointer instances were being credited for URLs that do not resolve.**

**`refused` and `js_challenge` grade LIVE, not dead.** The probe re-fetches a 403 with a browser UA
and downgrades to `dead` only if the browser also fails — so a surviving `refused` means the page
demonstrably exists and only our crawler was turned away. Without that split, **1,885 providers**
would have been marked down for an ordinary edge policy. TIBCO and SAP are the named cases.

**The shared control is a MODULE, not a convention** (`all/0-working/probe_control.py`). roadmap#37's
finding was that the lesson *failed to transfer twice inside one file* — once from
`probe-contract-truth.py` into a probe that quoted it in its own docstring without implementing it,
then from that probe's MCP branch into its GraphQL branch fifteen minutes later, voiding all 36
GraphQL verdicts. A module makes the reviewer question *"does this import the control"*.

**A control match does NOT mean "no information" — and getting that backwards mislabels both
canonical cases.** Only `200/200` means nothing. `404/404` means the host discriminates correctly and
your page is genuinely gone (roadmap#16 confirmed Avalara's three 404s exactly this way).
`403/403` means the host refuses this crawler everywhere. `401/401` is opaque, which is roadmap#37's
actual finding. The first implementation filed TIBCO as soft-404 and Avalara's dead links as
"no information"; caught by smoke-testing against the two providers the issues name.

### `components_reuse` had never fired, for any provider, in any release

Found in a parallel session. The check tested `s.to_yaml.scan('$ref:')` — and Psych quotes any key
beginning with `$`, so `to_yaml` renders `"$ref":` with a quote between the `f` and the colon. The
pattern matched **zero occurrences in every document in every shipped version**. Of 400 sampled
refined specs, 144 were eligible and **0 passed; all 144 pass with `scan('$ref')`.** Every eligible
provider has been losing 3 points of `contract_quality` for the life of the check.

It is a harder failure than the three rescued-exception bugs above: it raised nothing and rescued
nothing. A string comparison that could not match, returning a legitimate-looking `false` on a
healthy document. **The generalisable tell: a spec-scoped check reporting `0 of N pass` against
documents that visibly satisfy it is a serialization bug, not a data finding.**

### Regime means recomputed from a clean snapshot

The 0.11.0 means were measured from scores carrying the `CONFORMANCE_CACHE` collision. Corrected:
**banking_open_finance +2.8, payments +1.7** — the two regimes whose checks read `conformance_text`,
which is what the collision was corrupting. Re-centring against the dirty means would have
over-rewarded exactly those providers. `government` fell 978 -> 836 providers as `education` took the
universities that were only matching it on a tag brush; education now carries its own mean (n=834).

### Also

`#70` shipped smaller than designed. Its kill gate ran: `agentic_access` is **99.6% AE-generated**
(18 of 6,654 artifacts are provider-authored), so the in-contract tier was killed on evidence. Only
the `robots.txt` tier survives, at 11.6% — where the artifact IS the policy rather than a claim
about it.

## 0.11.0 — 2026-08-11

**A second conditional facet, and the math generalised to hold N of them.** Open-source
providers were being measured against a surface they do not have, and the rubric had only one
slot for "this facet applies to some providers."

**1. `open_source` — Open Source Surface (weight 0.10, conditional).** Four checks read from a
live GitHub API read of the provider's own product repository: a published
vulnerability-disclosure path (`os_security_policy`, 14 pts, 35.0% coverage), a documented
contribution route (`os_contribution_guide`, 10, 62.4%), a published release history
(`os_releases`, 10, 76.0%), and a stated code of conduct (`os_code_of_conduct`, 6, 49.6%).

**Additive, NOT an exemption** (roadmap#39). The obvious fix for an open-source provider scoring
thin on `commercial_clarity` — no pricing page, no SLA — is to exempt it. That was measured and
rejected: exemption shrinks the denominator and strips a provider of points it *does* earn,
costing WSO2 a band. Exemption treats a difference as an absence. Nothing is removed; a facet is
added, scoring what an open-source provider actually publishes on the same standard as everyone
else.

**Read from the harvest, never from `common[]` pointers.** Every other provider-level check reads
the pointers. These deliberately do not: a pointer records that *we* wired something, the harvest
records that the *provider* published something, and scoring the pointer docks a provider for
catalog work we had not got to. Not theoretical — 647 of the first evidence file's 1,151 records
had been reconstructed from pointers after a partial run clobbered the originals, and they
disagreed with a live read systematically (CodeOfConduct +22.2 points, ContributionGuide +18.0,
SecurityPolicy +13.9). All 647 were re-harvested live before the facet shipped, and reconstructed
records are excluded by `score.rb` regardless.

**`IssueTracker` is deliberately not a check.** It reads 100.0% across all 1,148 live-harvested
repositories, because the harvester derives `/issues` from the repository URL and every GitHub
repo has one. It observes the harvester, not the provider.

**Unreadable is not missing.** A repository we could not read drops out of the facet entirely
rather than scoring zero — so an `open_source` zero can only mean we looked and it was absent.

**2. The conditional-facet math now takes N facets, not one.** Was a single hard-coded
`regulatory` slice:

    composite = (1 − 0.15) × base + 0.15 × facet[regulatory]

Now:

    base      = Σ(base_weight[f] × facet[f])      # 6 base facets, weights sum to 1.0
    W         = Σ(weight[c]) over APPLICABLE conditional facets
    composite = (1 − W) × base + Σ(weight[c] × facet[c])

This reduces exactly to the previous form, so **no provider that is neither regulated nor open
source moves at all**. A provider that is both carries 0.25 conditional and 0.75 base.

**3. Attribution exception for the `os_*` checks.** They are classified `harvest`, whose zeros
normally may not be stated as market findings without a live probe — because a harvest zero
cannot distinguish "they never published it" from "we never fetched it." For these four the
harvest *is* the probe: a direct read across the full set in one pass, with the read-success gate
above. Their zeros are reportable.

## 0.10.5 — 2026-08-11

**Score the OpenAPI version the provider published, not the one we produced** (roadmap#45). Two
defects in two lines.

`start_with?` is not a version comparison. `refine-openapis` upgrades harvested documents to
OpenAPI 3.2.0, and `"3.2.0"` begins with neither `"3.1"` nor `"3.0"`, so **6,861 specs across 339
providers** fell through both checks and scored zero — read as publishing no recognisable version
at all.

The deeper defect: the version being read was **ours**. Of those 339 providers, 275 hold a 3.2
document only because we upgraded it (154 from 3.1, 121 from 3.0) and exactly three publish 3.2
themselves. Crediting the refined document rewards our transformation; scoring it zero penalises
them for it. Neither says anything about the provider.

The checks now read `openapi/_original/`, which refine writes before transforming and which 7,016
providers carry, and test **membership of the set of versions published** rather than one
collapsed value — these are any-match checks and a provider can ship several versions at once.
Three intermediate fixes were wrong and are recorded because the failure mode repeats: reading
only a same-named original left per-tag splits unmatched; requiring the originals to agree left
Anaconda (three 3.0, two 3.1) scoring zero; taking the max made the checks mutually exclusive.

## 0.10.4 — 2026-08-11

**The weak regime tier stops matching word fragments** (roadmap#42) — a regression introduced by
0.10.0. `tag_forms()` expands every tag into its words and the weak tier matched that word set, so
a compound whose meaning lives in the qualifier matched on the head noun alone. **Message Broker,
Microsoft Exchange, Ad Exchange, Freight Brokerage, Customs Brokerage, Trading Card** and a video
game's **Grand Exchange** were all scored against MiFID II. 337 providers matched a weak securities
tag on a fragment with no whole-tag match.

Phrase-only in the weak tier alone would have been the wrong fix: it un-regulates Citadel
Securities (Electronic Trading), Tradeweb, Trumid, Alpaca (FX Trading) and every Broker-Dealer and
Prime Brokerage firm — and because the regulatory facet averages below the base, escaping it is a
*reward*. That trades a visible error for a quieter, more generous one. So both halves shipped
together: the securities compounds were promoted to the strong tier (broker-dealer, prime
brokerage, algorithmic/electronic/proprietary/stock/spot/fx/copy/social/options/futures trading,
exchange-traded fund, decentralized and crypto exchange, market maker, order book) as whole tags,
and the weak tier went phrase-only.

## 0.10.3 — 2026-08-11

**Provenance grading wired for the derived tier — inert** (roadmap#35, remaining half). The
instinct was to backfill `rules/`, `json-schema/`, `json-ld/` and `vocabulary/` for the thinner
cohorts so all three match. That would have recreated the distortion 0.10.2 had just removed, in a
larger place.

`governance` rests 42 of its 48 points on artifacts API Evangelist writes — the Spectral ruleset
alone is 33 — at weight 0.12, roughly **10.5% of every composite**. `contract_quality` carries
another 21 points of json-schema and json-ld derived from the provider's own spec by our tooling.
None of it was provenance-graded, so all of it credited at 1.00.

Wired inert exactly as plans/rate-limits shipped: `unknown` credits 1.00, and unmarked is what
these artifacts are. Of 5,785 rules files exactly **one** carries a `method:`; of 120,553
json-schema files, **ten**. The tell is unusually clean for rules — 4,516 of 5,785 name their own
generator in the header.

## 0.10.2 — 2026-08-11

**The prepared provenance grading now bites** (roadmap#35). No rubric edit; the data changed.
**12,214 artifacts across 4,067 providers** were stamped `method: generated` on the evidence that
they carry no `method:` and a `created:` of 2026-05-04 or 2026-05-08 — the two bulk sweep dates.

These four checks are ~10.4% of every composite, and their coverage tracked which enrichment wave
reached which roster: API Management 100%, US Payments 57%, US Banking 34%. **A report comparing
those markets was partly comparing our own collection history.** The fix was not to scaffold the
thinner cohorts up to match; it was to stop calling our sweep the provider's evidence.

| cohort | before | after |
|---|---|---|
| API Management | 54.5 | 47.2 |
| US Payments | 42.9 | 40.7 |
| US Banking | 27.6 | 26.3 |
| **cross-cohort spread** | **27.0** | **20.9** |

~9,300 unmarked artifacts created on other dates were deliberately left alone and still credit 1.00.

## 0.10.1 — 2026-08-11

**Telecom regime drops `voice` and `messaging`.** rtcStats — a WebRTC observability tool — was
scored against the FCC's CPNI rules, Ofcom, ACMA, the ITU Constitution and the ePrivacy Directive
on the strength of a single tag: `voice`. It reported this itself
(`api-evangelist/rtcstats#1`) while trying to reconcile its own score.

The regime is drawn around carrier network capability — its own `basis` says "number verification,
SIM swap, device location". `voice` and `messaging` are product words that mean something else
almost everywhere they appear: `messaging` overwhelmingly means a message queue. Measured over all
26,598 catalog `apis.yml` (17,792 carry top-level tags): telecom matches **639 → 303**; of the 336
that leave, 315 become unregulated and 21 move to a better-fitting regime. What leaves includes
Apache ActiveMQ, Apache RocketMQ, AMQP and Apache ServiceMix — message-queue middleware scored
against CPNI.

Nothing real is lost: every genuine carrier and CPaaS keeps the regime on a strong tag of its own,
verified individually (Twilio `SMS`, Vonage `Telecommunications`, Bandwidth and Sinch `CPaaS`).
`sms` is kept — it names telephone numbering, not a product category. This is the
`broker`/`exchange` defect from 0.6 in a different regime.

## 0.10.0 — 2026-08-11

**The cohort release.** Everything here was found by running three published Market Report cohorts
per-provider rather than in aggregate: API Management (36), US Payments (68), US Banking (113).

**1. Regime matching is normalised** (roadmap#34). Regime tags were compared as exact lowercased
strings, so `Credit Cards` never matched the payments regime's `cards` and Discover was scored with
no regulatory facet at all. 11 of 68 payments providers matched no regime; Wells Fargo and State
Street matched none inside a banking cohort. Because the facet averages below the base, **escaping
it was a reward and thin tagging beat honest tagging**.

The two failed passes are recorded because they are the interesting part. Normalising
case/separator/plural alone still missed `Credit Cards`, so tags expand to their words — which
over-matched twice: Bank of America moved to `payments` because the regime lists both `payments`
and `payment`, which normalise to one string and double-counted a single provider tag; Alloy's
`Credit Underwriting` matched `insurance` on the fragment `underwriting` at higher specificity.
Fixed by deduping the regime list and ranking whole-tag matches above word fragments.

Net across 206 providers: 6 gained a regime they should always have had, 0 lost one, 7 swapped
banking → payments defensibly. Composite mean +0.51, range −3.70..+4.10.

**2. `thresholds:` block** (roadmap#30). Sixteen checks pass on a count crossing a bar, not on one
artifact appearing, and nothing in the rubric said so — the remediation math credited 12.2 points
across one cohort that no amount of wiring can deliver. Declarative only; no math change.

## 0.9.4 — 2026-08-11

**Whose gap is it, plus four alias silent zeros.** Writing the first Area Market Report cohort
per-provider rather than in aggregate exposed that the rubric could say a check was unearned and
could not say *whose work would earn it*. For a score that measures a provider **as it exists in
our index**, that is the difference between a market finding and a collection backlog reported as
one.

**1. The `attribution:` block.** All 120 checks classified `catalog` / `index` / `harvest` / `spec`
/ `frontier`. No math changed. `score.rb --explain` carries an `actor` on every check row, so a
cohort pass splits into two work queues without a human sorting it by hand. The rule it enforces:
**only `spec` and `frontier` zeros may be stated as market findings without a live probe.**

**2. Four alias silent zeros**, found by inventorying the `common[].type` vocabulary the enrichment
pipeline *writes* against the vocabulary the checks *read*: `SignUp ← Signup|Sign Up|Register|
Registration`, `LLMsTxt ← LlmsText|LLMsText|LlmsTxt`, `AgentSkill ← AgentSkills`, and
`Community ← Forums|Forum|Discord|Discourse|Slack`. `LlmsText` is the expensive one: 15 of 36 API
management providers carry the pointer, `llms_txt_published` credited 2, and live probes confirmed
21 of 36 serve a real llms.txt.

The MCP near-aliases (`ModelContextProtocol`, `MCPServers`, `MCPClient`, `MCPServerRegistry`,
`ProxyExistingMCP`, `ExportRESTToMCP`, `MCPServerOverview`) were examined and **deliberately
rejected** — every one points at a vendor page selling MCP to customers, and crediting the sales
page would erase the sell-versus-publish finding the report series rests on.

**Still open:** the `LlmsTxt` alias credits a *declared pointer* where we have never probed, which
reopens the 0.9.2 false-credit hole. On the management cohort: 15 declared, 11 real, 2 soft 404s,
1 hard 404, 1 pointing at Slack's own llms.txt — four false credits in fifteen. This was **not
resolved before the 0.11.0 re-score**. Cite the probe, not a scored llms.txt number.

**3. `--explain` is cohort-capable.** `--explain=a,b,c` / `--explain-file=`, with `--explain-out`
as a directory for more than one slug. `build_spec_index` is paid once either way, so 36 providers
take ~70s instead of ~41 minutes of looping. Single-slug output verified byte-identical to the
prior build.

## 0.9.3 — 2026-08-10

**Finishing the sweep 0.9.2 started, and making the band gate say what it did.** Three fixes, all in
the reader or the payload. No weight, point value, check, rule text or band moved.

**1. `conformance_declared` reads the artifact.** The rule reads *"a conformance/ artifact declares
conformance to named standards"*; the code read `repo_has?(slug, "conformance")`. **33** artifacts
assert every standard false and **24** carry no assertion list at all — all 57 scored as declaring
conformance.

The interesting part is what nearly went wrong fixing it. The assertion list lives under `standards:`
in most artifacts and under `assertions:` in 54 of them. A reader that knew only the first spelling
would have zeroed **30 providers that genuinely do declare conformance** — trading a false positive
for a false negative, which is not a fix. Both keys are read, and the corrected number is 57 rather
than the 87 the first measurement suggested.

**2. `llms_txt_published` requires an actual `llms.txt`.** Exactly one provider in the catalog is
credited without one, so this is hygiene rather than a correction. It ships anyway: a check that
reads the folder is the defect whatever its blast radius happens to be today, and leaving the last
one behind is how there comes to be a fourth accident.

**3. `band_gated_from` — the gate no longer demotes in silence.** Agent Readiness demotes a provider
out of Agent-Native when idempotency and a stable error envelope are both missing. That gate is
right, and **1,024 providers** carry a band one step below the band their score implies because of
it. None of them said so. A provider page printing `score: 59.5` beside `band: agent-ready`, against
a published table where Agent-Native starts at 46, hands the reader two contradictory facts from the
same payload — which is precisely the defect the *composite* band carried before recalibration, just
relocated one axis over.

`band_gated_from` names the band the score alone would have earned. It is **absent when no gate
fired**, so its presence is the disclosure. It reaches all three surfaces that publish the band: the
`kin/` artifact, the provider-page frontmatter and the `--explain` payload.

**Nothing moves except the 57 and the 1.** Verified against Solo.io, which returns 80.8 composite and
59.5 agent readiness unchanged, now carrying `band_gated_from: agent-native`.

**Also fixed, outside the scorer:** the enrichment pipeline emitted the `WellKnown` common-type
pointer unconditionally, which is how **2,169** providers came to advertise a discovery surface their
own probe records as 404 on every path. The generator now emits the pointer only on a real 200
carrying a real document, and treats an HTML/SPA shell as a miss — the same rule the agent-card step
has always had, for the same reason: the pointer asserts that the *provider* serves that surface.
0.9.2 already stopped the scorer trusting those pointers, so no score depends on the sweep; the 2,169
existing records still want one.

## 0.9.2 — 2026-08-10

**A file that documents an absence was being read as a presence.** The `well-known/` artifact in a
provider repo is a *probe result*, not a publication: it records what a live GET returned on every
host in `apis.yml`, including the entirely ordinary answer that every path 404s. The better-behaved
harvests say so explicitly — Twilio's artifact ends *"no WellKnown rating pointer is emitted because
no catalog was found."*

The scorer never read any of it. `well_known_published` was `repo_has?(slug, "well-known")` — does
the directory exist and contain a file — and `well_known_catalog` matched a `WellKnown` entry in the
provider's `common:` block. Both credited the *existence of a record* rather than the *existence of
a document*, which is the one distinction the artifact was written to capture.

This is a reader fix, not a rubric change. No weight, point value, check, band or rule text moved.
The rule for `well_known_published` has always read *"well-known/ carries an api-catalog,
security.txt, or a protected-resource doc"*; the code now reads the artifact for one.

**How much of the catalog it affected.** Measured 2026-08-10 across `all/*/well-known/`:

| | providers |
|---|---:|
| carried a `well-known/` directory → **credited** | **5,875** |
| actually serve a 2xx on a rubric-named `/.well-known/` document | **1,345** |
| any 2xx on any `/.well-known/` path | 1,399 |
| answered 200 with an HTML shell only (a soft 404) | 202 |
| directory present but empty | 132 |
| **credited without evidence** | **4,530** |

On the agent side, **2,169 of the 3,265** providers emitting a `WellKnown`/`APICatalog` pointer in
`common:` had no served document behind it, and each collected the 4-point `well_known_catalog`
dimension for it.

**How it surfaced.** Scoring Solo.io for v1.3 of *The State of API Management*. Solo.io moved from
43.8 to 81.9 in a quarter on genuine first-party publishing — an MCP server and agent skills — but
part of the jump was a `.well-known` credit awarded for an artifact whose own note reads *"No
/.well-known/ discovery documents are served on any Solo.io host… Absence here is a valid, recorded
result — nothing was fabricated."* It would also have broken that report's headline finding, which
is that all five agentic primitives sit at absolute zero across the market. The report published
Solo.io at 80.8 / 59.5 with the credit withheld and the adjustment recorded; **0.9.2 makes that the
scorer's own answer** — a `--only=solo-io` run now returns exactly 80.8 composite, 81.5
discoverability and 59.5 agent readiness.

**What changed in `score.rb`.** A memoized `well_known_docs(slug)` walks the artifact's
`hosts[].documents[]` and collects the paths that genuinely answered. Two traps it is written
around: these artifacts also probe `/llms.txt`, `/openapi.json` and live API endpoints, so "has a
200 somewhere" is not a discovery surface and the path must contain `/.well-known/`; and a 200 with
no saved `file:` whose note describes an HTML or SPA shell is a soft 404 — Stripe's artifact records
precisely that for `dashboard.stripe.com`. `well_known_real?` backs the discoverability check;
`well_known_catalog?` backs the narrower agent dimension, which asks specifically for the RFC 9727
`api-catalog` linkset. Both keep a declared-pointer fallback for providers we have **never probed**,
so a company that genuinely serves a `security.txt` is not scored to zero for our own missing
artifact; wherever a probe exists, the probe is the evidence.

## 0.9.1 — 2026-08-04

**A contract the reader cannot parse is indistinguishable from a contract that does not exist.**
The scorer classified a specification by looking for an `openapi:` declaration, and every per-spec
check read the OpenAPI 3.x container keys — `servers`, `components.schemas`,
`components.securitySchemes`. A Swagger 2.0 document declares `swagger: "2.0"` and uses
`host`/`basePath`, `definitions` and `securityDefinitions` instead. It was therefore dropped from
the spec index before a single check ran, and a provider whose entire corpus is 2.0 scored as
publishing **no contract at all**.

This is a reader fix, not a rubric change. No weight, point value, check or band moved.

**How much of the catalog it affected.** Measured 2026-08-04 across `all/*/openapi/`: **190 Swagger
2.0 documents in a 3,024-file sample, spread across 90 providers** — Microsoft Azure the heaviest by
a wide margin, then Kaltura, Mailchimp, Mastercard and Zuora. Rebuilding the index with the fix in
place took it from **81,867 to 87,680 OpenAPI documents across 6,997 to 7,200 providers**, and cut
parse errors from 800 to 126.

**How it surfaced.** Oracle publishes a first-party contract for every Oracle Cloud Infrastructure
service — 161 documents covering 7,918 operations, indexed at
`https://docs.oracle.com/en-us/iaas/api/specs/index.json`. Harvesting them to replace six
API-Evangelist-authored OpenAPI 3.1 documents *lowered* Oracle's contract quality, because the six
models were the only documents the rubric could read. A provider was being scored on our modelling
and penalised for its own engineering.

**What changed in `score.rb`.** The index classifier now recognises `swagger:` as well as
`openapi:`, anchored to the start of a line — "swagger" appears in prose and portal names far more
often than "openapi:" does, and a description mentioning it must not classify a document as a
contract. `adapt_swagger_2` then presents a 2.0 document through the 3.x-shaped keys the checks
already read, filling `servers` from `host`/`basePath`/`schemes`, `components.schemas` from
`definitions` and `components.securitySchemes` from `securityDefinitions`, leaving every original
key in place.

**What deliberately did not change.** `openapi_3_0` and `openapi_3_1` still return false for a 2.0
document: shipping an eleven-year-old specification version earns fewer points than shipping the
current one. It is simply not the same as shipping nothing. And a 2.0 document with no `host` keeps
an empty `servers` and is reported by `servers_defined` rather than handed an invented hostname —
that is the normal shape for a regional platform that publishes its endpoint list separately, as
Oracle does across forty-odd regions.

**A second reader fix shipped in the same release: a declaration can arrive late.** Both readers
classified from a bounded head — 4 KB in `score.rb`, 24 KB in `build_provenance.py`. A YAML mapping
is unordered, and a publisher emitting keys alphabetically puts `basePath`, `consumes` and
`definitions` ahead of `swagger`; Oracle does exactly that across 161 contracts, one of them 3.8 MB,
so 153 of them were counted as non-spec files even after `swagger:` was recognised. Both readers now
fall back to a bounded stream for a column-zero declaration, and only when the head is inconclusive
and the file is spec-shaped, so a 200-document sample still classifies in 38 ms.

**Not yet applied to published scores.** The `--write` rescore is held until the next APIs.io
rebuild, so the engine change, the mass re-score and the site deploy land together. Published scores
remain 0.9 until then.

This is the same class of blindness as the GraphQL correction in 0.6, and the lesson repeats: when a
provider publishes an artifact in a form the reader does not speak, the score reports an absence
that is really our own.

## 0.9 — 2026-07-31

**The dimension was named after an artifact, and measured the wrong thing.** `asyncapi_events` is
renamed **`event_surface_described`** and widened to count a `webhooks` or `callbacks` object inside
the provider's as-published OpenAPI, equally with an AsyncAPI document.

**Why.** A webhook does not have to be described in AsyncAPI. OpenAPI 3.1 added a top-level
`webhooks` object and `callbacks` has existed since 3.0. Measured across `openapi/_original/`,
**125 providers describe their event surface that way** — 87 via `webhooks` across 2,218 individual
events, 39 via `callbacks` across 174 — against **zero** who publish AsyncAPI. The old dimension read
only the `asyncapi/` directory, which produced errors in both directions:

- **False negatives — 100 providers.** They published a machine-readable event description in the
  contract they actually maintain, never received an authored AsyncAPI document, and scored `false`
  on a dimension they satisfy. These were the best-behaved providers on this axis and the rubric gave
  them nothing.
- **False positives — 19 providers.** 0.6.1 correctly cut authored AsyncAPI documents to `derived`
  at 0.25, but for these the right answer was never 0.25 — it was **1.0 first-party**, because the
  provider had published the same surface in their own OpenAPI and our document merely duplicated it.
  0.6.1 was right about the artifact and wrong about the provider.

**New rubric key: `provenance.first_party_when`.** A dimension satisfiable from more than one
artifact class must grade against whichever class actually satisfied it. `openapi_events` is built
from `openapi/_original/` — the verbatim harvest archive — so its presence is proof of provider
action and outranks the authorship of anything API Evangelist wrote.

**A pipeline defect this exposed.** The refinement that produces the per-tag specs **drops the
top-level `webhooks` object**. OpenAI and Wise both publish it, and not one of their 37 and 47
refined documents carries it. The new check therefore reads `_original/` via the provenance indexer
rather than the spec index, which cannot see the thing being measured. The refinement loss is a
separate open defect.

**Impact.** Agent-readiness only; composites untouched. Webflow 56.8 → 60.8 (`derived` → `true`);
Ada `false` → `true`. Consumers reading the `asyncapi_events` key must move to
`event_surface_described`.

## 0.8 — 2026-07-31

**The provenance half-measure, closed.** This is the item the roadmap slated for 0.7 and 0.7 did
not carry.

0.6 introduced authorship grading and applied it to `contract_present` — 20 of the 132 points in
`contract_quality`. The other 112 were awarded in full regardless of who wrote the document, so a
provider whose entire specification corpus API Evangelist authored still earned credit for
`info_complete`, `operations_summary_coverage`, `operations_description_coverage`, `operationIds`,
`response_coverage`, `components_reuse` and `security_schemes_defined` — spec craftsmanship it had
no part in. We write good specs, so a thoroughly modeled provider scored well on our work.

### One rule, not twenty entries

`provenance.applies_to_artifact` grades every check in a named artifact block, so the rubric stays
the single knob and no check id has to be listed twice. An explicit per-check entry in
`applies_to` still wins. `PROV_APPLIES` is expanded from both at load.

### It grades DOWN to the floor, not to zero — deliberately

The roadmap raised this and answered it: the depth checks are also where a derived spec is most
*useful*. A thoroughly modeled OpenAPI with real descriptions and stable operationIds genuinely
helps a consumer whatever its provenance. Credit is a multiplier (derived = 0.25), never a gate.

### Blast radius, measured before writing

Measured with `--snapshot` against the live catalog rather than estimated:

- **318 providers move. All 318 fall. None rise.** Only a corpus that is ≥75% derived is affected.
- **187 change band** (0.7% of the catalog): developing→thin 90, strong→developing 56,
  thin→emerging 24, **exemplar→strong 16**, emerging→minimal 1.
- Mean composite 22.72 → 22.61. Band shares moved ≤0.3 points, so the cuts were left alone and the
  documented shares updated.
- The canonical case from the roadmap: **Yardi 57.7 → 49.6, Strong → Developing.** Its whole spec
  corpus is ours, and it had been Strong on the strength of it.

Agent readiness is untouched — these are composite checks.

## 0.7 — 2026-07-31

**Security defects the contract declares about itself.** Three checks, all added to
`contract_quality`, all measured at scale across 14,195 as-published OpenAPI documents in
*The OAuth 2.0 Standard* and *The OpenID Connect Standard*, and none of them previously visible
to the rubric.

| Check | Points | What it catches |
|---|---|---|
| `oauth_flows_current` | 4 | A contract declaring the implicit or resource-owner-password grant. 775 and 72 in the corpus; both removed in OAuth 2.1. |
| `credentials_not_in_query` | 3 | An `apiKey` scheme with `in: query`. 815 in the corpus; the credential lands in logs, history and referrer headers. |
| `oauth_scopes_enumerated` | 4 | An `oauth2` scheme whose flows enumerate no scope. Only 15.3% of contracts enumerate any. |

### All three are framed as "no violation present"

N/A is handled per artifact **class**, not per check, so a check that simply returns false where
the mechanism is unused would penalise an API for declining to use OAuth. Each of these is
therefore vacuously satisfied by a contract that does not use the mechanism at all — they score
the PRESENCE of a defect, not the absence of a feature. A bearer-token API passes all three.
Both OAS 3 (`components.securitySchemes`) and Swagger 2.0 (`securityDefinitions`, single-string
`flow`) shapes are handled.

`oauth_scopes_enumerated` is deliberately distinct from `reg_oauth_scopes`, which sits on the
conditional regulatory facet and therefore reaches only regulated providers. Scope is how OAuth
expresses least privilege for everybody, and this check applies to everybody.

### Impact

- Composite mean 22.5 → 22.7. Bands drifted ≤0.5 points and none emptied or swelled, so the
  documented shares were updated and the cuts left alone.
- 25,574 providers re-scored, 0 errors. Agent-readiness untouched — these are composite checks.
- Adding 11 points to the OpenAPI denominator means most providers gain (they pass vacuously or
  genuinely) while contracts carrying a deprecated flow or a query-string credential lose ground
  relative to their peers. That is the intended discrimination.

## 0.6.1 — 2026-07-31

**Provenance gap fix.** 0.6 introduced authorship grading so the rubric would stop crediting a
provider for artifacts API Evangelist wrote on their behalf. One dimension was left out of the map,
and it was the one where derived work is most common.

### `asyncapi_events` is now provenance-graded

`provenance.applies_to` covered `mcp_server`, `agent_skills`, `spec_presence`, `agentic_access`,
`contract_present` and `conformance_declared` — but not `asyncapi_events`, so its 6 points were
awarded in full whether the provider published an AsyncAPI document, merely documented some
webhooks, or had an event surface written for them here.

This was found while researching *The AsyncAPI Standard*, which measured the underlying fact: across
25,574 providers there are **zero** `asyncapi/_original/` archives — the directory the pipeline uses
for anything harvested verbatim — against 6,776 for OpenAPI. No provider in the catalog publishes an
AsyncAPI document we harvested. The 723 documents that exist were authored here from provider
webhook and streaming documentation.

### The indexer had to learn the class first

`signals/build_provenance.py` did not emit an `asyncapi` provenance class at all, and the obvious fix
was wrong in an instructive way. Reading the artifact header the way MCP and skills are read
classified **966 providers as first-party**, because those records say `method: searched` — which
here means *API Evangelist searched for and found the provider's event documentation*, not *the
provider published AsyncAPI*. One such record cites `source: …/openapi.yaml (Webhooks tag)`.

`index_asyncapi` now requires evidence of something the provider actually did: an `_original/`
archive, or a `source:` resolving to an AsyncAPI specification file rather than to documentation.
Result: **1,711 providers `derived`, 0 first-party** — which matches the measured reality.

### Impact

- Agent-readiness falls for providers holding an authored event surface. A representative case drops
  **29.5 → 25.5** as the 6-point dimension is credited at 0.25.
- Providers with no `asyncapi/` artifact are unchanged; `unknown` still carries full credit.
- Composite scores are untouched — `asyncapi_events` is an agent-readiness dimension only.
- The dimension now renders as `asyncapi_events: derived` rather than `true`, matching how
  `mcp_server` and `agent_skills` already report.

Three Market Reports resting on the old figure were corrected to v1.1 on the day the gap was found,
before this fix shipped.

## 0.6 — 2026-07-28

**The provenance release.** The largest correctness batch in the rubric's history, landing the
queue eight sector quartets accumulated. Both band sets are re-cut; 8.8% of the catalog
changes composite band and every one of them moved because its evidence changed.

### 1. Provenance grading — the rubric can finally see who wrote the artifact

Through 0.5.1 the score credited an artifact's **presence** and could not see its **author**.
The API Evangelist enrichment pipeline authors artifacts on a provider's behalf and stamps
each one `method: derived|generated` / `status: candidate` as it writes it. The score read
none of it, so work done *about* a provider scored as work done *by* one.

Measured across the catalog on 2026-07-28, this was not a nuance:

| Artifact class | AE-authored | Provider-published | derived |
|---|---:|---:|---:|
| Agentic-access contracts | 6,383 | 5 | **99.9%** |
| Agent skills | 2,018 | 256 | 88.7% |
| MCP servers | 1,882 | 1,164 | 61.8% |
| Conformance declarations | 1,881 | 1,903 | 49.7% |

**1,679 providers listed an `MCPServer` in their index on the strength of a candidate with
`url: null`** — earning the third-largest agent-readiness award, and a developer-ergonomics
award, for a server nobody can connect to.

Three authorship states now grade the award — `first-party` 1.00, `conformance` 0.75,
`derived` 0.25, `unknown` 1.00 — applied to `contract_present`, `mcp_server`, `agent_skills`,
`agentic_access`, `conformance_declared` and their ergonomics siblings. `conformance` exists
as a third state because energy forced it: three Ontario utilities publish the Green Button
Alliance's ESPI spec and four Australian retailers publish the DSB's `cds-energy` documents —
genuinely provider-hosted, and the provider wrote not a line. `derived` keeps a floor rather
than scoring zero because a groundable candidate is a real artifact one adapter from working;
it simply can no longer outrank the real thing.

**The limitation, stated rather than hidden.** Only artifacts this pipeline authored carry a
marker, so `unknown` is credited in full — scoring it as derived would punish providers for a
gap in our own metadata. For MCP, skills, agentic-access and conformance the marking is
effectively complete. For the **OpenAPI corpus it is 2.6%** (2,278 of 87,612 specs), so
contract provenance is a **floor, not a census**. Every score now carries its own
`provenance.contracts.marker_coverage`, and backfilling `x-provenance` across the corpus is
the top item on the roadmap. Index-level `x-provenance` in `apis.yml` is read as authoritative
for a whole repository, which is what catches the hand-curated cases — Yardi's six specs
among them.

### 2. A contract you cannot call

`servers[].url` is now parsed and graded (`servers_resolvable`, 5 pts). A resolvable production
host outscores a placeholder (`example.com`) or a bare template (`{apiRoot}`). **10,950 of
87,612 specs are uncallable as published, and 834 providers hold no spec with a resolvable host
at all.** Every CAMARA server declaration in the telecom stack is `{apiRoot}`; Majesco declares
`api.majesco.example.com` and ACORD `api.insurer-internal.example.com`.

The care this needed: a templated host that still carries a real domain —
`https://{region}.api.acme.com`, or Yardi's `https://{server}.yardi.com/{clientUrl}/webservices`
— **passes**. Only a host that is nothing but substitution variables, or a known placeholder
domain, fails. A "contains a brace" test would have failed a large share of callable
multi-region specs, and a full-text grep for `example.com` over the catalog returns 4,320 false
positives because real specs use it in their *examples*.

### 3. Contract-type-agnostic scoring

`openapi_present` becomes **`contract_present`**, satisfied by an OpenAPI, AsyncAPI, **GraphQL
SDL** or **FHIR CapabilityStatement**. `spec_presence` in Agent Readiness follows. New graded
checks for GraphQL (SDL, type depth, docstring coverage) and FHIR (CapabilityStatement,
resource coverage), both N/A when the provider has no such surface.

Entire FHIR-native, GraphQL-native and EDI-native markets were undercounted by roughly a band
for a format the rubric declined to read: Epic served a 59-resource FHIR R4 CapabilityStatement
and scored `spec_presence: false`, `contract_quality: 22.6`. The GraphQL cohort is the clearest
beneficiary — grafast, pothos, envelop, graphql-code-generator, basehub and agility-cms all
rise 10.7 points. *Honest caveat:* only 22 CapabilityStatements are held across 11 providers,
so this corrects the rubric but cannot yet correct the healthcare sector — harvesting
statements is collection work that has to follow.

### 4. Spec-verified agent readiness

The three link-based proxies become **graded**: `verified` (1.0) when the behaviour is in the
contract, `documented` (0.5) when only a provider-level link asserts it.

- `idempotency` — an `Idempotency-Key` header on mutating operations, checked against the
  operation's own parameters *and* the path item's shared ones.
- `error_semantics` — one error schema `$ref`-ed across at least two distinct error responses.
- `rate_limit_signal` — `X-RateLimit-*` / `RateLimit` / `Retry-After` in response headers,
  including shared `components.responses`.
- `openapi_examples` — graded by the **share** of operations carrying examples, replacing a
  boolean that fired on the string `example:` appearing anywhere.

Plus a new dimension, **`dry_run_mode`** (4 pts): a destructive operation exposing
`dry_run` / `simulate` / `preview` / `validate_only`. Fourteen dimensions now.

Grading rather than replacing is deliberate — superseding the proxies outright would zero every
provider with a documented behaviour and no published spec, a different error from the one
being fixed. This closes the one criticism a published competitor (Jentic's Apache-2.0 JAIRF)
can fairly make: a provider used to earn nine points for a page titled *Idempotent Requests*.

### 5. The Agent-Native band gate

**No provider reaches Agent-Native without `idempotency` AND `error_semantics`.** Agent
Readiness is additive, so strengths covered for absent safety rails: contract + agentic-access
+ MCP + auth + examples cleared the floor with every rail at zero — precisely the provider whose
agent retries a payment twice and branches on free-text errors. **1,210 providers score above
the Agent-Native cut; the gate demotes 895 of them.** A dimension satisfied at the `documented`
half-credit still passes: the gate asks whether the rail exists, not how well it is evidenced.

A weighted harmonic mean would also fix this and would destabilise every score in the catalog
for a problem that lives in one band. The gate is the proportionate version.

### 6. Regime fixes — a confirmed bug, and two missing regimes

**Regime matching is now most-specific-wins rather than first-declared.** `securities_market_data`
claimed the bare tags `broker`, `brokerage` and `exchange`, which insurance brokers match
cleanly, and 16 of 35 UK, 10 of 20 Canadian and 7 of 20 Australian insurance organizations were
being scored against MiFID II — Beazley, a Lloyd's syndicate, among them. Every regime is now
scored by tag-hit count, tie-broken on a declared `specificity`; the ambiguous tags are demoted
to `weak_tags` that count only when nothing else matched. Verified: Beazley, QBE, IAG, Lloyd's
and Hiscox all now resolve to `insurance`; Cboe stays `securities_market_data`; PPL Corporation
correctly moves to `energy_utilities`.

**Two regimes added.** `telecommunications` (FCC/CPNI, Ofcom, ACMA, ITU, ePrivacy) — 83 telecom
organizations previously fired the conditional facet seven times, via Government, Payments and
Health. `energy_utilities` (CDR Energy, Green Button/ESPI, Smart Energy Code, Ofgem Data Best
Practice, FERC Order 889). They now match 703 and 621 providers.

**Eleven regime-specific checks**, each N/A outside its regime and each resolved against the
provider's `conformance/` artifact matched to its regime's declared `standards:` list — which
turns the Standards catalog into a scoring input. Named-standard conformance, FAPI/PAR, consent
model, write surface, SMART-on-FHIR configuration, PCI+SCA, entitlement terms, third-party
certification, CAMARA conformance, and **`reg_mandate_verified`** — the largest unmeasured
effect in the catalog, where a *verified* mandate is worth ~12 points of composite while a
*claimed* one scores below having no obligation at all. Self-declared compliance is negative
signal, so a claim with no callable surface behind it earns nothing.

`reg_certification_signal` is credited **only alongside a resolvable contract**, because RESO
certification is real, independently tested, industry-mandated — and worth 2.0 measured points,
since all three certified organizations return 401 on the very contract they are certified
against.

### 7. Two facets rebuilt because they had stopped discriminating

**Discoverability** averaged 84.6 across 252 organizations in two quartets with *not one
provider at zero in any of eight markets*, including thirteen US utilities publishing no
contract at all. Its bar was human findability, which any company with a marketing department
clears. It now also credits **machine** discoverability: a `.well-known` surface (6), an
`llms.txt` (4), and a **self-hosted** APIs.json index (4). The facet mean falls to 61.2.

**Governance** had the opposite problem — effectively one check, scoring ~0 across all six
sectors measured (63 of 79 US insurance organizations at zero, 34 of 35 UK, 66 of 83 in
telecom). It now credits a declared conformance profile (6, provenance-graded) and a published
OpenAPI Overlay (4). The boundary it holds: **adopting someone else's standard is not
governance.** Joining CAMARA or TM Forum earns nothing; governance is what you do to yourself.

### 8. The detector sanity pass

Every scoring run now flags facets and dimensions that are unanimously zero across the catalog,
signals so saturated they no longer discriminate, and **providers with a strong developer
surface and no contract found** — the shape of a missed harvest rather than a company without
an API. Two detector bugs had already been caught by hand in this series, and both looked
plausible until checked; two confident negatives (REA Group, recorded as publishing no OpenAPI
while serving nine, and AEMC, recorded as having no API while serving 304 versions of the
National Electricity Rules) were wrong in the same direction — *the agent did not find it, so
it concluded it did not exist*. The first run flags **24 reprofile candidates**.

### Bands re-cut — both sets

**Composite 70/60/45/30/15 → 66/56/42/28/13.** 0.6 is a correctness release, not a change in
ambition: a provider that published nothing different should not change band because the rubric
learned to read authorship. The batch moved the composite by a mean of −1.92, so the cuts move
with it, and the re-cut preserves what each rung means (exemplar 1.1% → 1.0%, strong 3.8% →
4.1%, developing 13.4% → 13.7%, thin 15.0% → 15.0%, emerging 22.5% → 23.5%, minimal 44.2% →
42.6%). 2,239 providers change band — 8.8%, against 13.8% if the old cuts were left alone.

**Agent Readiness 56/42/14 → 46/34/6**, each cut at a real feature of the re-scored
distribution: 6 is the valley above the no-signal floor, **34 sits above the collapsed
enrichment plateau** (34–36 holds 244 against 2,084 at 30–32), 46 is the shoulder of a >50%
drop. Agent-native falls from 6.1% to 1.2%, and that *is* the finding — most of the old cohort
was agent-native on artifacts API Evangelist wrote.

### Also

- New `signals/build_provenance.py` builds `signals/_data/provenance.json`; run it before
  every scoring pass.
- `score.rb --snapshot=PATH` dumps the full result set without touching a provider file, so
  bands can be cut against the new distribution rather than the one already shipped.
- Scored output carries a `provenance:` block; the `kin/` artifact and the glyph carry it too.
- **The K'in sun gains two rays** (14 total) — `agent_card` shipped in 0.5.1 and was never
  drawn — and a **three-state ray**: solid at full length, solid at 55% for partial credit,
  hollow when unsatisfied. The compact listing encoding becomes a trit string; `1` keeps its
  old meaning so pre-0.6 payloads still render correctly.

## 0.5.1 — 2026-07-28

**Added the A2A Agent Card to Agent Readiness, and re-cut its bands.**

Additive and standalone: the composite, the six base facets and the conditional regulatory
facet are untouched. No provider's composite score moves.

- New **`agent_card` dimension** (8 points) in the standalone Agent Readiness score. The
  provider serves a machine-readable agent discovery manifest at the A2A well-known path,
  `/.well-known/agent-card.json` ([RFC 8615](https://www.rfc-editor.org/rfc/rfc8615)),
  advertising its identity, capabilities, skills, endpoint and auth.
- **The first *graded* dimension in the rubric.** Every other dimension is a bit; this one is
  scored against the [A2A 1.0.0](https://a2a-protocol.org/latest/specification/) `AgentCard`
  object on a three-step scale — `conformant` 1.0, `near-conformant` 0.6, `flavored` 0.25.
- **Agent Readiness bands re-cut, 60/45/15 → 56/42/14.** Mandatory, not cosmetic: the score is
  `earned / max`, so a new dimension raised `max` from 104 to 112 and rescaled every provider's
  score by 104/112. At the old cut points that arithmetic alone would have **demoted 3,726
  providers (14.6% of the catalog)** for publishing nothing different — the baseline plateau
  falls from 48 to 44.6, just under the old 45 line. The cuts are re-derived at the same valleys
  in the rescaled distribution. Net effect: **15 providers change band, every one of them
  upward, and every one because it publishes an agent card.**
- Scored output now records the **grade**, not a boolean: `dimensions.agent_card: conformant`.

**Motivation.** A survey of the catalog on 2026-07-28 — every absolute host recorded across
25,622 providers, reduced to **22,341 unique hosts** and fetched at the canonical path plus the
pre-0.3 `/.well-known/agent.json` — found **65 providers serving an agent card, and only 10
conformant.** Fifty-five invented their own shape: `capabilities` as an array where the spec
defines an object, `supportedInterfaces` where the spec says `additionalInterfaces`, no
`protocolVersion` at all. A boolean would have recorded 65 adopters of a specification 41 of
them are not following, which is why this dimension grades.

Two findings shaped the weighting. First, the Agent Card is **decoupling from A2A**: several
conformant cards point at MCP endpoints, and one declares `preferredTransport: MCP`, which is
not an A2A transport. What is being scored is machine-readable agent *discovery*; A2A
conformance is a grade within it, not the container. Second, and the reason it outweighs
`agent_skills` despite 0.29% adoption — **an agent card cannot be derived.** It is served from
the provider's own host or it does not exist. Where `mcp_server`, `agent_skills` and
`agentic_access` can all credit an artifact API Evangelist authored on a provider's behalf —
the provenance defect that distorted the insurance and telecom sector reports — this dimension
is provider-published by construction and immune to it.

## 0.5 — 2026-07-23

**Added a conditional regulatory facet.**

- New **`regulatory` facet** (weight 0.15), **conditional** — it enters the composite only for
  providers in a regulated industry, matched by tags via the new **`industry_regulatory`** map.
  When it applies, the six base facets (whose weights sum to 1.0) scale to the remaining 0.85 and
  regulatory takes a fixed 0.15 slice; when it does not apply, the composite is the base six-facet
  score, **unchanged from 0.4**. Unregulated providers do not move.
  ```
  regulated  → composite = 0.85 · base + 0.15 · regulatory
  otherwise  → composite = base
  ```
- New **`industry_regulatory`** applicability map seeding six regime families — **banking & open
  finance** (CDR, UK Open Banking, PSD2, 1033, FDX), **securities & market data** (MiFID II,
  SEC/FINRA, data licensing), **health** (HIPAA, FHIR, 21st Century Cures, EHDS), **payments**
  (PCI-DSS, card rules, ISO 20022), **insurance** (NAIC, open insurance, IDD), and **government**
  (FedRAMP, eIDAS, open-data standards). Applicability is tag-based and extensible.
- New **regulatory checks** (regime-agnostic in 0.5): consent-scoped authorization (OAuth/OIDC
  scopes), authentication model documented, security posture published, vulnerability-disclosure
  program, terms of service, privacy policy, compliance/certification disclosure, and data-standard
  conformance. Regime-*specific* checks (e.g. FAPI for open banking, a FHIR capability statement for
  health) are the intended next iteration.
- Scored output now carries a **`regulatory:`** sub-block (`applies`, `regime`, `regime_id`,
  `score`) for regulated providers.

**Motivation.** The API Evangelist sector reports on Australian banking and market data surfaced a
gap: in a regulated space, the consent, security, and compliance posture a regime demands is core to
readiness, and an API that ignores it should score lower — but a weather or maps API should never be
judged against a regime that doesn't apply to it. A conditional facet captures both.

## 0.4 — 2026-07-17

- Six-facet composite: contract_quality (0.25), developer_ergonomics (0.20), commercial_clarity
  (0.20), operational_transparency (0.13), governance (0.12), discoverability (0.10).
- Standalone **Agent Readiness** score (twelve dimensions, own bands), never merged into the
  composite.
- Bands re-cut against the observed catalog distribution (2026-07-15 snapshot, 8,956 providers):
  split the old undifferentiated 0–29 `minimal` bucket into `minimal` (0–14.9) and `emerging`
  (15–29.9) at the real valley in the distribution; expressed `exemplar` as an open-ended 70+ floor.
- Checks on absent artifact types treated as N/A (excluded from the facet denominator) rather than
  scored as zero.

---

<sub>Rubric versions are snapshots of a living argument. Weights, points, regimes, and bands are
tunable and are re-derived against the catalog distribution after any material change.</sub>

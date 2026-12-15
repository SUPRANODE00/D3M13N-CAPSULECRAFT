# D3M13N 𖤐 CAPSULECRAFT — Roadmap

**Independent Browser · Independent Search Engine · Connected Intelligence**

Milestones are versioned and released as they land. A milestone is only marked done when it is in this repository and verifiable.

## Phase 0 — Public identity (current)

- [x] Public repository under the D3M13N-CAPSULECRAFT identity
- [x] README, roadmap, contributing guide, security policy
- [ ] GitHub Pages project website live
- [ ] Repository topics and description set for discovery
- [ ] Discussions enabled for developer collaboration
- [ ] First tagged release (`v0.1.0` — public identity)

## Phase 1 — Discovery prototype

- [ ] Client-side discovery search over a curated project index (transparent, in-browser)
- [ ] Structured index format (JSON) with provenance for every entry
- [ ] Ranking experiments documented with test queries and expected results
- [ ] Accessibility pass on the public site (keyboard, contrast, reduced motion)

## Phase 2 — Search engine core

- [ ] Crawler design document: politeness, robots.txt, rate limits, consent
- [ ] Indexer prototype over a bounded, permitted corpus
- [ ] Query API with honest result provenance (source, crawl time, rank signals)
- [ ] Evaluation harness: relevance tests that run in CI

## Phase 3 — Independent browser

- [ ] Browser shell prototype (tabs, address/search bar wired to CAPSULECRAFT search)
- [ ] Capsule identity integration: signed identity envelopes, trust registry checks
- [ ] Privacy defaults documented and enforced (no silent telemetry)
- [ ] Packaged desktop build for at least one platform

## Phase 4 — Connected intelligence

- [ ] Continuity sync between browser, search, and capsule registry
- [ ] AXIS-09 spatial layer integration
- [ ] Sponsor/collaborator program with public credits
- [ ] Versioned releases for browser and search milestones

## Principles

1. **Honest labels** — live, verified, cached, simulated, unavailable. Never present simulated as live.
2. **Consent first** — no telemetry, location, or identity collection without explicit consent.
3. **Provenance** — every index entry, node, and agent is traceable to its source.
4. **No credentials in the repo** — secrets live only in secure storage, never in code, issues, or chat.

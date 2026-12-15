# D3M13N 𖤐 CAPSULECRAFT

**Independent Browser · Independent Search Engine · Connected Intelligence**

Independent browser, search engine, discovery intelligence and continuity infrastructure — built in the open by **Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT** ([@SUPRANODE00](https://github.com/SUPRANODE00)).

- **Project website:** https://supranode00.github.io/D3M13N-CAPSULECRAFT/
- **Repository:** https://github.com/SUPRANODE00/D3M13N-CAPSULECRAFT
- **Status:** Active development. The browser and search engine are being built milestone by milestone; this repository is the public home for the work, its prototypes, and its continuity infrastructure. Nothing here claims a finished browser or a live web-scale search index yet — see the [roadmap](ROADMAP.md) for what exists, what is next, and what is still a goal.

## What this is

D3M13N 𖤐 CAPSULECRAFT is an independent platform effort with three connected layers:

1. **Independent Browser** — a browser experience under the project's own identity and control, developed in stages from web-based prototypes toward a standalone client.
2. **Independent Search Engine** — discovery and search built on the project's own indexing and ranking work, starting with curated, transparent, client-side discovery and growing toward a real crawler/index pipeline.
3. **Connected Intelligence** — the continuity layer that binds the first two together: capsule-based identity envelopes, trust registry, telemetry and signal models, spatial/AXIS-09 operations, and provenance for every node and agent.

## What is in this repository today

This repository already contains the working foundation the public identity is built on:

| Area | Examples in this repo |
| --- | --- |
| Web interface | `index.html` — public project site (GitHub Pages) |
| Identity & trust | `CAPSULE_REGISTRY.cfg`, `trust_validator.py`, `trust_registry/` |
| Continuity & sync | `continuity_sync.py`, `sync_matrix.sh`, `bridge.js` |
| Mesh / signal models | `mesh_envelope_oscillator.py`, `signal_pll.py`, `pll_mesh.py`, `radius_shield.py` |
| Node & geofence services | `earth_node_server.py`, `kml_geofence_gateway.py`, `deploy_sovereign_nodes.py` |
| Diagnostics | `envelope_diagnostic.py`, `verify_capsules.sh`, `node_inventory.log` |
| Automation | `.github/workflows/` — validation, compliance and Pages deployment |

Related public work by the same owner includes AXIS-09 (`SUPRANODE00/rf-network`), DS Daemon Radar, and Houston 3D Maps. Those repositories keep their own histories; this one is the flagship public identity.

## For developers

- Start with [ROADMAP.md](ROADMAP.md) — milestones for browser, search, and connected intelligence.
- Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.
- Open contribution opportunities are tracked as [issues](https://github.com/SUPRANODE00/D3M13N-CAPSULECRAFT/issues), including `good first issue` tasks.
- Security reports: see [SECURITY.md](SECURITY.md). Never commit credentials, tokens, or private identifiers.

## For collaborators and sponsors

CAPSULECRAFT is presented as a collaborative engineering initiative, not only a concept. Developers, researchers, designers, and sponsors who want to help build an independent browser and search stack are welcome:

- Pick an open issue, or propose a milestone in an issue first so work does not collide.
- Sponsorship and support options are listed in `.github/FUNDING.yml` when configured by the maintainer.
- Attribution matters here: contributions are credited, and the project identity remains D3M13N 𖤐 CAPSULECRAFT.

## Honest state labels

This project labels its work plainly: **live**, **verified**, **cached**, **simulated**, or **unavailable**. Simulated and demo surfaces are never presented as live systems, and no telemetry, location, or identity data is collected from visitors by the public website.

## License

No open-source license has been granted yet. Until a `LICENSE` file is added by the maintainer, all rights are reserved by Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT. Contributions are accepted under the terms in [CONTRIBUTING.md](CONTRIBUTING.md).

## Attribution

**Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT** · SUPRANODE00 · Houston, Texas

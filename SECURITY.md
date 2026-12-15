# Security Policy

## Reporting a vulnerability

Please report security issues privately, not in a public issue:

- Use GitHub's private vulnerability reporting for this repository if enabled (**Security → Report a vulnerability**), or
- Contact the maintainer, **Erik Ivan Rivera (SUPRANODE00)**, through the repository owner profile.

Include what you found, how to reproduce it, and the impact you believe it has. Do not include other people's personal data or any credentials in a report.

## Scope and principles

- **No credentials in this repository.** Secrets are entered only through secure storage or directly on the server by the maintainer — never in code, config examples, issues, or chat.
- **Consent-first telemetry.** No telemetry frame, location, or identity data is collected or shown without explicit, revocable consent.
- **Honest state labels.** Live, verified, cached, simulated, and unavailable are kept distinct; simulated surfaces are never presented as live.
- **Approval gates stand.** Deployments, merges, and integrations require the maintainer's explicit approval; they are not auto-approved.

## Supported versions

Until the first tagged release, only the current `main` branch is supported. After `v0.1.0`, the latest release and `main` are supported.

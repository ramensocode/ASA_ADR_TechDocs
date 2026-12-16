# ADR 0001: Use Sphinx for documentation

- **Status:** Accepted
- **Date:** 2026-12-16

## Context

Documentation must be versioned with the code, reviewed through pull requests
and published automatically.

## Decision

Write documentation in Markdown, build it with Sphinx using MyST and publish
the HTML to Amazon S3 from GitHub Actions using OIDC.

## Consequences

Every change is validated by a build and a spell check before merge. Merging to
`main` deploys the site without manual steps.

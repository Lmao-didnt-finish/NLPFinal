---
name: netlify-deploy-previews
description: "Use when verifying a deploy on Netlify: deploy previews, logs, rollbacks."
---

# netlify-deploy-previews

**Primary:** netlify-engineer  |  **Supporting:** test-engineer

- Every push to main redeploys; pull requests get deploy previews (`[context.deploy-preview]`).
- On failure: open the deploy log, copy the first error, give it to the orchestrator.
- Rollback = publish a previous deploy from the Deploys list.

**Read first:** `knowledge/netlify-engineer/netlify-toml.md` (the sourced note behind this skill; check its `Verification:` line).

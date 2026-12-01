---
name: reproducible-outputs
description: "Use when making build outputs deterministic: stable ordering, rounding, pinned versions, no timestamps."
---

# reproducible-outputs

**Primary:** pipeline-engineer  |  **Supporting:** test-engineer, netlify-engineer

- Same inputs must give byte-identical JSON: `json.dump(..., sort_keys=True, ensure_ascii=False, indent=1)`.
- No timestamps or absolute paths in output; put the NLTK/spaCy/model versions in a `build_info.json` instead.
- Sort counters by (-count, text).
- Test: run the build twice and diff.

**Read first:** `knowledge/pipeline-engineer/requirements-and-models.md` (the sourced note behind this skill; check its `Verification:` line).

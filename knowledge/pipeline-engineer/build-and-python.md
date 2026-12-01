# Netlify build image and Python

**Sources**
- https://docs.netlify.com/build/configure-builds/available-software-at-build-time/

## Key facts
- The build image is based on Ubuntu 24.04 (Noble Numbat).
- Python: default `3.x`; any official Python version; set with the `PYTHON_VERSION` build environment variable, a `Pipfile`, or a `runtime.txt`. pip corresponds with the installed Python; Pipenv defaults to latest.
- Node.js default `24`; set with `.nvmrc`, `.node-version` or `NODE_VERSION`.
- Related page for dependencies: https://docs.netlify.com/build/configure-builds/manage-dependencies/ (not fetched).

## How we use it in this project
- `PYTHON_VERSION = "3.12"`; install deps explicitly in the build command.

**Verification:** Fetched from the official page(s) on 30 Nov 2026.

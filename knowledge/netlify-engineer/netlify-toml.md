# netlify.toml reference notes

**Sources**
- https://docs.netlify.com/build/configure-builds/file-based-configuration/

## Key facts
- `[build]` keys: `base`, `publish`, `command` (runs in Bash), `environment`; `[build.environment]` sets variables.
- Contexts: `[context.production]`, `[context.deploy-preview]`, `[context.branch-deploy]`, `[context.dev]`, `[context.<branch>]` (most specific wins). Context-aware: `[build]` and `[[plugins]]`; NOT `[[redirects]]` or `[[headers]]`.
- `[[headers]]` with `for = "/*"` and `[headers.values]`; `[[redirects]]` with `from`, `to`, `status`, `force`.
- Headers and redirects in netlify.toml are global for all builds. If both the UI and netlify.toml define a property, netlify.toml wins.
- `key = "$VAR"` does not inject a variable value (except signed proxy redirects).

## How we use it in this project
- Single `[build]` with the Python build command and `publish = "site"`.
- Cache headers via `[[headers]]` (global).

**Verification:** Fetched from the official page(s) on 30 Nov 2026.

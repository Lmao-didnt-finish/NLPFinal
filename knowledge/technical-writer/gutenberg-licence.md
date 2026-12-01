# Project Gutenberg terms and public-domain reasoning

**Sources**
- https://www.gutenberg.org/policy/permission.html
- https://www.gutenberg.org/policy/license.html
- docs/03-dataset.md

## Key facts
- Gutenberg labels works 'Public domain in the USA' when they are public domain there.
- Background (the policy pages could not be fetched this session: robots.txt unreachable): redistributing with the Gutenberg name/trademark requires keeping the licence and header/footer; removing ALL Gutenberg references and trademark frees you from the licence terms; non-commercial use does not need permission.
- US works first published in 1930 or earlier entered the public domain on 1 Jan 2026 (95-year term). US federal government works are not copyrighted in the US. Not legal advice.

## How we use it in this project
- Use NLTK inaugural at build time; if Gutenberg text is added, strip header/footer and all Gutenberg mentions, and list it in SOURCES.md.

**Verification:** Background knowledge, NOT fetched this session. Re-check against the official page before relying on it. Policy pages were unreachable (robots.txt) during this session.

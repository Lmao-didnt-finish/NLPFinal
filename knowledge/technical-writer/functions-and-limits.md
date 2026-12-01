# Netlify runtimes and limits

**Sources**
- https://docs.netlify.com/build/functions/overview/
- https://docs.netlify.com/build/functions/configuration.md
- https://docs.netlify.com/build/server/
- docs/04-netlify-capabilities.md

## Key facts
- Functions: TypeScript, JavaScript and Go only. Sync 60 s, scheduled 30 s, background 15 min, 1024 MB default memory (up to 4096 MB on credit-based plans), 6 MB buffered / 20 MB streamed payload.
- Edge Functions: Deno. Netlify Server (Early Access): Node.js only.
- Build-time compute is the only place Python runs; marketing page says 15-minute limit (medium confidence; confirm for your plan).
- Conclusion for this project: Python at build time, static output, NLTK in the browser via Pyodide.

## How we use it in this project
- Reject any design that needs Python in a Function.

**Verification:** From the project's earlier research (docs/04-netlify-capabilities.md, fetched 30 Nov 2026). Re-check limits in the Netlify dashboard before quoting.

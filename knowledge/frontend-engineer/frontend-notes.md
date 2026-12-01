# Frontend notes (accessibility, SVG charts, responsive)

**Sources**
- https://www.w3.org/WAI/WCAG22/quickref/
- https://developer.mozilla.org/en-US/docs/Web/SVG

## Key facts
- WCAG text contrast minimum is 4.5:1 for normal text.
- SVG charts need `role='img'` and an accessible name; provide a data table alternative.
- CSS `clamp()` and grid `minmax(0, 1fr)` give fluid layouts without horizontal scroll.

## How we use it in this project
- Hand-drawn SVG sentiment arc, no chart dependency.

**Verification:** Background knowledge, NOT fetched this session. Re-check against the official page before relying on it.

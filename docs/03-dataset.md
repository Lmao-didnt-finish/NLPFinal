# 03 · Free, public-domain text/dataset

## Recommendation

**Primary corpus: U.S. presidential inaugural addresses.** Two equivalent sources:

1. **NLTK `inaugural` corpus** (`nltk.download("inaugural")`). It contains the addresses from Washington (1789) onward. Files are named like `1789-Washington.txt`. NLTK's own doctests show `1789-Washington.txt` has 1,538 word tokens. One secondary article describes the NLTK corpus as covering 1789 to 2009.
2. **Project Gutenberg eBook #925**, "United States Presidents' Inaugural Speeches: From Washington to George W. Bush". Gutenberg lists its copyright status as **"Public domain in the USA."**

**Why this fits the project:** each text is rich in people ("Washington", "Jefferson"), places ("Union", "America", "Europe"), and noun phrases. They are long enough for 8 to 10 sections, and the vocabulary shifts across two centuries, which makes the richness chart interesting.

**Headline demo texts (safest for "public domain"):** Washington 1789, Jefferson 1801, Lincoln 1861 and 1865, FDR 1933. For the strictest reading use only pre-1931 texts. U.S. works first published in **1930 or earlier** entered the public domain on Jan 1, 2026. Later inaugurals are U.S. federal government works, which are not copyrighted in the U.S., but explain that nuance in the report.

## Optional additions
- **Gettysburg Address (Lincoln, 1863):** very short, so good for a one-screen demo. Source from Gutenberg or the Library of Congress.
- **Lyrics mode (to match the "speech or lyrics" brief):** use hymns and folk songs published in 1930 or earlier (e.g., "Amazing Grace", "Battle Hymn of the Republic"). Use Gutenberg or Wikisource transcriptions. **Do not** use modern lyrics or lyric sites such as Genius (copyrighted).
- Do **not** include famous modern speeches such as MLK's "I Have a Dream". It is under copyright.

## Handling & licensing rules
- If using Gutenberg text, **strip the Project Gutenberg header/footer boilerplate** (between the `*** START` and `*** END` markers). Keep a `SOURCES.md` crediting the source and URL.
- **Vendor the text files in the repo** (`data/raw/*.txt`) so the build never depends on a download.
- Keep metadata in `data/manifest.json`: `id, title, speaker, year, source_url, license_note`.

## Section strategy (affects sentiment-by-section)
- **Default:** split sentences with NLTK, then divide into **N equal-sentence sections** (N = 8 to 10, or fewer for short texts). This works for any text.
- **Alternative:** paragraph-based sections. Only valid if the file has reliable blank-line paragraph breaks, so check each file first.
- Store section boundaries in the output JSON so the UI can show the section's text on hover.

## Size
~60 speeches, a few hundred KB of raw text, a few MB at most of output JSON. Fits comfortably as static assets on Netlify.

## Verification status
- NLTK corpus identity and file naming: confirmed in NLTK docs.
- Gutenberg #925 public-domain status: confirmed on its Gutenberg page (updated Sep 27, 2025).
- NLTK corpus licensing/provenance: it derives from the C-SPAN Inaugural Address Corpus (per NLTK's readme). **Agents should read `inaugural.readme()` and record it in `SOURCES.md`.**
- The "1930 or earlier → public domain on Jan 1, 2026" rule is the standard U.S. 95-year term. This is not legal advice.

## Sources
- https://www.nltk.org/howto/corpus.html
- https://gutenberg.org/ebooks/925
- https://archive.org/details/Inaugural-Address-Corpus-1789-2009 (upstream copy cited by other packages)

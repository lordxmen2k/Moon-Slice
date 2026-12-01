# Moon Slice

**The Arithmetic of Lunar Resources and Who Gets Paid**

Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC · 2026 First Edition
DOI `10.5281/zenodo.24717497` · Apache License 2.0

Facts current as of 1 December 2026, 13:00 UTC.

---

## What this book is

The lunar resource economy is a **government procurement market**. Every
large dollar in it is a contract with an agency, and nobody yet buys lunar
water or oxygen commercially. The question of who benefits is therefore not
a question about prices. It is a question about contracts, coalitions and the
rules of allocation.

The book's finding: the instrument that says what the owner wrote it for —
the Moon Agreement's Article 11, with its "equitable sharing by all States
Parties in the benefits" and its special consideration for developing
countries — is the one the three states that will be on the Moon have not
signed. Seventeen States are bound by it. The United States, Russia and
China are not among them.

The book then does what it says: reads the treaty texts in the original,
separates a contract value from a budget line from a forecast, prints the
disagreements rather than resolving them, and tests three candidate
mechanisms for sharing lunar proceeds against the same three questions — does
it have a forum, a formula, and an enforcement path.

## Layout

```
source/            the book's LaTeX source
  identity.tex     the standing identity: title, author, imprint, DOI
  preamble.tex     the house preamble: palette, type, page furniture
  main.tex         the master file
  frontmatter.tex  half-title, title page, copyright, notice, epigraph, TOC
  body.tex         the part structure
  chapters/        seventeen chapters, ch01 to ch17
  backmatter.tex   what's next, glossary, references, index, colophon
  cover_front.tex  the front cover, typeset standalone
  cover_back.tex   the back cover, typeset standalone
build/             the build scripts
  make_figures.py  the eleven figures
  make_cover_art.py the cover plates, at 300 DPI
  make_covers.sh   the cover build
  mark_index.py    the index marks
  geometry_sweep.py the layout sweep
build.sh           the book build
figures/           the generated figures and cover plates
research/          the research record
  DISCOVERY.md     the demand and gap assessment
  PLAN.md          the research plan, and its revision log
  FINDINGS-30-NOV-2026.md  the findings at the end of discovery
  SOURCE_LEDGER.md every source, with what it supports and its status
  RESEARCH-LOG.md  the dated record of what was done and what changed
  COVER-DRAW.md    the cover style draw, with its seed
  sources/         the primary documents, as retrieved
output/            the finished PDF
```

## Building it

```sh
./build.sh              # the book: figures, typeset, index, colophon
./build/make_covers.sh  # the cover plates and the two cover documents
python3 build/mark_index.py && ./build.sh   # after editing the chapters
```

The build needs XeLaTeX, `makeindex`, Python 3 with matplotlib, and the
fonts in `fonts/`. The build script reads the page count, injects it into the
colophon, rebuilds, and fails loudly if the count will not settle.

## Verifying it

```sh
cd source
grep -c '^!' main.log            # errors: 0
grep -c 'Missing character' main.log  # 0
grep -c 'Overfull' main.log      # 0
grep -c 'Warning' main.log       # 0
cd ..
python3 build/geometry_sweep.py  # escaped words, overlaps, stray markers: 0
```

## The record

Every factual claim is traced to a source in `research/SOURCE_LEDGER.md`,
which marks each one as read in the original, computed from two originals,
secondary, a record only, or not obtained. The items that were sought and
not obtained are listed there with their consequences, and none of them
carries an argument in the book.

## Licence

Apache License 2.0. The complete text is at
apache.org/licenses/LICENSE-2.0.

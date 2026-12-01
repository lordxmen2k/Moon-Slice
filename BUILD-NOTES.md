# Moon Slice — build notes

**Title:** *Moon Slice: The Arithmetic of Lunar Resources and Who Gets Paid*
**Author:** Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC
**Edition:** 2026 First Edition · **DOI:** `10.5281/zenodo.24717497`
**Facts current as of:** 1 December 2026, 13:00 UTC
**Repository:** `github.com/lordxmen2k/Moon-Slice`

---

## Extent

| | |
|---|---|
| Text pages | **142** |
| Leaves in the PDF | **144** (the front and back covers are leaves 1 and 144) |
| Words | **32,878** |
| Chapters | 17, in five parts |
| Figures | 11 |
| Tables | 12 |
| Trim | 6 × 9 in |
| Licence | Apache License 2.0 |

## Cover

**Style: minimalist geometric.** Drawn at random from the fixed fourteen-item
house pool, seed **`14698482675561643644`**, pool index 1. The first draw was
accepted and no redraw was taken. The full record, including the pool and
the sanity check, is in `research/COVER-DRAW.md`; the same seed and index are
in `build/cover_draw.json`.

The plate is the house's dark instrument panel: ink ground `#0C1016`, the
single phosphor accent `#8FD6C0`, the amber rule `#E0A458`, the grid
`#1A222C`. The composition is a single large circle with one wedge cut from
it and divided into three unequal parts, a row of small marks for the states
that are not inside the wedge, and a horizon rule. The back plate carries
the same circle and slice, the three lists along a chord, and the three
instruments by force of law.

The front panel carries the **full identity block**: title, subtitle,
author, imprint, edition, licence and DOI. There are no logos, no service
names, no badges and no watermark, and all four corners were checked.

Both plates were composed twice. The first front plate put a row of marks on
the same line as the overline; the first back plate ran its three bars into
the blurb and hid the overline behind it. Both were recomposed so that every
graphic element sits above 3.80 in and the typography below it.

## Verification — what was actually tested

| Check | Result |
|---|---|
| `grep -c '^!' main.log` | **0** errors |
| `grep -c 'Missing character' main.log` | **0** |
| `grep -c 'Overfull' main.log` | **0** |
| `grep -c 'Warning' main.log` | **0** |
| `build/geometry_sweep.py` — escaped words | **0** |
| `build/geometry_sweep.py` — overlapping words | **0** |
| `build/geometry_sweep.py` — stray markers | **0** (markdown, HTML, literal `\item`, literal `\textbf`, literal `\begin`, literal `\n`, brace imbalance) |
| Pages rendered and inspected | **144 of 144**, at 72 dpi in contact sheets and at 110–300 dpi individually |
| Embedded fonts | all of them; `pdffonts` shows `emb yes` on every entry |
| PDF bookmarks | the full part / chapter / section hierarchy |
| Link annotations | 469 |
| Page count convergence | the build reads it, injects it into the colophon, rebuilds, and fails loudly if it will not settle |
| Index | built by `makeindex` from 140 marks placed by `build/mark_index.py` |

### Defects found and fixed during the verification pass

1. The Moon Agreement parties table had four cells in a two-column
   `tabularx` and produced three "Extra alignment tab" errors.
2. The `url` package in this installation does not break its own URLs. A
   170-character NASA path came out as a single overfull box 642 pt wider
   than the measure, and there were seven overfull boxes in the references.
   Replaced with `xurl`, which is a drop-in and breaks them.
3. A cross-reference pointed at a figure where a chapter was meant.
4. Six figures were rebuilt after visual inspection: the money chart's
   y-axis labels ran off the canvas; the cadence chart's twin axis produced
   an unreadable scale and colliding labels; the blind-spot chart's values
   overlapped their labels; the instruments chart's footnote overlapped its
   last row; the geostationary chart's footnote ran past the measure; and
   the lists panel put its values on top of its names.
5. The colophon spilled its signature block onto a second, otherwise empty
   page. Fixed by setting the colophon in footnotesize.
6. The front and back cover plates each had a graphic collision with the
   cover typography. Recomposed.

## Corrections made during preparation

Recorded in full in `research/SOURCE_LEDGER.md` and `research/PLAN.md`.
The four that changed the book:

1. **The NASA OIG aggregate is $2.8 billion, not $2.9 billion.** The $2.9bn
   is Boeing's estimate for the Exploration Upper Stage alone. The
   memorandum's own sentence says "from nearly $2.8 billion to $5.9 billion".
2. **The Accords–Moon Agreement overlap is 12, not 13.** Senegal, Serbia
   and Thailand are in the Accords and the ILRS, not in the Accords and the
   Moon Agreement.
3. **The ITU proposal was renumbered.** Filed as CHN/RUS/86/1, de-posted, and
   re-posted as contribution 102 with Brazil added. Now B/CHN/RUS/102/1.
4. **The SpaceX Human Landing System award figure is not printed.** NASA's
   16 April 2021 release could not be retrieved in original form, so the
   money figure carries only the Blue Origin award, which was verified.

## Claims flagged as uncertain or unverified

These are handled in the text, not hidden. All of them are also in the
book's own "Items that could not be verified" list.

| Claim | How the book handles it |
|---|---|
| The $8.5bn (2026) and $30bn (2036) lunar economy projections | Named, attributed to market-research houses and labelled as projections in Chapter 2. The original reports were not obtained. The book says so and relies on neither figure for anything |
| The $500m aggregate helium-3 order book | Identified throughout as the **seller's own** figure, with the underlying contracts not public. The book's load-bearing facts are the two published buyer announcements: the Bluefors volume and delivery window, and the Department of Energy's three litres by April 2029 |
| The ILRS membership count | All three official counts printed side by side — 17 (CNSA), 13 (SWF), 13 besides Russia and China (Roscosmos) — with the statement that they do not reconcile |
| The Artemis Accords count | NASA's list gives 78 with Vietnam on 28 October 2026; the Department of State's list page still shows 77. Both printed |
| The Roscosmos count of 13 besides Russia and China | The session transcript was not obtained. The figure is used only to show that the counts disagree |
| The text of Radio Regulations Article 22, Section V | Not obtained. The reference is taken from Resolution 680's own noting a), which was read in the original. No text of Article 22 is quoted |
| The English file of ITU contribution 102 | Read in the Union's published rendering. The limitation is stated in the book's own notes |
| The nine African Accords signatories' national laws | The McGill study's account is used and attributed to the study |
| The eleven Accords signatories outside the Outer Space Treaty | This is the author's own arithmetic on two primary documents, and the book says so and gives the working |
| ESA's commitment total | ESA's own advisory gives €22.3bn and the budget as allocated is €22.1bn. Both printed, with the source of each |

## Items for the owner to review

1. **The policy appendix.** The plan raised whether the book should carry a
   policy appendix addressed to the COPUOS working group. It was not
   written: it would change the register and the length of the book, and
   the instruction was to build what was asked for. The material for it
   already exists in Chapter 15, and it can be added without disturbing the
   rest of the book.
2. **The author's name on the cover is set on one line**, following the most
   recent house practice. The five earlier books keep their two-line split.
   If the one-line setting was meant for one title only, it is a one-line
   change in `source/cover_front.tex` and `source/cover_back.tex`.
3. **The policy of not using forecasts.** Chapter 2 names the two market
   projections and then relies on neither. This is the book's claim
   discipline and it may be worth confirming that it should stand.
4. **The DOI** is the owner's reservation, `10.5281/zenodo.24717497`. It
   lives in one place, `source/identity.tex`, and is read by the book and
   both cover documents.
5. **The Zenodo record for this title** is reserved but not published. The
   owner releases books at their own pace; this is not a blocker.

## Repository

`github.com/lordxmen2k/Moon-Slice`. The sources, the build scripts, the
research ledger, the primary documents and the scripts that compute every
figure are published with the book, and the colophon points at them.

# Moon Slice — research log

A dated record of what was done, what was found, and what was changed.
Times are UTC on the dates given.

---

## 30 November 2026 — discovery

The brief: updated sources only; a deep dive on the metrics behind every
figure; honest assessment on hard evidence with no conjecture; a
forward-looking chapter on integrating smaller nations into the lunar
economy so that it is not might-makes-right; a concrete way to pay other
countries or to share equitably, since the Moon has no owner and belongs to
all of us.

The term "third world nations" was rejected in favour of the field's own
term, **Global South**, and the reason is recorded here so it is not
re-litigated.

**Demand: 7/10. Gap: 8/10.** Recorded in `DISCOVERY.md`. The gap is not that
nobody has made the moral case. It is that the moral case has been made in
four legal volumes in the last eighteen months and nobody has done the
arithmetic.

**Competitive set.** Four titles: *Artemis Accords and Resource Mining in
Outer Space* (Springer, 12 Nov 2025); *Legal Responses to Space Resource
Utilisation* (Springer, 11 Sep 2026), whose opening chapter is "Space Mining
for the Benefit of All?"; *SOLAR* (Bethencourt, Nov 2026); *Open Space*
(Ariosto, Knopf, 24 Mar 2026). Two of them make the equity argument. The
book's contribution therefore had to be the demand arithmetic and the
mechanism.

## 30 November 2026 — plan

`PLAN.md` written: the claim discipline (three kinds of number, each
labelled), the thesis, seventeen chapters in five parts, ten figures with a
named source and a stated metric each, and the design of the forward-looking
chapter as a test rather than a proposal.

## 1 December 2026, 07:00–09:00 — primary source retrieval, pass one

Eight documents listed as still to be retrieved. Nothing in the repository
was yet the real thing: the five files with a `.pdf` extension in
`research/sources/` were HTML error pages, and `moon-agreement-unoosa.html`
was a 404 page. This was established by `file` and by opening each one, not
by trusting the extension.

Retrieval routes tried and their outcomes:

| Document | Route | Outcome |
|---|---|---|
| Moon Agreement | `treaties.un.org` with A/20963 | 404 — wrong symbol |
| Moon Agreement | UNOOSA `moon-agreement.html` | 404 |
| Moon Agreement | NASA history mirror | 404 |
| Moon Agreement | `treaties.un.org` with **No. 23002** | **577,961 bytes, 44 pp — obtained** |
| Benefits Declaration | `treaties-prod.un.org` A_RES_51_122-E.pdf | JS challenge page |
| Benefits Declaration | `documents.un.org/api/symbol/access?s=A/RES/51/122&t=pdf` | **76,858 bytes, 3 pp — obtained** |
| Outer Space Treaty | same API, symbol A/RES/2341(XXII) | **123,516 bytes, 2 pp — obtained** |
| Resolution 680 | `itu.int/dms_pub/itu-r/oth/0c/0a/R0C0A0000110015PDFE.pdf` | **250,658 bytes — obtained** |
| ITU PP-26 proposal | `itu.int/dms_pub/.../S26-PP-C-0086!!MSW-E.docx` | 1,245-byte error page; then 404 (de-posted) |
| NASA Ignition fact sheet | `nasa.gov/wp-content/uploads/2026/03/ignition.pdf` | **158,862 bytes, 4 pp — obtained** |
| NASA OIG memo ML-26-002 | `oig.nasa.gov/wp-content/uploads/2026/06/...pdf` | **1,432,774 bytes — obtained** |
| COPUOS CRP.9 / CRP.10 | `unoosa.org/res/oosadoc/data/documents/2026/...` | **obtained, 13 pp and 23 pp** |
| Accords signatory list | `nasa.gov/wp-content/uploads/2024/10/signatories-02.pdf` | **165,993 bytes, 5 pp — obtained** |
| Accords full text | `nasa.gov/wp-content/uploads/2022/11/Artemis-Accords-signed-13Oct2020.pdf` | **obtained, 18 pp** |
| McGill IASL paper | `mcgill.ca/iasl/files/iasl/paper-15.pdf` | **587,926 bytes, 38 pp — obtained** |
| ITU Constitution | `itu.int/en/council/Documents/basic-texts-2023/Constitution-E.pdf` | **obtained, 66 pp** |
| ITU Resolution 218 | `itu.int/en/council/Documents/basic-texts-2023/RES-218-E.pdf` | **obtained** |
| WRC-23 Final Acts | `itu.int/dms_pub/itu-r/opb/act/R-ACT-WRC.16-2024-PDF-E.pdf` | **7,254,099 bytes, 794 pp — obtained** |

The working rule that produced most of these: **the UN document system
serves General Assembly resolutions through
`documents.un.org/api/symbol/access?s=<symbol>&l=en&t=pdf`, and the UN
Treaty Series through
`treaties.un.org/doc/Publication/UNTS/Volume <n>/volume-<n>-A-<no>-English.pdf`
where `<no>` is the registration number, not the working-paper symbol.**

## 1 December 2026, 09:00–10:30 — the counts

**Artemis Accords: 78.** NASA's own signatory list has 78 rows, the last
Vietnam on 28 October 2026. The Department of State's list page still shows
77 as of its October update. Both facts are in the record and Chapter 4
prints the discrepancy.

**Regional split, computed** from NASA's list against UN M49: Europe 35,
Asia 19, Africa 9, South America 8, North America 5, Oceania 2 = 78.

**Moon Agreement: 17 parties.** Parsed from A/AC.105/C.2/2026/CRP.9 with
`pdftotext -layout` and a nearest-column assignment of each mark. The parse
reproduces 13 of the 16 printed column totals exactly, and the Moon
Agreement column gives 17 against a printed 17. The four signature-only
states are France, Guatemala, India and Romania. Saudi Arabia's withdrawal
is dated by the compilation: notified 5 January 2023, effective 5 January
2024.

**Eleven Accords signatories were not OST parties as at 1 January 2026.**
Five signature-only (Rwanda, the Philippines, Jordan, Botswana, Serbia) and
six neither signatories nor parties (Angola, Liechtenstein, Senegal,
Djibouti, Albania, Côte d'Ivoire). This is the only figure in the book
computed across two primary documents.

**The ILRS has three counts.** CNSA, 24 April 2025: "17 countries and
international organizations, as well as more than 50 international research
institutions". Secure World Foundation, 17 July 2026: thirteen countries,
and the principles are not public. Roscosmos, 1 April 2026: thirteen
countries besides Russia and China. The book prints all three and does not
reconcile them.

**Correction made at this point.** The working notes had Senegal, Serbia and
Thailand in both the Accords and the Moon Agreement. They are in the Accords
and the ILRS. The Accords–Moon Agreement overlap is 12.

## 1 December 2026, 10:30–11:30 — the OIG figures, and a correction

The OIG memorandum's own sentence gives the aggregate as going "from nearly
\$2.8 billion to \$5.9 billion". The \$2.9bn that circulates widely is
Boeing's March 2026 estimate for the Exploration Upper Stage alone. The
book distinguishes the two in Chapter 2 and in Table 2.3, and the commonly
quoted "more than \$5.3 billion in overruns" is identified as an analyst's
derivation that the memorandum does not print.

## 1 December 2026, 11:30–12:30 — the ITU, and the finding

Resolution 680 (WRC-23) read in full. Its noting a) — "Section V of Article
22 addresses protection of radio astronomy in the SZM" — was the first
evidence that the Radio Regulations already reach the Moon's far side.

The ITU's own document list then produced the finding that shapes the last
part of the book: the lunar spectrum proposal was filed as contribution 86
by China and Russia on 19 October 2026, **de-posted**, and re-posted as
contribution 102 with **Brazil** added as a co-sponsor on the same date. The
text of the draft resolution includes "guarantee non-discriminatory access to
frequency resources for all countries and mission operators", and recitals
naming "traditional space powers, emerging space nations and developing
countries" and the principles of "thorough consultation, common contribution
and benefit sharing".

Separately, CRP.10 paragraph 61 was found to name the ITU itself, alongside
the International Seabed Authority and the Antarctic Treaty System, as a
framework for managing international common resources, and paragraph 63 to
propose that "other forums govern orbits, frequencies, and solar energy".

## 1 December 2026, 12:30–13:30 — writing

Seventeen chapters and the front and back matter written against the plan.
The forward-looking part was written as the plan specified: three mechanisms
tested against forum, formula and enforcement path, with the finding that
the route with the strongest evidence is the one that does not distribute
money.

## 1 December 2026, 13:30–14:00 — figures

Eleven figure files written from the primary documents, each with a named
source and a stated metric. Six were rebuilt after inspection: the money
chart's y-axis labels ran off the canvas; the cadence chart's twin axis
produced an unreadable scale and colliding labels; the blind-spot chart's
values overlapped their labels; the instruments chart's footnote overlapped
its last row; the geostationary chart's footnote ran past the measure; and
the lists panel put its values on top of its names.

## 1 December 2026, 14:00–14:30 — build and verification

- The Moon Agreement parties table had four cells in a two-column `tabularx`
  and produced three "Extra alignment tab" errors. Rebuilt as four columns.
- The `url` package in this installation does not break its own URLs: a
  170-character NASA path came out as a single overfull box 642pt wider than
  the measure. `xurl` replaces it and the overfull count goes to zero.
- A cross-reference pointed at a figure where a chapter was meant.
- The colophon spilled its signature block onto a second, otherwise empty
  page. Fixed by setting the colophon in footnotesize.
- Final state: **144 leaves, 142 text pages, 32,878 words.** Log: 0 errors,
  0 missing characters, 0 overfull boxes, 0 warnings. Sweep: 0 escaped
  words, 0 overlapping pairs, 0 stray markers. All 144 pages rendered and
  inspected.

## Open questions for the owner

1. **The policy appendix.** The plan raised whether the book should carry a
   policy appendix addressed to the COPUOS working group. It was not
   written, because it would change the register and the length of the
   book and the instruction was to build the thing that was asked for. It
   remains available as an addition, and the material for it already exists
   in Chapter 15.
2. **The author's name on the cover is set on one line**, following the
   most recent house practice. The earlier books keep their two-line split.
   If the one-line setting should be confined to a single title, this is a
   one-line change in `source/cover_front.tex` and `source/cover_back.tex`.
3. **The policy of not using forecasts.** Chapter 2 names the \$8.5bn and
   \$30bn projections and then relies on neither. That is the book's own
   claim discipline and it is worth an explicit confirmation.

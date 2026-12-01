# Moon Slice — source ledger

Every source the book relies on, with what it supports and whether it was
read in the original.

**Status vocabulary**

- **VERIFIED (original)** — the document itself was downloaded and read, at
  the publisher's own address.
- **VERIFIED (computed)** — a figure derived by the author from two or more
  VERIFIED (original) sources, with the arithmetic given in the text.
- **SECONDARY** — a trade, press or commentary source, used only for dated
  status facts and labelled as such at the point of use.
- **RECORD** — the bibliographic record was confirmed but the full text was
  not read. No load-bearing claim rests on it.
- **NOT OBTAINED** — sought and not obtained in original form by the facts
  date. Nothing in the book depends on it.

Facts date of the book: **1 December 2026, 13:00 UTC**.

---

## A. The treaty texts

| # | Source | URL | Status | Supports |
|---|---|---|---|---|
| A1 | Outer Space Treaty, UNGA Res 2222 (XXI), annex; A/RES/2341 (XXII), 19 Dec 1966 | `https://documents.un.org/api/symbol/access?s=A/RES/2341(XXII)&l=en&t=pdf` | VERIFIED (original), 2 pp | Articles I, II, VI–IX, XI |
| A2 | Moon Agreement, UNGA Res 34/68, annex, 5 Dec 1979 | `https://treaties-prod.un.org/doc/source/docs/A_RES_34_68-E.pdf` | VERIFIED (original), 4 pp | The full text of Articles 1–21, and the Article 11 quotation in Chapter 8 |
| A3 | Moon Agreement, United Nations Treaty Series vol. 1363, No. 23002 | `https://treaties.un.org/doc/Publication/UNTS/Volume%201363/volume-1363-A-23002-English.pdf` | VERIFIED (original), 44 pp | The registered certified text; cross-check on A2 |
| A4 | UNOOSA, text of the Moon Agreement | `https://www.unoosa.org/oosa/en/ourwork/spacelaw/treaties/moon-agreement.html` | VERIFIED (original) | Second reading of Article 11 against A2 and A3 |
| A5 | Benefits Declaration, UNGA Res 51/122, 13 Dec 1996 | `https://documents.un.org/api/symbol/access?s=A/RES/51/122&l=en&t=pdf` | VERIFIED (original), 3 pp | The full text of the annex, paragraphs 1–8 |

**Note on retrieval.** The earlier attempts in this project used the symbol
`A/20963`, which is the General Assembly working-paper symbol and not the
registered treaty number. The registered number is **23002**. Three fetch
routes were tried against the wrong symbol before the working
`treaties.un.org/doc/Publication/UNTS/Volume 1363/` path was found. The UN
document system serves the General Assembly resolutions through
`documents.un.org/api/symbol/access?s=<symbol>&l=en&t=pdf`, which is the
route used above.

## B. The United Nations' own compilations

| # | Source | URL | Status | Supports |
|---|---|---|---|---|
| B1 | *Status of international agreements relating to activities in outer space (as at 1 January 2026)*, A/AC.105/C.2/2026/CRP.9, 15 Apr 2026 | `https://www.unoosa.org/res/oosadoc/data/documents/2026/aac_105c_22026crp/aac_105c_22026crp_9_0_html/AC105_C2_2026_CRP09E.pdf` | VERIFIED (original), 13 pp | 118 OST parties; 17 Moon Agreement parties; four signature-only states; Saudi Arabia's withdrawal note |
| B2 | *Consolidated summary by the Chair and Vice-Chair of the Working Group on Legal Aspects of Space Resource Activities*, A/AC.105/C.2/2026/CRP.10, 15 Apr 2026 | `https://www.unoosa.org/res/oosadoc/data/documents/2026/aac_105c_22026crp/aac_105c_22026crp_10_0_html/AC105_C2_2026_CRP10E.pdf` | VERIFIED (original), 23 pp | Paragraphs 60–63; the 2026 and 2027 workplan in Annex I |
| B3 | UNOOSA, Working Group on Legal Aspects of Space Resource Activities | `https://www.unoosa.org/unoosa/en/ourwork/copuos/lsc/space-resources/index.html` | VERIFIED (original) | The July 2026 consolidated draft's existence and date; the terms of reference |
| B4 | UNOOSA, Treaty Status | `https://www.unoosa.org/oosa/en/ourwork/spacelaw/treaties/status/index.html` | VERIFIED (original) | Depository notifications; the annual compilation programme |

**Derived from B1 (VERIFIED, computed).** The party table was parsed with
`pdftotext -layout` and a nearest-column assignment of each R/S/D mark. The
parse reproduces the totals printed on page 13 of B1 exactly for 13 of the 16
columns (OST 118, ARRA 100, LIAB 100, REG 78 against a printed 77, NTB 126,
BRS 38, ITSO 149, INTR 25 against a printed 26, ESA 22, ARB 21, INTC 10,
IMSO 103, EUTL 49, EUM 30, ITU 194, MOON 17). The three columns where the
parse differs from the printed total by one are REG, INTR and OST
signatories, and none of the three carries an argument in the book. The
**Moon Agreement count of 17** matches both the parse and the printed total.

## C. The International Telecommunication Union

| # | Source | URL | Status | Supports |
|---|---|---|---|---|
| C1 | *Constitution of the International Telecommunication Union*, as amended at Bucharest 2022 | `https://www.itu.int/en/council/Documents/basic-texts-2023/Constitution-E.pdf` | VERIFIED (original), 66 pp | Article 44, Nos. 195 and 196; Article 12, No. 98; Article 10, No. 11 |
| C2 | *World Radiocommunication Conference 2023 (WRC-23) — Final Acts* | `https://www.itu.int/dms_pub/itu-r/opb/act/R-ACT-WRC.16-2024-PDF-E.pdf` | VERIFIED (original), 794 pp | The Radio Regulations articles as amended; the WRC-23 resolutions |
| C3 | *Resolution 680 (WRC-23)*, four pages | `https://www.itu.int/dms_pub/itu-r/oth/0c/0a/R0C0A0000110015PDFE.pdf` | VERIFIED (original) | The full text, quoted in Chapter 12: the title, the recitals on the SZM and on the global nature of exploration, noting a) on Section V of Article 22, and the eight frequency ranges |
| C4 | *Resolution 218 (Bucharest, 2022)* | `https://www.itu.int/en/council/Documents/basic-texts-2023/RES-218-E.pdf` | VERIFIED (original) | The recitals on the space plans, the first-come-first-served remainder, the degradation of developing countries' assignments, and the LDC/SIDS/LLDC capacity constraint |
| C5 | *ITU Radio Regulatory Framework for Space Services* | `https://www.itu.int/en/ITU-R/space/snl/Documents/ITU-Space_reg.pdf` | VERIFIED (original) | The Union's own description of the space plans and of the equitable-access principle |
| C6 | ITU contribution 102 to the 2026 Plenipotentiary Conference, 19 Oct 2026 — source: China, Brazil, Russian Federation; destination PL; meeting 9 Nov 2026 | `https://www.itu.int/md/S26-PP-C-0102/en` | VERIFIED (original, access restricted) | The draft lunar spectrum resolution; the de-posting of contribution 86 and the addition of Brazil |

**Note on C6.** The Union's document list records that the same content was
first filed as contribution 86 by China and the Russian Federation, that
contribution 86 was then de-posted, and that the same content was re-posted
as contribution 102 with Brazil added as a co-sponsor on the same date. The
English file is served only to authenticated users of the Union's document
system; the text quoted in Chapter 12 is the Union's own published rendering
of the document. The book states this limitation in its notes rather than
concealing it.

## D. The Artemis Accords

| # | Source | URL | Status | Supports |
|---|---|---|---|---|
| D1 | *The Artemis Accords*, adopted 13 Oct 2020 | `https://www.nasa.gov/wp-content/uploads/2022/11/Artemis-Accords-signed-13Oct2020.pdf` | VERIFIED (original), 18 pp | Sections 10, 11 and 13 in full, quoted in Chapter 9 |
| D2 | NASA, *List of the Signatories by Date* | `https://www.nasa.gov/wp-content/uploads/2024/10/signatories-02.pdf` | VERIFIED (original), 5 pp | The 78 signatories with dates; the regional distribution and the signing rate per year are computed from it |
| D3 | US Department of State, *Artemis Accords* | `https://www.state.gov/bureau-of-oceans-and-international-environmental-and-scientific-affairs/artemis-accords` | VERIFIED (original) | The signatory list showing 77 as of October 2026 — the discrepancy reported in Chapter 4 |
| D4 | US Department of State, media note on Vietnam's signature, 28 Oct 2026 | `https://www.state.gov/releases/office-of-the-spokesman/2026/10/united-states-welcomes-vietnams-signing-of-the-artemis-accords/` | VERIFIED (original) | Vietnam as the 78th signatory |
| D5 | NASA, *NASA Welcomes Vietnam as Newest Artemis Accords Signatory*, 28 Oct 2026 | `https://www.nasa.gov/organizations/oiir/artemis-accords/nasa-welcomes-vietnam-as-newest-artemis-accords-signatory/` | VERIFIED (original) | The same fact from the second official source |

**Derived from D2 + B1 (VERIFIED, computed).** The regional split (Europe 35,
Asia 19, Africa 9, South America 8, North America 5, Oceania 2 = 78) is the
author's arithmetic on NASA's list against UN M49, with Cyprus in Western
Asia. The count of **eleven Accords signatories that were not parties to the
Outer Space Treaty as at 1 January 2026** — five signature-only (Rwanda, the
Philippines, Jordan, Botswana, Serbia) and six neither signatories nor parties
(Angola, Liechtenstein, Senegal, Djibouti, Albania, Côte d'Ivoire) — is the
same arithmetic on the two primary lists. Two of the 78 (United Kingdom,
Vietnam) do not appear as rows in the 1 January 2026 compilation, so the
denominator for that count is 76, and the book says so.

## E. NASA

| # | Source | URL | Status | Supports |
|---|---|---|---|---|
| E1 | *Ignition Fact Sheet*, 24 Mar 2026 | `https://www.nasa.gov/wp-content/uploads/2026/03/ignition.pdf` | VERIFIED (original), 4 pp | The three Moon Base phases; thirty robotic landings from 2027; the Gateway pause; the Artemis III and IV descriptions; the named international contributions; the CLPS 2.0 ceiling and ordering period |
| E2 | *Going Back to the Moon*, Mar 2026 | `https://www.nasa.gov/wp-content/uploads/2026/03/going-back-to-the-moon.pdf` | VERIFIED (original), 2 pp | The before-and-after Artemis sequence and the February 2026 restructuring |
| E3 | *Moon Base User's Guide: Architecture Resources*, Apr 2026 | `https://www.nasa.gov/wp-content/uploads/2026/04/moon-base-architecture-users-guide.pdf` | VERIFIED (original), 16 pp | The phase table (launches, landings, payload); the shared-infrastructure statement; the interoperability statement; the market-enablers statement |
| E4 | RELEASE 26-022, *NASA Adds Mission to Artemis Lunar Program, Updates Architecture*, 27 Feb 2026 | `https://www.nasa.gov/news-release/nasa-adds-mission-to-artemis-lunar-program-updates-architecture/` | VERIFIED (original) | The redesignation of Artemis III as an Earth-orbit demonstration and Artemis IV as the landing |
| E5 | RELEASE 26-048, 9 Jun 2026 | `https://www.nasa.gov/news-release/nasa-marches-toward-artemis-iii-mission-in-2027-names-crew-members/` | VERIFIED (original) | The fourteen-day Earth-orbit test |
| E6 | *NASA Shares Plans to Accelerate Artemis, Return to Moon*, 4 Nov 2026 | `https://www.nasa.gov/missions/artemis/nasa-shares-plans-to-accelerate-artemis-return-to-moon/` | VERIFIED (original) | The 23 Oct 2026 update; SpaceX and Blue Origin both targeting a crewed landing in 2028 |
| E7 | NASA OIG interim memorandum **ML-26-002**, 24 Jun 2026 | `https://oig.nasa.gov/wp-content/uploads/2026/06/interim-memo-ml-26-002-nasas-management-of-programs-and-projects-after-mission-termination-artemis-campaign-systems.pdf` | VERIFIED (original) | The \$2.8bn→\$5.9bn aggregate; the HALO contract history; the July 2031 projection; the 2032 Gateway date; the \$8.1bn completion estimate; Boeing's \$2.9bn EUS estimate |
| E8 | RELEASE 23-056, *NASA Selects Blue Origin as Second Artemis Lunar Lander Provider*, 19 May 2023 | `https://www.nasa.gov/news-release/nasa-selects-blue-origin-as-second-artemis-lunar-lander-provider/` | VERIFIED (original) | The \$3.4bn firm-fixed-price Blue Origin HLS award |
| E9 | NASA *Ignition* event page | `https://www.nasa.gov/ignition/` | VERIFIED (original) | The event index and the fact sheet links |

## F. The coalitional and commercial record

| # | Source | URL | Status | Supports |
|---|---|---|---|---|
| F1 | CNSA statement, 24 Apr 2025 | `https://www.cnsa.gov.cn/english/n6465652/n6465653/c10670178/content.html` | VERIFIED (original) | "17 countries and international organizations, as well as more than 50 international research institutions" |
| F2 | Secure World Foundation, *Lunar Space Cooperation Initiatives* | `https://www.swfound.org/publications-and-reports/lunar-space-cooperation-initiatives` | VERIFIED (original) | Thirteen countries on the public tracking sheet; the note that the ILRS principles are not publicly available |
| F3 | Roscosmos, statement of the head of the agency to the Federation Council, 1 Apr 2026 | — | **SECONDARY** | Thirteen countries besides Russia and China. The video or transcript of the session was **not obtained**; the figure is used only to show that the three official counts do not reconcile, which is the point being made |
| F4 | Bluefors press release, 16 Sep 2025 | `https://bluefors.com/press-releases/bluefors-to-source-helium-3-from-the-moon-with-interlune-to-power-next-phase-of-quantum-industry-growth/` | VERIFIED (original) | Up to 10,000 litres a year, delivery 2028–2037 |
| F5 | Interlune press release, 20 Jul 2026 | `https://www.interlune.space/press-release/interlune-produces-pure-helium-3-from-domestic-helium-using-novel-cryogenic-technology` | VERIFIED (original) | Nearly \$500m in legally binding purchase agreements; \$23m venture capital; about \$18m non-dilutive; 99% purity; the AFWERX award of November 2025 |
| F6 | ESA media advisory N° 79-2025, 27 Nov 2025 | `https://www.esa.int/media-advisories/news-media/media/media-advisories/n-79-2025-esa-member-states-commit-to-largest-contributions-at-ministerial` | VERIFIED (original) | The CM25 ministerial in Bremen; the commitment total; the programme structure |
| F7 | ESPI *Insights*, Issue 65, Dec 2025 | `https://www.espi.eu/wp-content/uploads/2025/12/ESPI-Insights-Issue-November-2025.pdf` | VERIFIED (original) | The allocation across programmes; Human and Robotic Exploration at €2.97bn against a €3.77bn request; Moonlight at €176m |
| F8 | ESA, Intermediate Ministerial Meeting 2026, Rome, 15 Dec 2026 | `https://www.esa.int/it/eventi/esa-intermediate-ministerial-meeting-2026` | VERIFIED (original) | The date and the remit |

## G. The legal scholarship

| # | Source | URL | Status | Supports |
|---|---|---|---|---|
| G1 | Ali, M. S. (2026), *Impact of the Artemis Accords on its Signatories' National Space Laws*, McGill Institute of Air & Space Law | `https://www.mcgill.ca/iasl/files/iasl/paper-15.pdf` | VERIFIED (original), 38 pp | The abstract's finding on safety zones; the seven African signatories; India and the UAE as the only Global South signatories with property-right provisions, alongside the US, Luxembourg and Japan; five signatories with private-property-right provisions; the 31 July 2026 cut-off; the count of 62 of the 118 OST parties |
| G2 | McGill IASL, *The Moon Agreement: Hanging by a Thread?*, 26 Jan 2023 | `https://www.mcgill.ca/iasl/article/moon-agreement-hanging-thread` | RECORD | The existence of the debate about the Moon Agreement's dormancy; not used for any claim |
| G3 | Variath, A. (2026), *Artemis Accords Diplomacy and Resource Utilisation*, in *Legal Responses to Space Resource Utilisation*, Springer | `https://link.springer.com/10.1007/978-981-95-8864-0_4` | RECORD | The competitive set; the existence and date of the literature. Used in the discovery note, not as support for any claim |
| G4 | Cotterell, A. (2026), *Space Mining for the Benefit of All?*, in the same volume | `https://link.springer.com/10.1007/978-981-95-8864-0_5` | RECORD | The competing equity argument; the reason this book's contribution has to be the arithmetic and the mechanism rather than the moral case |

## H. Used for dated status only, and labelled as such in the text

| # | Source | Status | Supports |
|---|---|---|---|
| H1 | SpaceNews, 24 Mar 2026 | SECONDARY | The \$180.4m Intuitive Machines award and the phase landing counts given at the Ignition event, which the agency's own material states in the same terms |
| H2 | *Space Mining Data*, COPUOS working-group catalogue | SECONDARY | The sequence of the working group's draft outputs |
| H3 | *International News* (INT News), Artemis programme tracker | SECONDARY | Italy's statement of intent of 31 Mar 2026 and the ASI Multipurpose Habitats contract of Jul 2025, with a planned launch in 2033; the ESA CM25 figures; the statement that at NASA's 16–17 Jun 2026 Council ESA took I-Hab to critical design review, slowed Lunar View and folded Lunar Link into Moonlight |

## I. Sought and not obtained

| # | Item | Consequence |
|---|---|---|
| I1 | The market-research reports behind the projections that the lunar economy is worth about \$8.5bn in 2026 and about \$30bn by 2036 | The figures are named and labelled as projections in Chapter 2 and are **not used as evidence anywhere**. The book says explicitly that the original reports were not obtained |
| I2 | The full text of Article 22 of the Radio Regulations, Section V | The reference is taken from Resolution 680's own noting a), which was read in the original (C3). No text of Article 22 is quoted |
| I3 | The English file of ITU contribution 102 | Read in the Union's published rendering; the limitation is stated in the book's own notes |
| I4 | The video or transcript of the Federation Council session of 1 Apr 2026 | F3 is SECONDARY and is used only to show that the counts disagree |
| I5 | The individual national space policies and laws of the nine African Accords signatories | G1's account of them is used instead, and is attributed to the study |
| I6 | NASA's original 16 Apr 2021 release selecting SpaceX for the Human Landing System | The \$2.89bn SpaceX figure is therefore **not printed** in the book, and the money figure (Figure 2.1) carries only the Blue Origin award, which was verified (E8) |

---

## Corrections made during preparation

These are recorded here rather than in the book, because the book's own
errata note points to this file.

1. **The NASA OIG aggregate is \$2.8bn, not \$2.9bn.** The memorandum's own
   sentence is that the combined contract values went "from nearly \$2.8
   billion to \$5.9 billion". The \$2.9bn is Boeing's March 2026 estimate for
   the Exploration Upper Stage alone. The book's chapter and Table 2.3
   distinguish the two, and the caption of Figure 2.1 carries only the
   \$5.9bn.
2. **The overlap between the Accords and the Moon Agreement is 12, not 13.**
   The parse of A/AC.105/C.2/2026/CRP.9 gives 17 Moon Agreement parties; 12
   of them are Accords signatories.
3. **Senegal, Serbia and Thailand are in the Accords and the ILRS, not the
   Accords and the Moon Agreement.** They are not parties to the Moon
   Agreement. The three-country overlap belongs to a different pair of lists.
4. **The ITU proposal was renumbered.** It was filed as CHN/RUS/86/1 and was
   de-posted; the same content was re-posted as contribution 102 with Brazil
   added, and is now indexed as B/CHN/RUS/102/1.
5. **The book's own count of eleven Accords signatories outside the Outer
   Space Treaty** is a computation from two primary documents, and is the
   only figure in the book computed across sources rather than read from one.

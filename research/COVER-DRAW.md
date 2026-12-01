# Cover style draw — Moon Slice

The house draws a cover style at random from a fixed pool of fourteen. The
seed and the result are recorded here, as they are for every book in the
series.

## The pool

1. retro sci-fi pulp
2. minimalist geometric
3. vaporwave
4. blueprint / technical drawing
5. watercolour
6. art deco
7. cyberpunk neon
8. vintage NASA poster
9. Swiss / International style
10. paper-cut layers
11. holographic gradient
12. woodcut / linocut
13. isometric 3D
14. ink and line art

## The draw

| | |
|---|---|
| **Seed** | `14698482675561643644` |
| **Index** | 1 |
| **Style** | **minimalist geometric** |
| **Redraw** | none — the first draw was accepted |

The seed is drawn from the system entropy and the index is taken from the
pool with `random.Random(seed).choice(pool)`. The same seed and index are
recorded in `build/cover_draw.json` and in the header comment of
`build/make_cover_art.py`.

## Sanity check

The rule is that a draw is accepted unless it clashes badly with the
subject, in which case one redraw is taken and both draws are recorded.

Minimalist geometric suits this book. A *slice* is a segment of a circle, and
the book's argument is about how a finite whole is allotted among states
that all claim it. The plate is therefore a single large circle with one
wedge cut from it and divided into three unequal parts, a row of small marks
for the states that are not inside the wedge, and a horizon rule. It is the
same palette as the interior — the house's dark instrument panel — and it
carries no logos, no service names and no watermark.

## The plates

- `figures/cover_front.pdf` and `figures/cover_front.png` — the front
  panel, with the full identity block: title, subtitle, author, imprint,
  edition, licence and DOI.
- `figures/cover_back.pdf` and `figures/cover_back.png` — the back panel,
  with the blurb.
- `build/make_cover_art.py` — the plates, at 300 DPI.
- `source/cover_front.tex` and `source/cover_back.tex` — the typography,
  set in LaTeX over the plates so that the cover type is identical to the
  book's own.

## Layout note

The front plate was composed twice. The first version put a row of small
marks on the same line as the overline that the cover typography sets at
3.96in from the foot, and the marks ran underneath the text. The plate was
recomposed so that every graphic element sits above 3.80in and the
typography sits below it, and the collision is gone. The back plate was
recomposed for the same reason: the three bars ran into the blurb, and the
overline was hidden behind it.

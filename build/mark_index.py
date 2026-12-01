#!/usr/bin/env python3
"""Insert index marks into the chapter sources.

One mark per term per chapter: the first occurrence of the term in each
chapter file gets an \\idx{entry} immediately after it.

The script is idempotent and safe to re-run: it removes every mark it has
placed before it places any, so a mark can never end up nested inside
another one. A nested \\index is a runaway recursion, and the build dies
with a TeX capacity error that explains nothing.

Marks are not placed inside a \\label, a heading, a \\caption or an \\item
argument, because those are written to an auxiliary file and read back,
where an \\index expands again. Nor inside a verbatim region, where the
mark would be printed as literal text.
"""
import glob
import os
import re
import sys

TERMS = [
    ("Accords, Artemis", r"Artemis Accords"),
    ("Agreement, Moon", r"Moon Agreement"),
    ("Treaty, Outer Space", r"Outer Space Treaty"),
    ("Declaration, Benefits", r"Benefits Declaration"),
    ("Article II, OST", r"Article II"),
    ("Article 11, Moon Agreement", r"Article 11"),
    ("Article 22, Radio Regulations", r"Article 22"),
    ("Article 18, Moon Agreement", r"Article 18"),
    ("Article IX, OST", r"Article IX"),
    ("Article VIII, OST", r"Article VIII"),
    ("Helium-3", r"helium-3|He-3"),
    ("Interlune", r"Interlune"),
    ("Bluefors", r"Bluefors"),
    ("Maybell Quantum", r"Maybell"),
    ("Department of Energy, US", r"Department of Energy"),
    ("In-situ resource utilisation", r"in-situ resource utili[sz]ation|ISRU"),
    ("Equitable access", r"equitable access"),
    ("Geostationary orbit", r"geostationary orbit"),
    ("International Telecommunication Union", r"International Telecommunication Union"),
    ("Radio Regulations", r"Radio Regulations"),
    ("Resolution 680", r"Resolution 680"),
    ("Resolution 218", r"Resolution 218"),
    ("International Lunar Research Station", r"International Lunar Research Station"),
    ("COPUOS", r"COPUOS"),
    ("Working group on space resources", r"Working Group"),
    ("Safety zone", r"safety zone"),
    ("CLPS", r"CLPS"),
    ("Moon Base, NASA", r"Moon Base"),
    ("Gateway", r"Gateway"),
    ("Artemis III", r"Artemis III"),
    ("Artemis IV", r"Artemis IV"),
    ("Shielded zone of the Moon", r"shielded zone"),
    ("First come, first served", r"first come|first-come"),
    ("Plenipotentiary Conference", r"Plenipotentiary Conference"),
    ("WRC-27", r"WRC-27"),
    ("Dilution refrigerator", r"dilution refrigerator"),
    ("Safety zone principle", r"Safety zones will ultimately be temporary"),
    ("Committee on the Peaceful Uses of Outer Space", r"Committee on the Peaceful Uses of Outer Space"),
    ("Article 11(7)(d)", r"equitable sharing by all States Parties"),
    ("Space resources, concept of", r"space resources"),
    ("Deed of adherence, Moon Agreement", r"accede|acceded"),
    ("Treaty, non-binding instrument", r"not eligible for registration"),
]

BLOCKED = re.compile(
    r"\\(label|caption|texttt|code|chapter|section|subsection|part|title|item)\["
    r"|\\(label|caption|texttt|code|chapter|section|subsection|part|title|"
    r"ref|eqref|pageref)\{")
MARK = re.compile(r"\\idx\{[^{}]*\}")
VERB_START = re.compile(r"\\begin\{(codeblock|verbatim|leanquote)\}")
VERB_END = re.compile(r"\\end\{(codeblock|verbatim|leanquote)\}")


def bounded(pattern):
    out = []
    for part in pattern.split("|"):
        if part.startswith("\\b") or part.endswith("\\b"):
            out.append(part)
        else:
            out.append(r"\b%s\b" % part)
    return "|".join(out)


def strip_marks(text):
    previous = None
    while previous != text:
        previous = text
        text = MARK.sub("", text)
    return text


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    files = sorted(glob.glob(os.path.join(root, "source", "chapters", "ch*.tex")))
    total = 0
    for path in files:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
        text = strip_marks(text)
        lines = text.split("\n")
        verbatim = False
        for entry, pattern in TERMS:
            placed = False
            for n, line in enumerate(lines):
                if verbatim:
                    if VERB_END.search(line):
                        verbatim = False
                    continue
                if VERB_START.search(line):
                    verbatim = True
                    continue
                if line.lstrip().startswith("%"):
                    continue
                if BLOCKED.search(line):
                    continue
                spans = [m.span() for m in MARK.finditer(line)]
                match = None
                for candidate in re.finditer(bounded(pattern), line):
                    if any(a <= candidate.start() < b for a, b in spans):
                        continue
                    match = candidate
                    break
                if not match:
                    continue
                lines[n] = (line[:match.end()] + ("\\idx{%s}" % entry)
                            + line[match.end():])
                placed = True
                break
            if placed:
                total += 1
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
    print("marks inserted:", total)
    return 0


if __name__ == "__main__":
    sys.exit(main())

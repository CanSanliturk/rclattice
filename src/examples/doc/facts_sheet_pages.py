"""Page of every numbered section heading in an exported PDF of the facts sheet.

The sheet's Contents list carries page numbers that refer to its PDF export on A4 paper. They go
stale whenever the sheet is edited: export the PDF again, run this, and correct the list.

    python examples/doc/facts_sheet_pages.py <exported.pdf>

Needs poppler's `pdfinfo` and `pdftotext`. A heading is a line that starts with "N." or "N.M"
followed by text, set flush left, and is not a Contents entry (those end in ", page N").
"""
from __future__ import annotations

import re
import subprocess
import sys


def section_pages(pdf: str) -> list[tuple[str, int]]:
    info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, check=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    seen: dict[str, int] = {}
    for p in range(1, pages + 1):
        text = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-layout", pdf, "-"],
                              capture_output=True, text=True, check=True).stdout
        for line in text.splitlines():
            m = re.match(r"([1-9]\.[1-9]?) ([A-Z][^\n]{2,70})$", line)   # flush left: no table cell
            if m and ", page" not in line and m.group(1) not in seen:
                seen[m.group(1)] = p
                print(f"{p:>4}  {m.group(1)} {m.group(2).strip()}")
    return list(seen.items())


if __name__ == "__main__":
    section_pages(sys.argv[1])

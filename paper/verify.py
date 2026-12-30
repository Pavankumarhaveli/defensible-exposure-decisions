"""Check the published PDF and make small, readable four-page contact sheets."""
import csv
import json
import subprocess
from pathlib import Path

from PIL import Image
from pypdf import PdfReader

paper = Path("beyond-vulnerability-scanning.pdf")
reader = PdfReader(paper)
assert len(reader.pages) == len(reader.outline) == 12
sources = json.loads(Path("paper/sources.json").read_text(encoding="utf-8"))
notes = Path("RESEARCH.md").read_text(encoding="utf-8")
links = set()
for i, page in enumerate(reader.pages, 1):
    text = page.extract_text()
    assert len(text) > (200 if i == 1 else 840), (i, len(text))
    assert 595 < page.mediabox.width < 596 and 841 < page.mediabox.height < 842
    for item in page.get("/Annots", []):
        obj = item.get_object()
        if obj.get("/A", {}).get("/URI"):
            links.add(obj["/A"]["/URI"])
    if i == 2:
        assert "40 minutes" in text and "18" in text
    if i == 4:
        clean = " ".join(text.split())
        assert all(s in clean for s in ["20 + 20 = 40", "25 + 18 = 43", "29 + 11 = 40"])
    if i == 5:
        assert "10 to 24 minutes" in " ".join(text.split())
    if i == 7:
        assert "DD-017-W" in text and "DD-018" in text
for org, title, locator, url, note, application in sources:
    assert url in links and url in notes and note in notes and application in notes, title
print(f"Verified {len(reader.pages)} pages, 12 bookmarks and {len(sources)} source links.")

build = Path(".build")
build.mkdir(exist_ok=True)
previews = Path("preview")
previews.mkdir(exist_ok=True)
subprocess.run(["pdftoppm", "-scale-to", "1280", "-png", str(paper), str(build/"page")], check=True)
files = sorted(build.glob("page-*.png"))
assert len(files) == 12
w, h, gutter = 646, 914, 14
for first in range(0,12,4):
    sheet = Image.new("RGB",(2*w + 3*gutter,2*h + 3*gutter),"#DFE7EA")
    for i, file in enumerate(files[first:first+4]):
        with Image.open(file) as page:
            assert page.getextrema()[0][1] - page.getextrema()[0][0] > 150
            page = page.convert("RGB").resize((w,h),Image.Resampling.LANCZOS)
            sheet.paste(page,(gutter + i%2*(w+gutter),gutter + i//2*(h+gutter)))
            if first == 0 and i == 0:
                page.save(previews/"cover.png", optimize=True)
    sheet.save(previews/f"pages-{first+1:02}-{first+4:02}.jpg",quality=88,optimize=True)
print("Rendered all pages. PDF size",paper.stat().st_size)

# The text edition and repository use the very same figures as the PDF.
figures = json.loads((build/"figures.json").read_text(encoding="utf-8"))
assert set(figures) == {"totals", "swap", "timeline", "controls"}
for name,(page,x,y,w,h) in figures.items():
    subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-singlefile",
                    "-r","216", "-x",str(round(3*x)), "-y",str(round(3*y)),
                    "-W",str(round(3*w)), "-H",str(round(3*h)),
                    "-png",str(paper), str(previews/name)],check=True)
    assert (previews/f"{name}.png").stat().st_size > 5000

with Path("case/minutes.csv").open(encoding="utf-8",newline="") as stream:
    rows = list(csv.DictReader(stream))
assert [int(row["minute"]) for row in rows] == list(range(60))
for key, total in (("record",40),("desk",43),("recipient",40)):
    assert sum(r[key] == "True" for r in rows) == total
assert sum(r["record"] != r["recipient"] for r in rows) == 18
print("Verified the 60-row ledger and the three timelines.")

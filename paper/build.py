"""Typeset the Markdown paper, draw figures from the replay and render annotated sources."""
import json
import re
import sys
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "case"))
from replay import DEMO, at, intervals, measures, series

URL = "https://github.com/Pavankumarhaveli/defensible-exposure-decisions"
FONT = Path("/usr/share/fonts/truetype")
for family, file in [
    ("Body", "lato/Lato-Regular.ttf"), ("Strong", "lato/Lato-Bold.ttf"),
    ("Black", "lato/Lato-Heavy.ttf"), ("Title", "liberation2/LiberationSerif-Regular.ttf"),
    ("Accent", "liberation2/LiberationSerif-Italic.ttf"),
]:
    pdfmetrics.registerFont(TTFont(family, str(FONT / file)))

W, H = A4
M = 48
R = W - M
B = R - M
NAVY, INK, SLATE = "#102B3A", "#203C49", "#496370"
TEAL, MINT, ICE = "#006D65", "#87E3CD", "#E6F5F1"
COPPER, WARM, FOAM = "#A24819", "#FFE2C4", "#FBFAF5"
GRAY, LIGHT, RULE = "#F1F5F6", "#C5D9DF", "#CEDCDE"
WHITE = "#FFFFFF"
C = canvas.Canvas(str(ROOT / "beyond-vulnerability-scanning.pdf"), pagesize=A4,
                  pageCompression=1, invariant=1, lang="en-GB")
C.setTitle("Beyond vulnerability scanning | When can a bank say a service is unaffected?")
C.setAuthor("@Pavankumarhaveli")
C.setSubject("Service-level vulnerability decisions across live and recovery deployments")
C.setCreator("Pavankumarhaveli / Defensible exposure decisions")


def width(s, font, size):
    return pdfmetrics.stringWidth(s, font, size)


def rect(x, y, w, h, colour):
    C.setFillColor(HexColor(colour))
    C.rect(x, H - y - h, w, h, fill=1, stroke=0)


def dot(x, y, radius, colour, centre=None):
    C.setFillColor(HexColor(colour))
    C.circle(x, H-y, radius, fill=1, stroke=0)
    if centre:
        dot(x, y, radius * .51, centre)


def line(x, y, x2, y2, colour=RULE, weight=0.7, dashed=False):
    C.setLineWidth(weight)
    C.setStrokeColor(HexColor(colour))
    C.setDash([4, 4] if dashed else [])
    C.line(x, H-y, x2, H-y2)
    C.setDash([])


def label(s, x, y, font="Body", size=11, colour=INK, align="left", link=None):
    w = width(s, font, size)
    start = x - (w if align == "right" else w / 2 if align == "center" else 0)
    assert start >= 0 and start + w <= W and 0 < y < H, (s, x, y)
    C.setFont(font, size)
    C.setFillColor(HexColor(colour))
    C.drawString(start, H - y, s)
    if link:
        C.linkURL(link, (start, H-y-3, start+w, H-y+size), relative=0, thickness=0)


def fit(s, font, size, space, minimum=9.5):
    size = min(size, size * space / width(s, font, size))
    assert size >= minimum, (s, size)
    return size


def wrap(s, font, size, limit):
    lines = []
    for word in s.split():
        if lines and width(lines[-1] + " " + word, font, size) <= limit:
            lines[-1] += " " + word
        else:
            assert width(word, font, size) <= limit, word
            lines.append(word)
    if len(lines) > 1 and len(lines[-1].split()) == 1:
        prev = lines[-2].rsplit(" ", 1)
        if len(prev) == 2 and width(prev[1]+" "+lines[-1], font, size) <= limit:
            lines[-2:] = [prev[0], prev[1] + " " + lines[-1]]
    return lines


def paragraph(s, x, y, limit, font, size, leading, colour, render):
    rows = wrap(s, font, size, limit)
    if render:
        for i, row in enumerate(rows):
            label(row, x, y + size * .82 + i * leading, font, size, colour)
    return len(rows) * leading


def mark(n, title):
    C.bookmarkPage("p" + str(n))
    C.addOutlineEntry(title, "p" + str(n))


def cover():
    mark(1, "Beyond vulnerability scanning")
    rect(0, 0, W, H, NAVY)
    rect(M, 46, 20, 4, MINT)
    label("EXPOSURE MANAGEMENT     /     WHITE PAPER", M+30, 51, "Black", 9, MINT)
    label("BANKING", R, 51, "Black", 9, LIGHT, "right")
    line(M, 72, R, 72, "#375563")
    label("Beyond vulnerability", M-2, 166, "Title", 55, WHITE)
    label("scanning", M-2, 224, "Title", 55, WHITE)
    label("When can a bank say a service", M, 291, "Accent", 30, MINT)
    label("is unaffected?", M, 326, "Accent", 30, MINT)
    label("A decision method for live and recovery systems", M, 378, "Body", 14, LIGHT)
    # Three membership tracks, with a broken recovery interval.
    a, b = M + B/3, M + 2*B/3
    for i, (name, y) in enumerate([("LIVE   A", 480), ("LIVE   B", 533), ("RECOVERY", 586)]):
        label(name, M, y-14, "Black", 8.4, LIGHT)
        if i < 2:
            line(M,y,R,y,MINT,2)
            for x in (M,a,b,R):
                dot(x,y,5,MINT,NAVY)
        else:
            line(M,y,a,y,MINT,2)
            line(a,y,b,y,WARM,1.6,True)
            line(b,y,R,y,MINT,2)
            for x in (M,R):
                dot(x,y,5,MINT,NAVY)
            for x in (a,b):
                dot(x,y,7,WARM,NAVY)
            label("EVIDENCE GAP", (a+b)/2, y+24, "Black", 9, WARM, "center")
    label("R1", M, 610, "Strong", 10, WHITE)
    label("R2", R, 610, "Strong", 10, WHITE, "right")
    line(M,698,R,698,"#375563")
    label("A worked case in direct debit collections", M, 733, "Title", 20, WHITE)
    label("Independent analysis    /    Synthetic evidence", M, 760, "Body", 11, LIGHT)
    label("@Pavankumarhaveli", M, 799, "Strong", 10.5, MINT, link=URL)
    label("PAPER    01", R, 799, "Black", 9, LIGHT, "right")
    C.showPage()


def frame(n, topic, title):
    mark(n, title)
    label("BEYOND VULNERABILITY SCANNING", M, 39, "Black", 8.6, TEAL)
    label("EXPOSURE MANAGEMENT     /     BANKING", R, 39, "Strong", 8.6, SLATE, "right")
    line(M, 53, R, 53)
    rect(M, 75, 15, 3, TEAL)
    label(topic.upper(), M+24, 80, "Black", 9, TEAL)
    label(title, M-1, 120, "Title", fit(title, "Title", 30.5, B), NAVY)
    line(M, 789, R, 789)
    label("Pavankumarhaveli    /    Research and case files", M, 810, "Strong", 9, TEAL, link=URL)
    label(f"{n:02}    /    12", R, 810, "Black", 9, SLATE, "right")


def comparison(y):
    result = at(DEMO, 25, as_of=25)
    count = sum(r["received"] <= 25 for r in DEMO["evidence"])
    size = (B - 10) / 2
    for i, (k, number, caption, colour, bg) in enumerate([
            ("COUNT ONLY", count, "Prior assessments on file", LIGHT, NAVY),
            ("IDENTITY CHECK", result["matched"], "Eligible deployments covered", TEAL, ICE)]):
        x = M + i * (size + 10)
        rect(x,y,size,105,bg)
        label(k,x+16,y+21,"Black",9,colour)
        label(f"{number} of {result['eligible']}",x+14,y+62,"Title",35,WHITE if not i else NAVY)
        label(caption,x+16,y+86,"Strong",10.7,colour)
    label("FIG. 1     /     At minute 25, one record still belongs to the retired standby.", M, y+123,
          "Strong", 9.5, SLATE)


def swap(y):
    rect(M,y,B,140,GRAY)
    x1, x2, x3 = M+23, M+160, M+365
    for x, s in [(x1,"PATH"), (x2,"BEFORE  20"), (x3,"FROM  20")]:
        label(s,x,y+22,"Black",9,SLATE)
    for i, (route, old, new) in enumerate(zip(["Primary","Primary","Recovery"],
            DEMO["roster"][0]["eligible"], DEMO["roster"][1]["eligible"])):
        yy = y + 49 + i*34
        shift = old != new
        label(route,x1,yy,"Strong",11,NAVY)
        label(old,x2,yy,"Strong",11,TEAL)
        line(x2+70, yy-4, x3-18, yy-4, COPPER if shift else TEAL, 1.4, shift)
        dot(x3-14, yy-4, 4, COPPER if shift else TEAL, GRAY if shift else None)
        label(new,x3,yy,"Black",11,COPPER if shift else TEAL)
    label("FIG. 2     /     Each key gives the deployment, build and configuration. R2 has no match at entry.",
          M, y+157, "Strong", 9.5, SLATE)


def timeline(y):
    x0, span = M + 108, B-108
    tick = lambda t: x0 + span * t / 60
    for t in range(0,61,10):
        label(str(t),tick(t),y+12,"Strong",9,SLATE,"center")
        line(tick(t),y+19,tick(t),y+101,RULE,.7)
    for i, (name, desk) in enumerate([("Reconstructed",False),("Desk record",True)]):
        yy = y + 26 + i*41
        label(name,M,yy+18,"Strong",10.7,NAVY)
        for start, end, status in intervals(series(DEMO, desk)):
            ok = status == "supported"
            rect(tick(start),yy,tick(end) - tick(start),28,TEAL if ok else WARM)
            label(f"{'Yes' if ok else 'Hold'}  {start}–{end}",(tick(start)+tick(end))/2,yy+18,
                  "Black",9.5,WHITE if ok else NAVY,"center")
    label("FIG. 3     /     Minutes from the start. “Yes” means the evidence supports an exclusion.",
          M,y+119,"Strong",9.5,SLATE)


FIGURES = {"comparison": (comparison, 127), "swap": (swap, 161), "timeline": (timeline, 123)}

def table(block, y, f, draw):
    top = y
    col = round(B * .274)
    rows = [[s.strip() for s in row.strip("|").split("|")] for row in block.splitlines()]
    for idx, (key, value) in enumerate(rows):
        if idx == 1:
            continue
        header = idx == 0
        size = f - .55
        lh = size * 1.29
        left = (key, M+10, y+8, col-18, "Strong", size, lh, WHITE if header else NAVY)
        right = (value, M+col+9, y+8, B-col-20, "Strong" if header else "Body", size, lh,
                 WHITE if header else INK)
        h = max(paragraph(*left, False), paragraph(*right, False)) + 14
        if draw:
            rect(M,y,B,h,NAVY if header else GRAY if idx%2 == 0 else WHITE)
            paragraph(*left, True)
            paragraph(*right, True)
            if not header:
                line(M,y+h,R,y+h,RULE,.55)
        y += h
    return y-top


def block_height(s, idx, y, f, draw):
    if s.startswith("<!--"):
        fn, height = FIGURES[s.split()[1]]
        if draw:
            fn(y)
        return height
    if s.startswith("### "):
        if draw:
            label(s[4:], M, y+11.5, "Black", 13, TEAL)
        return 15
    if s.startswith("> "):
        p = (s[2:],M+16,y+13,B-30,"Strong",f-.1,f*1.36,NAVY)
        h = paragraph(*p, False)+24
        if draw:
            rect(M,y,B,h,ICE)
            rect(M,y,3,h,TEAL)
            paragraph(*p, True)
        return h
    if s.startswith("|"):
        return table(s, y, f, draw)
    if s.startswith("1. "):
        start = y
        for row in s.splitlines():
            if draw:
                label(row[0],M,y+f*.82,"Black",f,TEAL)
            y += paragraph(row[3:],M+19,y,B-19,"Body",f,f*1.33,INK,draw)+5
        return y-start-5
    if idx == 0:
        return paragraph(s,M,y,B,"Strong",f+1.15,(f+1.15)*1.36,NAVY,draw)
    return paragraph(s,M,y,B,"Body",f,f*1.36,INK,draw)


def section(n, topic, raw):
    title, body = raw.split("\n", 1)
    frame(n, topic, title)
    parts = body.strip().split("\n\n")
    factors = [.48 if p.startswith("### ") else 1 for p in parts[:-1]]
    for tenth in range(120, 100, -1):
        f = tenth/10
        heights = [block_height(p,i,0,f,False) for i,p in enumerate(parts)]
        gap = (618-sum(heights))/sum(factors)
        if gap >= 10.5:
            break
    if gap < 9:
        raise ValueError(f"Too much copy for page {n}: {gap}")
    gap = min(gap,23)
    y = 145
    for i,p in enumerate(parts):
        y += block_height(p,i,y,f,True)
        if i < len(factors):
            y += gap*factors[i]
    print(f"Page {n:02}: type {f:.1f} pt, gap {gap:.1f}, bottom {y:.1f}")
    assert y < 765
    C.showPage()


def references():
    entries = json.loads((ROOT / "paper/sources.json").read_text(encoding="utf-8"))
    assert len(entries) == 20
    for page, start in [(11,0),(12,10)]:
        frame(page, "Annotated references    /    " + ("1 of 2" if page == 11 else "2 of 2"),
              "Sources and further reading")
        label("Select a title to open its source. The research notes explain the selection and limits.",
              M,146,"Body",10.8,INK)
        for i, (org,title,loc,link,note,_) in enumerate(entries[start:start+10]):
            y = 162 + i*60.8
            line(M,y,R,y)
            label(f"{start+i+1:02}",M,y+15,"Black",10,TEAL)
            x, limit = M+30, B-30
            meta = org + "     /     " + loc.replace("  /  ", "  ·  ")
            label(meta,x,y+14,"Strong",fit(meta,"Strong",9.3,limit,8.7),SLATE)
            label(title,x,y+28,"Black",fit(title,"Black",10.35,limit,9.1),TEAL,link=link)
            h = paragraph(note,x,y+33,limit,"Body",9.5,11.4,INK,True)
            assert h <= 23, (title,h)
        label("Review method and source comparison",M,779,"Strong",9.4,TEAL,
              link=URL+"/blob/main/RESEARCH.md")
        C.showPage()


if __name__ == "__main__":
    md = (ROOT / "paper.md").read_text(encoding="utf-8").split("\n---\n")[0]
    sections = md.split("\n## ")[1:]
    topics = ["Executive brief", "Review of prior work", "Decision criteria", "Collections case",
              "Evidence over time", "Challenge cases", "Owner and communication",
              "Third parties and AI", "Field evaluation"]
    assert len(sections) == len(topics)
    assert list(measures(DEMO).values()) == [40,43,5,2]
    cover()
    for num, (topic, raw) in enumerate(zip(topics,sections),2):
        section(num,topic,raw)
    references()
    C.save()

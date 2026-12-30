"""Typeset the Markdown paper, draw figures from the replay and render annotated sources."""
import json
import sys
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "case"))
from replay import DEMO, comparison, intervals, measures, trace, variants

URL = "https://github.com/Pavankumarhaveli/defensible-exposure-decisions"
FONT = Path("/usr/share/fonts/truetype")
for family, file in [
    ("Body", "Lato-Regular.ttf"), ("Strong", "Lato-Bold.ttf"),
    ("Black", "Lato-Heavy.ttf"), ("Title", "LiberationSerif-Regular.ttf"),
    ("Accent", "LiberationSerif-Italic.ttf"),
]:
    pdfmetrics.registerFont(TTFont(family, str(next(FONT.rglob(file)))))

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
    # Show exactly where the two outer histories differ.
    rows = list(trace(DEMO))
    for i, (key, name) in enumerate([("record","EVIDENCE"),("recipient","RECIPIENT")]):
        yy = 477 + i*69
        label(name, M, yy-13, "Black", 9, MINT)
        label(f"{sum(r[key] for r in rows)} MIN", R, yy-13, "Strong", 9, WHITE, "right")
        for a,b,yes in intervals({r["minute"]: r[key] for r in rows}):
            x, end = M+B*a/60, M+B*b/60
            line(x, yy, end, yy, MINT if yes else "#6A8996", 3.2 if yes else 1.2, not yes)
            dot(x,yy,5,MINT,NAVY)
        dot(R,yy,5,MINT,NAVY)
    for a,b,diff in intervals({r["minute"]: r["record"] != r["recipient"] for r in rows}):
        if not diff:
            continue
        x, end = M+B*a/60, M+B*b/60
        rect(x, 566, end-x, 4, WARM)
        label(f"{b-a} min", (x+end)/2, 587, "Strong", 11, WARM, "center")
    label("18 minutes of disagreement", M, 634, "Accent", 22, WARM)
    line(M,698,R,698,"#375563")
    label("A worked case in direct debit collections", M, 733, "Title", 20, WHITE)
    label("Independent analysis    /    Synthetic evidence", M, 760, "Body", 11, LIGHT)
    label("@Pavankumarhaveli", M, 799, "Strong", 10.5, MINT, link=URL)
    label("SECOND EDITION", R, 799, "Black", 9, LIGHT, "right")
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
    target = {4: ("Inspect all 60 minutes", "case/minutes.csv"),
              5: ("Reproduce the comparison", "case/README.md"),
              7: ("Use the decision record", "decision-record.md"),
              9: ("Open the facilitator guide", "exercise.md"),
              10: ("Read the research notes", "RESEARCH.md")}.get(n)
    name, link = ("Research and case files", URL) if not target else (target[0], URL+"/blob/main/"+target[1])
    label("Pavankumarhaveli    /    " + name, M, 810, "Strong", 9, TEAL, link=link)
    label(f"{n:02}    /    12", R, 810, "Black", 9, SLATE, "right")


CROPS = {}


def totals(y):
    stats = comparison(DEMO)
    rec = measures(DEMO)["reconstructed_support"]
    w = B/3
    for i, (amount, head, desc) in enumerate([
            (rec, "RECONSTRUCTED", "Supported by evidence"),
            (stats["clear"], "DELIVERED", "Clearance on screen"),
            (stats["disagreement"], "DISAGREEMENT", "Different answers")]):
        x = M+i*w
        rect(x,y,w+.1,111,[NAVY,"#164456",WARM][i])
        main, small = (WHITE,MINT) if i<2 else (NAVY,COPPER)
        label(head,x+14,y+20,"Black",8.9,small)
        label(str(amount),x+12,y+67,"Title",45,main)
        label("min",x+65,y+65,"Strong",12,main)
        label(desc,x+14,y+92,"Strong",11,main)
    label("FIG. 1    /    One hour of direct debit collections. The exercise uses fictional records.",
          M,y+128,"Strong",9.5,SLATE)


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
    rows = list(trace(DEMO))
    x = M + 89
    span = B - 140
    def tick(t):
        return x + span * t/60
    for t in range(0,61,10):
        label(str(t),tick(t),y+10,"Strong",9,SLATE,"center")
        line(tick(t),y+15,tick(t),y+126,RULE,.6)
    label("MINUTES",M,y+10,"Black",8.5,SLATE)
    label("TOTAL",R,y+10,"Black",8.5,SLATE,"right")
    for i,(name,field,positive) in enumerate([("Evidence","record","Supported"),("Desk","desk","Supported"),
                                             ("Screen","recipient","Clear")]):
        yy = y+21+i*36
        label(name,M,yy+17,"Strong",11,NAVY)
        label(str(sum(r[field] for r in rows)),R,yy+17,"Black",11,TEAL,"right")
        for start,end,ok in intervals({r["minute"]:r[field] for r in rows}):
            w = tick(end)-tick(start)
            rect(tick(start),yy,w,26,TEAL if ok else GRAY)
            s = f"{positive if ok else 'Hold'}  {start}–{end}"
            label(s,tick(start)+w/2,yy+16.5,"Strong",fit(s,"Strong",9.8,w-5,8.3),
                  WHITE if ok else INK,"center")
    label("Mismatch",M,y+143,"Black",10,COPPER)
    for a,b,diff in intervals({r["minute"]:r["record"]!=r["recipient"] for r in rows}):
        if diff:
            rect(tick(a),y+129,tick(b)-tick(a),20,WARM)
            label(f"{a}–{b}",(tick(a)+tick(b))/2,y+142.5,"Black",9.5,NAVY,"center")
    label("FIG. 3    /    The screen is clear too early at 20–29 and still on hold at 40–49.",
          M,y+168,"Strong",9.5,SLATE)


def controls(y):
    rect(M,y,B,28,NAVY)
    for x, text in [(M+11,"Channel and process"),(M+200,"Clear"),(M+264,"Unsupported"),(M+393,"Waiting")]:
        label(text,x,y+18,"Black",10,WHITE)
    for i,(name,case) in enumerate(list(variants(DEMO))[:3]):
        m = comparison(case)
        yy = y+28+i*32
        rect(M,yy,B,32,GRAY if i%2==0 else WHITE)
        label(name,M+11,yy+20,"Strong",10.8,NAVY)
        label(f"{m['clear']} min",M+200,yy+20,"Strong",10.6,INK)
        for x,key,colour in [(M+264,"unsupported",COPPER),(M+393,"waiting",TEAL)]:
            val = m[key]
            label(str(val),x,yy+20,"Black",10.8,colour)
            if val:
                rect(x+16,yy+12,val*8,8,colour)
            else:
                dot(x+17,yy+16,2.5,colour,WHITE)
    line(M,y+124,R,y+124)
    label("FIG. 4    /    Minutes on one screen. Unsupported means clear without proof. Waiting is the reverse.",
          M,y+141,"Strong",9.5,SLATE)


FIGURES = {"totals": (totals,132), "swap": (swap,161), "timeline": (timeline,172),
           "controls": (controls,145)}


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
    if s.startswith("!["):
        name = s.split("(preview/")[1].split(".png")[0]
        fn, height = FIGURES[name]
        if draw:
            CROPS[name] = [C.getPageNumber(), M-8, y-4, B+16, height+8]
            fn(y)
        return height
    if s.startswith("### DD-"):
        if draw:
            head, issued, received = s[4:].split("    /    ")
            label(head,M,y+11,"Black",12,TEAL)
            label(issued,R-143,y+11,"Strong",10,INK)
            label(received,R,y+11,"Strong",10,INK,"right")
        return 14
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
    assert len(entries) == 24
    for page, start in [(11,0),(12,12)]:
        frame(page, "Annotated references    /    " + ("1 of 2" if page == 11 else "2 of 2"),
              "Sources and further reading")
        label("Select a title to open its source. The research notes explain the selection and limits.",
              M,146,"Body",10.8,INK)
        for i, (org,title,loc,link,note,_) in enumerate(entries[start:start+12]):
            y = 155 + i*51.0
            line(M,y,R,y)
            label(f"{start+i+1:02}",M,y+12,"Black",10,TEAL)
            x, limit = M+30, B-30
            meta = org + "     /     " + loc.replace("  /  ", "  ·  ")
            label(meta,x,y+11,"Strong",fit(meta,"Strong",9.3,limit,8.7),SLATE)
            label(title,x,y+23,"Black",fit(title,"Black",10.35,limit,9.1),TEAL,link=link)
            h = paragraph(note,x,y+27,limit,"Body",9.3,10.7,INK,True)
            assert h <= 23, (title,h)
        label("Review method and source comparison",M,779,"Strong",9.4,TEAL,
              link=URL+"/blob/main/RESEARCH.md")
        C.showPage()


if __name__ == "__main__":
    md = (ROOT / "paper.md").read_text(encoding="utf-8").split("\n---\n")[0]
    sections = md.split("\n## ")[1:]
    topics = ["Executive brief", "Collections case", "Evidence, decision and delivery",
              "Control comparison", "Decision criteria", "Correction record",
              "Supplier assurance", "Tabletop exercise", "Review of prior work"]
    assert len(sections) == len(topics)
    assert list(measures(DEMO).values()) == [40,43,5,2]
    assert comparison(DEMO)["disagreement"] == 18
    cover()
    for num, (topic, raw) in enumerate(zip(topics,sections),2):
        section(num,topic,raw)
    references()
    C.save()
    (ROOT / ".build").mkdir(exist_ok=True)
    (ROOT / ".build/figures.json").write_text(json.dumps(CROPS), encoding="utf-8")

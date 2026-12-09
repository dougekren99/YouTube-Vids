"""Cover, back page and PDF assembly for the Christmas coloring book."""
import random
import sys
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import white
from reportlab.lib.colors import HexColor
from drawers import put, W, H, RED, GOLD, GREEN, BLUE, PINK, DK_RED, DK_GREEN, INK, snowflake, starshape, tree, present, santa, snowman, starshape
from scenes import frame, sprinkle
from drawers_extra import garland, bear
from pages import PAGES


import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "christmas-coloring-book.pdf")


def _snowhill(c):
    p = c.beginPath()
    p.moveTo(0, 0)
    p.lineTo(0, 118)
    p.curveTo(120, 146, 220, 104, 306, 120)
    p.curveTo(400, 136, 480, 100, W, 130)
    p.lineTo(W, 0)
    p.close()
    c.setFillColor(white)
    c.drawPath(p, stroke=0, fill=1)


def _ctext(c, x, y, s, size, col, shadow):
    c.setFont("Helvetica-Bold", size)
    c.setFillColor(shadow)
    c.drawCentredString(x + 4, y - 4, s)
    t = c.beginText()
    t.setFont("Helvetica-Bold", size)
    t.setTextRenderMode(2)
    t.setFillColor(col)
    t.setStrokeColor(shadow)
    c.setLineWidth(size / 14.0)
    t.setTextOrigin(x - c.stringWidth(s, "Helvetica-Bold", size) / 2.0, y)
    t.textOut(s)
    c.drawText(t)


def cover(c):
    n = 160
    for i in range(n):
        t = i / (n - 1)
        r = DK_GREEN.red + (DK_RED.red - DK_GREEN.red) * t
        g = DK_GREEN.green + (DK_RED.green - DK_GREEN.green) * t
        b = DK_GREEN.blue + (DK_RED.blue - DK_GREEN.blue) * t
        c.setFillColorRGB(r, g, b)
        c.rect(0, i * H / n, W, H / n + 1, stroke=0, fill=1)

    rnd = random.Random(7)
    for _ in range(90):
        x, y = rnd.uniform(30, W - 30), rnd.uniform(130, H - 30)
        k = rnd.random()
        if k < 0.6:
            put(c, snowflake, x, y, rnd.uniform(0.2, 0.4), r=44, ink=white)
        else:
            put(c, starshape, x, y, rnd.uniform(0.3, 0.6), fill=GOLD, ink=white)

    _snowhill(c)

    put(c, tree, 306, 118, 2.8, fill=GREEN, star_top=False)
    c.saveState()
    c.translate(306, 118)
    c.scale(2.8, 2.8)
    c.setLineWidth(2 / 2.8)
    c.setStrokeColor(INK)
    for ux, uy, col in ((-14, 28, RED), (14, 34, BLUE), (-5, 46, GOLD), (8, 56, PINK)):
        c.setFillColor(col)
        c.circle(ux, uy, 4.2, stroke=1, fill=1)
    c.restoreState()
    put(c, starshape, 306, 118 + 108 * 2.8, 2.8, fill=GOLD)

    put(c, present, 200, 118, 0.95, fill=RED)
    put(c, present, 420, 118, 1.05, fill=GOLD)
    put(c, bear, 95, 118, 1.5, fill=HexColor('#C98B4E'), hat=True)
    put(c, santa, 530, 118, 1.05, fill=RED)

    put(c, garland, 306, 752, 1.0, w=440, ink=white)
    _ctext(c, 306, 640, "CHRISTMAS", 66, white, DK_RED)
    _ctext(c, 306, 576, "COLORING BOOK", 46, GOLD, DK_RED)

    c.setFillColor(GOLD)
    c.setStrokeColor(DK_RED)
    c.setLineWidth(3)
    c.roundRect(110, 498, 392, 44, 22, stroke=1, fill=1)
    c.setFillColor(DK_RED)
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(306, 512, f"{len(PAGES)} Cute Designs to Color!")

    c.setFillColor(DK_RED)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(306, 60, "Fun for kids of all ages!")


def back(c):
    frame(c, "Happy coloring!")
    c.setFillColor(DK_RED)
    c.setFont("Helvetica-Bold", 40)
    c.drawCentredString(306, 600, "Happy Coloring!")
    c.setFont("Helvetica", 14)
    c.setFillColor(white)
    put(c, tree, 306, 150, 2.2)
    c.setFillColor(DK_RED)
    c.drawCentredString(306, 110, "Tip: print on one side of the paper")


def contents(c):
    frame(c, "Contents")
    c.setFillColor(DK_RED)
    c.setFont("Helvetica-Bold", 30)
    c.drawCentredString(306, 680, "What's Inside")
    c.setFillColor(INK)
    half = (len(PAGES) + 1) // 2
    for col, start in enumerate((0, half)):
        x0 = 64 + col * 262
        y = 640
        for i in range(start, min(start + half, len(PAGES))):
            title = PAGES[i][0]
            page_no = i + 3  # cover and contents come first
            c.setFont("Helvetica", 9.5)
            c.drawString(x0, y, f"{i + 1}. {title}")
            c.drawRightString(x0 + 228, y, str(page_no))
            c.setDash(1, 2)
            c.setLineWidth(0.4)
            c.line(x0 + c.stringWidth(f"{i + 1}. {title}", "Helvetica", 9.5) + 4, y + 2,
                   x0 + 218, y + 2)
            c.setDash()
            y -= 13.2


def build():
    c = canvas.Canvas(OUT, pagesize=letter)
    c.setTitle("Christmas Coloring Book")
    c.setSubject(f"{len(PAGES)} Christmas coloring pages for kids")
    cover(c)
    c.showPage()
    contents(c)
    c.showPage()
    for i, (title, fn) in enumerate(PAGES, start=1):
        frame(c, f"{i}  {title}")
        sprinkle(c, i)
        fn(c)
        c.setFillColor(INK)
        c.setFont("Helvetica", 12)
        c.drawString(62, 728, "Name:")
        c.setLineWidth(0.8)
        c.line(104, 725, 290, 725)
        c.showPage()
    back(c)
    c.showPage()
    c.save()
    print(f"Wrote {OUT} with {len(PAGES)} coloring pages")


if __name__ == "__main__":
    build()

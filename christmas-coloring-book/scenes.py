"""Buildings, sky, ground and page helpers for the coloring book."""
import math
import random
from drawers import put, dot, star, starshape, snowflake, sparkle, sparkle4, tiny, W, H, INK, GRAY
from reportlab.lib.colors import white
from reportlab.lib.colors import HexColor


def cottage(c):
    c.rect(22, 74, 12, 26, stroke=1, fill=1)
    c.rect(-40, 0, 80, 50, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(-50, 48)
    p.lineTo(0, 96)
    p.lineTo(50, 48)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.rect(-10, 0, 20, 30, stroke=1, fill=1)
    dot(c, 5, 15, 1.8)
    for x in (-34, 18):
        c.rect(x, 22, 16, 16, stroke=1, fill=1)
        c.line(x + 8, 22, x + 8, 38)
        c.line(x, 30, x + 16, 30)
    c.circle(30, 108, 4.5, stroke=1, fill=1)
    c.circle(37, 118, 6, stroke=1, fill=1)


def gbhouse(c):
    c.rect(-44, 0, 88, 56, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(-54, 54)
    p.lineTo(-34, 88)
    p.lineTo(34, 88)
    p.lineTo(54, 54)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    for x in range(-50, 50, 12):
        c.arc(x, 48, x + 12, 60, 180, 180)
    c.roundRect(-10, 0, 20, 30, 9, stroke=1, fill=1)
    for x in (-34, 18):
        c.rect(x, 28, 16, 16, stroke=1, fill=1)
        c.line(x + 8, 28, x + 8, 44)
        c.line(x, 36, x + 16, 36)
    for x, y in ((-24, 68), (-10, 76), (0, 80), (10, 76), (24, 68)):
        c.circle(x, y, 3, stroke=1, fill=1)
    for x, y in ((-37, 10), (-37, 22), (37, 10), (37, 22)):
        c.circle(x, y, 2.5, stroke=1, fill=1)


def igloo(c):
    p = c.beginPath()
    p.moveTo(-50, 0)
    p.curveTo(-50, 30, -28, 50, 0, 50)
    p.curveTo(28, 50, 50, 30, 50, 0)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.rect(-14, 0, 28, 26, stroke=1, fill=1)
    c.arc(-30, 4, -6, 28, 0, 180)
    c.arc(6, 4, 30, 28, 0, 180)


def moon(c):
    p = c.beginPath()
    p.moveTo(4.5, 35.6)
    p.arcTo(-36, -36, 36, 36, 82.8, 247.6)
    p.arcTo(-14, -22, 46, 38, -59.3, 172)
    p.close()
    c.drawPath(p, stroke=1, fill=1)


def cloud(c):
    c.circle(-26, 18, 16, stroke=1, fill=1)
    c.circle(0, 26, 22, stroke=1, fill=1)
    c.circle(26, 18, 16, stroke=1, fill=1)
    c.roundRect(-46, 0, 92, 16, 8, stroke=1, fill=1)


def ground(c, y, amp=8):
    """Open snow-line across the page at absolute height y."""
    p = c.beginPath()
    p.moveTo(36, y)
    p.curveTo(170, y + amp, 260, y - amp, 330, y)
    p.curveTo(400, y + amp, 480, y - amp, 576, y)
    c.drawPath(p, stroke=1, fill=0)


def rays(c, cx, cy, r1, r2, a0=20, a1=160, n=9):
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * k / (n - 1))
        c.line(cx + r1 * math.cos(a), cy + r1 * math.sin(a),
               cx + r2 * math.cos(a), cy + r2 * math.sin(a))


def flakes(c, n, seed, x0=60, x1=552, y0=90, y1=700):
    rnd = random.Random(seed)
    for _ in range(n):
        put(c, snowflake, rnd.uniform(x0, x1), rnd.uniform(y0, y1),
            rnd.uniform(0.25, 0.45), r=44, lw=0.8)


def globe(c):
    c.setFillColor(white)
    c.circle(306, 450, 160, stroke=1, fill=0)
    rnd = random.Random(11)
    for _ in range(26):
        a = rnd.uniform(0, 2 * math.pi)
        rr = 150 * math.sqrt(rnd.uniform(0, 1))
        put(c, snowflake, 306 + rr * math.cos(a), 450 + rr * math.sin(a),
            rnd.uniform(0.2, 0.3), r=30, lw=0.8)
    c.roundRect(226, 252, 160, 38, 10, stroke=1, fill=1)
    put(c, globe_snowman, 306, 290, 1.5)


def globe_snowman(c):
    from drawers import snowman
    snowman(c)


def twinkle(c):
    c.setLineWidth(2.2)
    c.circle(256, 392, 11, stroke=1, fill=0)
    c.circle(356, 392, 11, stroke=1, fill=0)
    dot(c, 276, 418, 7)
    dot(c, 336, 418, 7)
    p = c.beginPath()
    p.moveTo(282, 380)
    p.curveTo(296, 360, 316, 360, 330, 380)
    c.drawPath(p, stroke=1, fill=0)


def outline_text(c, x, y, text, size, font="Helvetica-Bold"):
    c.saveState()
    c.setFillColor(white)
    c.setStrokeColor(INK)
    c.setLineWidth(size / 40.0)
    t = c.beginText()
    t.setFont(font, size)
    t.setTextRenderMode(2)
    width = c.stringWidth(text, font, size)
    t.setTextOrigin(x - width / 2.0, y)
    t.textOut(text)
    c.drawText(t)
    c.restoreState()


def sprinkle(c, seed, n=16):
    rnd = random.Random(seed * 7919)
    for _ in range(n):
        x = rnd.uniform(56, W - 56)
        y = rnd.uniform(78, H - 62)
        k = rnd.random()
        if k < 0.45:
            put(c, sparkle4, x, y, rnd.uniform(0.7, 1.0), lw=0.8)
        elif k < 0.7:
            put(c, starshape, x, y, rnd.uniform(0.5, 0.8), lw=0.7)
        elif k < 0.9:
            put(c, sparkle4, x, y, rnd.uniform(0.6, 0.9), lw=0.8)
        else:
            put(c, tiny, x, y, 1.0)


def frame(c, label):
    c.saveState()
    c.setStrokeColor(INK)
    c.setLineWidth(2.5)
    c.roundRect(26, 26, W - 52, H - 52, 16, stroke=1, fill=0)
    c.setLineWidth(1)
    c.setDash(4, 4)
    c.roundRect(38, 38, W - 76, H - 76, 10, stroke=1, fill=0)
    c.setDash()
    c.setFillColor(GRAY)
    c.setFont("Helvetica", 10)
    c.drawCentredString(W / 2, 46, label)
    c.restoreState()

"""Line-art drawing primitives for the Christmas coloring book.

Every drawer takes the canvas as its first argument and draws in unit
coordinates with the origin at the bottom-centre of the object.
Use put() to place, scale, colour and optionally mirror a drawer.
"""
import math
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.pagesizes import letter

W, H = letter
INK = black
LW = 3.0  # visual line width in points (bold, rounded look)

RED = HexColor("#D7263D")
GOLD = HexColor("#FFC83D")
GREEN = HexColor("#2E9E5B")
BLUE = HexColor("#2E86DE")
PINK = HexColor("#FF8FB1")
DK_RED = HexColor("#7A0E1A")
DK_GREEN = HexColor("#0E4D2E")
GRAY = HexColor("#8A8A8A")


def put(c, fn, x, y, s=1.0, *args, fill=None, ink=None, flip=False, lw=LW, **kw):
    """Draw drawer fn at (x, y) with scale s, keeping line width constant."""
    c.saveState()
    c.translate(x, y)
    c.scale(-s if flip else s, s)
    c.setLineWidth(lw / s)
    c.setStrokeColor(ink or INK)
    c.setFillColor(fill or white)
    c.setLineJoin(1)
    c.setLineCap(1)
    fn(c, *args, **kw)
    c.restoreState()


def dot(c, x, y, r):
    c.saveState()
    c.setFillColor(INK)
    c.setStrokeColor(INK)
    c.circle(x, y, r, stroke=0, fill=1)
    c.restoreState()


def cheeks(c, pts, r=3.5):
    """Blush-cheek outlines for cute characters."""
    for x, y in pts:
        c.circle(x, y, r, stroke=1, fill=0)


def sparkle4(c):
    """Four-point twinkle with concave sides."""
    p = c.beginPath()
    p.moveTo(0, 8)
    p.curveTo(1, 1, 1, 1, 8, 0)
    p.curveTo(1, -1, 1, -1, 0, -8)
    p.curveTo(-1, -1, -1, -1, -8, 0)
    p.curveTo(-1, 1, -1, 1, 0, 8)
    p.close()
    c.drawPath(p, stroke=1, fill=1)


def tiny(c):
    c.circle(0, 0, 2.2, stroke=1, fill=1)


def sparkle(c):
    c.line(-6, 0, 6, 0)
    c.line(0, -6, 0, 6)


def star(c, cx, cy, r, n=5, inner=0.45):
    p = c.beginPath()
    for i in range(2 * n):
        rad = r if i % 2 == 0 else r * inner
        a = math.pi / 2 + i * math.pi / n
        x, y = cx + rad * math.cos(a), cy + rad * math.sin(a)
        if i == 0:
            p.moveTo(x, y)
        else:
            p.lineTo(x, y)
    p.close()
    c.drawPath(p, stroke=1, fill=1)


def starshape(c):
    star(c, 0, 0, 12)


def snowball(c):
    c.circle(0, 0, 14, stroke=1, fill=1)


def snowflake(c, r=44):
    for k in range(6):
        c.saveState()
        c.rotate(60 * k)
        c.line(0, 0, 0, r)
        for t in (0.45, 0.72):
            y = r * t
            c.line(0, y, -r * 0.16, y + r * 0.16)
            c.line(0, y, r * 0.16, y + r * 0.16)
        c.restoreState()
    c.circle(0, 0, r * 0.08, stroke=1, fill=1)


def bow(c):
    for sx, ang in ((-1, 25), (1, -25)):
        c.saveState()
        c.translate(sx * 7, 0)
        c.rotate(ang)
        c.ellipse(-7, -4, 7, 4, stroke=1, fill=1)
        c.restoreState()
    c.circle(0, 0, 3, stroke=1, fill=1)


def leaf(c):
    p = c.beginPath()
    p.moveTo(0, 0)
    p.curveTo(-12, 14, -10, 40, 0, 56)
    p.curveTo(10, 40, 12, 14, 0, 0)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.line(0, 4, 0, 46)


def holly(c):
    for ang in (-45, -15, 15, 45):
        c.saveState()
        c.rotate(ang)
        leaf(c)
        c.restoreState()
    dot(c, -5, 6, 4.5)
    dot(c, 4, 10, 4.5)
    dot(c, -1, 2, 4.5)


def tree(c, tiers=3, star_top=True):
    c.rect(-7, 0, 14, 18, stroke=1, fill=1)
    for i in range(tiers):
        yb = 14 + i * 24
        hw = 42 - i * 9
        p = c.beginPath()
        p.moveTo(-hw, yb)
        p.lineTo(0, yb + 38)
        p.lineTo(hw, yb)
        p.close()
        c.drawPath(p, stroke=1, fill=1)
    top = 14 + (tiers - 1) * 24 + 38
    if star_top:
        star(c, 0, top + 8, 11)
    for x, y in ((-14, 28), (14, 34), (-5, 46), (8, 56)):
        if y < top - 10:
            c.circle(x, y, 3.5, stroke=1, fill=1)


def snowman(c, hat=True):
    c.circle(0, 24, 24, stroke=1, fill=1)
    c.circle(0, 62, 17, stroke=1, fill=1)
    c.circle(0, 88, 13, stroke=1, fill=1)
    dot(c, -4.5, 91, 1.9)
    dot(c, 4.5, 91, 1.9)
    p = c.beginPath()
    p.moveTo(-1, 87)
    p.lineTo(13, 85)
    p.lineTo(-1, 83)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(-5, 82)
    p.curveTo(-2, 79, 2, 79, 5, 82)
    c.drawPath(p, stroke=1, fill=0)
    c.line(-14, 66, -36, 78)
    c.line(14, 66, 36, 72)
    c.roundRect(-15, 70, 30, 8, 3, stroke=1, fill=1)
    c.roundRect(8, 58, 8, 16, 3, stroke=1, fill=1)
    for y in (50, 40):
        dot(c, 0, y, 2.2)
    cheeks(c, [(-8, 84), (8, 84)], 2.6)
    if hat:
        c.roundRect(-14, 97, 28, 6, 2, stroke=1, fill=1)
        c.rect(-10, 100, 20, 17, stroke=1, fill=1)


def santa(c):
    c.roundRect(-26, -6, 18, 11, 4, stroke=1, fill=1)
    c.roundRect(8, -6, 18, 11, 4, stroke=1, fill=1)
    c.ellipse(-40, 12, -22, 42, stroke=1, fill=1)
    c.ellipse(22, 12, 40, 42, stroke=1, fill=1)
    c.circle(-31, 10, 6, stroke=1, fill=1)
    c.circle(31, 10, 6, stroke=1, fill=1)
    c.ellipse(-28, 4, 28, 52, stroke=1, fill=1)
    c.rect(-27, 20, 54, 8, stroke=1, fill=1)
    c.rect(-5, 19, 10, 10, stroke=1, fill=1)
    c.circle(0, 66, 16, stroke=1, fill=1)
    c.ellipse(-14, 46, 14, 62, stroke=1, fill=1)
    dot(c, 0, 64, 3.5)
    dot(c, -6, 72, 2)
    dot(c, 6, 72, 2)
    cheeks(c, [(-12, 66), (12, 66)], 3)
    c.roundRect(-19, 74, 38, 8, 4, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(-17, 78)
    p.curveTo(-8, 102, 10, 106, 22, 92)
    p.lineTo(18, 78)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.circle(23, 92, 6, stroke=1, fill=1)


def reindeer(c):
    for x in (-18, -8, 10, 20):
        c.rect(x - 3, 0, 6, 26, stroke=1, fill=1)
    c.ellipse(-30, 20, 30, 56, stroke=1, fill=1)
    c.circle(-32, 42, 4, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(14, 46)
    p.lineTo(24, 74)
    p.lineTo(38, 72)
    p.lineTo(30, 44)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.ellipse(30, 64, 46, 80, stroke=1, fill=1)
    c.ellipse(42, 62, 52, 74, stroke=1, fill=1)
    dot(c, 51, 69, 3)
    dot(c, 40, 76, 1.8)
    cheeks(c, [(36, 66)], 3)
    c.saveState()
    c.translate(30, 80)
    c.rotate(30)
    c.ellipse(-4, 0, 4, 10, stroke=1, fill=1)
    c.restoreState()
    c.line(34, 84, 30, 102)
    c.line(31, 93, 23, 100)
    c.line(40, 84, 46, 100)
    c.line(44, 93, 52, 98)


def present(c, w=56, h=38):
    c.rect(-w / 2, 0, w, h, stroke=1, fill=1)
    c.rect(-w / 2 - 4, h, w + 8, 9, stroke=1, fill=1)
    c.rect(-4, 0, 8, h + 9, stroke=1, fill=0)
    c.saveState()
    c.translate(0, h + 12)
    bow(c)
    c.restoreState()


def ornament(c):
    c.circle(0, 48, 36, stroke=1, fill=1)
    c.roundRect(-5, 84, 10, 9, 2, stroke=1, fill=1)
    c.line(0, 93, 0, 104)
    c.circle(0, 107, 4, stroke=1, fill=1)
    c.arc(-24, 30, -8, 54, 100, 70)
    p = c.beginPath()
    p.moveTo(-34, 42)
    for i in range(1, 9):
        p.lineTo(-34 + i * 8.5, 36 if i % 2 else 48)
    c.drawPath(p, stroke=1, fill=0)
    star(c, 0, 20, 7)


def bell(c):
    p = c.beginPath()
    p.moveTo(-8, 86)
    p.curveTo(-8, 62, -34, 60, -34, 22)
    p.lineTo(-38, 12)
    p.lineTo(38, 12)
    p.lineTo(34, 22)
    p.curveTo(34, 60, 8, 62, 8, 86)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.circle(0, 90, 4, stroke=1, fill=1)
    c.circle(0, 4, 5, stroke=1, fill=1)
    c.line(-30, 22, 30, 22)


def stocking(c):
    p = c.beginPath()
    p.moveTo(-22, 100)
    p.lineTo(22, 100)
    p.lineTo(22, 50)
    p.curveTo(22, 36, 46, 30, 46, 14)
    p.curveTo(46, 2, 40, 0, 30, 0)
    p.lineTo(-22, 0)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.roundRect(-24, 86, 48, 14, 4, stroke=1, fill=1)
    c.arc(-8, 100, 8, 116, 0, 180)
    c.line(-22, 70, 22, 70)
    c.line(-22, 58, 22, 58)
    star(c, 0, 93, 5)


def candy(c, sx=1):
    stem, hook_r, hook_cy = 56, 12, 56
    pts = [(0.0, y) for y in [i * stem / 19 for i in range(20)]]
    for i in range(1, 20):
        a = math.pi - i * (4 * math.pi / 3) / 19
        pts.append((hook_r + hook_r * math.cos(a), hook_cy + hook_r * math.sin(a)))
    w = 5.0
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        x0, y0 = pts[max(i - 1, 0)]
        x1, y1 = pts[min(i + 1, len(pts) - 1)]
        tx, ty = x1 - x0, y1 - y0
        L = math.hypot(tx, ty) or 1.0
        nx, ny = -ty / L, tx / L
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    p = c.beginPath()
    outline = left + right[::-1]
    p.moveTo(outline[0][0] * sx, outline[0][1])
    for x, y in outline[1:]:
        p.lineTo(x * sx, y)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    for i in range(0, len(pts), 3):
        lx, ly = left[i]
        rx, ry = right[i]
        c.line(lx * sx, ly, rx * sx, ry)

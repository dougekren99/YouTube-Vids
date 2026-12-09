"""Second batch of drawers: food, animals, buildings, scenery."""
import math
from drawers import star, dot, bow, leaf, holly, snowflake, present, cheeks, W, H


def gingerbread(c):
    c.roundRect(-32, 52, 16, 8, 4, stroke=1, fill=1)
    c.roundRect(16, 52, 16, 8, 4, stroke=1, fill=1)
    c.roundRect(-16, 4, 14, 32, 6, stroke=1, fill=1)
    c.roundRect(2, 4, 14, 32, 6, stroke=1, fill=1)
    c.roundRect(-16, 30, 32, 44, 10, stroke=1, fill=1)
    c.circle(0, 88, 14, stroke=1, fill=1)
    dot(c, -5, 91, 2)
    dot(c, 5, 91, 2)
    p = c.beginPath()
    p.moveTo(-6, 82)
    p.curveTo(-3, 78, 3, 78, 6, 82)
    c.drawPath(p, stroke=1, fill=0)
    dot(c, 0, 62, 2)
    dot(c, 0, 50, 2)
    cheeks(c, [(-10, 84), (10, 84)], 3)


def starcookie(c):
    star(c, 0, 0, 40, inner=0.55)
    c.circle(0, 0, 6, stroke=1, fill=1)
    for k in range(5):
        a = math.pi / 2 + k * 2 * math.pi / 5
        dot(c, 22 * math.cos(a), 22 * math.sin(a), 2)


def lollipop(c):
    c.rect(-3, 0, 6, 40, stroke=1, fill=1)
    c.circle(0, 62, 24, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(0, 62)
    for i in range(1, 60):
        t = i / 59
        a = t * 4 * math.pi
        r = 22 * t
        p.lineTo(r * math.cos(a), 62 + r * math.sin(a))
    c.drawPath(p, stroke=1, fill=0)


def candle(c):
    c.rect(-12, 0, 24, 64, stroke=1, fill=1)
    c.line(0, 64, 0, 70)
    p = c.beginPath()
    p.moveTo(0, 70)
    p.curveTo(-9, 80, -7, 96, 0, 98)
    p.curveTo(7, 96, 9, 80, 0, 70)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.ellipse(-3, 72, 3, 86, stroke=1, fill=0)
    for x in (-6, 6):
        c.arc(x - 4, 60, x + 4, 68, 180, 180)
    c.line(-12, 20, 12, 20)
    c.line(-12, 28, 12, 28)


def cocoa(c):
    c.roundRect(-20, 0, 40, 44, 6, stroke=1, fill=1)
    c.arc(16, 10, 34, 30, -90, 180)
    c.ellipse(-20, 38, 20, 50, stroke=1, fill=1)
    c.circle(-8, 50, 6, stroke=1, fill=1)
    c.circle(6, 53, 6, stroke=1, fill=1)
    c.circle(-1, 60, 5, stroke=1, fill=1)
    for x in (-8, 0, 8):
        p = c.beginPath()
        p.moveTo(x, 70)
        p.curveTo(x - 6, 78, x + 6, 82, x, 94)
        c.drawPath(p, stroke=1, fill=0)


def wreath(c, r=44):
    n = 18
    for k in range(n):
        a = 2 * math.pi * k / n
        c.saveState()
        c.translate(r * math.cos(a), r * math.sin(a))
        c.rotate(math.degrees(a) + 90)
        c.ellipse(-7, -3.5, 7, 3.5, stroke=1, fill=1)
        c.restoreState()
    c.saveState()
    c.translate(0, -r - 2)
    bow(c)
    c.restoreState()
    for a in (60, 120, 200, 240):
        rad = math.radians(a)
        dot(c, r * math.cos(rad), r * math.sin(rad), 3)


def garland(c, w=440):
    P0, P1, P2, P3 = (-w / 2, 0), (-w / 4, -45), (w / 4, -45), (w / 2, 0)
    p = c.beginPath()
    p.moveTo(*P0)
    p.curveTo(P1[0], P1[1], P2[0], P2[1], P3[0], P3[1])
    c.drawPath(p, stroke=1, fill=0)
    for i in range(1, 12):
        t = i / 12
        mt = 1 - t
        x = mt ** 3 * P0[0] + 3 * mt * mt * t * P1[0] + 3 * mt * t * t * P2[0] + t ** 3 * P3[0]
        y = mt ** 3 * P0[1] + 3 * mt * mt * t * P1[1] + 3 * mt * t * t * P2[1] + t ** 3 * P3[1]
        c.circle(x, y - 8, 5, stroke=1, fill=1)


def ornament_ring_placeholder(c):
    pass


def bunny(c, scarf=True):
    c.ellipse(-17, 78, -3, 120, stroke=1, fill=1)
    c.ellipse(3, 78, 17, 120, stroke=1, fill=1)
    c.ellipse(-12, 86, -8, 110, stroke=1, fill=0)
    c.ellipse(8, 86, 12, 110, stroke=1, fill=0)
    c.ellipse(-20, 0, 20, 44, stroke=1, fill=1)
    c.ellipse(-16, -4, -2, 8, stroke=1, fill=1)
    c.ellipse(2, -4, 16, 8, stroke=1, fill=1)
    c.circle(0, 62, 24, stroke=1, fill=1)
    dot(c, -8, 66, 2.6)
    dot(c, 8, 66, 2.6)
    dot(c, 0, 56, 3)
    cheeks(c, [(-12, 58), (12, 58)], 3.5)
    c.line(-8, 55, -22, 58)
    c.line(-8, 52, -22, 50)
    c.line(8, 55, 22, 58)
    c.line(8, 52, 22, 50)
    if scarf:
        c.roundRect(-18, 34, 36, 8, 3, stroke=1, fill=1)
        c.rect(8, 22, 8, 14, stroke=1, fill=1)


def bear(c, hat=False):
    c.circle(-18, 88, 8, stroke=1, fill=1)
    c.circle(18, 88, 8, stroke=1, fill=1)
    c.ellipse(-38, 12, -22, 42, stroke=1, fill=1)
    c.ellipse(22, 12, 38, 42, stroke=1, fill=1)
    c.ellipse(-27, 0, 27, 58, stroke=1, fill=1)
    c.ellipse(-28, -6, -4, 8, stroke=1, fill=1)
    c.ellipse(4, -6, 28, 8, stroke=1, fill=1)
    c.circle(0, 74, 24, stroke=1, fill=1)
    c.ellipse(-12, 52, 12, 70, stroke=1, fill=1)
    dot(c, 0, 66, 4)
    dot(c, -9, 80, 2.8)
    dot(c, 9, 80, 2.8)
    cheeks(c, [(-16, 68), (16, 68)], 4)
    p = c.beginPath()
    p.moveTo(-5, 60)
    p.curveTo(-2, 56, 2, 56, 5, 60)
    c.drawPath(p, stroke=1, fill=0)
    if hat:
        c.roundRect(-22, 92, 44, 8, 3, stroke=1, fill=1)
        p = c.beginPath()
        p.moveTo(-18, 96)
        p.curveTo(-6, 118, 12, 118, 20, 106)
        p.lineTo(18, 96)
        p.close()
        c.drawPath(p, stroke=1, fill=1)
        c.circle(22, 108, 6, stroke=1, fill=1)


def penguin(c, scarf=True):
    c.ellipse(-20, -4, -2, 6, stroke=1, fill=1)
    c.ellipse(2, -4, 20, 6, stroke=1, fill=1)
    c.ellipse(-36, 20, -20, 52, stroke=1, fill=1)
    c.ellipse(20, 20, 36, 52, stroke=1, fill=1)
    c.ellipse(-26, 0, 26, 70, stroke=1, fill=1)
    c.ellipse(-15, 6, 15, 46, stroke=1, fill=1)
    dot(c, -8, 64, 2.4)
    dot(c, 8, 64, 2.4)
    cheeks(c, [(-15, 58), (15, 58)], 2.8)
    if scarf:
        c.roundRect(-22, 44, 44, 7, 3, stroke=1, fill=1)
        c.rect(8, 30, 8, 16, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(-4, 58)
    p.lineTo(4, 58)
    p.lineTo(0, 52)
    p.close()
    c.drawPath(p, stroke=1, fill=1)


def owl(c):
    c.ellipse(-30, 0, 30, 72, stroke=1, fill=1)
    c.ellipse(-44, 22, -22, 58, stroke=1, fill=1)
    c.ellipse(22, 22, 44, 58, stroke=1, fill=1)
    c.ellipse(-16, 12, 16, 54, stroke=1, fill=1)
    for y in (22, 34, 46):
        c.arc(-10, y - 4, 10, y + 4, 180, 180)
    p = c.beginPath()
    p.moveTo(-20, 94)
    p.lineTo(-24, 110)
    p.lineTo(-6, 102)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(20, 94)
    p.lineTo(24, 110)
    p.lineTo(6, 102)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.ellipse(-24, 62, 24, 100, stroke=1, fill=1)
    c.circle(-10, 82, 10, stroke=1, fill=1)
    c.circle(10, 82, 10, stroke=1, fill=1)
    dot(c, -10, 82, 4)
    dot(c, 10, 82, 4)
    p = c.beginPath()
    p.moveTo(-4, 78)
    p.lineTo(4, 78)
    p.lineTo(0, 70)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.roundRect(-18, -5, 12, 6, 2, stroke=1, fill=1)
    c.roundRect(6, -5, 12, 6, 2, stroke=1, fill=1)


def cat(c):
    p = c.beginPath()
    p.moveTo(20, 8)
    p.curveTo(48, 6, 52, 34, 40, 44)
    c.drawPath(p, stroke=1, fill=0)
    c.ellipse(-22, -4, -4, 6, stroke=1, fill=1)
    c.ellipse(4, -4, 22, 6, stroke=1, fill=1)
    c.ellipse(-24, 0, 24, 48, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(-20, 74)
    p.lineTo(-24, 98)
    p.lineTo(-6, 86)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(20, 74)
    p.lineTo(24, 98)
    p.lineTo(6, 86)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.circle(0, 66, 22, stroke=1, fill=1)
    dot(c, -8, 68, 2.6)
    dot(c, 8, 68, 2.6)
    dot(c, 0, 57, 2.5)
    cheeks(c, [(-13, 60), (13, 60)], 3)
    c.line(-12, 58, -30, 62)
    c.line(-12, 54, -30, 50)
    c.line(12, 58, 30, 62)
    c.line(12, 54, 30, 50)
    c.roundRect(-17, 36, 34, 7, 3, stroke=1, fill=1)
    c.circle(0, 30, 4, stroke=1, fill=1)


def mitten(c):
    c.ellipse(-34, 26, -16, 54, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(-22, 0)
    p.lineTo(-22, 56)
    p.curveTo(-22, 76, -10, 88, 0, 88)
    p.curveTo(10, 88, 22, 76, 22, 56)
    p.lineTo(22, 0)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.roundRect(-25, -10, 50, 14, 4, stroke=1, fill=1)
    for x in (-14, 0, 14):
        dot(c, x, -3, 1.8)


def cardinal(c):
    p = c.beginPath()
    p.moveTo(-6, 18)
    p.lineTo(-30, -6)
    p.lineTo(-22, -8)
    p.lineTo(4, 12)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.saveState()
    c.translate(-2, 26)
    c.rotate(-30)
    c.ellipse(-22, -15, 22, 15, stroke=1, fill=1)
    c.restoreState()
    c.circle(12, 50, 13, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(4, 56)
    p.lineTo(0, 68)
    p.lineTo(8, 62)
    p.lineTo(10, 74)
    p.lineTo(16, 62)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(23, 54)
    p.lineTo(34, 50)
    p.lineTo(23, 46)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    dot(c, 17, 54, 2.2)
    c.line(0, 6, -2, -4)
    c.line(6, 6, 4, -4)
    c.line(-6, -4, 2, -4)
    c.line(0, -4, 8, -4)


def sack(c):
    p = c.beginPath()
    p.moveTo(-14, 58)
    p.curveTo(-44, 46, -42, 14, -28, 0)
    p.lineTo(28, 0)
    p.curveTo(42, 14, 44, 46, 14, 58)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.roundRect(-16, 54, 32, 10, 4, stroke=1, fill=1)
    star(c, 10, 22, 6)
    c.saveState()
    c.translate(0, 68)
    bow(c)
    c.restoreState()


def sleigh(c):
    p = c.beginPath()
    p.moveTo(-50, 10)
    p.lineTo(64, 10)
    p.curveTo(76, 10, 78, 30, 70, 34)
    c.drawPath(p, stroke=1, fill=0)
    c.line(-40, 10, -40, 26)
    c.line(50, 10, 50, 26)
    p = c.beginPath()
    p.moveTo(-44, 72)
    p.curveTo(-40, 40, -26, 28, -10, 26)
    p.lineTo(50, 26)
    p.curveTo(62, 28, 66, 46, 64, 72)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.rect(-30, 26, 20, 18, stroke=1, fill=1)
    c.rect(-6, 26, 16, 12, stroke=1, fill=1)
    c.line(-20, 26, -20, 44)


def boxcar(c):
    for x in (-20, 20):
        c.circle(x, 10, 8, stroke=1, fill=1)
    c.rect(-34, 16, 68, 36, stroke=1, fill=1)
    c.line(0, 16, 0, 52)
    c.rect(-24, 52, 18, 14, stroke=1, fill=1)
    c.rect(-4, 52, 16, 18, stroke=1, fill=1)
    c.line(4, 52, 4, 70)


def train(c):
    for x in (-56, -26, 6, 26):
        c.circle(x, 10, 9, stroke=1, fill=1)
    c.roundRect(-72, 20, 64, 34, 6, stroke=1, fill=1)
    c.rect(-10, 20, 46, 56, stroke=1, fill=1)
    c.rect(4, 50, 20, 16, stroke=1, fill=1)
    c.rect(-66, 54, 10, 18, stroke=1, fill=1)
    c.roundRect(-70, 70, 18, 6, 2, stroke=1, fill=1)
    c.ellipse(-50, 50, -34, 64, stroke=1, fill=1)


def angel(c):
    c.ellipse(-44, 38, -14, 78, stroke=1, fill=1)
    c.ellipse(14, 38, 44, 78, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(-22, 6)
    p.lineTo(22, 6)
    p.lineTo(10, 60)
    p.lineTo(-10, 60)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.line(-10, 56, -20, 44)
    c.line(10, 56, 20, 44)
    c.circle(0, 72, 12, stroke=1, fill=1)
    c.ellipse(-14, 94, 14, 100, stroke=1, fill=0)
    dot(c, -4, 73, 1.4)
    dot(c, 4, 73, 1.4)
    cheeks(c, [(-8, 68), (8, 68)], 2.6)
    p = c.beginPath()
    p.moveTo(-4, 66)
    p.curveTo(-2, 64, 2, 64, 4, 66)
    c.drawPath(p, stroke=1, fill=0)


def elf(c):
    c.ellipse(-18, 0, -2, 8, stroke=1, fill=1)
    c.ellipse(2, 0, 18, 8, stroke=1, fill=1)
    c.rect(-11, 4, 9, 18, stroke=1, fill=1)
    c.rect(2, 4, 9, 18, stroke=1, fill=1)
    c.roundRect(-16, 20, 32, 36, 8, stroke=1, fill=1)
    c.line(-16, 48, -26, 34)
    c.line(16, 48, 26, 34)
    c.circle(-26, 33, 3, stroke=1, fill=1)
    c.circle(26, 33, 3, stroke=1, fill=1)
    c.rect(-16, 28, 32, 5, stroke=1, fill=1)
    c.rect(-4, 27, 8, 7, stroke=1, fill=1)
    c.circle(0, 66, 13, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(-12, 68)
    p.lineTo(-24, 74)
    p.lineTo(-12, 62)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(12, 68)
    p.lineTo(24, 74)
    p.lineTo(12, 62)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    dot(c, -4, 68, 1.5)
    dot(c, 4, 68, 1.5)
    cheeks(c, [(-8, 64), (8, 64)], 2.6)
    p = c.beginPath()
    p.moveTo(-4, 62)
    p.curveTo(-2, 59, 2, 59, 4, 62)
    c.drawPath(p, stroke=1, fill=0)
    p = c.beginPath()
    p.moveTo(-15, 74)
    p.lineTo(10, 104)
    p.lineTo(16, 74)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.roundRect(-17, 70, 34, 8, 3, stroke=1, fill=1)
    c.circle(10, 104, 4, stroke=1, fill=1)

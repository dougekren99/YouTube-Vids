"""The 84 coloring pages, as (title, draw_fn) pairs."""
import math
from drawers import *  # noqa: F401,F403
from drawers_extra import *  # noqa: F401,F403
from scenes import *  # noqa: F401,F403
from reportlab.lib.colors import white


def _orn_ring(c):
    out = []
    for k in range(8):
        a = 2 * math.pi * k / 8
        out.append(put(c, ornament, 306 + 80 * math.cos(a), 396 + 80 * math.sin(a) - 24, 0.5))
    return out


def _border(c):
    pts = [(x, 668) for x in (90, 190, 290, 390, 490)]
    pts += [(x, 95) for x in (90, 190, 290, 390, 490)]
    pts += [(66, y) for y in (200, 330, 460, 590)]
    pts += [(546, y) for y in (200, 330, 460, 590)]
    for x, y in pts:
        put(c, snowflake, x, y, 0.7, r=44)
    put(c, snowflake, 306, 396, 2.2, r=44)


def _text_christmas(c):
    outline_text(c, 306, 330, "CHRISTMAS", 64)
    outline_text(c, 306, 450, "MERRY", 100)
    put(c, starshape, 110, 520, 2.0)
    put(c, starshape, 500, 520, 2.0)
    put(c, starshape, 150, 240, 1.4)
    put(c, starshape, 470, 240, 1.4)
    put(c, tree, 306, 96, 1.1)


def _text_joy(c):
    outline_text(c, 306, 470, "JOY", 130)
    outline_text(c, 306, 400, "to the", 44)
    outline_text(c, 306, 300, "WORLD", 78)
    put(c, snowflake, 110, 150, 1.0, r=44)
    put(c, snowflake, 500, 150, 1.0, r=44)
    put(c, snowflake, 110, 600, 0.8, r=44)
    put(c, snowflake, 500, 600, 0.8, r=44)


def _text_hohoho(c):
    outline_text(c, 306, 440, "Ho Ho Ho!", 80)
    put(c, santa, 306, 96, 2.4)


def _text_end(c):
    outline_text(c, 306, 470, "THE END", 84)
    outline_text(c, 306, 410, "Merry Christmas!", 34)
    put(c, tree, 306, 96, 1.8)


def _back_ground(c, y):
    ground(c, y)


PAGES = [
    ("Big Christmas Tree", lambda c: [ground(c, 96), put(c, tree, 306, 96, 3.0),
                                      put(c, present, 112, 96, 1.2), put(c, present, 492, 96, 1.0)]),
    ("Snowman Family", lambda c: [ground(c, 96), put(c, snowman, 220, 96, 2.2),
                                  put(c, snowman, 420, 96, 1.4), put(c, snowman, 530, 96, 0.9)]),
    ("Jolly Santa", lambda c: [ground(c, 96), put(c, santa, 306, 96, 3.0)]),
    ("Reindeer Friends", lambda c: [ground(c, 96), put(c, reindeer, 190, 96, 2.4),
                                    put(c, reindeer, 470, 96, 1.7, flip=True)]),
    ("Sleigh Ride", lambda c: [ground(c, 96), put(c, reindeer, 90, 96, 1.7),
                               put(c, sleigh, 330, 96, 2.2)]),
    ("Gift Pile", lambda c: [ground(c, 96), put(c, present, 120, 96, 1.5),
                             put(c, present, 290, 96, 2.0), put(c, present, 470, 96, 1.4),
                             put(c, present, 290, 190, 1.0)]),
    ("Shiny Ornaments", lambda c: [c.line(140, 740, 140, 700), put(c, ornament, 140, 700 - 176, 1.6),
                                   c.line(306, 740, 306, 700), put(c, ornament, 306, 700 - 264, 2.4),
                                   c.line(470, 740, 470, 700), put(c, ornament, 470, 700 - 209, 1.9),
                                   put(c, present, 160, 96, 1.1), put(c, present, 440, 96, 1.1)]),
    ("Jingle Bells", lambda c: [ground(c, 96), put(c, bell, 120, 96, 1.8),
                                put(c, bell, 306, 96, 2.2), put(c, bell, 492, 96, 1.8)]),
    ("Cozy Stocking", lambda c: [ground(c, 96), put(c, stocking, 240, 96, 2.8),
                                 put(c, candy, 440, 96, 2.2), put(c, present, 110, 96, 1.2)]),
    ("Candy Cane Lane", lambda c: [ground(c, 96), put(c, candy, 190, 96, 3.0),
                                   put(c, candy, 420, 96, 3.0, flip=True)]),
    ("Gingerbread Man", lambda c: [ground(c, 96), put(c, gingerbread, 306, 96, 3.2)]),
    ("Gingerbread Family", lambda c: [ground(c, 96), put(c, gingerbread, 240, 96, 2.6),
                                      put(c, gingerbread, 400, 96, 2.2), put(c, gingerbread, 524, 96, 1.3)]),
    ("Snowflake Mandala", lambda c: [put(c, snowflake, 306, 396, 3.6, r=44),
                                     put(c, snowflake, 100, 160, 1.2, r=30),
                                     put(c, snowflake, 520, 160, 1.2, r=30),
                                     put(c, snowflake, 110, 620, 1.2, r=30),
                                     put(c, snowflake, 515, 620, 1.2, r=30)]),
    ("Angel from Above", lambda c: [put(c, starshape, 110, 540, 1.6), put(c, starshape, 500, 560, 1.4),
                                    put(c, starshape, 150, 300, 1.1), put(c, starshape, 470, 300, 1.2),
                                    put(c, angel, 306, 96, 3.0)]),
    ("Elf Helper", lambda c: [ground(c, 96), put(c, elf, 306, 96, 3.2)]),
    ("Hot Cocoa Time", lambda c: [ground(c, 96), put(c, cocoa, 230, 96, 3.0), put(c, candy, 440, 96, 2.2)]),
    ("Glowing Candle", lambda c: [ground(c, 96), put(c, candle, 306, 96, 3.2),
                                  rays(c, 306, 370, 85, 115)]),
    ("Christmas Wreath", lambda c: [put(c, wreath, 306, 396, 3.4, r=44)]),
    ("Penguin in a Scarf", lambda c: [ground(c, 96), put(c, penguin, 306, 96, 3.6)]),
    ("Teddy Bear with Santa Hat", lambda c: [ground(c, 96), put(c, bear, 306, 96, 3.0, hat=True)]),
    ("Bunny with Scarf", lambda c: [ground(c, 96), put(c, bunny, 306, 96, 2.9)]),
    ("Owl on a Branch", lambda c: [c.line(60, 290, 552, 290), c.line(60, 302, 552, 302),
                                   put(c, holly, 120, 302, 1.6), put(c, holly, 500, 302, 1.6, flip=True),
                                   put(c, owl, 306, 302, 3.0)]),
    ("Kitty with Collar", lambda c: [ground(c, 96), put(c, cat, 306, 96, 3.2)]),
    ("Warm Mittens", lambda c: [put(c, mitten, 200, 96, 2.6), put(c, mitten, 410, 96, 2.6, flip=True),
                                put(c, starshape, 306, 380, 2.0)]),
    ("Star Cookies", lambda c: [put(c, starcookie, 160, 300, 2.4), put(c, starcookie, 440, 380, 2.0),
                                put(c, starcookie, 320, 120, 1.8)]),
    ("Igloo Home", lambda c: [ground(c, 96), put(c, igloo, 306, 96, 3.2),
                              put(c, snowman, 90, 96, 1.3), put(c, snowman, 530, 96, 1.1)]),
    ("Cottage in the Snow", lambda c: [ground(c, 96), put(c, tree, 110, 96, 1.7),
                                       put(c, cottage, 306, 96, 2.4), put(c, tree, 500, 96, 1.5)]),
    ("Gingerbread House", lambda c: [ground(c, 96), put(c, gbhouse, 260, 96, 2.5),
                                     put(c, gingerbread, 500, 96, 1.4)]),
    ("Lollipop Forest", lambda c: [ground(c, 96), put(c, lollipop, 150, 96, 2.4),
                                   put(c, lollipop, 306, 96, 3.0), put(c, lollipop, 460, 96, 2.2)]),
    ("Moon and Snowflakes", lambda c: [put(c, moon, 430, 560, 2.2), put(c, cloud, 150, 470, 1.5),
                                       flakes(c, 10, 30, 60, 552, 420, 720), ground(c, 96)]),
    ("Snowy Hill with Trees", lambda c: [ground(c, 200, 20), ground(c, 140, 15),
                                         put(c, tree, 130, 140, 2.0), put(c, tree, 330, 140, 2.6),
                                         put(c, tree, 490, 140, 1.8)]),
    ("Christmas Train", lambda c: [ground(c, 118), put(c, train, 180, 118, 1.8),
                                   put(c, cloud, 66, 300, 1.0), put(c, cloud, 96, 330, 0.8),
                                   put(c, boxcar, 380, 118, 1.8)]),
    ("Holly and Berries", lambda c: [put(c, holly, 220, 96, 3.0), put(c, holly, 400, 96, 3.0, flip=True),
                                     put(c, bow, 306, 120, 2.0)]),
    ("Garland Border", lambda c: [put(c, garland, 306, 650, 1.0, w=460),
                                  put(c, garland, 306, 150, 1.0, w=460),
                                  put(c, starshape, 306, 400, 6.0)]),
    ("Night Village", lambda c: [ground(c, 130), put(c, moon, 520, 600, 1.4),
                                 put(c, starshape, 100, 600, 1.2), put(c, starshape, 250, 520, 1.0),
                                 put(c, starshape, 380, 640, 1.3),
                                 put(c, cottage, 150, 130, 1.3), put(c, cottage, 320, 130, 1.7),
                                 put(c, cottage, 480, 130, 1.2)]),
    ("Christmas Morning", lambda c: [c.setFillColor(white), c.rect(60, 330, 492, 18, stroke=1, fill=1),
                                     put(c, stocking, 160, 348, 1.8), put(c, stocking, 450, 348, 1.8, flip=True),
                                     put(c, candle, 260, 348, 1.2), put(c, candle, 340, 348, 1.2),
                                     put(c, present, 160, 96, 1.4), put(c, present, 320, 96, 1.8),
                                     put(c, present, 470, 96, 1.2)]),
    ("Snowman and Penguin", lambda c: [ground(c, 96), put(c, snowman, 210, 96, 2.6),
                                       put(c, penguin, 420, 96, 2.6)]),
    ("Reindeer in the Snow", lambda c: [ground(c, 96), put(c, reindeer, 210, 96, 2.8),
                                        put(c, tree, 480, 96, 2.0)]),
    ("Santa in the Chimney", lambda c: [put(c, santa, 372, 290, 1.1), ground(c, 96),
                                        put(c, cottage, 306, 96, 2.4)]),
    ("Snow Globe", lambda c: [globe(c)]),
    ("Candy Shop", lambda c: [ground(c, 96), put(c, lollipop, 130, 96, 2.0),
                              put(c, candy, 300, 96, 2.6), put(c, lollipop, 480, 96, 2.0),
                              put(c, starcookie, 306, 400, 1.6)]),
    ("Twinkle Star", lambda c: [put(c, starshape, 306, 400, 12.0), twinkle(c)]),
    ("Cuddly Teddy", lambda c: [ground(c, 96), put(c, bear, 306, 96, 3.0)]),
    ("Bunny Friends", lambda c: [ground(c, 96), put(c, bunny, 210, 96, 2.6), put(c, bear, 430, 96, 2.0)]),
    ("Snowball Fight", lambda c: [ground(c, 96), put(c, snowman, 180, 96, 2.2, hat=False),
                                  put(c, snowman, 430, 96, 2.2, flip=True),
                                  put(c, snowball, 300, 260, 1.4), put(c, snowball, 250, 210, 1.0),
                                  put(c, snowball, 360, 300, 1.0)]),
    ("Ornament Wreath", lambda c: [put(c, wreath, 306, 396, 3.0, r=44), _orn_ring(c)]),
    ("Present Parade", lambda c: [ground(c, 96), put(c, present, 80, 96, 1.0), put(c, present, 190, 96, 1.4),
                                  put(c, present, 310, 96, 0.9), put(c, present, 420, 96, 1.3),
                                  put(c, present, 520, 96, 1.0)]),
    ("Snowman Solo", lambda c: [ground(c, 96), put(c, snowman, 306, 96, 3.2)]),
    ("Elf with Gift", lambda c: [ground(c, 96), put(c, elf, 200, 96, 2.8), put(c, present, 410, 96, 2.0)]),
    ("Angel and Tree", lambda c: [ground(c, 96), put(c, tree, 190, 96, 2.4), put(c, angel, 430, 96, 2.4)]),
    ("Gingerbread Cookies Tray", lambda c: [put(c, gingerbread, 160, 110, 2.3),
                                            put(c, gingerbread, 460, 110, 2.3, flip=True),
                                            put(c, starcookie, 306, 220, 1.8)]),
    ("Penguin Family", lambda c: [ground(c, 96), put(c, penguin, 190, 96, 2.8),
                                  put(c, penguin, 430, 96, 2.8, flip=True), put(c, penguin, 306, 96, 1.6)]),
    ("Owl Family", lambda c: [put(c, owl, 190, 96, 2.6), put(c, owl, 430, 96, 2.6, flip=True)]),
    ("Stocking Trio", lambda c: [ground(c, 96), put(c, stocking, 120, 96, 2.0),
                                 put(c, stocking, 300, 96, 2.4), put(c, stocking, 490, 96, 2.0, flip=True)]),
    ("Candle Trio", lambda c: [ground(c, 96), put(c, candle, 140, 96, 2.4),
                               put(c, candle, 306, 96, 3.0), put(c, candle, 472, 96, 2.4)]),
    ("Snowflake Border", lambda c: [_border(c)]),
    ("Falling Snowflakes", lambda c: [flakes(c, 40, 57)]),
    ("Winter Forest", lambda c: [ground(c, 96), put(c, tree, 90, 96, 1.1), put(c, tree, 190, 96, 2.0),
                                 put(c, tree, 300, 96, 1.6), put(c, tree, 420, 96, 2.4),
                                 put(c, tree, 520, 96, 1.3)]),
    ("Little Trees", lambda c: [ground(c, 96), put(c, tree, 130, 96, 2.0, tiers=2),
                                put(c, tree, 306, 96, 2.8), put(c, tree, 480, 96, 2.0, tiers=2)]),
    ("Mitten Family", lambda c: [put(c, mitten, 120, 96, 1.5), put(c, mitten, 306, 96, 2.2),
                                 put(c, mitten, 490, 96, 1.5, flip=True)]),
    ("Tree Topper Star", lambda c: [put(c, tree, 306, 96, 3.2, star_top=False),
                                    put(c, starshape, 306, 470, 5.5)]),
    ("Cardinal on Holly", lambda c: [put(c, holly, 300, 180, 3.0), put(c, cardinal, 280, 250, 2.6)]),
    ("Sack of Toys", lambda c: [ground(c, 96), put(c, sack, 240, 96, 3.0),
                                put(c, candy, 262, 276, 1.2), put(c, present, 430, 96, 1.6)]),
    ("Santa Delivers", lambda c: [ground(c, 96), put(c, santa, 190, 96, 2.6), put(c, sack, 420, 96, 2.6)]),
    ("Hot Cocoa Duo", lambda c: [ground(c, 96), put(c, cocoa, 200, 96, 2.9),
                                 put(c, cocoa, 420, 96, 2.9, flip=True)]),
    ("Advent Candles", lambda c: [put(c, wreath, 306, 520, 2.4, r=44), put(c, candle, 150, 96, 2.2),
                                  put(c, candle, 306, 96, 2.2), put(c, candle, 462, 96, 2.2)]),
    ("Cottage Door Wreath", lambda c: [ground(c, 96), put(c, cottage, 306, 96, 2.6),
                                       put(c, wreath, 306, 96 + 15 * 2.6, 0.55, r=44)]),
    ("Gingerbread Village", lambda c: [ground(c, 96), put(c, gbhouse, 180, 96, 2.0),
                                       put(c, gbhouse, 430, 96, 2.0, flip=True)]),
    ("Penguin with Present", lambda c: [ground(c, 96), put(c, penguin, 240, 96, 3.2),
                                        put(c, present, 430, 96, 2.0)]),
    ("Winter Friends Gang", lambda c: [ground(c, 96), put(c, snowman, 90, 96, 1.4),
                                       put(c, penguin, 200, 96, 1.5), put(c, bear, 330, 96, 1.5),
                                       put(c, bunny, 470, 96, 1.5)]),
    ("Owl with Bow", lambda c: [ground(c, 96), put(c, owl, 306, 96, 3.2), put(c, bow, 306, 294, 2.0)]),
    ("Gift Train", lambda c: [ground(c, 118), put(c, train, 180, 118, 1.8),
                              put(c, boxcar, 330, 118, 1.8), put(c, boxcar, 480, 118, 1.8)]),
    ("Merry Christmas", lambda c: [_text_christmas(c)]),
    ("Joy to the World", lambda c: [_text_joy(c)]),
    ("Ho Ho Ho", lambda c: [_text_hohoho(c)]),
    ("Reindeer Trio", lambda c: [ground(c, 96), put(c, reindeer, 110, 96, 1.4),
                                 put(c, reindeer, 300, 96, 1.8), put(c, reindeer, 480, 96, 1.4, flip=True)]),
    ("String of Lights", lambda c: [put(c, garland, 306, 700, 1.0, w=470),
                                    put(c, garland, 306, 520, 1.0, w=470),
                                    put(c, garland, 306, 340, 1.0, w=470),
                                    put(c, garland, 306, 160, 1.0, w=470)]),
    ("Gingerbread and Cocoa", lambda c: [ground(c, 96), put(c, gingerbread, 180, 96, 2.4),
                                         put(c, cocoa, 430, 96, 2.4)]),
    ("Crescent Moon Night", lambda c: [ground(c, 130), put(c, moon, 450, 560, 2.8),
                                       put(c, cloud, 140, 520, 1.6), put(c, cloud, 330, 600, 1.2),
                                       put(c, starshape, 300, 380, 1.2), put(c, starshape, 80, 350, 1.2),
                                       put(c, starshape, 540, 340, 1.0),
                                       put(c, cottage, 200, 130, 1.6), put(c, tree, 440, 130, 2.0)]),
    ("Snow Day", lambda c: [flakes(c, 25, 80, 90, 540, 150, 700), put(c, cloud, 200, 560, 2.4),
                            ground(c, 96), put(c, snowman, 330, 96, 2.2)]),
    ("Gingerbread Boy Running", lambda c: [ground(c, 96), put(c, gingerbread, 330, 96, 2.9),
                                           c.line(120, 280, 190, 280), c.line(90, 250, 180, 250),
                                           c.line(130, 220, 200, 220)]),
    ("Snowman and Mug", lambda c: [ground(c, 96), put(c, snowman, 200, 96, 2.6, hat=False),
                                   put(c, cocoa, 430, 96, 2.2)]),
    ("Penguin on Ice", lambda c: [ground(c, 96), put(c, penguin, 306, 96, 3.6),
                                  c.line(430, 120, 470, 150), c.line(470, 150, 500, 140)]),
    ("The End", lambda c: [_text_end(c)]),
]

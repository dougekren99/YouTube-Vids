# Christmas Coloring Book

A printable PDF coloring book: a cover, a contents page, 84 Christmas
line-art pages (each with a Name line), and a back page. All art is
generated with Python and reportlab.

## Build

```bash
pip install -r requirements.txt
python3 build.py
```

This writes `christmas-coloring-book.pdf` in this folder.

## Files

- `build.py` - cover, contents, back page, and PDF assembly
- `pages.py` - the list of 84 page titles and their layouts
- `drawers.py` / `drawers_extra.py` - line-art drawing functions (characters, trees, food, animals)
- `scenes.py` - buildings, sky, ground, text, and page frame helpers

To add a page, write a drawing function and append `("Title", lambda c: [...])`
to `PAGES` in `pages.py`. Use `put(c, fn, x, y, scale)` to place drawings.

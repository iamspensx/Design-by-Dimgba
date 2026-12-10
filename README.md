# Design by Dimgba

One-page portfolio for Design by Dimgba. Plain HTML, hosted free on GitHub Pages.
It asks search engines not to list it (`noindex` and `robots.txt`), so only people you send the link to will find it.

## Add new work
1. Put the image in `work/` as two files: `name.jpg` (up to 2000px) and `name-t.jpg` (900px wide thumbnail).
   `tools/prepare-images.py` makes both from a folder of originals. Videos go in as `name.mp4` plus a `name-t.jpg` still.
2. Add a line to the `WORKS` list near the top of the script in `index.html`:
   `{ src: "work/name.jpg", title: "Client or project", w: 1080, h: 1350 },`
   Lines higher in the list show earlier on the page.

Text, prices, services and contact links are in the `SITE` block just above `WORKS`.

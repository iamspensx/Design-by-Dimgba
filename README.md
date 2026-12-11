# Design by Dimgba

One-page portfolio for Design by Dimgba, hosted free on GitHub Pages.
It asks search engines not to list it (`noindex` and `robots.txt`), so only people you send the link to find it.

- Main site, with pricing: `https://iamspensx.github.io/Design-by-Dimgba/`
- Portfolio version, no pricing (for job and freelance applications): `https://iamspensx.github.io/Design-by-Dimgba/portfolio/`

## Editing the site yourself (no code)

1. Go to https://app.pagescms.org and sign in with GitHub.
2. The first time, install the Pages CMS app on this repository when it asks, then open **Design-by-Dimgba**.
3. You'll see three sections:
   - **Work feed**: add, remove, reorder or replace pieces. Upload a JPG, PNG or MP4 and give it a caption. The top of the list shows first.
   - **Testimonials**: quote, client name, role and an optional photo.
   - **Site text, prices and contacts**: the numbers under the name, the scrolling line, pricing plans, services and contact links.
4. Click **Save**. About a minute later the site updates.

You don't need to resize anything. After each save, a GitHub Action (`.github/workflows/tidy-content.yml`) shrinks new uploads to web size, makes the small preview and fills in the width and height.

## Where things live

- `content/works.json`, `content/testimonials.json`, `content/site.json`: everything the page shows.
- `work/`: the images and videos.
- `index.html`: the page itself. `portfolio/index.html` loads the same page with pricing hidden.

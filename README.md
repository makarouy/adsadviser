# Ads Adviser — adsadviser.com

Static website (Khmer / English) for Ads Adviser.

## Folders
- `site/` — the built website. This is what goes live in `public_html` (includes `.htaccess`, `sitemap.xml`, `robots.txt`).
- `project/` — page designs (`*.dc.html`) used to build the site.
- `gen/` — Python scripts that generate the pages (`plans.py`, `hc.py`, `pages.py`, `legal.py`, `nf.py`, `common.py`).
- `build/` — `build.py` turns `project/` into `site/`.
- `seo/` — head tags, sitemap and schema.
- `assets/`, `favicon/`, `og/`, `gbp/` — images and icons.

## Rebuild
```
python3 gen/plans.py   # (and the other gen/*.py when their text changes)
python3 build/build.py # writes site/
```

## Deploy to cPanel
`.cpanel.yml` copies `site/` into `~/public_html/`.
In cPanel → Git™ Version Control: clone this repo, then on the repo's **Pull or Deploy** tab press
**Update from Remote**, then **Deploy HEAD Commit**.

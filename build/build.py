import os, re, json, shutil, subprocess
ROOT = '/home/claude/adsadviser'
SITE = ROOT + '/site'
shutil.rmtree(SITE, ignore_errors=True)
os.makedirs(SITE + '/assets', exist_ok=True)

# ---- runtime (morphdom + dc-lite)
morph = open('/tmp/npmw/node_modules/morphdom/dist/morphdom-umd.min.js').read()
lite = open(ROOT + '/build/dc-lite.src.js').read()
open(SITE + '/assets/dc-lite.js', 'w').write('/*! morphdom v2.7.8 | MIT License | github.com/patrick-steele-idem/morphdom */\n' + morph + '\n' + lite)

# ---- assets
shutil.copy(ROOT + '/assets/logo-mark.png', SITE + '/assets/logo-mark.png')
shutil.copy(ROOT + '/assets/logo-full.png', SITE + '/assets/logo-full.png')
shutil.copy(ROOT + '/assets/grain.png', SITE + '/assets/grain.png')
for f in ['favicon.ico', 'favicon-16.png', 'favicon-32.png', 'favicon-192.png', 'favicon-512.png', 'apple-touch-icon.png', 'og-image.jpg', 'robots.txt', 'sitemap.xml', 'site.webmanifest']:
    shutil.copy(ROOT + '/seo/' + f, SITE + '/' + f)
BLOBS = {'/_blob/ad8a308552fde84e90245dbebd634c7b': '/assets/logo-mark.png',
         '/_blob/e13de374071622b6c7edadb4ab60dc0d': '/assets/logo-full.png',
         '/_blob/c9f98f9a326c00fc1092cf93f2219611': '/assets/grain.png'}
LINKS = {'Main.dc.html': '/', 'Services.dc.html': '/services', 'About.dc.html': '/about', 'Contact.dc.html': '/contact',
         'Privacy.dc.html': '/privacy', 'Terms.dc.html': '/terms', 'Refund.dc.html': '/refund', 'HelpCenter.dc.html': '/help-center',
         'NotFound.dc.html': '/404'}

# ---- SEO head sections
seo = open(ROOT + '/seo/head-tags-all-pages.html').read()
SEC = {}
parts = re.split(r'<!-- ===== (\S+) ===== -->', seo)
for i in range(1, len(parts), 2):
    SEC[parts[i]] = parts[i + 1].strip()

PAGES = [('Main.dc.html', '/', 'index.html'), ('Services.dc.html', '/services', 'services.html'), ('About.dc.html', '/about', 'about.html'),
         ('Contact.dc.html', '/contact', 'contact.html'), ('Privacy.dc.html', '/privacy', 'privacy.html'), ('Terms.dc.html', '/terms', 'terms.html'),
         ('Refund.dc.html', '/refund', 'refund.html'), ('HelpCenter.dc.html', '/help-center', 'help-center.html'), ('NotFound.dc.html', None, '404.html')]

def fix(s):
    for k, v in BLOBS.items(): s = s.replace(k, v)
    def lk(m):
        f, anchor = m.group(1), m.group(2) or ''
        base = LINKS[f]
        if anchor and base == '/': return 'href="/' + anchor + '"'
        return 'href="' + base + anchor + '"'
    s = re.sub(r'href="([A-Za-z]+\.dc\.html)(#[^"]*)?"', lk, s)
    return s

for src, path, out in PAGES:
    m = open(ROOT + '/project/' + src).read()
    a, b = m.find('<x-dc>') + 6, m.find('</x-dc>')
    xdc = m[a:b]
    h1, h2 = xdc.find('<helmet>'), xdc.find('</helmet>')
    helmet = xdc[h1 + 8:h2] if h1 > -1 else ''
    tpl = (xdc[:h1] + xdc[h2 + 9:]) if h1 > -1 else xdc
    sm = re.search(r'<script type="text/x-dc"[^>]*data-props=\'([^\']*)\'[^>]*>(.*?)</script>', m, re.S)
    props_def, code = json.loads(sm.group(1)), sm.group(2)
    defaults = {k: v.get('default') for k, v in props_def.items() if not k.startswith('$') and isinstance(v, dict)}
    title = re.search(r'<title>(.*?)</title>', m, re.S).group(1)
    if path and path in SEC:
        head = SEC[path]
        en = re.search(r'<!-- <title>(.*?)</title> -->', head)
        en_d = re.search(r'<!-- <meta name="description" content="(.*?)"> -->', head)
    else:
        head = '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>' + title + '</title>\n<meta name="robots" content="noindex">'
        en = en_d = None
    langjs = '<script>(function(){try{var q=new URLSearchParams(location.search).get("lang");if(q==="en"){document.documentElement.lang="en";' + \
        ('document.title=' + json.dumps(en.group(1)) + ';' if en else '') + \
        ('var d=document.querySelector(\'meta[name="description"]\');if(d)d.setAttribute("content",' + json.dumps(en_d.group(1)) + ');' if en_d else '') + \
        '}window.__DC_LANG=(q==="en"||q==="km")?q:"auto";var th=new URLSearchParams(location.search).get("theme");window.__DC_THEME=(th==="light"||th==="dark")?th:"";}catch(e){window.__DC_LANG="auto";}})();</script>'
    icons = '<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">'
    if 'rel="icon"' in head: icons = ''
    props = dict(defaults)
    html = ('<!doctype html>\n<html lang="km">\n<head>\n' + head + '\n' + icons + '\n' + langjs + '\n' + fix(helmet).strip() +
            '\n<style>#dc-root{min-height:100vh}</style>\n</head>\n<body>\n<div id="dc-root"></div>\n<template id="dc-tpl">' + fix(tpl) + '</template>\n'
            '<script src="/assets/dc-lite.js"></script>\n<script>\n' + code.strip() + '\n;(function(){var p=' + json.dumps(props) +
            ';if(window.__DC_LANG&&window.__DC_LANG!=="auto"&&("startLanguage" in p))p.startLanguage=window.__DC_LANG;if(window.__DC_THEME&&("startTheme" in p))p.startTheme=window.__DC_THEME;DCLite.start(Component,p);})();\n</script>\n</body>\n</html>\n')
    open(SITE + '/' + out, 'w').write(html)
    print('built', out, len(html))

# ---- help center article pages (static)
subprocess.run(['python3', ROOT + '/gen/hc_export.py'], check=True)
os.makedirs(SITE + '/help-center', exist_ok=True)
for d in os.listdir(ROOT + '/export/help-center'):
    p = ROOT + '/export/help-center/' + d
    if os.path.isdir(p): shutil.copy(p + '/index.html', SITE + '/help-center/' + d + '.html')

# ---- .htaccess for cPanel (Apache)
open(SITE + '/.htaccess', 'w').write('''# Ads Adviser — Apache / cPanel config
Options -Indexes
DirectoryIndex index.html
DirectorySlash Off
ErrorDocument 404 /404.html

<IfModule mod_rewrite.c>
RewriteEngine On
# Force HTTPS
RewriteCond %{HTTPS} !=on
RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
# Force non-www
RewriteCond %{HTTP_HOST} ^www\\.(.+)$ [NC]
RewriteRule ^ https://%1%{REQUEST_URI} [L,R=301]
# Remove trailing slash (except root)
RewriteCond %{REQUEST_URI} !^/$
RewriteRule ^(.+)/$ /$1 [L,R=301]
# Removed page -> home
RewriteRule ^monthly-plans(\.html)?$ / [L,R=301]
# Clean URLs: /services -> services.html, /help-center/slug -> help-center/slug.html
RewriteCond %{REQUEST_FILENAME}.html -f
RewriteRule ^(.+)$ $1.html [L]
# Old .html URLs -> clean
RewriteCond %{THE_REQUEST} \\s/([^.\\s?]+)\\.html[\\s?]
RewriteRule ^ /%1 [L,R=301]
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml text/xml application/xml
</IfModule>

<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/png "access plus 1 year"
ExpiresByType image/webp "access plus 1 year"
ExpiresByType image/jpeg "access plus 1 year"
ExpiresByType image/x-icon "access plus 1 year"
ExpiresByType application/javascript "access plus 1 year"
ExpiresByType text/javascript "access plus 1 year"
ExpiresByType text/css "access plus 1 year"
ExpiresByType text/html "access plus 0 seconds"
</IfModule>

<IfModule mod_headers.c>
Header set X-Content-Type-Options "nosniff"
Header set Referrer-Policy "strict-origin-when-cross-origin"
Header set X-Frame-Options "SAMEORIGIN"
</IfModule>
''')
shutil.copy(ROOT + '/build/README-cPanel.txt', SITE + '/README-cPanel.txt')
# verification files etc. that must sit at the site root
for f in os.listdir(ROOT + '/static'):
    shutil.copy(ROOT + '/static/' + f, SITE + '/' + f)

# ---- performance: webp images, intrinsic sizes, non-blocking fonts, versioned runtime, <main>, prerender
from PIL import Image
import hashlib, http.server, threading, functools
def webp(src, out, w, q):
    im = Image.open(ROOT + '/assets/' + src); h = round(im.height * w / im.width)
    im.resize((w, h), Image.LANCZOS).save(SITE + '/assets/' + out, 'WEBP', quality=q, method=6)
    return w, h
MK_S = webp('logo-mark.png', 'logo-mark-240.webp', 240, 82)
MK_L = webp('logo-mark.png', 'logo-mark-600.webp', 600, 50)
LF = webp('logo-full.png', 'logo-full-440.webp', 440, 82)
Image.open(ROOT + '/assets/grain.png').save(SITE + '/assets/grain.webp', 'WEBP', quality=70, method=6)
dv = hashlib.md5(open(SITE + '/assets/dc-lite.js', 'rb').read()).hexdigest()[:8]
FONT_RE = re.compile(r'<link href="(https://fonts\.googleapis\.com/css2[^"]*)" rel="stylesheet">')
def perf(h):
    def img(m):
        t = m.group(0)
        if 'width=' in t: return t
        if '/assets/logo-mark.png' in t:
            big = re.search(r'width:\s*1[0-9]{3}px', t)
            w, hh = MK_L if big else MK_S
            t = t.replace('/assets/logo-mark.png', '/assets/logo-mark-600.webp' if big else '/assets/logo-mark-240.webp')
        elif '/assets/logo-full.png' in t:
            w, hh = LF; t = t.replace('/assets/logo-full.png', '/assets/logo-full-440.webp')
        else: return t
        if 'style="' in t and 'height:' not in t: t = t.replace('style="', 'style="height:auto;', 1)
        return t.replace('<img ', '<img width="%d" height="%d" ' % (w, hh), 1)
    h = re.sub(r'<img\b[^>]*>', img, h)
    h = h.replace('/assets/grain.png', '/assets/grain.webp')
    h = FONT_RE.sub(lambda m: '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="preload" as="style" href="%s" onload="this.onload=null;this.rel=\'stylesheet\'">\n<noscript><link rel="stylesheet" href="%s"></noscript>' % (m.group(1), m.group(1)), h)
    h = h.replace('<script src="/assets/dc-lite.js">', '<script src="/assets/dc-lite.js?v=' + dv + '">')
    h = h.replace('<div id="dc-root"></div>', '<main id="dc-root"></main>')
    if '/assets/logo-mark-600.webp' in h and 'rel="preload" as="image"' not in h:
        h = h.replace('</head>', '<link rel="preload" as="image" href="/assets/logo-mark-600.webp" fetchpriority="high">\n</head>', 1)
    return h
for dp, dn, fn in os.walk(SITE):
    for f in fn:
        if f.endswith('.html'):
            fp = os.path.join(dp, f); h = perf(open(fp, encoding='utf-8').read()); open(fp, 'w', encoding='utf-8').write(h)

# prerender: tested and slower on this host (no gzip doubles the HTML), so it is off
PRERENDER = False
from playwright.sync_api import sync_playwright
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8899), functools.partial(http.server.SimpleHTTPRequestHandler, directory=SITE))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as pw:
  if PRERENDER:
    br = pw.chromium.launch()
    ctx = br.new_context(locale='km-KH', timezone_id='Asia/Phnom_Penh', viewport={'width': 412, 'height': 900})
    ctx.route(re.compile(r'^https?://(?!127\.0\.0\.1)'), lambda r: r.abort())
    for src, path, out in PAGES:
        pg = ctx.new_page(); pg.goto('http://127.0.0.1:8899/' + out); pg.wait_for_timeout(400)
        inner = pg.evaluate("document.getElementById('dc-root').innerHTML")
        pg.close()
        fp = SITE + '/' + out; h = open(fp, encoding='utf-8').read()
        assert h.count('<main id="dc-root"></main>') == 1
        open(fp, 'w', encoding='utf-8').write(h.replace('<main id="dc-root"></main>', '<main id="dc-root">' + inner + '</main>'))
        print('prerendered', out, len(inner))
    br.close()
srv.shutdown()

# ---- Google Analytics (GA4) on every page
GA_ID = 'G-T76NX7FMB7'
GA = ('<script async src="https://www.googletagmanager.com/gtag/js?id=' + GA_ID + '"></script>\n'
      '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());gtag("config","' + GA_ID + '");</script>\n')
for dp, dn, fn in os.walk(SITE):
    for f in fn:
        if f.endswith('.html'):
            fp = os.path.join(dp, f); h = open(fp, encoding='utf-8').read()
            if 'googletagmanager.com/gtag' not in h and '</head>' in h:
                open(fp, 'w', encoding='utf-8').write(h.replace('</head>', GA + '</head>', 1))
print('done')

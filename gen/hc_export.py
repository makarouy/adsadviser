import json, os, html, shutil
A=json.load(open('/home/claude/adsadviser/gen/hc_articles.json'))
OUT='/home/claude/adsadviser/export'; shutil.rmtree(OUT,ignore_errors=True)
SITE='https://adsadviser.com'
PL={'facebook':'Facebook','instagram':'Instagram','tiktok':'TikTok'}
TP={'page':('Pages & accounts','Page និងអាខោន'),'security':('Security','សុវត្ថិភាព'),'ads':('Ads','Ads')}
e=html.escape
CSS='''*{box-sizing:border-box}body{margin:0;background:#05070D;color:#EEF0F4;font:16px/1.75 Inter,'Kantumruy Pro',sans-serif}a{color:#6AA8FF;text-decoration:none}a:hover{color:#C9DDFF}
.wrap{max-width:820px;margin:0 auto;padding:0 22px}.top{position:sticky;top:0;z-index:5;background:rgba(5,7,13,.86);backdrop-filter:blur(14px);border-bottom:1px solid rgba(255,255,255,.08)}
.top .in{max-width:1180px;margin:0 auto;padding:14px 22px;display:flex;align-items:center;justify-content:space-between;gap:14px}.brand{font:700 16px 'Space Grotesk';letter-spacing:.2em;color:#EEF0F4}
nav a{color:#A3A9B6;margin-left:18px;font-size:15px}.lang a{display:inline-block;padding:6px 12px;border-radius:9px;border:1px solid rgba(255,255,255,.14);margin-left:6px;color:#C8CCD5;font-size:14px}.lang a.on{background:#EEF0F4;color:#0A0D14}
.crumb{font-size:13px;color:#7E8594;margin:34px 0 0}.crumb a{color:#A3A9B6}.eye{margin:22px 0 0;font:600 12px 'JetBrains Mono',monospace;letter-spacing:.14em;color:#6AA8FF;text-transform:uppercase}
h1{margin:10px 0 0;font:700 clamp(28px,4.6vw,42px)/1.3 'Space Grotesk','Kantumruy Pro'}.lead{margin:14px 0 0;font-size:18px;color:#A3A9B6}hr{border:0;height:1px;background:rgba(255,255,255,.08);margin:28px 0}
h2{margin:34px 0 14px;font:600 22px/1.45 'Space Grotesk','Kantumruy Pro'}p{color:#C8CCD5;font-size:17px;line-height:1.85;margin:0 0 16px}
ol.steps{list-style:none;padding:0;margin:0 0 18px;counter-reset:s}ol.steps li{counter-increment:s;display:flex;gap:14px;padding:14px 16px;margin:0 0 10px;border-radius:14px;border:1px solid rgba(255,255,255,.07);background:rgba(255,255,255,.025);color:#D5D9E1}
ol.steps li:before{content:counter(s);flex:none;width:28px;height:28px;border-radius:50%;border:1px solid rgba(90,150,255,.45);color:#6AA8FF;font:600 13px 'JetBrains Mono',monospace;display:flex;align-items:center;justify-content:center}
ul.chk{padding-left:20px;margin:0 0 18px;color:#D5D9E1}ul.chk li{margin:0 0 8px}.tip,.warn{padding:16px 18px;border-radius:14px;margin:0 0 16px;color:#D5D9E1;font-size:15px}.tip{border:1px solid rgba(90,150,255,.3);background:rgba(90,150,255,.07)}.warn{border:1px solid rgba(255,120,95,.35);background:rgba(255,120,95,.07)}
.cta{margin:40px 0 0;border-radius:22px;padding:30px;text-align:center;border:1px solid rgba(90,150,255,.25);background:radial-gradient(ellipse at 50% 120%,rgba(90,150,255,.25),transparent 60%),#070A13}.btn{display:inline-block;margin-top:16px;padding:13px 24px;border-radius:13px;font-weight:600;background:linear-gradient(110deg,#C9CDD5 15%,#FFF 45%,#E6E8EC 55%,#B6BBC5 85%);color:#0A0D14}
.rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:14px 0 0}.card{display:block;padding:18px;border-radius:16px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.03);color:#EEF0F4}.card small{display:block;color:#6AA8FF;font:600 11px 'JetBrains Mono',monospace;letter-spacing:.12em;text-transform:uppercase;margin-bottom:6px}
.disc{font-size:13px;color:#7E8594;margin:24px 0 0}footer{margin:60px 0 0;border-top:1px solid rgba(255,255,255,.08);padding:26px 22px;text-align:center;font-size:13px;color:#7E8594}footer a{color:#A3A9B6;margin:0 9px}
[data-l]{display:none}html[lang=km] [data-l=km],html[lang=en] [data-l=en]{display:revert}'''
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Inter:wght@400;600&family=Kantumruy+Pro:wght@400;600;700&family=JetBrains+Mono:wght@600&display=swap" rel="stylesheet">'
LANGJS="<script>(function(){var q=new URLSearchParams(location.search).get('lang');var l=q==='en'?'en':'km';document.documentElement.lang=l;document.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('.lang a').forEach(function(a){a.classList.toggle('on',a.dataset.v===l)})})})();</script>"
def bi(k,en,tag='span'): return f'<{tag} data-l="km">{k}</{tag}><{tag} data-l="en">{en}</{tag}>'
def header(path):
    return f'''<header class="top"><div class="in"><a class="brand" href="/">ADS ADVISER</a><nav>{bi('<a href="/">ទំព័រដើម</a><a href="/services">សេវាកម្ម</a><a href="/help-center">ជំនួយ</a><a href="/contact">ទំនាក់ទំនង</a>','<a href="/">Home</a><a href="/services">Services</a><a href="/help-center">Help Center</a><a href="/contact">Contact</a>')}</nav><span class="lang"><a data-v="km" href="{path}?lang=km">ខ្មែរ</a><a data-v="en" href="{path}?lang=en">EN</a></span></div></header>'''
FOOT='<footer><a href="/about">About</a><a href="/privacy">Privacy</a><a href="/terms">Terms</a><a href="/refund">Refund</a><div style="margin-top:10px">© 2026 Ads Adviser · Phnom Penh, Cambodia · <a href="mailto:support@adsadviser.com">support@adsadviser.com</a></div></footer>'
def head(title_km,title_en,desc_km,desc_en,path,extra=''):
    url=SITE+path
    return f'''<!doctype html><html lang="km"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title_km)} | Ads Adviser</title><meta name="description" content="{e(desc_km)}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="km" href="{url}?lang=km"><link rel="alternate" hreflang="en" href="{url}?lang=en"><link rel="alternate" hreflang="x-default" href="{url}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Ads Adviser"><meta property="og:url" content="{url}"><meta property="og:title" content="{e(title_km)} | Ads Adviser"><meta property="og:description" content="{e(desc_km)}"><meta property="og:image" content="{SITE}/og-image.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico"><meta name="theme-color" content="#05070D">{FONTS}<style>{CSS}</style>{LANGJS}
<script>if(new URLSearchParams(location.search).get('lang')==='en'){{document.title={json.dumps(title_en+' | Ads Adviser')};}}</script>{extra}</head><body>'''
def block(b):
    t=b['t']
    if t in('steps','list'):
        cls='steps' if t=='steps' else 'chk'; tag='ol' if t=='steps' else 'ul'
        return f'<{tag} class="{cls}" data-l="km">'+''.join(f'<li><span>{e(x)}</span></li>' for x in b['km'])+f'</{tag}><{tag} class="{cls}" data-l="en">'+''.join(f'<li><span>{e(x)}</span></li>' for x in b['en'])+f'</{tag}>'
    k,en=e(b['km']),e(b['en'])
    if t=='h': return bi(k,en,'h2')
    if t=='p': return bi(k,en,'p')
    return f'<div class="{t}" data-l="km">{k}</div><div class="{t}" data-l="en">{en}</div>'
urls=[]
for a in A:
    path=f"/help-center/{a['slug']}"; urls.append(path)
    ld=[{"@context":"https://schema.org","@type":"Article","headline":a['en'],"inLanguage":["km","en"],"description":a['sen'],"author":{"@type":"Organization","name":"Ads Adviser"},"publisher":{"@type":"Organization","name":"Ads Adviser","logo":{"@type":"ImageObject","url":SITE+"/favicon-512.png"}},"datePublished":"2026-12-08","dateModified":"2026-12-08","mainEntityOfPage":SITE+path},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"},{"@type":"ListItem","position":2,"name":"Help Center","item":SITE+"/help-center"},{"@type":"ListItem","position":3,"name":a['en'],"item":SITE+path}]}]
    extra=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld)
    rel=[x for x in A if x['plat']==a['plat'] and x['id']!=a['id']][:3]
    te,tk=TP[a['cat']]
    body=header(path)+f'''<main class="wrap"><p class="crumb"><a href="/">{bi('ទំព័រដើម','Home')}</a> › <a href="/help-center">{bi('ជំនួយ','Help Center')}</a> › {PL[a['plat']]}</p>
<p class="eye">{PL[a['plat']]} · {bi(tk,te)} · {bi('អាន '+str(a['mins'])+' នាទី',str(a['mins'])+' min read')}</p>
{bi(e(a['km']),e(a['en']),'h1')}{bi(e(a['skm']),e(a['sen']),'p').replace('<p ','<p class="lead" ')}<hr>
'''+''.join(block(b) for b in a['b'])+f'''
<div class="cta">{bi('<b style="font-size:21px">នៅតែមិនទាន់ដោះស្រាយបាន? យើងជួយបាន។</b><p style="margin:8px 0 0">ផ្ញើករណីរបស់អ្នកមក Telegram។ យើងនឹងពិនិត្យ ហើយឆ្លើយតបជាមួយជំហានបន្ទាប់ច្បាស់លាស់។</p>','<b style="font-size:21px">Still stuck? We can handle it for you.</b><p style="margin:8px 0 0">Send us your case on Telegram. We’ll review it and reply with clear next steps.</p>','div')}<a class="btn" href="https://t.me/adssupportz">{bi('ឆាតតាម Telegram','Chat on Telegram')}</a></div>
<h2>{bi('អត្ថបទពាក់ព័ន្ធ','Related guides')}</h2><div class="rel">'''+''.join(f'<a class="card" href="/help-center/{r["slug"]}"><small>{PL[r["plat"]]}</small>{bi(e(r["km"]),e(r["en"]))}</a>' for r in rel)+f'''</div>
<p class="disc">{bi('ម៉ឺនុយ និងគោលការណ៍របស់ Platform អាចផ្លាស់ប្តូរជាយូរៗម្តង។ សូមធ្វើតាមការណែនាំចុងក្រោយ ដែលបង្ហាញក្នុងអាខោនរបស់អ្នក។','Platform menus and policies change from time to time. Always follow the latest instructions shown in your account.')}</p></main>'''+FOOT+'</body></html>'
    os.makedirs(OUT+path,exist_ok=True)
    open(OUT+path+'/index.html','w').write(head(a['km'],a['en'],a['skm'],a['sen'],path,extra)+body)
# index
path='/help-center'
groups=''
for pk,pn in PL.items():
    items=[x for x in A if x['plat']==pk]
    groups+=f'<h2>{pn}</h2><div class="rel">'+''.join(f'<a class="card" href="/help-center/{x["slug"]}"><small>{bi(*TP[x["cat"]][::-1])}</small>{bi(e(x["km"]),e(x["en"]))}</a>' for x in items)+'</div>'
ld={"@context":"https://schema.org","@type":"CollectionPage","name":"Ads Adviser Help Center","url":SITE+path,"hasPart":[{"@type":"Article","headline":x['en'],"url":SITE+'/help-center/'+x['slug']} for x in A]}
idx=head('មជ្ឈមណ្ឌលជំនួយ','Help Center','ការណែនាំជាជំហានៗ សម្រាប់ Facebook, Instagram និង TikTok៖ ទាញអាខោនមកវិញ ដោះស្រាយ Ads ត្រូវ Reject និងការពារ Page។','Step-by-step guides for Facebook, Instagram and TikTok.',path,f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>').replace('content="article"','content="website"')+header(path)+f'''<main class="wrap" style="max-width:1100px"><p class="eye" style="margin-top:44px">// HELP CENTER</p>{bi('ការណែនាំសម្រាប់ Page អាខោន និង Ads របស់អ្នក','Guides for your Page, account and ads','h1')}{bi('ការណែនាំជាជំហានៗ សម្រាប់ Facebook, Instagram និង TikTok ពីក្រុមការងារ Ads Adviser។','Practical, step-by-step guides for Facebook, Instagram and TikTok from the Ads Adviser team.','p').replace('<p ','<p class="lead" ')}{groups}</main>'''+FOOT+'</body></html>'
os.makedirs(OUT+path,exist_ok=True); open(OUT+path+'/index.html','w').write(idx)
json.dump(urls,open('/home/claude/adsadviser/gen/hc_urls.json','w'))
print(len(urls),'pages')

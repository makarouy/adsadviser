import sys, json; sys.path.insert(0,'/home/claude/adsadviser/gen')
from common import *
SILVER='background:linear-gradient(110deg,#C9CDD5 15%,#FFFFFF 45%,#E6E8EC 55%,#B6BBC5 85%);color:#0A0D14'
CARD='border:1px solid rgba(255,255,255,.08);border-radius:22px;background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.012));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)'
CK='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#6AA8FF" stroke-width="2.4" stroke-linecap="round" aria-hidden="true" style="flex:none;margin-top:5px"><path d="M5 12l5 5L20 7"></path></svg>'
MONO="font-family:'JetBrains Mono',monospace"
HF="font-family:'Space Grotesk','Kantumruy Pro'"

body = hero('// ALL-IN MONTHLY PLANS','// កញ្ចប់ផ្តាច់ខែ',
  'One monthly price. Ad budget, tax and Page management included.',
  'ខែមួយបង់តែមួយដង រួមលុយបូស ពន្ធ និងថ្លៃកាន់ផេកហើយ',
  'No separate ad bills, no hidden fees. Pick the plan that matches your business size, see the estimated results from real market data, and we run everything for you.',
  'មិនបាច់បង់លុយបូសដាច់ពីគ្នាទេ គ្មានថ្លៃលាក់ទេ។ រើសកញ្ចប់ឲ្យត្រូវនឹងលុយដែលចង់ចាយ មើលថាប្រហែលបានភ្ញៀវប៉ុន្មាន ហើយទុកឲ្យយើងបូសជំនួស។')

# ---- plan cards
body += '''<section style="max-width:1240px;margin:0 auto;padding:40px 24px 0">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,270px),1fr));gap:16px;align-items:stretch">
<sc-for list="{{plans}}" as="p" hint-placeholder-count="4">
<div style="{{p.wrap}}"><article class="lift" style="{{p.box}}">
<sc-if value="{{p.hot}}" hint-placeholder-val="{{false}}"><span style="align-self:flex-start;font-size:12px;font-weight:600;letter-spacing:.1em;border-radius:999px;padding:4px 12px;''' + SILVER + '''">{{popular}}</span></sc-if>
<h2 style="margin:0;''' + HF + ''';font-size:24px;font-weight:600;line-height:1.4">{{p.name}}</h2>
<p style="margin:-6px 0 0;color:#A3A9B6;font-size:15px">{{p.desc}}</p>
<p style="margin:0;font-size:14px;color:#C8CCD5"><b style="color:#EEF0F4">{{fitLbl}}</b> {{p.fit}}</p>
<p style="margin:2px 0 0;align-self:flex-start;'''+MONO+''';font-size:12px;letter-spacing:.06em;padding:5px 10px;border-radius:8px;border:1px solid rgba(255,255,255,.12);color:#C8CCD5">{{p.range}}</p>
<p style="margin:0;font-size:13px;color:#A3A9B6">{{fromLbl}}</p>
<p style="margin:-10px 0 0;display:flex;align-items:baseline;gap:6px;font-family:'Space Grotesk';font-size:40px;font-weight:700;line-height:1.1"><span class="chrome">{{p.price}}</span><span style="font-size:16px;font-weight:500;color:#A3A9B6">{{perMonth}}</span></p>
<div style="border-radius:14px;padding:14px 16px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.025);font-size:14px">
<p style="margin:0 0 8px;'''+MONO+''';font-size:11px;letter-spacing:.14em;color:#8FB8FF">{{splitH}}</p>
<div style="display:flex;justify-content:space-between;gap:10px;color:#C8CCD5"><span>{{adLbl2}}</span><b style="color:#EEF0F4">{{p.ad}}</b></div>
<div style="display:flex;justify-content:space-between;gap:10px;color:#C8CCD5"><span>{{vatLbl}}</span><b style="color:#EEF0F4">{{p.vat}}</b></div>
<div style="display:flex;justify-content:space-between;gap:10px;color:#C8CCD5;padding-bottom:8px;border-bottom:1px solid rgba(255,255,255,.08)"><span>{{feeLbl2}}</span><b style="color:#EEF0F4">{{p.fee}}</b></div>
<div style="display:flex;justify-content:space-between;gap:10px;padding-top:8px;font-weight:600"><span>{{totalLbl}}</span><span>{{p.price}}</span></div>
</div>
<span style="align-self:flex-start;font-size:13px;font-weight:600;padding:5px 12px;border-radius:999px;border:1px solid rgba(80,210,150,.35);background:rgba(80,210,150,.1);color:#7EE2B0">{{p.save}}</span>
<div style="border-radius:16px;padding:16px;border:1px solid rgba(90,150,255,.22);background:rgba(90,150,255,.06)">
<p style="margin:0 0 10px;''' + MONO + ''';font-size:11px;letter-spacing:.14em;color:#8FB8FF">{{estLabel}}</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">
<div><p style="margin:0;font-family:'Space Grotesk';font-size:20px;font-weight:700">{{p.reach}}</p><p style="margin:0;font-size:13px;color:#A3A9B6">{{reachLbl}}</p></div>
<div><p style="margin:0;font-family:'Space Grotesk';font-size:20px;font-weight:700">{{p.k2}}</p><p style="margin:0;font-size:13px;color:#A3A9B6">{{k2Lbl}}</p></div>
</div></div>
<p style="margin:4px 0 0;'''+MONO+''';font-size:11px;letter-spacing:.14em;color:#8FB8FF">{{inclH}}</p>
<ul style="list-style:none;margin:0;padding:0;flex:1">
<sc-for list="{{p.feats}}" as="f" hint-placeholder-count="5"><li style="display:flex;gap:10px;align-items:flex-start;margin:0 0 8px;font-size:15px;color:#D5D9E1">''' + CK + '''{{f}}</li></sc-for>
</ul>
<a href="https://t.me/adssupportz" style="{{p.btn}}">{{choose}}</a>
</article></div>
</sc-for>
</div>
</section>'''

# ---- how it works + compare
body += '''<section style="max-width:1240px;margin:0 auto;padding:110px 24px 0">
<div style="text-align:center;max-width:760px;margin:0 auto">
<p style="margin:0 0 12px;''' + MONO + ''';font-size:13px;font-weight:600;letter-spacing:.18em;color:#C9DDFF">{{stepsEye}}</p>
<h2 style="margin:0;''' + HF + ''';font-size:clamp(28px,4.4vw,42px);line-height:{{h2lh}};letter-spacing:-.02em">{{stepsH}}</h2>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:16px;margin-top:40px">
<sc-for list="{{steps}}" as="x" hint-placeholder-count="4"><div style="''' + CARD + ''';padding:26px">
<span style="display:inline-flex;width:44px;height:44px;border-radius:50%;border:1px solid rgba(90,150,255,.4);align-items:center;justify-content:center;''' + MONO + ''';font-weight:600;color:#6AA8FF">{{x.n}}</span>
<h3 style="margin:16px 0 6px;''' + HF + ''';font-size:19px;line-height:1.5">{{x.t}}</h3><p style="margin:0;color:#A3A9B6;font-size:15px">{{x.d}}</p></div></sc-for>
</div>
</section>
<section style="max-width:1240px;margin:0 auto;padding:110px 24px 0">
<div style="text-align:center;max-width:760px;margin:0 auto">
<p style="margin:0 0 12px;''' + MONO + ''';font-size:13px;font-weight:600;letter-spacing:.18em;color:#C9DDFF">{{cmpEye}}</p>
<h2 style="margin:0;''' + HF + ''';font-size:clamp(28px,4.4vw,42px);line-height:{{h2lh}};letter-spacing:-.02em">{{cmpH}}</h2>
</div>
<div style="''' + CARD + ''';margin-top:40px;overflow-x:auto;-webkit-overflow-scrolling:touch">
<div role="table" style="min-width:760px;font-size:15px"><div role="row" style="display:grid;grid-template-columns:minmax(200px,1.5fr) repeat(4,minmax(130px,1fr));align-items:center;border-bottom:1px solid rgba(255,255,255,.08)"><div role="columnheader" style="padding:18px 20px;color:#A3A9B6">{{cmpCol}}</div><sc-for list="{{cmpHead}}" as="h" hint-placeholder-count="4"><div role="columnheader" style="padding:18px 12px;text-align:center;''' + HF + ''';font-weight:600;line-height:1.4">{{h.n}}<span style="display:block;''' + MONO + ''';font-size:12px;font-weight:500;color:#8FB8FF">{{h.r}}</span></div></sc-for></div><sc-for list="{{cmpRows}}" as="r" hint-placeholder-count="8"><div role="row" style="display:grid;grid-template-columns:minmax(200px,1.5fr) repeat(4,minmax(130px,1fr));align-items:center;border-bottom:1px solid rgba(255,255,255,.06)"><div role="rowheader" style="padding:13px 20px;color:#D5D9E1">{{r.k}}</div><sc-for list="{{r.v}}" as="c" hint-placeholder-count="4"><div role="cell" style="padding:13px 12px;text-align:center;color:#EEF0F4">{{c}}</div></sc-for></div></sc-for></div></div>
<p style="margin:14px 0 0;text-align:center;font-size:13px;color:#8A909C">{{cmpNote}}</p>
</section>'''

# ---- calculator
body += '''<section id="estimate" style="max-width:1240px;margin:0 auto;padding:110px 24px 0">
<div style="text-align:center;max-width:760px;margin:0 auto">
<p style="margin:0 0 12px;''' + MONO + ''';font-size:13px;font-weight:600;letter-spacing:.18em;color:#C9DDFF">{{calcEye}}</p>
<h2 style="margin:0;''' + HF + ''';font-size:clamp(28px,4.4vw,42px);line-height:{{h2lh}};letter-spacing:-.02em">{{calcH}}</h2>
<p style="margin:14px auto 0;color:#A3A9B6;font-size:17px">{{calcP}}</p>
</div>

<div style="''' + CARD + ''';margin-top:40px;padding:clamp(22px,4vw,40px);display:flex;flex-wrap:wrap;gap:32px">
<div style="flex:1 1 360px;min-width:0">
<p style="margin:0;font-size:15px;color:#A3A9B6">{{budgetLbl}}</p>
<p style="margin:6px 0 0;font-family:'Space Grotesk';font-size:56px;font-weight:700;line-height:1.1"><span class="chrome">{{cTotal}}</span><span style="font-size:18px;font-weight:500;color:#A3A9B6"> {{perMonth}}</span></p>
<input type="range" min="300" max="5000" step="50" value="{{cVal}}" onInput="{{onB}}" aria-label="{{budgetLbl}}" style="width:100%;margin:22px 0 6px;accent-color:#6AA8FF;height:28px;cursor:pointer">
<div style="display:flex;justify-content:space-between;''' + MONO + ''';font-size:12px;color:#7E8594"><span>$300</span><span>$5,000</span></div>
<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:18px">
<sc-for list="{{quick}}" as="q" hint-placeholder-count="5"><button type="button" onClick="{{q.pick}}" style="{{q.style}}">{{q.label}}</button></sc-for>
</div>
<div style="margin-top:24px;display:flex;flex-direction:column;gap:10px;font-size:15px">
<div style="display:flex;justify-content:space-between;gap:12px;padding-bottom:10px;border-bottom:1px solid rgba(255,255,255,.07)"><span style="color:#A3A9B6">{{adLbl}}</span><b>{{cAd}}</b></div>
<div style="display:flex;justify-content:space-between;gap:12px;padding-bottom:10px;border-bottom:1px solid rgba(255,255,255,.07)"><span style="color:#A3A9B6">{{vatLbl}}</span><b>{{cVat}}</b></div>
<div style="display:flex;justify-content:space-between;gap:12px"><span style="color:#A3A9B6">{{feeLbl}}</span><b>{{cFee}}</b></div>
<p style="margin:6px 0 0;padding:12px 14px;border-radius:12px;border:1px solid rgba(80,210,150,.3);background:rgba(80,210,150,.08);color:#7EE2B0;font-weight:600;font-size:15px">{{cSave}}</p>
</div>
</div>
<div style="flex:1.2 1 420px;min-width:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));gap:12px;align-content:start">
<sc-for list="{{stats}}" as="s" hint-placeholder-count="4">
<div style="border-radius:16px;padding:20px;border:1px solid rgba(90,150,255,.22);background:radial-gradient(ellipse at 0% 0%,rgba(90,150,255,.14),transparent 60%),rgba(255,255,255,.02)">
<p style="margin:0;''' + MONO + ''';font-size:11px;letter-spacing:.14em;color:#8FB8FF">{{s.k}}</p>
<p style="margin:8px 0 0;font-family:'Space Grotesk';font-size:28px;font-weight:700;line-height:1.2">{{s.v}}</p>
<p style="margin:4px 0 0;font-size:13px;color:#A3A9B6">{{s.d}}</p>
</div>
</sc-for>
<p style="grid-column:1/-1;margin:4px 0 0;font-size:13px;line-height:1.7;color:#8A909C">{{calcNote}}</p>
</div>
</div>
</section>'''

# ---- how we estimate + rules
body += '''<section style="max-width:1240px;margin:0 auto;padding:110px 24px 0">
<div style="display:flex;flex-wrap:wrap;gap:16px">
<div style="''' + CARD + ''';padding:30px;flex:1 1 380px;min-width:0">
<h2 style="margin:0;''' + HF + ''';font-size:24px;line-height:1.4">{{howH}}</h2>
<ul style="list-style:none;margin:16px 0 0;padding:0">
<sc-for list="{{how}}" as="h" hint-placeholder-count="4"><li style="display:flex;gap:10px;align-items:flex-start;margin:0 0 10px;color:#C8CCD5">''' + CK + '''{{h}}</li></sc-for>
</ul></div>
<div style="''' + CARD + ''';padding:30px;flex:1 1 380px;min-width:0">
<h2 style="margin:0;''' + HF + ''';font-size:24px;line-height:1.4">{{rulesH}}</h2>
<ul style="list-style:none;margin:16px 0 0;padding:0">
<sc-for list="{{rules}}" as="h" hint-placeholder-count="4"><li style="display:flex;gap:10px;align-items:flex-start;margin:0 0 10px;color:#C8CCD5">''' + CK + '''{{h}}</li></sc-for>
</ul></div>
</div>
</section>'''

# ---- glossary + faq
body += '''<section style="max-width:1240px;margin:0 auto;padding:110px 24px 0">
<div style="text-align:center;max-width:760px;margin:0 auto">
<p style="margin:0 0 12px;''' + MONO + ''';font-size:13px;font-weight:600;letter-spacing:.18em;color:#C9DDFF">{{glEye}}</p>
<h2 style="margin:0;''' + HF + ''';font-size:clamp(28px,4.4vw,42px);line-height:{{h2lh}};letter-spacing:-.02em">{{glH}}</h2>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:12px;margin-top:40px">
<sc-for list="{{gloss}}" as="g" hint-placeholder-count="8"><div style="''' + CARD + ''';padding:20px 22px"><p style="margin:0;font-weight:600;color:#C9DDFF">{{g.t}}</p><p style="margin:4px 0 0;color:#A3A9B6;font-size:15px">{{g.d}}</p></div></sc-for>
</div>
</section>
<section style="max-width:860px;margin:0 auto;padding:110px 24px 0">
<h2 style="margin:0;text-align:center;''' + HF + ''';font-size:clamp(28px,4.4vw,42px);line-height:{{h2lh}};letter-spacing:-.02em">{{pfH}}</h2>
<div style="margin-top:36px;display:flex;flex-direction:column;gap:12px">
<sc-for list="{{pfaq}}" as="q" hint-placeholder-count="6"><div style="''' + CARD + ''';border-radius:18px">
<button type="button" onClick="{{q.toggle}}" aria-expanded="{{q.open}}" style="width:100%;min-height:60px;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:16px 22px;background:none;border:0;color:#EEF0F4;font:600 17px \'Space Grotesk\',\'Kantumruy Pro\';text-align:left;cursor:pointer;line-height:1.5">{{q.q}}<span aria-hidden="true" style="flex:none;color:#6AA8FF;font-size:22px">{{q.ic}}</span></button>
<sc-if value="{{q.open}}" hint-placeholder-val="{{false}}"><p style="margin:0;padding:0 22px 20px;color:#A3A9B6">{{q.a}}</p></sc-if>
</div></sc-for>
</div>
</section>'''

body += '''<section style="max-width:1240px;margin:0 auto;padding:110px 24px 0"><div style="border-radius:28px;padding:64px 32px;text-align:center;border:1px solid rgba(90,150,255,.25);background:radial-gradient(ellipse at 50% 120%,rgba(90,150,255,.28),transparent 60%),#070A13">
<h2 style="margin:0;''' + HF + ''';font-size:clamp(28px,4.4vw,42px);line-height:{{h2lh}};letter-spacing:-.02em">{{ctaH}}</h2>
<p style="margin:12px auto 0;max-width:600px;color:#A3A9B6">{{ctaP}}</p>
<div class="cbtns" style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:30px">
<a href="https://t.me/adssupportz" style="''' + SILVER + ''';font-weight:600;padding:16px 26px;border-radius:14px">Telegram @adssupportz</a>
<a href="https://m.me/adsadviser" style="border:1px solid rgba(255,255,255,.16);color:#EEF0F4;font-weight:600;padding:16px 26px;border-radius:14px">Messenger</a>
<a href="tel:+85569212228" style="border:1px solid rgba(255,255,255,.16);color:#EEF0F4;font-weight:600;padding:16px 26px;border-radius:14px">+855 69 212 228</a>
</div></div></section>'''

html = HEAD.format(title='All-in Monthly Plans — Ads Adviser', logo=LOGO) + body + FOOT.format(logo=LOGO, h=6600, cur='plans')

code = r'''    // ===== EDIT HERE: plans and market assumptions =====
    // Packages by business size. total = starting price shown on the card; lo/hi = monthly budget range
    const BASE = [
      { fk:'លក់អនឡាញនៅផ្ទះ ហាងកាហ្វេ ហាងខោអាវតូចៗ', fe:'home sellers, cafés, small clothing shops', id:'s', total:300, lo:300, hi:599, hot:false, en:'Small business', km:'ហាងតូច',
        den:'New Pages, home sellers and small shops.', dkm:'ផេកទើបបើក ឬលក់តូចតាចនៅផ្ទះ។',
        fen:['1 campaign (messages or reach)','Boost up to 4 of your posts','Audience setup and targeting','Monthly report'],
        fkm:['បូស ១ Campaign (យកមេសេច ឬឲ្យគេស្គាល់)','បូសប៉ុស្តិ៍បានដល់ទៅ ៤','រើសមនុស្សមើលឲ្យចំភ្ញៀវ','ផ្ញើលទ្ធផលឲ្យមើលរៀងរាល់ខែ'] },
      { fk:'ហាងអនឡាញ ហាងគ្រឿងសម្អាង ហាងបាយ ក្លីនិក', fe:'online stores, beauty shops, restaurants, clinics', id:'m', total:600, lo:600, hi:1499, hot:true, en:'Medium business', km:'ហាងមធ្យម',
        den:'Growing shops and online stores selling every day.', dkm:'ហាងដែលលក់ដាច់ ចង់បានភ្ញៀវឆាតចូលរាល់ថ្ងៃ។',
        fen:['Up to 3 campaigns (messages + reach)','Boost up to 10 of your posts','Weekly optimisation','Retargeting people who engaged','Report every 2 weeks'],
        fkm:['បូសបានដល់ ៣ Campaign (យកមេសេច + ឲ្យគេស្គាល់)','បូសប៉ុស្តិ៍បានដល់ទៅ ១០','មើល និងកែ Ads រាល់អាទិត្យ','បូសទៅអ្នកធ្លាប់ Like ធ្លាប់ឆាតម្តងទៀត','ផ្ញើលទ្ធផលឲ្យមើល ២ អាទិត្យម្តង'] },
      { fk:'ហាងមានសាខា លក់ដីផ្ទះ សាលារៀន អ្នកចែកចាយ', fe:'multi-branch brands, real estate, schools, distributors', id:'l', total:1500, lo:1500, hi:4999, hot:false, en:'Large business', km:'ហាងធំ',
        den:'Brands with several products, branches or provinces.', dkm:'មានទំនិញច្រើនមុខ មានសាខា ឬលក់ច្រើនខេត្ត។',
        fen:['Up to 6 campaigns incl. lead forms','Boost up to 20 of your posts','A/B testing of ad copy and audiences','Retargeting and lookalike audiences','Pixel / conversion tracking setup','Weekly report + dedicated manager'],
        fkm:['បូសបានដល់ ៦ Campaign (មានទាំង Form ឲ្យភ្ញៀវដាក់ឈ្មោះ លេខទូរស័ព្ទ)','បូសប៉ុស្តិ៍បានដល់ទៅ ២០','សាកបូសច្រើនបែប មើលមួយណាលក់ដាច់ជាង','បូសទៅអ្នកធ្លាប់ Like ធ្លាប់ឆាត និងមនុស្សដែលស្រដៀងភ្ញៀវរបស់អ្នក','ដាក់ Pixel លើ Website ដឹងថា Ads នាំភ្ញៀវមកទិញប៉ុន្មាននាក់','ផ្ញើលទ្ធផលរាល់អាទិត្យ + មានម្នាក់មើលផេកអ្នកផ្ទាល់'] },
      { fk:'ក្រុមហ៊ុនធំ ធនាគារ មីក្រូ ម៉ាកល្បីៗ', fe:'large companies, banks/MFIs, national brands', id:'e', total:5000, lo:5000, hi:0, hot:false, en:'Enterprise', km:'ក្រុមហ៊ុនធំ',
        den:'Companies running many Pages, brands or ad accounts.', dkm:'មានផេកច្រើន ម៉ាកច្រើន ឬអាខោនបូសច្រើន។',
        fen:['Unlimited campaigns on Facebook, Instagram and TikTok','Multiple Pages, branches and ad accounts','Daily monitoring and budget pacing','Custom plan per brand or branch','Weekly call + priority 24/7 support'],
        fkm:['បូសប៉ុន្មាន Campaign ក៏បាន លើ Facebook, Instagram និង TikTok','មើលការផេកច្រើន សាខាច្រើន អាខោនបូសច្រើន','មើល Ads និងលុយបូសរៀងរាល់ថ្ងៃ','រៀបផែនការបូសដាច់ពីគ្នា តាមម៉ាក ឬសាខា','ជួបពិភាក្សារាល់អាទិត្យ + ឆាតមកពេលណាក៏បាន 24/7'] } ];
    // Price = ad budget + VAT 10% + service fee (12% of ad budget, minimum $110)
    // Standard plan (for comparison) = ad budget + VAT + max($120, 15% of ad budget)
    const PCT = 0.12, MINFEE = 110, VAT = 0.10, STD_MIN = 120, STD_PCT = 0.15;
    const split = (t) => { let ad = (t * 1 >= (MINFEE / PCT) * (1 + VAT + PCT)) ? t / (1 + VAT + PCT) : (t - MINFEE) / (1 + VAT); ad = Math.round(ad); const vat = Math.round(ad * VAT); const std = ad + vat + Math.max(STD_MIN, Math.round(ad * STD_PCT)); return { ad, vat, fee: t - ad - vat, save: std - t }; };
    // Cambodia market ranges (USD). msg = Messages objective, aw = Awareness / Reach objective
    const MK = { msg: { cpmLo: 1.5, cpmHi: 3.5, freq: 1.8, cpmsgLo: 0.6, cpmsgHi: 1.5 }, aw: { cpmLo: 0.5, cpmHi: 1.5, freq: 2.2, cpvLo: 0.005, cpvHi: 0.02, cpeLo: 0.01, cpeHi: 0.04 } };
    // ===================================================
    const fmt$ = (n) => '$' + Math.round(n).toLocaleString('en-US');
    const kfmt = (n) => n >= 1e6 ? (Math.round(n / 1e5) / 10) + 'M' : n >= 1000 ? Math.round(n / 1000) + 'K' : String(Math.round(n / 10) * 10);
    const st = this.state; const obj = 'msg'; const M = MK[obj];
    const rng = (lo, hi) => kfmt(lo) + '–' + kfmt(hi); const rngN = (lo, hi) => Math.round(lo).toLocaleString('en-US') + '–' + Math.round(hi).toLocaleString('en-US');
    const est = (t) => { const sp = split(t); const ad = sp.ad; const impLo = ad / M.cpmHi * 1000, impHi = ad / M.cpmLo * 1000;
      const r = { ad, vat: sp.vat, fee: sp.fee, save: sp.save, reach: rng(impLo / M.freq, impHi / M.freq), imp: rng(impLo, impHi) };
      if (obj === 'msg') { r.msgs = rngN(ad / M.cpmsgHi, ad / M.cpmsgLo); r.cpm = '$' + M.cpmsgLo.toFixed(2) + '–$' + M.cpmsgHi.toFixed(2); r.k2 = r.msgs; }
      else { r.views = rng(ad / M.cpvHi, ad / M.cpvLo); r.eng = rng(ad / M.cpeHi, ad / M.cpeLo); r.k2 = r.views; }
      return r; };
    const cv = st.b || 600; const E = est(cv);
    const plans = BASE.map((p) => { const e = est(p.total); return { hot: p.hot, name: P(p.en, p.km), desc: P(p.den, p.dkm), price: fmt$(p.total), fit: P(p.fe, p.fk), ad: fmt$(e.ad), vat: fmt$(e.vat), fee: fmt$(e.fee), range: p.hi ? P('Budget ' + fmt$(p.lo) + '–' + fmt$(p.hi) + ' / month', 'លុយ ' + fmt$(p.lo) + '–' + fmt$(p.hi) + ' / ខែ') : P('Budget ' + fmt$(p.lo) + '+ / month', 'លុយ ' + fmt$(p.lo) + ' ឡើង / ខែ'), k2: e.k2,
      split: P('Includes ' + fmt$(e.ad) + ' ad budget', 'មានលុយបូស ' + fmt$(e.ad)), save: P('Save ' + fmt$(e.save) + ' vs standard plan', 'ថោកជាង ' + fmt$(e.save) + ' បើធៀបនឹងសេវាធម្មតា'), reach: e.reach, feats: km ? p.fkm : p.fen,
      wrap: p.hot ? 'display:flex;border-radius:24px;padding:1.5px;background:linear-gradient(140deg,#6AA8FF,rgba(255,255,255,.5) 40%,rgba(90,150,255,.2) 70%,#6AA8FF);box-shadow:0 40px 100px -30px rgba(90,150,255,.55)' : 'display:flex',
      box: 'flex:1;display:flex;flex-direction:column;gap:14px;padding:30px;border-radius:22px;' + (p.hot ? 'background:linear-gradient(180deg,#0E1424,#080B14)' : 'border:1px solid rgba(255,255,255,.08);background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.012));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)'),
      btn: 'margin-top:6px;text-align:center;font-weight:600;padding:15px 20px;border-radius:13px;' + (p.hot ? 'background:linear-gradient(110deg,#C9CDD5 15%,#FFFFFF 45%,#E6E8EC 55%,#B6BBC5 85%);color:#0A0D14' : 'border:1px solid rgba(255,255,255,.16);color:#EEF0F4') }; });
    const quick = [300, 600, 1500, 5000].map(v => ({ label: fmt$(v), pick: () => this.setState({ b: v }), style: 'height:38px;padding:0 14px;border-radius:999px;cursor:pointer;font:600 14px Inter,\'Kantumruy Pro\',sans-serif;' + (cv === v ? 'border:1px solid transparent;background:linear-gradient(110deg,#C9CDD5 15%,#FFFFFF 45%,#E6E8EC 55%,#B6BBC5 85%);color:#0A0D14' : 'border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.03);color:#C8CCD5') }));
    const stats = obj === 'msg' ? [
      { k: P('MESSAGES', 'មេសេចចូល'), v: E.msgs, d: P('New conversations started', 'ភ្ញៀវឆាតចូលថ្មី') },
      { k: P('COST PER MESSAGE', 'ថ្លៃមួយមេសេច'), v: E.cpm, d: P('Typical range in Cambodia', 'ថ្លៃធម្មតានៅខ្មែរ') },
      { k: P('PEOPLE REACHED', 'មនុស្សឃើញ Ads'), v: E.reach, d: P('Unique people per month', 'មនុស្សមិនជាន់គ្នា ក្នុងមួយខែ') },
      { k: P('IMPRESSIONS', 'Ads ចេញប៉ុន្មានដង'), v: E.imp, d: P('Times your ads are shown', 'Ads ចេញលើទូរស័ព្ទគេប៉ុន្មានដង') } ] : [
      { k: P('PEOPLE REACHED', 'មនុស្សឃើញ Ads'), v: E.reach, d: P('Unique people per month', 'មនុស្សមិនជាន់គ្នា ក្នុងមួយខែ') },
      { k: P('IMPRESSIONS', 'Ads ចេញប៉ុន្មានដង'), v: E.imp, d: P('Times your ads are shown', 'Ads ចេញលើទូរស័ព្ទគេប៉ុន្មានដង') },
      { k: P('VIDEO VIEWS', 'អ្នកមើលវីដេអូ'), v: E.views, d: P('ThruPlays (15s+ or full video)', 'មើល ១៥ វិនាទី ឬមើលចប់') },
      { k: P('ENGAGEMENT', 'Like · Comment · Share'), v: E.eng, d: P('Reactions, comments and shares', 'Like, Comment និង Share') } ];
    const tabSt = (on) => 'min-width:200px;padding:12px 22px;border-radius:16px;cursor:pointer;text-align:center;font:600 16px Inter,\'Kantumruy Pro\',sans-serif;line-height:1.5;' + (on ? 'border:1px solid transparent;background:linear-gradient(110deg,#C9CDD5 15%,#FFFFFF 45%,#E6E8EC 55%,#B6BBC5 85%);color:#0A0D14' : 'border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.03);color:#C8CCD5');
    const objs = [ { id:'msg', label: P('Boost for Messages', 'ប៊ូសយកសារ (Message)'), sub: P('Get people to chat and buy', 'ឲ្យភ្ញៀវឆាតចូលទិញ') }, { id:'aw', label: P('Boost for Awareness', 'ប៊ូសឲ្យគេស្គាល់ (Awareness)'), sub: P('Reach more people, more views', 'ឲ្យមនុស្សច្រើនឃើញ និងមើល') } ]
      .map(o => ({ ...o, on: obj === o.id, pick: () => this.setState({ obj: o.id }), style: tabSt(obj === o.id) }));
    const steps = [
      { n:'01', t: P('Pick a package', 'រើសកញ្ចប់'), d: P('Choose by your monthly budget, or send us your Page and we’ll suggest one.', 'រើសតាមលុយដែលចង់ចាយក្នុងមួយខែ ឬផ្ញើ Link ផេកមក យើងជួយមើលឲ្យ។') },
      { n:'02', t: P('Pay once for the month', 'បង់ម្តង បានមួយខែ'), d: P('Pay by KHQR, ABA, ACLEDA or card before the month starts. Nothing else to pay.', 'ស្កេន KHQR, ABA, ACLEDA ឬកាត មុនចាប់ផ្តើមបូស។ ក្រៅពីនេះ អត់មានបង់អីថែមទេ។') },
      { n:'03', t: P('We set up and boost', 'យើងបូសឲ្យ'), d: P('Send your photos, videos and captions. We pick the audience, launch and adjust the ads.', 'ផ្ញើរូប វីដេអូ និង Caption មក។ យើងរើសមនុស្សមើល ចាប់បូស ហើយកែ Ads ឲ្យល្អជាងមុនរហូត។') },
      { n:'04', t: P('You get a clear report', 'ដឹងលទ្ធផលច្បាស់ៗ'), d: P('See how much was spent, how many people saw your ads and how many messages came in.', 'ដឹងថាចាយលុយអស់ប៉ុន្មាន មនុស្សឃើញប៉ុន្មាននាក់ និងមេសេចចូលប៉ុន្មាន។') } ];
    const yes = '✓', no = '—';
    const cmpHead = BASE.map(p => ({ n: P(p.en, p.km), r: p.hi ? fmt$(p.lo) + '–' + fmt$(p.hi) : fmt$(p.lo) + '+' }));
    const ests = BASE.map(p => est(p.total));
    const cmpRows = [
      { k: P('Monthly price from', 'តម្លៃចាប់ពី / ខែ'), v: BASE.map(p => fmt$(p.total)) },
      { k: P('Ad budget inside', 'លុយបូសក្នុងនោះ'), v: ests.map(e => fmt$(e.ad)) },
      { k: P('Campaigns', 'ចំនួន Campaign'), v: ['1', '3', '6', P('Unlimited', 'មិនកំណត់')] },
      { k: P('Posts boosted', 'បូសបានប៉ុន្មានប៉ុស្តិ៍'), v: ['4', '10', '20', P('Unlimited', 'មិនកំណត់')] },
      { k: P('Est. people reached', 'មនុស្សឃើញ (ប្រហែល)'), v: ests.map(e => e.reach) },
      { k: P('Est. new messages', 'មេសេចចូល (ប្រហែល)'), v: ests.map(e => e.msgs) },
      { k: P('Optimisation', 'មើលកែ Ads'), v: [P('Monthly', 'ខែម្តង'), P('Weekly', 'អាទិត្យម្តង'), P('Weekly', 'អាទិត្យម្តង'), P('Daily', 'រាល់ថ្ងៃ')] },
      { k: P('Retargeting', 'បូសទៅអ្នកធ្លាប់ Like / ឆាត'), v: [no, yes, yes, yes] },
      { k: P('A/B testing', 'សាកបូសច្រើនបែប'), v: [no, no, yes, yes] },
      { k: P('Pixel / sales tracking', 'ដាក់ Pixel ដឹងចំនួនអ្នកទិញ'), v: [no, no, yes, yes] },
      { k: P('Report', 'ផ្ញើលទ្ធផល'), v: [P('Monthly', 'ខែម្តង'), P('Every 2 weeks', '២ អាទិត្យម្តង'), P('Weekly', 'អាទិត្យម្តង'), P('Weekly + call', 'អាទិត្យម្តង + ជួបពិភាក្សា')] },
      { k: P('Dedicated manager', 'មានម្នាក់មើលផេកអ្នកផ្ទាល់'), v: [no, no, yes, yes] } ];
    const gloss = [
      { t: P('Reach (people reached)', 'Reach (មនុស្សឃើញ)'), d: P('How many different people saw your ad.', 'មានមនុស្សប៉ុន្មាននាក់ ឃើញ Ads អ្នក (រាប់ម្នាក់ម្តង)។') },
      { t: P('Impressions', 'Impressions (ចេញប៉ុន្មានដង)'), d: P('How many times your ad was shown in total. One person can see it more than once.', 'Ads ចេញលើទូរស័ព្ទគេសរុបប៉ុន្មានដង។ ម្នាក់អាចឃើញ ២-៣ ដង។') },
      { t: P('Messages', 'Messages (មេសេច)'), d: P('New chats started in Messenger because of the ad.', 'ភ្ញៀវថ្មីឆាតចូលផេក ដោយសារឃើញ Ads។') },
      { t: P('Cost per message', 'ថ្លៃមួយមេសេច'), d: P('Ad money spent ÷ number of messages. Lower is better.', 'លុយបូសអស់ ចែកនឹងចំនួនមេសេច។ កាន់តែថោក កាន់តែល្អ។') },
      { t: P('CPM', 'CPM'), d: P('The cost to show your ad 1,000 times.', 'ថ្លៃឲ្យ Ads ចេញ ១,០០០ ដង។') },
      { t: 'VAT 10%', d: P('Tax that Meta and TikTok add to ad spend in Cambodia. Already included in our price.', 'ពន្ធដែល Facebook និង TikTok កាត់ពីលុយបូសនៅខ្មែរ។ យើងគិតបញ្ចូលក្នុងតម្លៃរួចហើយ។') },
      { t: P('Retargeting', 'Retargeting (បូសម្តងទៀត)'), d: P('Showing ads again to people who already liked, watched or messaged your Page.', 'បូសទៅអ្នកធ្លាប់ Like ធ្លាប់មើល ឬធ្លាប់ឆាតមកផេកម្តងទៀត។') },
      { t: P('A/B testing', 'A/B Test'), d: P('Running two versions of an ad to find which one sells better.', 'បូស ២ បែបព្រមគ្នា មើលថាមួយណាលក់ដាច់ជាង។') },
      { t: 'Pixel', d: P('A small code on your website that tells us which ads bring real buyers.', 'កូដតូចដាក់លើ Website ប្រាប់ថា Ads មួយណានាំភ្ញៀវមកទិញមែន។') } ];
    const PF = [
      [P('What do I need to give you?', 'ត្រូវផ្ញើអីខ្លះមក?'), P('Your Page link, the photos or videos to boost, prices and the areas you sell to. We do the rest.', 'Link ផេក រូប ឬវីដេអូដែលចង់បូស តម្លៃទំនិញ និងកន្លែងដែលអ្នកលក់។ ក្រៅពីនេះ យើងធ្វើឲ្យទាំងអស់។')],
      [P('Is my Page still mine?', 'ផេកនៅតែជារបស់ខ្ញុំមែនទេ?'), P('Yes. You only give us advertiser access to run ads. You keep full control of your Page.', 'មែនហើយ។ អ្នកគ្រាន់តែដាក់សិទ្ធិបូសឲ្យយើង។ ផេកនៅតែអ្នកកាន់ ១០០%។')],
      [P('What if I get fewer results than the estimate?', 'បើបានតិចជាងលេខប្រហែលនេះ ធ្វើម៉េច?'), P('Estimates are not a guarantee. We adjust the audience and ads every week, and explain the numbers in your report.', 'លេខនេះគ្រាន់តែប្រហែល មិនមែនធានាទេ។ យើងកែ Ads និងមនុស្សមើលរាល់អាទិត្យ ហើយប្រាប់ច្បាស់ៗក្នុងលទ្ធផលដែលផ្ញើឲ្យ។')],
      [P('Can I change package?', 'អាចប្តូរកញ្ចប់បានអត់?'), P('Yes. You can move up, move down or stop for the next month.', 'បាន។ ខែក្រោយចង់ឡើង ចង់ចុះ ឬចង់ឈប់ ប្រាប់មកបាន។')],
      [P('What happens to unspent ad money?', 'លុយបូសចាយមិនអស់ ទៅណា?'), P('It rolls over to your next month. It is not refunded in cash.', 'ទុកបូសបន្តខែក្រោយ។ អត់ដកជាលុយវិញទេ។')],
      [P('Why is it cheaper than the standard plan?', 'ម៉េចក៏ថោកជាងសេវាធម្មតា?'), P('Because you prepay for the month in one payment, we can charge a lower service fee.', 'ព្រោះអ្នកបង់មុនតែម្តងសម្រាប់មួយខែ យើងក៏អាចយកថ្លៃសេវាតិចជាង។')] ];
    const pfaq = PF.map((x, i) => { const open = (st.pf ?? 0) === i; return { q: x[0], a: x[1], open, ic: open ? '−' : '+', toggle: () => this.setState({ pf: open ? -1 : i }) }; });
    const pl = { plans, steps, cmpHead, cmpRows, gloss, pfaq,
      stepsEye: P('// HOW IT WORKS', '// ធ្វើម៉េចខ្លះ'), stepsH: P('4 simple steps', 'ងាយៗ ត្រឹម ៤ ជំហាន'), cmpEye: P('// COMPARE', '// ប្រៀបធៀប'), cmpH: P('Compare all packages', 'មើលកញ្ចប់ទាំងអស់ព្រមគ្នា'), cmpCol: P('What you get', 'អ្នកបានអី'), cmpNote: P('Swipe sideways on mobile to see all packages. Results are estimates, not a guarantee.', 'លើទូរស័ព្ទ អូសឆ្វេង-ស្តាំ ដើម្បីមើលគ្រប់កញ្ចប់។ លេខលទ្ធផលគ្រាន់តែប្រហែល មិនមែនធានាទេ។'),
      glEye: P('// GLOSSARY', '// ពាក្យគួរដឹង'), glH: P('Words in your report, explained', 'ពាក្យដែលឃើញក្នុងលទ្ធផល មានន័យម៉េច?'), pfH: P('Questions about monthly packages', 'សំណួរដែលភ្ញៀវសួរញឹកញាប់'),
      fitLbl: P('Good for:', 'ល្អសម្រាប់៖'), inclH: P('WHAT WE DO FOR YOU', 'យើងធ្វើឲ្យអីខ្លះ'), splitH: P('WHERE YOUR MONEY GOES', 'លុយអ្នកចាយលើអី'), adLbl2: P('Ads (Facebook / TikTok)', 'លុយបូស (Facebook / TikTok)'), feeLbl2: P('Our service', 'ថ្លៃឈ្នួលយើង'), totalLbl: P('Total', 'សរុប'), fromLbl: P('Starting from', 'ចាប់ពី'), quick, stats, objs, objAria: P('Campaign goal', 'គោលដៅ Ads'), k2Lbl: obj === 'msg' ? P('new messages', 'មេសេចចូល') : P('video views', 'អ្នកមើលវីដេអូ'),
      objDesc: obj === 'msg' ? P('Best when you sell by chat: ads that bring people straight into Messenger.', 'ល្អសម្រាប់ហាងលក់តាមឆាត៖ Ads ដែលនាំភ្ញៀវចូលឆាតក្នុង Messenger ផ្ទាល់។') : P('Best for new brands, launches and videos: show your Page to as many people as possible.', 'ល្អសម្រាប់ម៉ាកថ្មី ផលិតផលថ្មី និងវីដេអូ៖ បង្ហាញ Page របស់អ្នកដល់មនុស្សឲ្យបានច្រើនបំផុត។'), cVal: String(cv), cTotal: fmt$(cv), cAd: fmt$(E.ad), cVat: fmt$(E.vat), cFee: fmt$(E.fee), cSave: P('You save ' + fmt$(E.save) + ' / month vs the standard plan', 'អ្នកចំណេញ ' + fmt$(E.save) + ' / ខែ បើធៀបនឹងសេវាធម្មតា'),
      onB: (e) => { const v = parseInt(e && e.target ? e.target.value : '500', 10); if (!isNaN(v)) this.setState({ b: v }); },
      h2lh: km ? '1.4' : '1.15', popular: P('MOST POPULAR', 'គេរើសច្រើនជាងគេ'), perMonth: P('/ month', '/ ខែ'), estLabel: P('ESTIMATED / MONTH', 'ប្រហែលបាន / ខែ'),
      reachLbl: P('people reached', 'មនុស្សឃើញ Ads'), choose: P('Choose this plan', 'យកកញ្ចប់នេះ'),
      calcEye: P('// ESTIMATE YOUR RESULTS', '// គិតមើលខ្លួនឯង'), calcH: P('How far can your monthly budget go?', 'ចាយប៉ុន្មាន បានប៉ុន្មាន?'),
      calcP: P('Move the slider to your all-in monthly budget. We split it into ad budget, tax and service, then estimate results using real Cambodia market costs.', 'អូសរើសលុយដែលចង់ចាយក្នុងមួយខែ។ យើងចែកឲ្យឃើញថា លុយបូសប៉ុន្មាន ពន្ធប៉ុន្មាន ថ្លៃឈ្នួលប៉ុន្មាន ហើយប្រហែលបានភ្ញៀវប៉ុន្មាន តាមថ្លៃបូសពិតនៅខ្មែរ។'),
      budgetLbl: P('All-in monthly budget', 'លុយចាយក្នុងមួយខែ'), adLbl: P('Goes to ads (Meta / TikTok)', 'លុយបូស (Facebook / TikTok)'), feeLbl: P('Page management and reporting', 'ថ្លៃឈ្នួលកាន់ផេក និងបូស'), vatLbl: P('VAT 10% on ads', 'ពន្ធ VAT 10%'),
      calcNote: P('Estimates only, not a guarantee. Real results depend on your product, price, content, audience and season, and follow platform updates.', 'លេខនេះគ្រាន់តែប្រហែល មិនមែនធានាទេ។ បានច្រើនឬតិច អាស្រ័យលើទំនិញ តម្លៃ រូប/វីដេអូ មនុស្សមើល រដូវលក់ និងការធ្វើបច្ចុប្បន្នភាពរបស់ Facebook និង TikTok។'),
      howH: P('How we estimate', 'លេខទាំងនេះ គិតម៉េច?'),
      how: km ? ['Facebook និង TikTok កាត់ពន្ធ VAT 10% ពីលុយបូស (យើងគិតបញ្ចូលរួចហើយ)', 'ថ្លៃឈ្នួលកញ្ចប់ផ្តាច់ថោកជាងសេវាធម្មតា ព្រោះអ្នកបង់មុនខែម្តង', 'ឲ្យ Ads ចេញ ១,០០០ ដង (CPM) នៅខ្មែរ អស់ប្រហែល $1.5 – $3.5', 'បានមេសេចមួយ អស់ប្រហែល $0.6 – $1.5', 'ម្នាក់ៗឃើញ Ads ប្រហែល ២ ដង', 'យើងកែលេខទាំងនេះជាប្រចាំ តាមលទ្ធផលបូសពិតៗ']
               : ['Meta and TikTok add 10% VAT on ad spend (already included in the price)', 'The all-in service fee is lower than the standard plan because you prepay monthly', 'Cambodia ad delivery cost (CPM) of about $1.5 – $3.5 per 1,000 impressions', 'Cost per message of about $0.6 – $1.5', 'Average frequency of about 1.8 views per person', 'We review these figures regularly against live campaign data'],
      rulesH: P('What “all-in” means', 'កញ្ចប់ផ្តាច់ គឺម៉េច?'),
      rules: km ? ['ខែមួយបង់តែម្តង រួមលុយបូស ពន្ធ VAT និងថ្លៃឈ្នួលរួចហើយ', 'បង់គ្រប់ ១០០% មុនចាប់បូសខែនីមួយៗ។ ខែក្រោយចង់ឈប់ ឬប្តូរកញ្ចប់ក៏បាន', 'អ្នកផ្ញើរូប វីដេអូ និង Caption មក។ យើងបូសឲ្យ', 'លុយបូសចាយមិនអស់ ទុកបូសបន្តខែក្រោយ (អត់ដកជាលុយវិញទេ)', 'ថ្លៃឈ្នួល អត់សងវិញទេ ពេលយើងចាប់ផ្តើមបូសខែនោះហើយ', 'រាល់ខែ អ្នកឃើញច្បាស់ថា ចាយអស់ប៉ុន្មាន បានប៉ុន្មាន']
                 : ['One monthly payment covering ad budget, VAT and service', '100% paid before each month starts; stop or switch plans for the next month', 'You provide the photos, videos and post copy; we set up and boost them', 'Unspent ad budget rolls over to the next month (no cash refund)', 'The service fee is non-refundable once work for that month has started', 'You get a real spend and results report every month'],
      ctaH: P('Not sure which plan fits?', 'នៅមិនដឹងរើសកញ្ចប់ណា?'), ctaP: P('Send us your Page link. We’ll recommend a plan and a realistic estimate for your business.', 'ផ្ញើ Link ផេកមក យើងជួយមើល ហើយប្រាប់ថាកញ្ចប់ណាត្រូវនឹងហាងអ្នក។') };
'''
a = "    return { km, en: !km,"; assert html.count(a) == 1
html = html.replace(a, code + "    return { ...pl, km, en: !km,")
a = "this.state = { lang: null, menu: false };"; assert html.count(a) == 1
html = html.replace(a, "this.state = { lang: null, menu: false, b: 600, obj: 'msg', pf: 0 };")
open('/home/claude/adsadviser/project/Plans.dc.html', 'w').write(html); print('ok')

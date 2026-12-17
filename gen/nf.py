import sys; sys.path.insert(0,'/home/claude/adsadviser/gen')
from common import *
CARD='border:1px solid rgba(255,255,255,.08);border-radius:20px;background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.012));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)'
big='''<div aria-hidden="true" class="rv" style="position:relative;display:inline-block;margin:0 auto 8px">
<span class="grad" style="font-family:'Space Grotesk';font-weight:700;font-size:clamp(120px,22vw,240px);line-height:1;letter-spacing:-.04em;animation:sheen404 6s linear infinite;display:block">404</span>
<span style="position:absolute;left:0;right:0;top:50%;height:2px;background:linear-gradient(90deg,transparent,#6AA8FF,transparent);box-shadow:0 0 18px #6AA8FF;animation:scan 3.2s ease-in-out infinite"></span>
</div>
<style>@keyframes sheen404{to{background-position:-200% 0}}@keyframes scan{0%,100%{transform:translateY(-70px);opacity:0}15%,85%{opacity:1}50%{transform:translateY(70px)}}</style>'''
btn_pri="background:linear-gradient(110deg,#C9CDD5 15%,#FFFFFF 45%,#E6E8EC 55%,#B6BBC5 85%);color:#0A0D14;font-weight:600;padding:0 24px;height:52px;border-radius:14px;display:inline-flex;align-items:center"
btn_sec="border:1px solid rgba(255,255,255,.16);color:#EEF0F4;font-weight:600;padding:0 24px;height:52px;border-radius:14px;display:inline-flex;align-items:center"
btns=lambda home,chat: f'<div class="rv d2" style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:34px"><a href="Main.dc.html" style="{btn_pri}">{home}</a><a href="https://t.me/adssupportz" style="{btn_sec}">{chat}</a></div>'
links=[('Services.dc.html','Our services','សេវាកម្មរបស់យើង','See everything we can help with.','មើលសេវាទាំងអស់ដែលយើងអាចជួយបាន។'),
('Main.dc.html#pricing','Pricing','តម្លៃ','Plans and prices.','កញ្ចប់ និងតម្លៃសេវា។'),
('Main.dc.html#faq','FAQ','សំណួរញឹកញាប់','Quick answers to common questions.','ចម្លើយរហ័សលើសំណួរដែលគេសួរញឹកញាប់។'),
('Contact.dc.html','Contact','ទំនាក់ទំនង','Telegram, phone, Messenger or email.','Telegram ទូរស័ព្ទ Messenger ឬអ៊ីមែល។')]
cards='<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;max-width:1040px;margin:64px auto 0;text-align:left">'+''.join(
 f'<a href="{h}" class="lift" style="{CARD};padding:22px;display:block;color:#EEF0F4">'+bi(f'<p style="margin:0;font-weight:600;font-size:17px">{tk} <span style="color:#6AA8FF">→</span></p><p style="margin:6px 0 0;font-size:14px;color:#A3A9B6">{dk}</p>',f'<p style="margin:0;font-weight:600;font-size:17px">{te} <span style="color:#6AA8FF">→</span></p><p style="margin:6px 0 0;font-size:14px;color:#A3A9B6">{de}</p>')+'</a>' for h,te,tk,de,dk in links)+'</div>'
body=f'''<section style="position:relative;max-width:1240px;margin:0 auto;padding:70px 24px 20px;text-align:center">
{big}
'''+bi(f'''<p class="rv" style="margin:0;font-family:'JetBrains Mono',monospace;font-size:13px;font-weight:600;letter-spacing:.18em;color:#C9DDFF">// រកមិនឃើញទំព័រ</p>
<h1 class="rv d1" style="margin:16px auto 0;max-width:820px;font-family:'Kantumruy Pro';font-weight:700;font-size:clamp(30px,5vw,48px);line-height:1.4"><span class="chrome">សុំទោស! រកមិនឃើញទំព័រនេះទេ</span></h1>
<p class="rv d2" style="margin:16px auto 0;max-width:620px;font-size:18px;color:#A3A9B6">Link នេះអាចខុស ឬទំព័រត្រូវបានផ្លាស់ទីហើយ។ សូមត្រឡប់ទៅទំព័រដើម ឬឆាតមកយើង យើងរីករាយជួយ។</p>'''+btns('ត្រឡប់ទៅទំព័រដើម','ឆាតមកយើង'),
f'''<p class="rv" style="margin:0;font-family:'JetBrains Mono',monospace;font-size:13px;font-weight:600;letter-spacing:.18em;color:#C9DDFF">// PAGE NOT FOUND</p>
<h1 class="rv d1" style="margin:16px auto 0;max-width:820px;font-family:'Space Grotesk';font-weight:700;font-size:clamp(32px,5.4vw,54px);line-height:1.1;letter-spacing:-.02em"><span class="chrome">Sorry, we can't find this page</span></h1>
<p class="rv d2" style="margin:16px auto 0;max-width:620px;font-size:18px;color:#A3A9B6">The link may be wrong, or the page has moved. Go back home, or chat with us and we'll help.</p>'''+btns('Back to home','Chat with us'))+cards+'''
</section>
'''
open('/home/claude/adsadviser/project/NotFound.dc.html','w').write(HEAD.format(title='Page not found — Ads Adviser',logo=LOGO)+body+FOOT.format(logo=LOGO,h=1500,cur='none'))
print('ok')

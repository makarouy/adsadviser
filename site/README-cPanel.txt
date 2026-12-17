ADS ADVISER — របៀបដាក់ Website លើ cPanel
===========================================

មុនពេលចាប់ផ្តើម
- Domain adsadviser.com ត្រូវភ្ជាប់ទៅ Hosting រួចហើយ (Nameserver ឬ A record)
- Hosting ត្រូវជា Apache ឬ LiteSpeed (cPanel ស្ទើរតែទាំងអស់គឺបែបនេះ)

ជំហាន
1. Login ចូល cPanel › File Manager › បើក Folder public_html
2. ចុច Settings (ខាងស្តាំលើ) › ធីក "Show Hidden Files (dotfiles)" › Save
3. លុបឯកសារចាស់ៗក្នុង public_html ចេញ (បើមាន ដូចជា index.html ឬ default.html)
4. ចុច Upload › ជ្រើស ZIP នេះ (Ads-Adviser-Website.zip)
5. ត្រឡប់មក public_html › ចុចស្តាំលើ ZIP › Extract › ជ្រើស /public_html
   ត្រូវប្រាកដថា index.html, .htaccess និង Folder assets នៅផ្ទាល់ក្នុង public_html
   (មិនមែននៅក្នុង Folder រងផ្សេងទៀតទេ)
6. លុប ZIP ចេញពី public_html ក្រោយ Extract រួច
7. cPanel › SSL/TLS Status (ឬ Let's Encrypt / AutoSSL) › បើក SSL ឲ្យ adsadviser.com និង www
8. បើក https://adsadviser.com ដើម្បីពិនិត្យ

ពិនិត្យក្រោយដាក់រួច
- https://adsadviser.com/services            (Link ស្អាត មិនមាន .html)
- https://adsadviser.com/help-center/facebook-account-hacked
- https://adsadviser.com/abc                  (ត្រូវបង្ហាញទំព័រ 404)
- https://adsadviser.com/?lang=en             (បើកជាភាសាអង់គ្លេស)

បន្ទាប់ពី Website ដំណើរការ
- Google Search Console › បន្ថែម adsadviser.com › Submit sitemap: https://adsadviser.com/sitemap.xml
- Google Business Profile › ដាក់ Link Website
- ប្តូរ Link នៅលើ Facebook Page, TikTok, Instagram bio ទៅ https://adsadviser.com

បញ្ហាទូទៅ
- Link /services បង្ហាញ 404: ពិនិត្យថា .htaccess ត្រូវបាន Upload (បើក Show Hidden Files)
  ហើយ Hosting បើក mod_rewrite (សួរក្រុមហ៊ុន Hosting បើមិនប្រាកដ)
- ពុម្ពអក្សរខ្មែរមិនស្អាត: ពុម្ពអក្សរទាញពី Google Fonts ត្រូវការអ៊ីនធឺណិត វានឹងបង្ហាញត្រឹមត្រូវនៅលើ Browser ធម្មតា

ឯកសារក្នុង ZIP
index.html, services.html, about.html, contact.html, help-center.html,
privacy.html, terms.html, refund.html, 404.html
help-center/   — អត្ថបទ ៣០ (ទំព័រដាច់ៗសម្រាប់ Google)
assets/        — Logo, Grain, dc-lite.js (Runtime តូចសម្រាប់ Animation និង Interaction)
favicon*, og-image.jpg, sitemap.xml, robots.txt, site.webmanifest, .htaccess

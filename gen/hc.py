import sys, json; sys.path.insert(0,'/home/claude/adsadviser/gen')
from common import *
# ---------------- articles ----------------
def P(t,k,e): return {'t':t,'km':k,'en':e}
A=[
{'id':'page','cat':'page','mins':4,
 'km':'Page ត្រូវបិទ ឬត្រូវរឹតបន្តឹង៖ ត្រូវធ្វើអ្វីមុនគេ?','en':'Page restricted or unpublished: what to do first',
 'skm':'កុំភ័យ ហើយកុំទាន់បង្កើត Page ថ្មី។ នេះជាជំហានដំបូងដែលត្រូវធ្វើ។','sen':'Don’t panic, and don’t create a new Page yet. Here’s what to do first.',
 'b':[P('p','ជាធម្មតា Meta ប្រាប់មូលហេតុនៅក្នុងការជូនដំណឹង និងនៅក្នុង Account Quality (Business Support Home)។ ការអានមូលហេតុឲ្យច្បាស់ជាមុន គឺជាជំហានសំខាន់បំផុត។','Meta usually explains the reason in a notification and in Account Quality (Business Support Home). Reading the exact reason first is the most important step.'),
  P('h','ជំហានដែលត្រូវធ្វើ','Steps to take'),
  {'t':'steps','km':['បើក Business Support Home (Account Quality) ហើយជ្រើស Page ដែលមានបញ្ហា។','អានគោលការណ៍ (Policy) ដែល Meta បានបញ្ជាក់ថាត្រូវបានបំពាន។','លុប ឬកែមាតិកាដែលបង្កបញ្ហា (បើមាន)។','ចុច "Request review" នៅក្នុងផ្នែក "What you can do" ហើយពន្យល់ខ្លីៗ និងច្បាស់លាស់។','រង់ចាំលទ្ធផល។ ជាធម្មតាចំណាយពេលប្រហែល ១–២ ថ្ងៃ ប៉ុន្តែពេលខ្លះយូរជាងនេះ។'],
   'en':['Open Business Support Home (Account Quality) and select the affected Page.','Read the specific policy Meta says was violated.','Remove or edit the content that caused the issue, if any.','Select “Request review” under “What you can do” and explain your case briefly and clearly.','Wait for the decision. Reviews often take 1–2 days, but can take longer.']},
  P('tip','ចំនួនដងនៃការស្នើពិនិត្យឡើងវិញអាចមានកំណត់។ ដូច្នេះ ត្រូវដោះស្រាយមូលហេតុឲ្យរួចជាមុនសិន ទើបស្នើ។','The number of review requests can be limited, so fix the cause before you submit one.'),
  P('warn','កុំបង្កើត Page ឬអាខោនថ្មីច្រើន ដើម្បីគេចពីការរឹតបន្តឹង។ Meta អាចរឹតបន្តឹងអាខោនដែលបង្កើតឡើងដើម្បីគេចពីការលុបពីមុន។','Don’t create new Pages or accounts to get around a restriction. Meta can restrict accounts created to evade a previous removal.')]},
{'id':'hacked','cat':'security','mins':5,
 'km':'អាខោន Facebook ត្រូវ Hack៖ ជំហានបន្ទាន់','en':'Facebook account hacked: urgent steps',
 'skm':'ធ្វើឲ្យលឿន។ អ្នក Hack នៅក្នុងអាខោនកាន់តែយូរ ការទាញមកវិញកាន់តែពិបាក។','sen':'Act fast. The longer a hacker has access, the harder recovery becomes.',
 'b':[P('h','បើអ្នកនៅតែអាច Login បាន','If you can still log in'),
  {'t':'steps','km':['ប្តូរ Password ភ្លាមៗ ហើយកុំប្រើ Password ដដែលនៅកន្លែងផ្សេង។','ចូល Accounts Center › Password and security › Where you’re logged in ហើយ Log out ឧបករណ៍ដែលអ្នកមិនស្គាល់។','ពិនិត្យអ៊ីមែល និងលេខទូរស័ព្ទក្នុងអាខោន ថានៅជារបស់អ្នក។','បើក Two-factor authentication (2FA)។','ពិនិត្យ Page roles និង Admin ក្នុង Business Portfolio ហើយដកអ្នកដែលមិនស្គាល់ចេញ។'],
   'en':['Change your password immediately, and don’t reuse it anywhere else.','Go to Accounts Center › Password and security › Where you’re logged in, and log out of any device you don’t recognize.','Check that the email address and phone number on the account are still yours.','Turn on two-factor authentication (2FA).','Review Page roles and Business Portfolio admins, and remove anyone you don’t know.']},
  P('h','បើអ្នក Login មិនបាន','If you can’t log in'),
  {'t':'steps','km':['ចូល facebook.com/hacked ពីឧបករណ៍ដែលអ្នកធ្លាប់ប្រើ Login ពីមុន។','ជ្រើសជម្រើសដែលត្រូវនឹងស្ថានភាពរបស់អ្នក ហើយធ្វើតាមការណែនាំ។','បើ Meta សុំផ្ទៀងផ្ទាត់អត្តសញ្ញាណ សូមធ្វើតាម។ ដំណើរការនេះអាចចំណាយពេលច្រើនថ្ងៃ។','ពិនិត្យអ៊ីមែលចាស់របស់អ្នក។ Facebook តែងផ្ញើអ៊ីមែលពេលមានការប្តូរព័ត៌មាន ដែលអាចមាន Link សម្រាប់ការពារអាខោន។'],
   'en':['Go to facebook.com/hacked from a device you’ve used to log in before.','Choose the option that matches your situation and follow the instructions.','If Meta asks you to verify your identity, complete it. This can take several days.','Check your original email inbox. Facebook sends an email when login details change, which may include a link to secure your account.']},
  P('warn','កុំផ្តល់ Password ឬលេខកូដ 2FA ទៅអ្នកណាដែលផ្ញើសារមកក្លែងថាជា Meta។','Never share your password or 2FA codes with anyone who messages you claiming to be Meta.')]},
{'id':'2fa','cat':'security','mins':3,
 'km':'របៀបបើក Two-factor authentication (2FA)','en':'How to turn on two-factor authentication (2FA)',
 'skm':'ការពារដ៏ល្អបំផុតមួយ ដើម្បីកុំឲ្យអាខោនត្រូវ Hack។','sen':'One of the best ways to stop your account from being hacked.',
 'b':[P('p','2FA តម្រូវឲ្យមានលេខកូដបន្ថែម ពេល Login ពីឧបករណ៍ថ្មី។ ទោះបីអ្នក Hack ដឹង Password ក៏គេចូលមិនបានដែរ។','2FA asks for an extra code when someone logs in from a new device, so a stolen password alone isn’t enough to get in.'),
  P('h','ជំហាន','Steps'),
  {'t':'steps','km':['ចុចរូប Profile ឬម៉ឺនុយ ☰ › Settings & privacy › Settings។','ចូល Accounts Center (ឬ Meta Account) › Password and security។','ចុច Two-factor authentication ហើយជ្រើសអាខោនរបស់អ្នក។','ជ្រើសវិធី៖ Authentication app (ណែនាំ), SMS/WhatsApp ឬ Security key។','រក្សាទុក Recovery codes នៅកន្លែងសុវត្ថិភាព ក្រៅទូរស័ព្ទ។'],
   'en':['Tap your profile picture or the ☰ menu › Settings & privacy › Settings.','Open Accounts Center (or Meta Account) › Password and security.','Select Two-factor authentication, then choose your account.','Pick a method: authentication app (recommended), SMS/WhatsApp, or a security key.','Save your recovery codes somewhere safe, offline.']},
  P('tip','ឈ្មោះម៉ឺនុយអាចខុសគ្នាបន្តិច អាស្រ័យលើកំណែកម្មវិធី។ Accounts Center អាចបង្ហាញជា "Meta Account"។','Menu names can vary by app version. Accounts Center may appear as “Meta Account”.'),
  P('tip','Authentication app ដូចជា Google Authenticator មានសុវត្ថិភាពជាង SMS ព្រោះលេខកូដមិនពឹងលើលេខទូរស័ព្ទ។','An authenticator app such as Google Authenticator is safer than SMS, because the codes don’t depend on your phone number.')]},
{'id':'rejected','cat':'ads','mins':4,
 'km':'ហេតុអ្វី Ads ត្រូវ Reject និងរបៀបស្នើពិនិត្យឡើងវិញ','en':'Why ads get rejected, and how to request a review',
 'skm':'មូលហេតុទូទៅ និងអ្វីដែលត្រូវធ្វើ ដើម្បីឲ្យ Ads ដំណើរការវិញ។','sen':'The most common reasons, and what to do to get your ads running again.',
 'b':[P('p','Meta ពិនិត្យរូបភាព វីដេអូ អត្ថបទ ការកំណត់អ្នកមើល (Targeting) និងទំព័រដែល Ads នាំទៅ (Landing page)។','Meta reviews your images, video, text, targeting and the landing page your ad links to.'),
  P('h','មូលហេតុទូទៅ','Common reasons'),
  {'t':'list','km':['ការសន្យាលើសការពិត ដូចជា "ធានាលទ្ធផល ១០០%"','រូបភាពមុន/ក្រោយ (Before/After)','ផលិតផលដែលហាម ឬមានការរឹតបន្តឹង','និយាយចំៗពីលក្ខណៈផ្ទាល់ខ្លួនអ្នកមើល ដូចជា "តើអ្នកធាត់មែនទេ?"','Landing page មិនត្រូវនឹង Ads ឬ Link ខូច'],
   'en':['Exaggerated or misleading claims, such as “100% guaranteed results”','Before-and-after images','Prohibited or restricted products','Targeting personal attributes directly, such as “Are you overweight?”','A landing page that doesn’t match the ad, or a broken link']},
  P('h','អ្វីដែលត្រូវធ្វើ','What to do'),
  {'t':'steps','km':['បើក Ads Manager ឬ Account Quality ហើយអានមូលហេតុ។','ប្រៀបធៀប Ads និង Landing page ជាមួយគោលការណ៍ដែលបានបញ្ជាក់។','កែ Ads ហើយផ្ញើម្តងទៀត។','បើគិតថាការសម្រេចចិត្តខុស ចុច "Request review"។'],
   'en':['Open Ads Manager or Account Quality and read the reason.','Compare your ad and landing page against the policy named.','Edit the ad and resubmit it.','If you believe the decision is wrong, select “Request review”.']},
  P('warn','កុំ Duplicate Ads ដដែលដោយមិនកែ។ វានឹងត្រូវ Reject ម្តងទៀត ហើយការ Reject ច្រើនដងអាចធ្វើឲ្យអាខោន Ads ត្រូវរឹតបន្តឹង។','Don’t duplicate the same ad without changes. It will likely be rejected again, and repeated rejections can lead to ad account restrictions.')]},
{'id':'boost','cat':'ads','mins':3,
 'km':'Boost Post និង Ads Manager ខុសគ្នាយ៉ាងណា?','en':'Boost Post vs Ads Manager: what’s the difference?',
 'skm':'ពេលណាគួរ Boost ហើយពេលណាគួរប្រើ Ads Manager។','sen':'When to boost a post, and when to use Ads Manager instead.',
 'b':[P('p','Boost Post ងាយស្រួល និងលឿន៖ ជ្រើស Post មួយ កំណត់អ្នកមើល ថវិកា និងរយៈពេល។ Ads Manager ផ្តល់ការគ្រប់គ្រងពេញលេញ៖ គោលដៅ (Objective), កន្លែងបង្ហាញ (Placements), ការសាកល្បង A/B, Pixel និង Custom/Lookalike audiences។','Boosting a post is quick and simple: pick a post, then set an audience, budget and duration. Ads Manager gives you full control: campaign objectives, placements, A/B testing, Pixel tracking, and custom and lookalike audiences.'),
  P('h','គួរប្រើមួយណា?','Which should you use?'),
  {'t':'list','km':['Boost Post៖ ចង់បាន Like, Comment, Share លើ Post មួយ ឲ្យលឿន','Ads Manager៖ ចង់បានសារ Lead ការលក់ ហើយចង់វាស់លទ្ធផលឲ្យច្បាស់'],
   'en':['Boost Post: when you want quick engagement on a single post','Ads Manager: when you want messages, leads or sales, and results you can measure']},
  P('tip','ចាប់ផ្តើមពីគោលដៅជានិច្ច៖ បើចង់ឲ្យគេឆាតមក ត្រូវជ្រើសគោលដៅដែលនាំគេមក Messenger មិនមែនគោលដៅ Like ទេ។','Always start with the objective. If you want people to message you, choose an objective that sends them to Messenger, not one built for likes.')]},
{'id':'scam','cat':'security','mins':3,
 'km':'សារក្លែងថាជា "Meta Support"៖ របៀបចំណាំ','en':'Fake “Meta Support” messages: how to spot them',
 'skm':'ល្បិចបោកប្រាស់ទូទៅបំផុត ដែលធ្វើឲ្យ Page ត្រូវ Hack។','sen':'The most common scam behind hacked Pages.',
 'b':[P('p','អ្នកបោកប្រាស់ផ្ញើសារ ឬ Comment ថា Page របស់អ្នកនឹងត្រូវបិទ ដោយសាររំលោភ Copyright ឬគោលការណ៍ ហើយប្រាប់ឲ្យចុច Link ដើម្បី "Appeal"។ គោលបំណងគឺលួច Password និងលេខកូដ 2FA របស់អ្នក។','Scammers send messages or comments claiming your Page will be disabled for a copyright or policy violation, with a link to “appeal”. The goal is to steal your password and 2FA codes.'),
  P('h','សញ្ញាព្រមាន','Warning signs'),
  {'t':'list','km':['អ្នកផ្ញើជា Page ឬ Profile ដាក់ឈ្មោះ "Meta Support", "Page Policy" ជាមួយ Logo Meta','បង្ខំឲ្យធ្វើបន្ទាន់ ដូចជា "ក្នុងរយៈពេល ២៤ ម៉ោង"','Link មិនមែនជា facebook.com ឬ meta.com','សុំ Password លេខកូដ 2FA ឬរូបអត្តសញ្ញាណប័ណ្ណ'],
   'en':['The sender is a Page or profile named “Meta Support” or “Page Policy”, using a Meta logo','Pressure to act urgently, such as “within 24 hours”','A link that doesn’t go to facebook.com or meta.com','Requests for your password, 2FA code or ID photo']},
  P('h','អ្វីដែលត្រូវធ្វើ','What to do'),
  {'t':'steps','km':['កុំចុច Link។','ពិនិត្យការជូនដំណឹងពិតដោយផ្ទាល់ នៅក្នុង Business Support Home ឬ Support Inbox។','Report សារនោះ។','បើបានបញ្ចូលព័ត៌មានរួចហើយ ប្តូរ Password ភ្លាម ហើយធ្វើតាមអត្ថបទ "អាខោន Facebook ត្រូវ Hack"។'],
   'en':['Don’t click the link.','Check for real notices directly in Business Support Home or your Support Inbox.','Report the message.','If you already entered your details, change your password right away and follow our “Facebook account hacked” guide.']},
  P('tip','ការជូនដំណឹងពិតរបស់ Meta បង្ហាញនៅក្នុង Notifications, Support Inbox និង Account Quality មិនមែនតាមរយៈឆាត Messenger ពីអ្នកមិនស្គាល់ទេ។','Real Meta notices appear in your notifications, Support Inbox and Account Quality, not in Messenger chats from strangers.')]},
{'id':'tiktok','cat':'ads','mins':4,
 'km':'អាខោន TikTok Ads ត្រូវ Suspend៖ ត្រូវធ្វើអ្វី?','en':'TikTok ad account suspended: what to do',
 'skm':'ពិនិត្យ Account Health ហើយដាក់ Appeal ឲ្យទាន់ពេល។','sen':'Check Account Health and submit your appeal in time.',
 'b':[P('p','TikTok ពិនិត្យ Ads និងសកម្មភាពអាខោន។ ពេល Account Health ធ្លាក់ដល់កម្រិត "Poor" អាខោននឹងត្រូវ Suspend ហើយ Ads ទាំងអស់ត្រូវបញ្ឈប់។','TikTok reviews both your ads and account behaviour. When Account Health drops to “Poor”, the account is suspended and all ads stop delivering.'),
  P('h','ជំហានដាក់ Appeal','How to appeal'),
  {'t':'steps','km':['ចូល TikTok Ads Manager ហើយពិនិត្យ Tab Account Health ដើម្បីដឹងពីការបំពាន។','កែ ឬបិទ Ads ដែលបំពាន ហើយពិនិត្យ Landing page និងឯកសារអាជីវកម្ម។','ចុចរូប ? Help › Ad Assistant › Submit ticket។','ជ្រើស Account/Ad Review › Account Review › Account Suspension Appeal។','ពន្យល់ករណីឲ្យច្បាស់ ហើយចុច Submit។ TikTok នឹងផ្ញើអ៊ីមែលពេលពិនិត្យរួច។'],
   'en':['Open TikTok Ads Manager and check the Account Health tab to see the violations.','Fix or pause the violating ads, and review your landing page and business details.','Click the ? Help icon › Ad Assistant › Submit ticket.','Choose Account/Ad Review › Account Review › Account Suspension Appeal.','Explain your case clearly and click Submit. TikTok emails you once the appeal is reviewed.']},
  P('warn','បើជាការបំពានលើកដំបូង អ្នកមានពេល ៣០ ថ្ងៃ ដើម្បីកែ ឬដាក់ Appeal។ បើមិនដោះស្រាយ ឬ Appeal ត្រូវបដិសេធ ការ Suspend អាចក្លាយជាអចិន្ត្រៃយ៍។','For a first violation, you have 30 days to fix the issues or appeal. If they remain, or the appeal is rejected, the suspension can become permanent.'),
  P('tip','ដាក់ Appeal តែម្តងសម្រាប់បញ្ហាមួយ។ ការដាក់ច្រើនដងក្នុងពេលខ្លី ធ្វើឲ្យការពិនិត្យយឺត។','File one appeal per issue. Submitting several in a short time slows the review down.')]},
{'id':'insta','cat':'security','mins':4,
 'km':'Instagram ត្រូវ Hack៖ របៀបទាញមកវិញ','en':'Instagram hacked: how to get it back',
 'skm':'ប្រើផ្លូវការរបស់ Instagram ផ្ទាល់ មិនមែនអ្នកដែលផ្ញើសារមកសន្យាជួយទេ។','sen':'Use Instagram’s official recovery tools, not strangers who message you offering help.',
 'b':[P('h','ជំហាន','Steps'),
  {'t':'steps','km':['ពិនិត្យអ៊ីមែលរបស់អ្នក រកសារពី security@mail.instagram.com។ សារនោះអាចមាន Link សម្រាប់បដិសេធការប្តូរព័ត៌មាន។','ចូល instagram.com/hacked ហើយបញ្ចូល Username អ៊ីមែល ឬលេខទូរស័ព្ទ។','ស្នើ Login link ឬ Security code តាមអ៊ីមែល ឬលេខទូរស័ព្ទ។','បើ Instagram សុំផ្ទៀងផ្ទាត់អត្តសញ្ញាណ ដូចជា Video selfie សូមធ្វើតាម។ វិធីនេះដំណើរការបាន លុះត្រាតែអាខោនមានរូបមុខរបស់អ្នក។','ពេលចូលបានវិញ ប្តូរ Password, Log out ឧបករណ៍ផ្សេង ហើយបើក 2FA។'],
   'en':['Check your inbox for an email from security@mail.instagram.com. It may include a link to undo the change.','Go to instagram.com/hacked and enter your username, email or phone number.','Request a login link or a security code by email or SMS.','If Instagram asks you to verify your identity, for example with a video selfie, complete it. This only works if your account has photos of your face.','Once you’re back in, change your password, log out of other devices and turn on 2FA.']},
  P('warn','កុំជឿអ្នកដែល DM មកសន្យាថាអាចទាញ Instagram មកវិញភ្លាមៗ ដោយសុំលុយជាមុន។ ភាគច្រើនជាការបោកប្រាស់។','Be wary of anyone who DMs you promising instant recovery for an upfront fee. Most are scams.')]},
{'id':'payment','cat':'ads','mins':3,
 'km':'Ads ឈប់ដំណើរការ ដោយសារការបង់ប្រាក់បរាជ័យ','en':'Ads stopped because a payment failed',
 'skm':'មូលហេតុទូទៅបំផុត ដែលធ្វើឲ្យ Ads ឈប់ដោយមិនដឹងខ្លួន។','sen':'One of the most common reasons ads suddenly stop delivering.',
 'b':[P('p','ពេលការបង់ប្រាក់បរាជ័យ Meta ផ្អាក Ads ហើយអាចបិទអាខោន Ads រហូតដល់អ្នកបង់ប្រាក់ជំពាក់រួច។','When a payment fails, Meta pauses your ads and can disable the ad account until the balance is paid.'),
  P('h','ពិនិត្យតាមលំដាប់','Check in this order'),
  {'t':'steps','km':['ចូល Billing & payments ក្នុង Ads Manager ហើយរកមើល Payment ដែលបរាជ័យ ឬប្រាក់ជំពាក់។','ពិនិត្យកាត៖ ផុតកំណត់? លុយមិនគ្រប់? ធនាគារបិទការបង់អនឡាញ ឬបង់ក្រៅប្រទេស?','កែ ឬបន្ថែមវិធីបង់ប្រាក់ថ្មី ហើយកំណត់ជា Default។','ចុច "Pay now" ដើម្បីទូទាត់ប្រាក់ជំពាក់។','ពិនិត្យ Account spending limit ផង ព្រោះបើដល់កំណត់ Ads ក៏ឈប់ដែរ។'],
   'en':['Open Billing & payments in Ads Manager and look for a failed payment or outstanding balance.','Check the card: is it expired, low on funds, or blocked by your bank for online or international payments?','Update the payment method or add a new one, and set it as the default.','Select “Pay now” to settle the outstanding balance.','Also check your account spending limit. Ads stop when it’s reached.']},
  P('tip','បន្ថែមវិធីបង់ប្រាក់បម្រុងមួយ ដើម្បីកុំឲ្យ Ads ឈប់ពេលកាតមេមានបញ្ហា។','Add a backup payment method so your ads keep running if the main card fails.'),
  P('warn','កុំបង្កើតអាខោន Ads ថ្មី ដើម្បីគេចពីប្រាក់ជំពាក់។ ត្រូវដោះស្រាយតាមវិធី Billing ផ្លូវការរបស់ Meta។','Don’t open a new ad account to get around an unpaid balance. Resolve it through Meta’s own billing steps.')]},
{'id':'admin','cat':'page','mins':4,
 'km':'បាត់សិទ្ធិ Admin លើ Page៖ ត្រូវធ្វើអ្វី?','en':'Lost admin access to your Page: what to do',
 'skm':'ពេលគេដកអ្នកចេញពី Page ឬអ្នកមិនឃើញ Page ក្នុងអាខោនរបស់អ្នកទៀត។','sen':'When you’ve been removed from your Page, or it no longer appears in your account.',
 'b':[P('h','ជំហាន','Steps'),
  {'t':'steps','km':['ការពារ Profile ផ្ទាល់ខ្លួនជាមុនសិន៖ ប្តូរ Password, Log out ឧបករណ៍មិនស្គាល់ ហើយបើក 2FA។','ពិនិត្យ Meta Business Suite › Settings › People និង Pages ថាអ្នកណាមានសិទ្ធិអ្វីខ្លះ។','បើនៅមាន Admin ផ្សេងដែលទុកចិត្តបាន សុំឲ្យគាត់បន្ថែមអ្នកវិញ។','បើ Page ត្រូវ Hack ហើយគ្មាន Admin ដែលទុកចិត្តបាន ប្រើជំនួយ Compromised Page របស់ Meta ក្នុង Business Help Center។','រៀបចំភស្តុតាងកម្មសិទ្ធិ៖ ឯកសារអាជីវកម្ម Screenshot ចាស់ៗ ប្រវត្តិបង់ប្រាក់ Ads។'],
   'en':['Secure your personal profile first: change your password, log out unknown devices and turn on 2FA.','Check Meta Business Suite › Settings › People and Pages to see who has which access.','If another trusted admin remains, ask them to add you back.','If the Page was hacked and no trusted admin remains, use Meta’s compromised Page support in the Business Help Center.','Prepare proof of ownership: business documents, older screenshots of your admin access and ad billing history.']},
  P('tip','កុំទុក Page ឲ្យមាន Admin តែម្នាក់។ ត្រូវមានយ៉ាងហោចណាស់ ២ នាក់ដែលទុកចិត្តបាន ហើយទាំងពីរត្រូវបើក 2FA។','Never leave a Page with a single admin. Keep at least two trusted admins, both with 2FA on.')]},
{'id':'disabled','cat':'page','mins':3,
 'km':'Profile Facebook ត្រូវបិទ ដោយសារបំពានគោលការណ៍','en':'Facebook profile disabled for a policy violation',
 'skm':'ខុសពីការត្រូវ Hack។ របៀបស្នើពិនិត្យឡើងវិញ។','sen':'Different from being hacked. How to ask for a review.',
 'b':[P('p','បើ Facebook បិទ Profile ដោយសារបំពាន Community Standards អ្នកនឹងឃើញសារនោះពេល Login។ ជាធម្មតាមានជម្រើសដើម្បីមិនយល់ព្រមនឹងការសម្រេចចិត្ត ក្នុងរយៈពេលកំណត់។','If Facebook disables your profile for violating the Community Standards, you’ll see a notice when you try to log in. There’s usually an option to disagree with the decision within a set time.'),
  P('h','ជំហាន','Steps'),
  {'t':'steps','km':['Login ហើយអានការជូនដំណឹង និងរយៈពេលដែលអាចស្នើពិនិត្យបាន។','ចុចជម្រើស ដើម្បីមិនយល់ព្រម ឬស្នើពិនិត្យឡើងវិញ ហើយធ្វើតាមការណែនាំ។','ត្រៀមរូបអត្តសញ្ញាណប័ណ្ណ បើ Facebook សុំផ្ទៀងផ្ទាត់។','ស្នើតែម្តង ហើយរង់ចាំលទ្ធផល។'],
   'en':['Log in and read the notice, including how long you have to request a review.','Choose the option to disagree or request a review, and follow the instructions.','Have a photo ID ready in case Facebook asks you to confirm your identity.','Submit once, then wait for the outcome.']},
  P('tip','បើអាខោនរបស់អ្នកនៅដំណើរការ ប៉ុន្តែត្រូវ Hack សូមប្រើ facebook.com/hacked ជំនួសវិញ។','If your account is still active but has been hacked, use facebook.com/hacked instead.')]},
{'id':'checklist','cat':'security','mins':3,
 'km':'Checklist ការពារ Page ប្រចាំខែ','en':'Monthly Page security checklist',
 'skm':'៥ នាទីក្នុងមួយខែ ដើម្បីកាត់បន្ថយហានិភ័យត្រូវ Hack។','sen':'Five minutes a month to cut your risk of being hacked.',
 'b':[{'t':'list','km':['Admin ទាំងអស់បើក 2FA','ដក Admin ឬបុគ្គលិកចាស់ដែលលែងធ្វើការចេញ','គ្រប់គ្រង Page តាម Business Portfolio មិនមែនតាម Profile តែម្នាក់','បើក Login alerts និងដំណើរការ Security Checkup','ពិនិត្យ Where you’re logged in ហើយ Log out ឧបករណ៍មិនស្គាល់','លុប Browser extension និងកម្មវិធីដែលមិនស្គាល់ចេញ','ប្រើអ៊ីមែលដាច់ដោយឡែក និង Password ខ្លាំងសម្រាប់អាខោន Admin'],
   'en':['Every admin has 2FA turned on','Former staff and unused admins are removed','The Page is managed through a Business Portfolio, not a single personal profile','Login alerts are on and Security Checkup has been run','“Where you’re logged in” is reviewed and unknown devices are logged out','Unknown browser extensions and connected apps are removed','Admin accounts use a dedicated email and a strong, unique password']},
  P('tip','ចង់ឲ្យយើងពិនិត្យជូន? ឆាតមក យើងអាចធ្វើ Security audit លើ Page និង Business Portfolio របស់អ្នក។','Want us to check it for you? Message us and we’ll run a security audit of your Page and Business Portfolio.')]},
{'id':'ttban','cat':'page','mins':3,
 'km':'អាខោន TikTok ត្រូវ Ban៖ របៀបដាក់ Appeal','en':'TikTok account banned: how to appeal',
 'skm':'ដាក់ Appeal ពីការជូនដំណឹងក្នុងកម្មវិធីផ្ទាល់។','sen':'Appeal directly from the notification in the app.',
 'b':[P('p','បើ TikTok ដាក់កំហិត ឬ Ban អាខោន អ្នកអាចដាក់ Appeal តាមការជូនដំណឹងដែលទទួលបាន។ អាខោនដែលត្រូវ Ban នៅតែអាច Login ដើម្បីដាក់ Appeal និងទាញយកទិន្នន័យផ្ទាល់ខ្លួនបាន។','If TikTok restricts or bans your account, you can appeal from the notification you receive. A banned account can still log in to submit an appeal and download its data.'),
  P('h','ជំហាន','Steps'),
  {'t':'steps','km':['បើកកម្មវិធី TikTok ហើយចុច Inbox។','ចុច System notifications › Account updates។','ចុចលើការជូនដំណឹងអំពីការដាក់កំហិត។','ចុច Appeal ហើយពន្យល់ខ្លីៗ និងច្បាស់ ព្រមទាំងភ្ជាប់ភស្តុតាងបើមាន។','ដាក់ Appeal តែម្តងសម្រាប់ការសម្រេចចិត្តនីមួយៗ ហើយរង់ចាំលទ្ធផល។'],
   'en':['Open the TikTok app and tap Inbox.','Tap System notifications › Account updates.','Tap the notification about the restriction.','Tap Appeal, explain your case briefly and clearly, and add evidence if the form allows.','Submit one appeal per decision, then wait for the outcome.']},
  P('tip','កុំលុបវីដេអូដែលត្រូវដកចេញ មុនពេលដាក់ Appeal។ ទាញយកទិន្នន័យរបស់អ្នកទុកជាមុនសិន។','Don’t delete removed videos before appealing, and download your data first.')]},
{'id':'tt2sv','cat':'security','mins':3,
 'km':'របៀបបើក 2-step verification លើ TikTok','en':'How to turn on 2-step verification on TikTok',
 'skm':'ការពារអាខោន TikTok និង TikTok Business Center។','sen':'Protect your TikTok account and your TikTok Business Center.',
 'b':[P('h','អាខោន TikTok','Your TikTok account'),
  {'t':'steps','km':['ចូល Profile › ម៉ឺនុយ ☰ › Settings and privacy។','ចុច Security & permissions › 2-step verification។','ជ្រើសយ៉ាងហោចណាស់ ២ វិធី (SMS, Email ឬ Password) ហើយចុច Turn on។','ដំណើរការ Security Checkup នៅកន្លែងដដែល ដើម្បីភ្ជាប់ទាំងលេខទូរស័ព្ទ និងអ៊ីមែល។'],
   'en':['Go to Profile › ☰ menu › Settings and privacy.','Tap Security & permissions › 2-step verification.','Choose at least two methods (SMS, email or password) and tap Turn on.','Run Security Checkup in the same section to link both a phone number and an email.']},
  P('h','TikTok Business Center (សម្រាប់ Ads)','TikTok Business Center (for ads)'),
  {'t':'steps','km':['Login ចូល TikTok Business Center ជា Admin។','ចុច Business Settings › Settings។','នៅផ្នែក Security ចុច Edit លើ 2-step verification ហើយជ្រើស Admins Only ឬ All members។','ចុច Confirm។'],
   'en':['Log in to TikTok Business Center as an admin.','Click Business Settings › Settings.','In the Security section, edit 2-step verification and select Admins only or All members.','Click Confirm.']},
  P('tip','ការបើក 2-step verification សម្រាប់សមាជិកទាំងអស់ គឺជាការអនុវត្តល្អបំផុត។','Turning on 2-step verification for all members is best practice.')]},
{'id':'igdisabled','cat':'page','mins':3,
 'km':'អាខោន Instagram ត្រូវ Suspend ឬបិទ','en':'Instagram account suspended or disabled',
 'skm':'ត្រូវដាក់ Appeal ក្នុងរយៈពេលកំណត់ មុនអាខោនត្រូវលុបជាអចិន្ត្រៃយ៍។','sen':'Appeal within the deadline, before the account is permanently removed.',
 'b':[P('p','ពេលអាខោន Instagram ត្រូវ Suspend ដោយសារបំពានគោលការណ៍ អ្នកនឹងឃើញសារនោះពេល Login ព្រមទាំងកាលបរិច្ឆេទចុងក្រោយសម្រាប់ដាក់ Appeal។','When an Instagram account is suspended for a policy violation, you’ll see a notice when you log in, along with the deadline to appeal.'),
  P('h','ជំហាន','Steps'),
  {'t':'steps','km':['បើក Instagram ហើយ Login ដោយ Username និង Password។','អានការជូនដំណឹង និងកាលបរិច្ឆេទចុងក្រោយ។','ចុច "Disagree with decision" ហើយធ្វើតាមការណែនាំ។','បើគេសុំផ្ទៀងផ្ទាត់អត្តសញ្ញាណ (ដូចជា Video selfie) សូមធ្វើតាម។','រង់ចាំលទ្ធផលតាមអ៊ីមែល ឬក្នុងកម្មវិធី។'],
   'en':['Open Instagram and log in with your username and password.','Read the notice and note the appeal deadline.','Select “Disagree with decision” and follow the steps.','If asked to verify your identity, for example with a video selfie, complete it.','Wait for the outcome by email or in the app.']},
  P('warn','កុំរង់ចាំដល់ថ្ងៃចុងក្រោយ។ បើហួសកំណត់ អាខោនអាចត្រូវបិទជាអចិន្ត្រៃយ៍ ហើយមិនអាចស្នើពិនិត្យបានទៀតទេ។','Don’t wait until the last day. Once the deadline passes, the account can be permanently disabled with no further review.')]},
{'id':'ig2fa','cat':'security','mins':2,
 'km':'របៀបបើក 2FA លើ Instagram','en':'How to turn on 2FA on Instagram',
 'skm':'Instagram 2FA ឥឡូវគ្រប់គ្រងនៅក្នុង Accounts Center។','sen':'Instagram 2FA is now managed in Accounts Center.',
 'b':[P('h','ជំហាន','Steps'),
  {'t':'steps','km':['ចូល Profile ហើយចុចម៉ឺនុយ ☰។','ចុច Accounts Center › Password and security។','ចុច Two-factor authentication ហើយជ្រើសអាខោន Instagram របស់អ្នក។','ជ្រើស Authentication app (ណែនាំ), SMS/WhatsApp ឬ Security key។','រក្សាទុក Backup codes នៅកន្លែងសុវត្ថិភាព។'],
   'en':['Go to your profile and tap the ☰ menu.','Tap Accounts Center › Password and security.','Tap Two-factor authentication and select your Instagram account.','Choose an authentication app (recommended), SMS/WhatsApp or a security key.','Save your backup codes somewhere safe.']},
  P('tip','បើ Instagram និង Facebook ភ្ជាប់គ្នាក្នុង Accounts Center អ្នកអាចការពារទាំងពីរពីអេក្រង់តែមួយ។','If your Instagram and Facebook accounts are linked in Accounts Center, you can protect both from the same screen.')]},
{'id':'access','cat':'page','mins':3,
 'km':'ផ្តល់សិទ្ធិគ្រប់គ្រង Page ដោយសុវត្ថិភាព','en':'Giving someone access to your Page safely',
 'skm':'Full control, Partial control និង Task access ខុសគ្នាយ៉ាងណា។','sen':'How full control, partial control and task access differ.',
 'b':[P('p','Facebook ឥឡូវមានសិទ្ធិពីរប្រភេទ៖ Facebook access (Full control ឬ Partial control) និង Task access។ អ្នកដែលមាន Task access ធ្វើការតាម Meta Business Suite ឬ Ads Manager តែមិនអាចប្តូរចូលជា Page បានទេ។','Facebook now offers two kinds of access: Facebook access (full or partial control) and task access. People with task access work through Meta Business Suite or Ads Manager, but can’t switch into the Page itself.'),
  P('h','គួរផ្តល់សិទ្ធិអ្វីដល់អ្នកណា?','Who should get what?'),
  {'t':'list','km':['Full control៖ តែម្ចាស់អាជីវកម្ម ឬដៃគូដែលទុកចិត្តបំផុតប៉ុណ្ណោះ','Partial control៖ បុគ្គលិកដែលគ្រប់គ្រងមាតិកា សារ និង Comment','Task access៖ Agency អ្នករត់ Ads ឬអ្នកវិភាគ ដែលមិនចាំបាច់ចូលជា Page'],
   'en':['Full control: business owners or your most trusted partners only','Partial control: staff who manage content, messages and comments','Task access: agencies, advertisers or analysts who don’t need to act as the Page']},
  P('warn','អ្នកដែលមាន Full control មានសិទ្ធិដូចអ្នកដែរ៖ គេអាចដកអ្នកចេញ ឬលុប Page បាន។ ផ្តល់ Full control តែអ្នកដែលទុកចិត្តពិតប្រាកដ។','Anyone with full control has the same power as you: they can remove you or delete the Page. Only give full control to people you fully trust.'),
  P('tip','Page ត្រូវមានយ៉ាងហោចណាស់ម្នាក់ដែលមាន Full control ជានិច្ច។ ល្អបំផុតគឺ ២ នាក់ដែលទុកចិត្តបាន ហើយទាំងពីរបើក 2FA។','A Page must always have at least one person with full control. Ideally keep two trusted people, both with 2FA on.')]},
{'id':'adrestrict','cat':'ads','mins':3,
 'km':'អាខោន Ads ឬ Page ត្រូវរឹតបន្តឹងមិនឲ្យផ្សាយ','en':'Ad account or Page restricted from advertising',
 'skm':'ការ Reject Ads មួយ និងការរឹតបន្តឹងអាខោន គឺជារឿងពីរផ្សេងគ្នា។','sen':'A rejected ad and a restricted account are two different things.',
 'b':[P('p','Meta ពិនិត្យ Ads នីមួយៗ ហើយពិនិត្យអាកប្បកិរិយារបស់អ្នកផ្សាយដាច់ដោយឡែក។ បើអាខោនត្រូវរឹតបន្តឹង អាខោន Ads, Page ឬ Profile នោះមិនអាចប្រើផ្សាយពាណិជ្ជកម្មបានទៀតទេ។','Meta reviews individual ads and, separately, advertiser behaviour. If an asset is restricted, that ad account, Page or profile can no longer be used to advertise.'),
  P('h','ជំហាន','Steps'),
  {'t':'steps','km':['បើក Business Support Home ហើយជ្រើស Account status overview។','ជ្រើសអាខោន ឬ Page ដែលត្រូវរឹតបន្តឹង ហើយអានមូលហេតុ។','ដោះស្រាយមូលហេតុជាមុន ដូចជាលុប Ads ដែលបំពាន ឬកែ Landing page។','នៅផ្នែក What you can do ចុច Request review។'],
   'en':['Open Business Support Home and select Account status overview.','Select the restricted ad account or Page and read the reason.','Fix the cause first, for example by removing violating ads or correcting the landing page.','Under What you can do, select Request review.']},
  P('tip','មានតែ Admin ទេដែលអាចស្នើពិនិត្យបាន ហើយចំនួនដងមានកំណត់។ ជាធម្មតាការពិនិត្យចំណាយពេលប្រហែល ៤៨ ម៉ោង ប៉ុន្តែអាចយូរជាងនេះ។','You must be an admin to request a review, and the number of requests is limited. Reviews typically take around 48 hours, but can take longer.')]},
{'id':'igstatus','cat':'page','mins':3,
 'km':'ពិនិត្យ Account Status លើ Instagram','en':'Check your Instagram Account Status',
 'skm':'ដឹងថាមាតិកាណាត្រូវដកចេញ និងមុខងារណាដែលអ្នកប្រើមិនបាន។','sen':'See what was removed and which features you can’t use.',
 'b':[P('p','Account Status បង្ហាញថាមាតិកាណាខ្លះត្រូវដកចេញ មុខងារណាដែលអ្នកលែងប្រើបាន និងថាអាខោនអាចត្រូវបង្ហាញ (Recommend) ទៅអ្នកដែលមិន Follow ឬអត់។','Account Status shows what content was removed, which features you can no longer use, and whether your account can be recommended to people who don’t follow you.'),
  P('h','ជំហាន','Steps'),
  {'t':'steps','km':['ចូល Profile ហើយចុចម៉ឺនុយ ☰។','ចុច Account Status (នៅក្រោម More info and support)។','ពិនិត្យ Removed content និង Features you can’t use។','ចុចលើមាតិកាដែលអ្នកមិនយល់ព្រម ហើយចុច Request a review។'],
   'en':['Go to your profile and tap the ☰ menu.','Tap Account Status (under More info and support).','Review Removed content and Features you can’t use.','Tap any item you disagree with, then tap Request a review.']},
  P('tip','ពិនិត្យ Account Status ម្តងក្នុងមួយខែ ដើម្បីដឹងបញ្ហាមុនពេលវាធ្ងន់ធ្ងរ។','Check Account Status once a month to catch problems before they become serious.')]},
{'id':'igscam','cat':'security','mins':2,
 'km':'DM ក្លែងថាជា Instagram ឬ Meta លើ Instagram','en':'Fake Instagram or Meta DMs on Instagram',
 'skm':'ល្បិចលួច Password តាម DM ដែលអាជីវកម្មជួបញឹកញាប់។','sen':'A common DM trick used to steal business logins.',
 'b':[P('p','អ្នកបោកប្រាស់ផ្ញើ DM ថាអាខោនរបស់អ្នកបំពាន Copyright ឬនឹងត្រូវបិទ ហើយភ្ជាប់ Link ទៅទំព័រ Login ក្លែងក្លាយ។','Scammers send DMs claiming your account broke copyright rules or will be disabled, with a link to a fake login page.'),
  P('h','អ្វីដែលត្រូវធ្វើ','What to do'),
  {'t':'steps','km':['កុំចុច Link ហើយកុំផ្ញើ Password ឬលេខកូដ។','ពិនិត្យ Account Status ក្នុងកម្មវិធីផ្ទាល់ ដើម្បីដឹងថាមានបញ្ហាពិតឬអត់។','Report និង Block អ្នកផ្ញើ។','បើបានបញ្ចូលព័ត៌មានរួចហើយ ប្តូរ Password ហើយបើក 2FA ភ្លាមៗ។'],
   'en':['Don’t click the link, and never send your password or codes.','Check Account Status in the app to see whether there’s a real issue.','Report and block the sender.','If you already entered your details, change your password and turn on 2FA right away.']},
  P('tip','Instagram មិនផ្ញើ DM មកសុំ Password ឬលេខកូដ 2FA របស់អ្នកឡើយ។','Instagram doesn’t DM you to ask for your password or 2FA codes.')]},
{'id':'tthacked','cat':'security','mins':3,
 'km':'អាខោន TikTok ត្រូវ Hack៖ របៀបទាញមកវិញ','en':'TikTok account hacked: how to get it back',
 'skm':'ចាប់ផ្តើមពីការ Reset Password។ បើមិនបាន ប្រើ Report a problem។','sen':'Start with a password reset. If that fails, use Report a problem.',
 'b':[P('h','ជំហាន','Steps'),
  {'t':'steps','km':['នៅទំព័រ Login ចុច Forgot password ហើយ Reset តាមអ៊ីមែល ឬលេខទូរស័ព្ទរបស់អ្នក។','បើអ្នក Hack បានប្តូរអ៊ីមែល ឬលេខទូរស័ព្ទ ចូល Profile › Settings and privacy › Report a problem។','ត្រៀមភស្តុតាងកម្មសិទ្ធិ៖ Username អ៊ីមែល ឬលេខទូរស័ព្ទចាស់ និងឧបករណ៍ដែលអ្នកធ្លាប់ប្រើ។','ពេលចូលបានវិញ បើក 2-step verification ហើយដំណើរការ Security Checkup។'],
   'en':['On the login screen, tap Forgot password and reset it using your email or phone number.','If the hacker changed your email or phone, go to Profile › Settings and privacy › Report a problem.','Prepare proof of ownership: your username, previous email or phone number, and the devices you’ve used.','Once you’re back in, turn on 2-step verification and run Security Checkup.']},
  P('warn','ប្រើតែផ្លូវការរបស់ TikTok ប៉ុណ្ណោះ។ កុំជឿបញ្ជីអ៊ីមែល ឬអ្នកដែលសន្យាថាអាចទាញមកវិញភ្លាមៗ។','Only use TikTok’s official channels. Avoid unofficial email lists or anyone promising instant recovery.')]},
{'id':'ttreject','cat':'ads','mins':3,
 'km':'Ads TikTok ត្រូវ Reject៖ ប្រើ One Click Appeal','en':'TikTok ad rejected: use One Click Appeal',
 'skm':'ដាក់ Appeal ពី Ad list ក្នុង TikTok Ads Manager ផ្ទាល់។','sen':'Appeal directly from the ad list in TikTok Ads Manager.',
 'b':[P('h','ជំហាន','Steps'),
  {'t':'steps','km':['បើក TikTok Ads Manager › Campaign tab។','រក Ads ដែលត្រូវ Reject ក្នុង Ad list ឬ Ad group។','បើក One Click Appeal ហើយជ្រើសមូលហេតុ។','សរសេរការពន្យល់ (ចាំបាច់ ដល់ ២,០០០ តួអក្សរ) ហើយចុច Submit។'],
   'en':['Open TikTok Ads Manager › Campaign tab.','Find the rejected ad in your ad list or ad group.','Open One Click Appeal and choose a reason.','Write your explanation (required, up to 2,000 characters) and select Submit.']},
  P('tip','អ្នកអាចសរសេរ Appeal ជាភាសាណាក៏បាន ប៉ុន្តែ TikTok នឹងឆ្លើយតបជាភាសាអង់គ្លេស។','You can write the appeal in any language, but TikTok replies in English.'),
  P('warn','ដាក់ Appeal តែម្តងសម្រាប់បញ្ហាមួយ។ បើអាខោនកំពុងត្រូវ Suspend អ្នកមិនអាចដាក់ Appeal លើ Ads បានទេ រហូតដល់ការ Suspend ត្រូវដកចេញ។','File one appeal per issue. While your account is suspended, you can’t appeal ads until the suspension is lifted.')]},
{'id':'pixel','cat':'ads','mins':3,
 'km':'Meta Pixel ជាអ្វី ហើយហេតុអ្វីត្រូវការ?','en':'What is the Meta Pixel, and why do you need it?',
 'skm':'វាស់លទ្ធផលពិតពី Ads របស់អ្នក មិនមែនត្រឹមតែ Like ទេ។','sen':'Measure real results from your ads, not just likes.',
 'b':[P('p','Meta Pixel ជាកូដតូចមួយដែលដាក់លើ Website។ វាប្រាប់ Meta ថាមានអ្នកណាបានធ្វើសកម្មភាពអ្វីខ្លះ ក្រោយពេលឃើញ Ads ដូចជាមើលផលិតផល បំពេញ Form ឬទិញ។','The Meta Pixel is a small piece of code on your website. It tells Meta what people do after seeing your ads, such as viewing a product, submitting a form or making a purchase.'),
  P('h','អត្ថប្រយោជន៍','Why it matters'),
  {'t':'list','km':['វាស់ថា Ads នាំមកការលក់ ឬ Lead ប៉ុន្មាន','ឲ្យ Meta ស្វែងរកអ្នកដែលទំនងជាទិញ','បង្កើត Audience សម្រាប់ Retargeting អ្នកដែលធ្លាប់ចូល Website'],
   'en':['Measure how many sales or leads your ads actually drive','Help Meta find people who are more likely to buy','Build audiences to retarget people who visited your website']},
  {'t':'steps','km':['ចូល Events Manager ក្នុង Meta Business Suite។','បង្កើត Pixel (Dataset) ហើយភ្ជាប់ទៅ Website របស់អ្នក។','កំណត់ Events សំខាន់ៗ ដូចជា Lead ឬ Purchase។','ពិនិត្យថា Events ដំណើរការត្រឹមត្រូវ មុនពេលចាប់ផ្តើម Ads។'],
   'en':['Open Events Manager in Meta Business Suite.','Create a Pixel (dataset) and connect it to your website.','Set up key events, such as Lead or Purchase.','Check that events fire correctly before launching your ads.']},
  P('tip','បើអ្នកលក់តាម Messenger ច្រើនជាងតាម Website គោលដៅ Messages អាចសមជាង។ យើងអាចជួយជ្រើសឲ្យត្រូវ។','If you sell mostly through Messenger rather than a website, a messages objective may suit you better. We can help you choose.')]},
{'id':'objective','cat':'ads','mins':3,
 'km':'ជ្រើសគោលដៅ (Objective) Ads ឲ្យត្រូវ','en':'Choosing the right ad objective',
 'skm':'គោលដៅខុស = លុយខាត។ គោលដៅណាសមនឹងអាជីវកម្មអ្នក?','sen':'The wrong objective wastes money. Which one fits your business?',
 'b':[P('p','Meta បង្ហាញ Ads ទៅអ្នកដែលទំនងជាធ្វើសកម្មភាពតាមគោលដៅដែលអ្នកជ្រើស។ បើជ្រើស Engagement អ្នកនឹងបាន Like ប៉ុន្តែមិនប្រាកដថាបានអ្នកទិញទេ។','Meta shows your ads to the people most likely to take the action you choose. Pick Engagement and you’ll get likes, but not necessarily buyers.'),
  {'t':'list','km':['Awareness៖ ឲ្យមនុស្សច្រើនស្គាល់ម៉ាកយីហោ','Traffic៖ នាំមនុស្សទៅ Website','Engagement៖ Like, Comment, ឬសារ Messenger','Leads៖ ប្រមូលលេខទូរស័ព្ទ ឬព័ត៌មានអតិថិជន','Sales៖ ការលក់លើ Website (ត្រូវការ Pixel)'],
   'en':['Awareness: get your brand in front of more people','Traffic: send people to your website','Engagement: likes, comments or Messenger conversations','Leads: collect phone numbers or customer details','Sales: purchases on your website (requires the Pixel)']},
  P('tip','អាជីវកម្មភាគច្រើននៅកម្ពុជាលក់តាម Messenger។ ក្នុងករណីនេះ គោលដៅដែលនាំគេឆាតមកផ្ទាល់ តែងមានប្រសិទ្ធភាពជាង Boost ធម្មតា។','Many businesses in Cambodia sell through Messenger. In that case, an objective that drives conversations usually outperforms a standard boost.')]},
{'id':'igpro','cat':'page','mins':2,
 'km':'ប្តូរទៅ Instagram Professional Account','en':'Switch to an Instagram professional account',
 'skm':'ទទួលបាន Insights ប៊ូតុងទំនាក់ទំនង និងមុខងារផ្សាយពាណិជ្ជកម្ម។','sen':'Unlock insights, contact buttons and advertising tools.',
 'b':[P('p','Professional account (Business ឬ Creator) ផ្តល់ Insights ប៊ូតុង Contact និងសមត្ថភាព Boost Post។ អាខោនផ្ទាល់ខ្លួនធម្មតាមិនមានមុខងារទាំងនេះទេ។','A professional account (Business or Creator) gives you insights, contact buttons and the ability to boost posts, which personal accounts don’t have.'),
  {'t':'steps','km':['ចូល Profile › ម៉ឺនុយ ☰ › Settings។','ស្វែងរក Account type and tools។','ចុច Switch to professional account។','ជ្រើស Category និង Business ឬ Creator ហើយធ្វើតាមការណែនាំ។'],
   'en':['Go to Profile › ☰ menu › Settings.','Find Account type and tools.','Tap Switch to professional account.','Choose a category and Business or Creator, then follow the steps.']},
  P('tip','ភ្ជាប់ Instagram ជាមួយ Facebook Page តាម Meta Business Suite ដើម្បីគ្រប់គ្រងសារ និង Ads នៅកន្លែងតែមួយ។','Connect Instagram to your Facebook Page through Meta Business Suite to manage messages and ads in one place.')]},
{'id':'igboost','cat':'ads','mins':2,
 'km':'Boost Post លើ Instagram៖ អ្វីដែលត្រូវដឹង','en':'Boosting posts on Instagram: what to know',
 'skm':'ពេលណាគួរ Boost ហើយពេលណាគួរប្រើ Ads Manager។','sen':'When to boost, and when to use Ads Manager instead.',
 'b':[P('p','ដើម្បី Boost លើ Instagram អ្នកត្រូវមាន Professional account។ Boost សាកសមនឹងការផ្សព្វផ្សាយ Post ដែលដំណើរការល្អរួចហើយ ឲ្យលឿន។','You need a professional account to boost on Instagram. Boosting works well for quickly promoting a post that’s already performing.'),
  {'t':'list','km':['ជ្រើស Post ដែលមាន Engagement ល្អ ជាជាង Post ថ្មីដែលមិនទាន់ដឹងលទ្ធផល','កំណត់គោលដៅ៖ មើល Profile, ចូល Website ឬផ្ញើសារ','ប្រើ Ads Manager បើចង់សាកល្បង Audience និង Creative ច្រើន'],
   'en':['Boost posts with proven engagement rather than untested new ones','Pick a clear goal: profile visits, website visits or messages','Use Ads Manager when you want to test several audiences and creatives']},
  P('warn','Boost ក៏ត្រូវឆ្លងកាត់ការពិនិត្យគោលការណ៍ផ្សាយពាណិជ្ជកម្មដូច Ads ធម្មតាដែរ។','Boosted posts go through the same advertising policy review as any other ad.')]},
{'id':'iglink','cat':'page','mins':2,
 'km':'ភ្ជាប់ Instagram ជាមួយ Facebook Page','en':'Connect Instagram to your Facebook Page',
 'skm':'គ្រប់គ្រងសារ Comment និង Ads ពីកន្លែងតែមួយ។','sen':'Manage messages, comments and ads from one place.',
 'b':[{'t':'steps','km':['ធានាថា Instagram ជា Professional account។','បើក Meta Business Suite › Settings។','ជ្រើស Instagram accounts ហើយចុច Connect។','Login ចូល Instagram ហើយអនុញ្ញាតការភ្ជាប់។'],
   'en':['Make sure your Instagram is a professional account.','Open Meta Business Suite › Settings.','Select Instagram accounts and click Connect.','Log in to Instagram and approve the connection.']},
  P('tip','ពេលភ្ជាប់រួច អ្នកអាចឆ្លើយសារ Instagram និង Messenger ក្នុងប្រអប់សារតែមួយ ក្នុង Meta Business Suite។','Once connected, you can reply to Instagram and Messenger messages from a single inbox in Meta Business Suite.'),
  P('tip','ឈ្មោះម៉ឺនុយអាចខុសគ្នាបន្តិច អាស្រ័យលើកំណែ Meta Business Suite។','Menu names can vary slightly depending on your version of Meta Business Suite.')]},
{'id':'ttbiz','cat':'page','mins':2,
 'km':'ប្តូរទៅ TikTok Business Account','en':'Switch to a TikTok Business Account',
 'skm':'ទទួលបាន Analytics, Link ទំនាក់ទំនង និងឧបករណ៍អាជីវកម្ម។','sen':'Get analytics, contact links and business tools.',
 'b':[{'t':'steps','km':['ចូល Profile › ម៉ឺនុយ ☰ › Settings and privacy។','ចុច Account › Switch to Business Account។','ជ្រើសប្រភេទអាជីវកម្ម ហើយបំពេញព័ត៌មាន។','បន្ថែមអ៊ីមែល ឬ Link ទំនាក់ទំនងលើ Profile។'],
   'en':['Go to Profile › ☰ menu › Settings and privacy.','Tap Account › Switch to Business Account.','Choose your business category and complete the details.','Add a contact email or link to your profile.']},
  P('tip','Business Account ប្រើបានតែតន្ត្រីក្នុង Commercial Music Library ប៉ុណ្ណោះ។ ពិនិត្យសំឡេងមុនពេល Post ដើម្បីកុំឲ្យវីដេអូត្រូវបិទសំឡេង។','Business accounts can only use sounds from the Commercial Music Library. Check your audio before posting so videos don’t get muted.')]},
{'id':'ttpromote','cat':'ads','mins':2,
 'km':'TikTok Promote និង TikTok Ads Manager ខុសគ្នាយ៉ាងណា?','en':'TikTok Promote vs TikTok Ads Manager',
 'skm':'ជ្រើសឧបករណ៍ឲ្យត្រូវនឹងគោលដៅរបស់អ្នក។','sen':'Pick the right tool for your goal.',
 'b':[P('p','Promote គឺជាការ Boost វីដេអូដែលមានស្រាប់ពីក្នុងកម្មវិធី ឲ្យលឿន និងងាយ។ TikTok Ads Manager ផ្តល់ការគ្រប់គ្រងពេញលេញ៖ គោលដៅ ការកំណត់ Audience, Pixel និងរបាយការណ៍លម្អិត។','Promote boosts an existing video from inside the app, quickly and simply. TikTok Ads Manager gives full control: objectives, audience targeting, Pixel tracking and detailed reporting.'),
  {'t':'list','km':['Promote៖ ចង់បាន View ឬ Follower បន្ថែមលើវីដេអូមួយ','Ads Manager៖ ចង់បាន Lead សារ ឬការលក់ ហើយវាស់លទ្ធផលបាន'],
   'en':['Promote: more views or followers for a single video','Ads Manager: leads, messages or sales, with measurable results']},
  P('tip','ពិនិត្យ Account Health ក្នុង TikTok Ads Manager ជាប្រចាំ ដើម្បីកុំឲ្យអាខោនត្រូវ Suspend ដោយមិនដឹងខ្លួន។','Check Account Health in TikTok Ads Manager regularly so your account isn’t suspended without warning.')]},
{'id':'tthealth','cat':'ads','mins':2,
 'km':'Account Health លើ TikTok Ads Manager','en':'Account Health in TikTok Ads Manager',
 'skm':'សញ្ញាព្រមានជាមុន មុនពេលអាខោនត្រូវ Suspend។','sen':'Your early warning before an account suspension.',
 'b':[P('p','Tab Account Health បង្ហាញថាអាខោន និង Ads របស់អ្នកស្របនឹងគោលការណ៍កម្រិតណា។ ស្ថានភាព "Attention Needed" មានន័យថាមានបញ្ហា ហើយអ្នកនឹងទទួលការព្រមាន។ ស្ថានភាព "Poor" មានន័យថាអាខោននឹងត្រូវ Suspend។','The Account Health tab shows how well your account and ads follow TikTok’s policies. “Attention Needed” means there are issues and you’ll receive warnings. “Poor” means the account will be suspended.'),
  {'t':'steps','km':['បើក TikTok Ads Manager › Account Health។','អានការព្រមាន ហើយចុចចូល Campaign ដែលមានការបំពាន។','កែ ឬបិទ Ads ដែលមានបញ្ហា។','បើគិតថាការសម្រេចចិត្តខុស ដាក់ Appeal ឬទាក់ទង Sales representative របស់អ្នក។'],
   'en':['Open TikTok Ads Manager › Account Health.','Read the warnings and open the campaigns with violations.','Edit or pause the problem ads.','If you believe a decision is wrong, submit an appeal or contact your TikTok sales representative.']},
  P('warn','កុំព្រងើយនឹងការព្រមាន។ ការបំពានបន្តទៀតអាចធ្វើឲ្យអាខោនត្រូវ Suspend។','Don’t ignore warnings. Continued violations can lead to suspension.')]}
]
PLAT={'page': 'facebook', 'hacked': 'facebook', '2fa': 'facebook', 'rejected': 'facebook', 'boost': 'facebook', 'scam': 'facebook', 'tiktok': 'tiktok', 'insta': 'instagram', 'payment': 'facebook', 'admin': 'facebook', 'disabled': 'facebook', 'checklist': 'facebook', 'ttban': 'tiktok', 'tt2sv': 'tiktok', 'igdisabled': 'instagram', 'ig2fa': 'instagram', 'access': 'facebook', 'adrestrict': 'facebook', 'igstatus': 'instagram', 'igscam': 'instagram', 'tthacked': 'tiktok', 'ttreject': 'tiktok', 'pixel': 'facebook', 'objective': 'facebook', 'igpro': 'instagram', 'igboost': 'instagram', 'iglink': 'instagram', 'ttbiz': 'tiktok', 'ttpromote': 'tiktok', 'tthealth': 'tiktok'}
SLUG={'page': 'facebook-page-restricted', 'hacked': 'facebook-account-hacked', '2fa': 'facebook-two-factor-authentication', 'rejected': 'facebook-ad-rejected', 'boost': 'facebook-boost-vs-ads-manager', 'scam': 'fake-meta-support-messages', 'tiktok': 'tiktok-ad-account-suspended', 'insta': 'instagram-hacked', 'payment': 'facebook-ads-payment-failed', 'admin': 'facebook-page-admin-access-lost', 'disabled': 'facebook-profile-disabled', 'checklist': 'facebook-page-security-checklist', 'ttban': 'tiktok-account-banned', 'tt2sv': 'tiktok-2-step-verification', 'igdisabled': 'instagram-account-disabled', 'ig2fa': 'instagram-two-factor-authentication', 'access': 'facebook-page-access-roles', 'adrestrict': 'facebook-ad-account-restricted', 'igstatus': 'instagram-account-status', 'igscam': 'instagram-fake-support-dm', 'tthacked': 'tiktok-account-hacked', 'ttreject': 'tiktok-ad-rejected-appeal', 'pixel': 'meta-pixel-guide', 'objective': 'facebook-ad-objectives', 'igpro': 'instagram-professional-account', 'igboost': 'instagram-boost-post', 'iglink': 'connect-instagram-facebook-page', 'ttbiz': 'tiktok-business-account', 'ttpromote': 'tiktok-promote-vs-ads-manager', 'tthealth': 'tiktok-account-health'}
for a in A: a['plat']=PLAT[a['id']]; a['slug']=SLUG[a['id']]
CATS=[('all','All','ទាំងអស់'),('facebook','Facebook','Facebook'),('instagram','Instagram','Instagram'),('tiktok','TikTok','TikTok')]
TOPICS=[('page','Pages & accounts','Page និងអាខោន'),('security','Security','សុវត្ថិភាព'),('ads','Ads','Ads')]
CARD='border:1px solid rgba(255,255,255,.08);border-radius:20px;background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.012));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)'
CK='<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#6AA8FF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:none;margin-top:6px"><path d="M20 6 9 17l-5-5"></path></svg>'
body=f'''<section style="position:relative;max-width:1240px;margin:0 auto;padding:70px 24px 20px">
<sc-if value="{{{{listView}}}}" hint-placeholder-val="{{{{true}}}}">
<div style="text-align:center;max-width:820px;margin:0 auto">
<p class="rv" style="margin:0;font-family:'JetBrains Mono',monospace;font-size:13px;font-weight:600;letter-spacing:.18em;color:#C9DDFF">{{{{eye}}}}</p>
<h1 class="rv d1" style="margin:16px 0 0;font-family:'Space Grotesk','Kantumruy Pro';font-weight:700;font-size:{{{{h1fs}}}};line-height:{{{{h1lh}}}};letter-spacing:-.02em"><span class="chrome">{{{{h1}}}}</span></h1>
<p class="rv d2" style="margin:18px auto 0;max-width:640px;font-size:18px;color:#A3A9B6">{{{{lead}}}}</p>
<label class="rv d2" style="margin:32px auto 0;max-width:560px;display:flex;align-items:center;gap:12px;height:56px;padding:0 18px;border-radius:16px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.04)">
<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#A3A9B6" stroke-width="2" stroke-linecap="round" aria-hidden="true" style="flex:none"><circle cx="11" cy="11" r="7"></circle><path d="m20 20-3.5-3.5"></path></svg>
<input type="search" value="{{{{q}}}}" onInput="{{{{onQ}}}}" placeholder="{{{{ph}}}}" aria-label="{{{{ph}}}}" style="flex:1;min-width:0;height:100%;background:none;border:0;outline:none;color:#EEF0F4;font:400 16px Inter,'Kantumruy Pro',sans-serif">
</label>
<div role="group" aria-label="Categories" style="display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:20px">
<sc-for list="{{{{cats}}}}" as="c" hint-placeholder-count="4"><button type="button" onClick="{{{{c.pick}}}}" aria-pressed="{{{{c.on}}}}" style="{{{{c.style}}}}">{{{{c.label}}}}</button></sc-for>
</div>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:16px;margin-top:48px">
<sc-for list="{{{{arts}}}}" as="a" hint-placeholder-count="6">
<button type="button" class="lift" onClick="{{{{a.open}}}}" style="{CARD};padding:26px;display:flex;flex-direction:column;gap:12px;text-align:left;cursor:pointer;color:#EEF0F4;font:inherit">
<span style="display:flex;align-items:center;justify-content:space-between;width:100%;gap:10px"><span style="font-family:'JetBrains Mono',monospace;font-size:11px;font-weight:600;letter-spacing:.12em;color:#6AA8FF;text-transform:uppercase">{{{{a.cat}}}}</span><span style="font-size:12px;color:#7E8594">{{{{a.mins}}}}</span></span>
<span style="font-family:'Space Grotesk','Kantumruy Pro';font-size:20px;font-weight:600;line-height:1.45">{{{{a.title}}}}</span>
<span style="font-size:15px;color:#A3A9B6;line-height:1.7">{{{{a.sum}}}}</span>
<span style="margin-top:auto;padding-top:6px;color:#6AA8FF;font-weight:600;font-size:14px">{{{{readMore}}}} →</span>
</button>
</sc-for>
</div>
<sc-if value="{{{{none}}}}" hint-placeholder-val="{{{{false}}}}"><p style="text-align:center;color:#A3A9B6;margin:40px 0 0">{{{{noneTxt}}}}</p></sc-if>
</sc-if>
<sc-if value="{{{{artView}}}}" hint-placeholder-val="{{{{false}}}}">
<article style="max-width:780px;margin:0 auto">
<button type="button" onClick="{{{{back}}}}" style="display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 16px;border-radius:12px;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.04);color:#EEF0F4;font:600 14px Inter,'Kantumruy Pro',sans-serif;cursor:pointer">← {{{{backTxt}}}}</button>
<p style="margin:32px 0 0;font-family:'JetBrains Mono',monospace;font-size:12px;font-weight:600;letter-spacing:.14em;color:#6AA8FF;text-transform:uppercase">{{{{art.cat}}}} · {{{{art.mins}}}}</p>
<h1 style="margin:12px 0 0;font-family:'Space Grotesk','Kantumruy Pro';font-weight:700;font-size:clamp(28px,4.6vw,42px);line-height:{{{{h1lh}}}};letter-spacing:-.01em">{{{{art.title}}}}</h1>
<p style="margin:14px 0 0;font-size:18px;color:#A3A9B6">{{{{art.sum}}}}</p>
<div style="height:1px;background:rgba(255,255,255,.08);margin:28px 0"></div>
<sc-for list="{{{{art.blocks}}}}" as="b" hint-placeholder-count="4">
<sc-if value="{{{{b.isH}}}}" hint-placeholder-val="{{{{false}}}}"><h2 style="margin:34px 0 14px;font-family:'Space Grotesk','Kantumruy Pro';font-size:22px;line-height:1.45">{{{{b.text}}}}</h2></sc-if>
<sc-if value="{{{{b.isP}}}}" hint-placeholder-val="{{{{true}}}}"><p style="margin:0 0 16px;color:#C8CCD5;font-size:17px;line-height:1.85">{{{{b.text}}}}</p></sc-if>
<sc-if value="{{{{b.isSteps}}}}" hint-placeholder-val="{{{{false}}}}"><ol style="list-style:none;margin:0 0 18px;padding:0;display:flex;flex-direction:column;gap:10px"><sc-for list="{{{{b.items}}}}" as="it" hint-placeholder-count="3"><li style="display:flex;gap:14px;align-items:flex-start;padding:14px 16px;border-radius:14px;border:1px solid rgba(255,255,255,.07);background:rgba(255,255,255,.025)"><span style="flex:none;width:28px;height:28px;border-radius:50%;border:1px solid rgba(90,150,255,.45);color:#6AA8FF;font:600 13px 'JetBrains Mono',monospace;display:flex;align-items:center;justify-content:center">{{{{it.n}}}}</span><span style="color:#D5D9E1;font-size:16px;line-height:1.75">{{{{it.t}}}}</span></li></sc-for></ol></sc-if>
<sc-if value="{{{{b.isList}}}}" hint-placeholder-val="{{{{false}}}}"><ul style="list-style:none;margin:0 0 18px;padding:0;display:flex;flex-direction:column;gap:8px"><sc-for list="{{{{b.items}}}}" as="it" hint-placeholder-count="3"><li style="display:flex;gap:10px;align-items:flex-start;color:#D5D9E1;font-size:16px;line-height:1.75">{CK}<span>{{{{it.t}}}}</span></li></sc-for></ul></sc-if>
<sc-if value="{{{{b.isTip}}}}" hint-placeholder-val="{{{{false}}}}"><div style="margin:0 0 16px;padding:16px 18px;border-radius:14px;border:1px solid rgba(90,150,255,.3);background:rgba(90,150,255,.07);display:flex;gap:12px;align-items:flex-start"><span aria-hidden="true" style="flex:none;color:#6AA8FF;font-weight:700">i</span><span style="color:#D5D9E1;font-size:15px;line-height:1.75">{{{{b.text}}}}</span></div></sc-if>
<sc-if value="{{{{b.isWarn}}}}" hint-placeholder-val="{{{{false}}}}"><div style="margin:0 0 16px;padding:16px 18px;border-radius:14px;border:1px solid rgba(255,120,95,.35);background:rgba(255,120,95,.07);display:flex;gap:12px;align-items:flex-start"><span aria-hidden="true" style="flex:none;color:#FF785F;font-weight:700">!</span><span style="color:#D5D9E1;font-size:15px;line-height:1.75">{{{{b.text}}}}</span></div></sc-if>
</sc-for>
<div style="margin-top:40px;border-radius:22px;padding:30px;text-align:center;border:1px solid rgba(90,150,255,.25);background:radial-gradient(ellipse at 50% 120%,rgba(90,150,255,.25),transparent 60%),#070A13">
<p style="margin:0;font-family:'Space Grotesk','Kantumruy Pro';font-size:22px;font-weight:600">{{{{helpH}}}}</p>
<p style="margin:8px auto 0;max-width:520px;color:#A3A9B6">{{{{helpP}}}}</p>
<a href="https://t.me/adssupportz" style="margin-top:20px;display:inline-flex;align-items:center;height:50px;padding:0 26px;border-radius:13px;font-weight:600;background:linear-gradient(110deg,#C9CDD5 15%,#FFFFFF 45%,#E6E8EC 55%,#B6BBC5 85%);color:#0A0D14">{{{{helpCta}}}}</a>
</div>
<p style="margin:22px 0 0;font-size:13px;color:#7E8594">{{{{disc}}}}</p>
</article>
</sc-if>
</section>
'''
html=HEAD.format(title='Help Center — Ads Adviser',logo=LOGO)+body+FOOT.format(logo=LOGO,h=5900,cur='help')
code='''    const ARTS = __ARTS__; const CATS = __CATS__; const TOPICS = __TOPICS__;
    const st = this.state; const cat = st.cat || 'all'; const q = (st.q || '').trim().toLowerCase();
    const catName0 = (id) => { const c = TOPICS.find(x => x[0] === id); return c ? P(c[1], c[2]) : ''; }; const platName = (id) => { const c = CATS.find(x => x[0] === id); return c ? c[1] : ''; }; const lbl = (a) => platName(a.plat) + ' · ' + catName0(a.cat);
    const mins = (m) => P(m + ' min read', 'អាន ' + m + ' នាទី');
    const shown = ARTS.filter(a => (cat === 'all' || a.plat === cat) && (!q || (a.plat + ' ' + a.km + ' ' + a.en + ' ' + a.skm + ' ' + a.sen).toLowerCase().includes(q)));
    const arts = shown.map(a => ({ cat: lbl(a), mins: mins(a.mins), title: P(a.en, a.km), sum: P(a.sen, a.skm), open: () => { this.setState({ art: a.id }); try { history.replaceState(null, '', '#' + a.slug); } catch (e) {} try { if (location.hash !== '#' + a.slug) location.hash = a.slug; window.scrollTo(0, 0); } catch (e) {} } }));
    const cats = CATS.map(c => ({ label: P(c[1], c[2]), on: cat === c[0], pick: () => this.setState({ cat: c[0] }), style: 'height:40px;padding:0 16px;border-radius:999px;cursor:pointer;font:600 14px Inter,\\'Kantumruy Pro\\',sans-serif;' + (cat === c[0] ? 'border:1px solid transparent;background:linear-gradient(110deg,#C9CDD5 15%,#FFFFFF 45%,#E6E8EC 55%,#B6BBC5 85%);color:#0A0D14' : 'border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.03);color:#C8CCD5') }));
    const A = ARTS.find(a => a.id === st.art);
    let n = 0;
    const art = A ? { cat: lbl(A), mins: mins(A.mins), title: P(A.en, A.km), sum: P(A.sen, A.skm), blocks: A.b.map(b => { const isS = b.t === 'steps', isL = b.t === 'list'; if (isS) n = 0; return { isH: b.t === 'h', isP: b.t === 'p', isTip: b.t === 'tip', isWarn: b.t === 'warn', isSteps: isS, isList: isL, text: (isS || isL) ? '' : P(b.en, b.km), items: (isS || isL) ? (km ? b.km : b.en).map((t, i) => ({ n: String(i + 1), t })) : [] }; }) } : { cat: '', mins: '', title: '', sum: '', blocks: [] };
    const hc = { listView: !A, artView: !!A, art, arts, cats, none: shown.length === 0, q: st.q || '', onQ: (e) => this.setState({ q: e && e.target ? e.target.value : '' }), back: () => { this.setState({ art: null }); try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {} try { if (location.hash) location.hash = ''; } catch (e) {} },
      eye: P('// HELP CENTER', '// មជ្ឈមណ្ឌលជំនួយ'), h1: P('Guides for your Page, account and ads', 'ការណែនាំសម្រាប់ Page អាខោន និង Ads របស់អ្នក'), lead: P('Practical, step-by-step guides for Facebook, Instagram and TikTok from the Ads Adviser team, based on real cases we handle every day.', 'ការណែនាំជាជំហានៗ សម្រាប់ Facebook, Instagram និង TikTok ពីក្រុមការងារ Ads Adviser ផ្អែកលើករណីពិតដែលយើងដោះស្រាយរាល់ថ្ងៃ។'),
      h1fs: km ? 'clamp(32px,5.4vw,54px)' : 'clamp(34px,5.8vw,60px)', h1lh: km ? '1.35' : '1.1', ph: P('Search guides…', 'ស្វែងរកអត្ថបទ…'), readMore: P('Read guide', 'អានបន្ត'), noneTxt: P('No guides match your search.', 'រកមិនឃើញអត្ថបទដែលត្រូវនឹងការស្វែងរកទេ។'), backTxt: P('All guides', 'អត្ថបទទាំងអស់'),
      helpH: P('Still stuck? We can handle it for you.', 'នៅតែមិនទាន់ដោះស្រាយបាន? យើងជួយបាន។'), helpP: P('Send us your case on Telegram. We’ll review it and reply with clear next steps.', 'ផ្ញើករណីរបស់អ្នកមក Telegram។ យើងនឹងពិនិត្យ ហើយឆ្លើយតបជាមួយជំហានបន្ទាប់ច្បាស់លាស់។'), helpCta: P('Chat on Telegram', 'ឆាតតាម Telegram'),
      disc: P('Platform menus and policies change from time to time. Always follow the latest instructions shown in your account.', 'ម៉ឺនុយ និងគោលការណ៍របស់ Platform អាចផ្លាស់ប្តូរជាយូរៗម្តង។ សូមធ្វើតាមការណែនាំចុងក្រោយ ដែលបង្ហាញក្នុងអាខោនរបស់អ្នក។') };
'''
code=code.replace('__ARTS__',json.dumps(A,ensure_ascii=False)).replace('__CATS__',json.dumps(CATS,ensure_ascii=False)).replace('__TOPICS__',json.dumps(TOPICS,ensure_ascii=False))
a="    return { km, en: !km,"
assert html.count(a)==1
html=html.replace(a,code+"    return { ...hc, km, en: !km,")
a="this.state = { lang: null, menu: false };"; assert html.count(a)==1
html=html.replace("this.state = { lang: null, menu: false }; }","this.state = { lang: null, menu: false }; } componentDidMount() { const rd = (ev) => { try { const h = decodeURIComponent((location.hash || '').slice(1)); if (!h) { if (ev) this.setState({ art: null }); return; } const f = (__ARTS2__).find(x => x.slug === h); if (f) this.setState({ art: f.id }); } catch (e) {} }; rd(); try { window.addEventListener('hashchange', rd); } catch (e) {} }",1)
html=html.replace('__ARTS2__',json.dumps([{'id':x['id'],'slug':x['slug']} for x in A]))
html=html.replace(a,"this.state = { lang: null, menu: false, cat: 'all', q: '', art: null };")
open('/home/claude/adsadviser/project/HelpCenter.dc.html','w').write(html); print('ok')
json.dump(A,open('/home/claude/adsadviser/gen/hc_articles.json','w'),ensure_ascii=False)

# Generates index.html. Edit the text here (English, Arabic pairs) and run: python3 build.py
def t(en, ar, tag='span', cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c} {extra} data-en="{en}" data-ar="{ar}">{en}</{tag}>'
def tags(*a): return '<ul class="tags">' + ''.join(f'<li>{x}</li>' for x in a) + '</ul>'
def shot(src, alt): return f'<button class="shot" data-zoom="assets/{src}.webp" aria-label="Zoom: {alt}"><img src="assets/{src}.webp" alt="{alt}" loading="lazy"></button>'
def head(en, ar, sen, sar):
    return '<header class="sh">' + t(en, ar, 'h2') + t(sen, sar, 'p') + '</header>'

nav = [('work','Work','الأعمال'),('services','What I do','ماذا أقدم'),('experience','Experience','الخبرة'),('certs','Certifications','الشهادات'),('contact','Contact','تواصل')]

def case(num, client_en, client_ar, title_en, title_ar, desc_en, desc_ar, metric_en, metric_ar, tg, visual, points, note=None):
    pts = ''.join('<div>' + t(a, b, 'h4') + t(c, d, 'p') + '</div>' for a,b,c,d in points)
    n = t(note[0], note[1], 'p', 'note') if note else ''
    return f'''<article class="case">
<div class="visual">{visual}</div>
<div class="body"><p class="eyebrow"><span class="num">{num}</span> {t(client_en, client_ar)}</p>
{t(title_en, title_ar, 'h3')}{t(desc_en, desc_ar, 'p')}{t(metric_en, metric_ar, 'p', 'metric')}{tags(*tg)}
<details>{t('Read the case', 'اقرأ دراسة الحالة', 'summary')}<div class="points">{pts}</div>{n}</details></div></article>'''

# Abstract, hand-drawn visuals for confidential work (no client screens)
rer_visual = '''<div class="abstract" aria-label="Abstract illustration, not product screens">
<div class="stack"><div class="layer l3"><b>Organisms</b><i></i><i></i><i></i></div><div class="layer l2"><b>Molecules</b><i></i><i></i></div><div class="layer l1"><b>Atoms</b><em></em><em></em><em></em><em></em></div></div></div>'''
moj_visual = '''<div class="abstract" aria-label="Abstract illustration of an approval journey">
<ol class="flow"><li class="done"><span>✓</span>''' + t('Submit','تقديم') + '''</li><li class="done"><span>✓</span>''' + t('Review','مراجعة') + '''</li><li class="now"><span>3</span>''' + t('Decision','القرار') + '''</li><li><span>4</span>''' + t('Outcome','النتيجة') + '''</li></ol>
<div class="chips"><b class="ok">''' + t('Approve','موافقة') + '''</b><b class="wait">''' + t('With conditions','موافقة بشروط') + '''</b><b class="no">''' + t('Return','إعادة') + '''</b></div></div>'''

manah_visual = shot('manah-home','Manah gift service home, concept redesign') + '<div class="thumbs">' + shot('manah-occasion','Choosing the occasion') + shot('manah-people','Zakat al-Fitr, people step') + shot('manah-zakat','Zakat al-Fitr, destination step') + '</div>'
nuzul_visual = shot('nuzul-themes','Nuzul app in light and dark themes') + '<div class="thumbs two">' + shot('nuzul-screens','Nuzul app screens') + '</div>'

cases = [
case('01','Saudi Arabia · Real estate registration · via Techvista','السعودية · التسجيل العقاري · عبر Techvista',
 'From inherited screens to one design system','من شاشات موروثة إلى نظام تصميم واحد',
 'Design system and product design across internal portals, public portals and a mobile app, Arabic and English.','نظام تصميم وتصميم منتج للبوابات الداخلية والعامة وتطبيق الموبايل، بالعربية والإنجليزية.',
 'Web + mobile · RTL and LTR · Atomic structure','ويب + موبايل · من اليمين لليسار والعكس · بنية ذرية',
 ['Design Systems','Variables','RTL','Developer handoff'], rer_visual,
 [('Challenge','التحدي','Inherited files with mixed UI styles and no shared structure.','ملفات موروثة بأنماط واجهات متعددة وبدون بنية مشتركة.'),
  ('Approach','المنهج','Audit first, then rebuild as atoms, molecules and organisms with tuned variables.','مراجعة أولًا، ثم إعادة بناء بمنهجية الذرّات والجزيئات والكائنات مع ضبط المتغيرات.'),
  ('My role','دوري','Product design from requirements to handoff, working with business analysts and developers.','تصميم المنتج من المتطلبات حتى التسليم، مع محللي الأعمال والمطورين.')],
 ('Client screens are confidential. The visual is an abstract drawing.','شاشات العميل سرية، والرسم هنا تجريدي.')),
case('02','UAE · Ministry of Justice · via Techvista','الإمارات · وزارة العدل · عبر Techvista',
 'Helping people decide with less reading','قرارات أسرع بقراءة أقل',
 'Justice services for mostly internal users, with approval journeys that end at a senior sign-off.','خدمات عدلية لمستخدمين داخليين في الأغلب، ورحلات اعتماد تنتهي بتوقيع قيادي.',
 'About 9 services · web, tablet, responsive and app','حوالي 9 خدمات · ويب وتابلت وموبايل وتطبيق',
 ['Service design','TDRA design system','Arabic-first','Edge cases'], moj_visual,
 [('Challenge','التحدي','Long pages and tables for people who need to act quickly.','صفحات وجداول طويلة لمستخدمين يحتاجون لاتخاذ قرار بسرعة.'),
  ('Approach','المنهج','Accordions, an inner sidebar, a highlighted current step and a stepper.','أقسام قابلة للطي، وقائمة جانبية داخلية، وإبراز الخطوة الحالية، ومؤشر خطوات.'),
  ('Collaboration','التعاون','Flow first, with edge cases and legal references ready for client reviews.','المسار أولًا، مع تجهيز الحالات الاستثنائية والمراجع القانونية لمراجعات العميل.')],
 ('Client screens are confidential. The visual is an abstract drawing.','شاشات العميل سرية، والرسم هنا تجريدي.')),
case('03','Oman · Manah Charity Team · at Arabica','عُمان · فريق منح الخيري · في Arabica',
 'Giving that feels clear and trusted','عطاء واضح وموثوق',
 'Donation and gifting services: zakat, gifts, monthly and daily giving, on one visual language.','خدمات تبرع وإهداء: الزكاة والهدايا والتبرع الشهري واليومي بلغة بصرية واحدة.',
 'About 3 years of features · one reusable system','حوالي 3 سنوات من المزايا · نظام واحد قابل لإعادة الاستخدام',
 ['UX flows','Brand-based design system','Arabic UI'], manah_visual,
 [('Problem','المشكلة','Each campaign was built as its own service, so trust had to be earned each time.','كل حملة بُنيت كخدمة منفصلة، فكانت الثقة تُكتسب من جديد كل مرة.'),
  ('Idea','الفكرة','Zakat al-Fitr per person in clear steps, with the destination chosen before paying.','زكاة الفطر لكل فرد بخطوات واضحة، مع اختيار وجهة الصرف قبل الدفع.'),
  ('Payment','الدفع','Payment ran on an external government portal.','كان الدفع يتم على بوابة حكومية خارجية.')],
 ('Screens are my recent concept redesign of work I shipped, with sample data.','الشاشات إعادة تصميم حديثة (تصورية) لعمل سبق إطلاقه، ببيانات تجريبية.')),
case('04','Personal project · Design engineering','مشروع شخصي · هندسة التصميم',
 'Nuzul: an agentic design system','نُزُل: نظام تصميم يعمل مع وكلاء الذكاء الاصطناعي',
 'A stays-booking app where Figma variables become tokens, CSS and React components.','تطبيق حجز إقامات تتحول فيه متغيرات Figma إلى توكنز ثم CSS ومكونات React.',
 '14 components · 3-tier tokens · light and dark','14 مكونًا · توكنز من 3 مستويات · فاتح وداكن',
 ['Figma','Style Dictionary','React','Storybook'], nuzul_visual,
 [('One source','مصدر واحد','Figma leads; code follows through DTCG tokens.','Figma هو المرجع، والكود يتبعه عبر توكنز بمعيار DTCG.'),
  ('Agents','الوكلاء','AI agents review and build by written rules.','وكلاء الذكاء الاصطناعي يراجعون ويبنون وفق قواعد مكتوبة.'),
  ('Code','الكود','<a href=\'https://github.com/monamardy/Agentic-Design-System-\'>See it on GitHub ↗</a>','<a href=\'https://github.com/monamardy/Agentic-Design-System-\'>شاهده على GitHub ↗</a>')]),
]

def mini(title, den, dar, tg, url=None, img=None):
    i = shot(img, title) if img else ''
    l = f'<a href="{url}" target="_blank" rel="noopener" data-en="View ↗" data-ar="عرض ↗">View ↗</a>' if url else ''
    return f'<article class="mini">{i}<h3 dir="ltr">{title}</h3>{t(den, dar, "p")}{tags(*tg)}{l}</article>'
G='https://github.com/monamardy/'
more = [
 mini('Nadira · Dahab','Luxury real estate website, with Lobna Mohsen at Arabica.','موقع عقارات فاخرة، مع لبنى محسن في Arabica.',['Web','Real estate'],'https://www.behance.net/monamardy','nadira'),
 mini('Relink to Local Components','Figma plugin that relinks instances to matching local components.','إضافة Figma تعيد ربط النسخ بالمكونات المحلية المطابقة.',['Figma plugin'],G+'figma-relink-to-local-components'),
 mini('Font Awesome → Hugeicons','Migrates a component library from icon fonts to icon components.','تنقل مكتبة المكونات من خطوط الأيقونات إلى مكونات أيقونات.',['Figma plugin'],G+'figma-fontawesome-to-hugeicons'),
 mini('RTL ⇄ LTR Orientation','Mirrors and translates Arabic screens into English versions.','تعكس وتترجم الشاشات العربية إلى نسخ إنجليزية.',['Figma plugin','RTL'],G+'figma-rtl-ltr-orientation'),
 mini('Figma-to-Codebase Connector','Maps design components and tokens to code, with evidence. Early milestone.','تربط مكونات وتوكنز التصميم بالكود مع أدلة. في مرحلة مبكرة.',['TypeScript','In progress'],G+'figma-to-codebase-connector-plugin'),
 mini('Figma playgrounds','Game-like prototypes built to practise variables and conditional logic.','نماذج تفاعلية أشبه بالألعاب للتدريب على المتغيرات والمنطق الشرطي.',['Prototyping','Variables'],'https://www.behance.net/monamardy'),
]

exp = [
 ('Mar 2026 – Present','مارس 2026 – الآن','Senior Product Designer','مصممة منتجات أولى','Systems Limited (Techvista)','Saudi real estate registration and UAE Ministry of Justice.','التسجيل العقاري السعودي ووزارة العدل الإماراتية.'),
 ('Mar – May 2026','مارس – مايو 2026','Teaching Coordinator','منسقة تعليمية','Zomra · Design System Bootcamp','Supporting a design systems bootcamp.','دعم معسكر تدريبي في أنظمة التصميم.'),
 ('2023 – 2026','2023 – 2026','Product Designer (part-time)','مصممة منتجات (دوام جزئي)','Cawedha','Product design.','تصميم المنتجات.'),
 ('2022 – 2026','2022 – 2026','Product Designer','مصممة منتجات','Arabica','Governmental and charity projects for Oman, plus educational, marketing and real estate work.','مشاريع حكومية وخيرية في سلطنة عمان، ومشاريع تعليمية وتسويقية وعقارية.'),
 ('2021','2021','Moved into product design','بداية تصميم المنتجات','Udacity Nanodegree · Google UX certificates','Self-directed study.','دراسة ذاتية.'),
 ('2014 – 2019','2014 – 2019','B.Eng. Computer & Automatic Control','بكالوريوس هندسة الحاسبات والتحكم الآلي','Tanta University','The engineering base behind how I think in systems.','الأساس الهندسي لطريقة تفكيري في الأنظمة.'),
]
expl = ''.join(f'<li>{t(a,b,"time")}<div>{t(c,d,"h3")}<p class="org" dir="ltr">{o}</p>{t(e,f,"p")}</div></li>' for a,b,c,d,o,e,f in exp)

svc = [
 ('UX & service design','تصميم تجربة المستخدم والخدمات','From PRDs and user stories to journeys, edge cases and flows.','من المتطلبات وقصص المستخدم إلى الرحلات والحالات الاستثنائية.',['Government','Charity']),
 ('Product UI/UX','واجهات المنتجات','Web portals, responsive and mobile apps.','بوابات ويب وتصميم متجاوب وتطبيقات موبايل.',['Saudi','UAE','Oman']),
 ('Design systems','أنظمة التصميم','Audits, tokens, components, documentation and governance.','مراجعة وتوكنز ومكونات وتوثيق وحوكمة.',['Figma variables','Atomic design']),
 ('Arabic & RTL','العربية واتجاه RTL','Arabic and English designed side by side, not translated after.','تصميم العربي والإنجليزي جنبًا إلى جنب، لا ترجمة لاحقة.',['Bilingual']),
 ('Design engineering','هندسة التصميم','Figma plugins, design-to-code pipelines and AI-assisted workflows.','إضافات Figma، وربط التصميم بالكود، وسير عمل بمساعدة الذكاء الاصطناعي.',['GitHub','React']),
]
svcs = ''.join(f'<article>{t(a,b,"h3")}{t(c,d,"p")}{tags(*g)}</article>' for a,b,c,d,g in svc)

sw = ''.join(f'<div class="sw"><i style="background:var(--{v})"></i><code>{v}</code></div>' for v in ['accent','ink','bg','surface','ok','wait','no'])
rows = [('#1042','New request','طلب جديد','ok','Approved','مقبول'),('#1043','Ownership update','تحديث ملكية','wait','Pending','قيد المراجعة'),('#1044','Document check','فحص مستند','no','Rejected','مرفوض')]
trs = ''.join(f'<tr><td dir="ltr">{i}</td><td>{t(a,b)}</td><td><b class="{c}">{t(d,e)}</b></td></tr>' for i,a,b,c,d,e in rows)

navl = ''.join(f'<a href="#{i}" data-en="{a}" data-ar="{b}">{a}</a>' for i,a,b in nav)
html = f'''<!doctype html>
<html lang="en" dir="ltr" data-theme="sand"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mona Elaraby · Product Designer & Design Engineer</title>
<meta name="claude:search" content="A bilingual English and Arabic portfolio website for a product designer: work, design system samples, experience and contact, with three colour themes.">
<meta name="description" content="Product designer for bilingual government services and design systems. Alexandria, Egypt, working across the Gulf.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="logo" href="#main">{t('Mona Elaraby','منى العربي')}</a>
<button class="menu" aria-label="Menu" aria-expanded="false">☰</button>
<nav>{navl}</nav>
<div class="tools"><button id="theme" aria-label="Change theme">◐</button><button id="lang" aria-label="Change language">ع</button>
<a class="btn small" href="mailto:mona.mardy@gmail.com?subject=CV%20request" data-en="Request CV" data-ar="اطلب السيرة الذاتية">Request CV</a></div>
</div></header>
<main id="main">
<section class="hero wrap">
<div>{t('Product designer & design engineer · Alexandria, Egypt','مصممة منتجات ومهندسة تصميم · الإسكندرية، مصر','p','eyebrow')}
{t('I design bilingual government services, and the systems that keep them consistent.','أصمم خدمات حكومية ثنائية اللغة، والأنظمة التي تحافظ على اتساقها.','h1')}
{t('Most designers hand off screens. I build systems that bring them to life: research and flows, components and tokens, all the way to code. Worked on products in Oman, the UAE and Saudi Arabia.','لا أكتفي بتسليم الشاشات، بل أبني أنظمة تجعلها حية: من البحث ومسارات المستخدم إلى المكونات والتوكنز وصولًا إلى الكود. عملت على منتجات في عُمان والإمارات والسعودية.','p','lead')}
<dl class="stats"><div><dt>4+</dt>{t('years in product design','سنوات في تصميم المنتجات','dd')}</div><div><dt>3</dt>{t('Gulf countries served','دول خليجية','dd')}</div><div><dt>3</dt>{t('open-source Figma plugins','إضافات Figma مفتوحة','dd')}</div></dl>
<p class="actions"><a class="btn" href="#work" data-en="See my work" data-ar="شاهد أعمالي">See my work</a><a class="btn ghost" href="https://www.behance.net/monamardy" target="_blank" rel="noopener" data-en="Behance ↗" data-ar="Behance ↗">Behance ↗</a></p></div>
<figure class="portrait"><img src="assets/mona.webp" alt="Illustration of Mona" width="520" height="506"></figure>
</section>

<section class="wrap system" aria-label="Design system showcase">
{head('This site runs on a small system','هذا الموقع مبني على نظام صغير','Redrawn with sample data. Switch the theme or language and every part follows.','مرسوم ببيانات تجريبية. غيّر السمة أو اللغة وكل العناصر تتبع.')}
<div class="bento">
<div class="box">{t('Colour','الألوان','h4')}<div class="sws">{sw}</div></div>
<div class="box">{t('Typography','الخطوط','h4')}<p class="specimen" dir="ltr">Aa <span lang="ar">أبجد</span></p><code>IBM Plex Sans / Arabic</code></div>
<div class="box">{t('Spacing · 8px grid','المسافات · شبكة 8px','h4')}<div class="space" dir="ltr">{''.join(f'<span><i style="inline-size:{n}px;block-size:{n}px"></i>{n}</span>' for n in [8,16,24,32,48])}</div></div>
<div class="box">{t('Buttons','الأزرار','h4')}<div class="btns"><button class="btn">{t('Submit','إرسال')}</button><button class="btn ghost">{t('Save draft','حفظ مسودة')}</button><button class="btn text">{t('Cancel','إلغاء')}</button><button class="btn" disabled>{t('Disabled','معطّل')}</button></div></div>
<div class="box two">{t('Input with error','حقل به خطأ','h4')}<label for="m">{t('Mobile number','رقم الجوال')}</label><input id="m" dir="ltr" value="5X XXX" aria-invalid="true" aria-describedby="me">{t('Enter a 9-digit mobile number.','أدخل رقم جوال من 9 أرقام.','p','err','id="me"')}</div>
<div class="box wide">{t('Data table','جدول البيانات','h4')}<table><thead><tr><th>{t('No.','الرقم')}</th><th>{t('Request','الطلب')}</th><th>{t('Status','الحالة')}</th></tr></thead><tbody>{trs}</tbody></table></div>
</div></section>

<section id="work" class="wrap">{head('Selected work','أعمال مختارة','Three Gulf projects and one I built in code.','ثلاثة مشاريع خليجية ومشروع بنيته بالكود.')}{''.join(cases)}</section>
<section class="wrap">{head('More work','أعمال أخرى','Side projects, tools and earlier work.','مشاريع جانبية وأدوات وأعمال سابقة.')}<div class="grid">{''.join(more)}</div></section>

<section id="experience" class="wrap">{head('Experience','الخبرة','From control engineering to product design.','من هندسة التحكم إلى تصميم المنتجات.')}
<ol class="timeline">{expl}</ol>
<div id="certs" class="certs">{t('Certifications','الشهادات','h3')}<ul><li dir="ltr">Udacity · Product Design Nanodegree</li><li dir="ltr">Google UX Design certificates</li></ul></div></section>

<section id="services" class="wrap">{head('What I do','ماذا أقدم','Five ways I help a product team.','خمس طرق أساعد بها فرق المنتج.')}<div class="grid svc">{svcs}</div></section>

<section class="wrap break">{t('Take a break','خذ استراحة','h2')}{t('A token name should tell you where it goes before you see its value. Tap a part.','اسم التوكن الجيد يخبرك بمكانه قبل أن ترى قيمته. اضغط على أي جزء.','p')}
<div class="token" dir="ltr"><button data-k="0" class="on">button</button>.<button data-k="1">primary</button>.<button data-k="2">background</button>.<button data-k="3">hover</button></div>
<p id="tok" aria-live="polite" data-en0="Component: what is it?" data-en1="Variant: which kind?" data-en2="Property: what is being styled?" data-en3="State: when does it apply?" data-ar0="المكوّن: ما هو؟" data-ar1="النوع: أي شكل منه؟" data-ar2="الخاصية: ما الذي ننسقه؟" data-ar3="الحالة: متى تنطبق؟">Component: what is it?</p></section>

<section id="contact" class="wrap contact"><div>{t('Say hello','قل أهلًا','h2')}{t('Happy to talk about design systems, Arabic products and government services.','يسعدني الحديث عن أنظمة التصميم والمنتجات العربية والخدمات الحكومية.','p')}
<p class="mail" dir="ltr"><a href="mailto:mona.mardy@gmail.com">mona.mardy@gmail.com</a> <button id="copy" class="btn ghost small" data-en="Copy" data-ar="نسخ">Copy</button></p>
<p class="actions"><a class="btn ghost" href="https://www.behance.net/monamardy" target="_blank" rel="noopener">Behance ↗</a><a class="btn ghost" href="https://github.com/monamardy" target="_blank" rel="noopener">GitHub ↗</a><a class="btn ghost" href="https://www.linkedin.com/in/mona-elaraby-4a9229248/" target="_blank" rel="noopener">LinkedIn ↗</a></p>
{t('Alexandria, Egypt · working across the Gulf','الإسكندرية، مصر · أعمل مع فرق الخليج','p','muted')}</div>
<img src="assets/mona.webp" alt="" loading="lazy" width="260" height="253"></section>
</main>
<footer class="wrap">{t('Mona Elaraby · Alexandria','منى العربي · الإسكندرية')}{t('Built like a product: 3 themes, 2 languages, 1 set of components.','مبني كأنه منتج: 3 سمات، لغتان، ومجموعة مكونات واحدة.')}</footer>
<dialog id="zoom"><button aria-label="Close">✕</button><img alt=""></dialog>
<script src="app.js"></script></body></html>'''
open('index.html','w',encoding='utf-8').write(html)

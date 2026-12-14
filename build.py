"""Generate a complete, script-independent Pages artifact."""
from pathlib import Path
import json, re, shutil
from html import escape as esc

base = Path(__file__).resolve().parent
out = base / 'dist'
domain = 'https://skills.cstoree.com'
cta = '<a class="primary" href="https://cstoree.com">ادخل سايبر ستور</a>'
art = '<div class="art" aria-hidden="true"><i></i><i></i><i></i><img src="/favicon.svg" alt=""></div>'
footer = """<footer><h2>من فريق سايبر ستور</h2><p>سايبر ستور منصة وساطة رقمية بين البائع والمشتري: فلوسك تنحجز بأمان وما توصل للبائع إلا بعد ما يوصلك طلبك، وكل طلب عليه ضمان 72 ساعة بعد الاستلام. منصة مسجّلة رسمياً، وخبرتنا بالمجال أكثر من 6 سنين.<br>البيع والشراء عليكم والأمان علينا.</p>""" + cta + '</footer>'

def page(path, title, desc, body, image='cover.jpg'):
    target = out / (path.strip('/') + '/index.html' if path != '/' else 'index.html')
    if path == '/404.html':
        target = out / '404.html'
    target.parent.mkdir(parents=True, exist_ok=True)
    title, desc = esc(title) + ' | Cyber Store', esc(desc)
    target.write_text(f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{domain}{path}">
<meta property="og:type" content="website"><meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}"><meta property="og:url" content="{domain}{path}">
<meta property="og:image" content="{domain}/{image}">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.svg">
<link rel="stylesheet" href="/style.css"><script defer src="/app.js?static=2"></script></head>
<body><header><a href="/"><img src="/favicon.svg" width="38" height="38" alt="">Cyber Store</a><a href="https://cstoree.com">ادخل سايبر ستور</a></header>
<main>{body}</main>{footer}</body></html>""",encoding='utf8')

def chips(items, tag='span'):
    return ''.join(f'<{tag}>{esc(x)}</{tag}>' for x in items)

def step(x):
    return '<code>'+esc(x)+'</code>' if x.startswith('~/') else esc(x)

def generate(items):
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    for name in ['app.js','style.css','favicon.svg','cover.jpg','majlis.jpg','CNAME','skills.json']:
        shutil.copy(base/name,out)
    for folder in ['fonts','checks']:
        shutil.copytree(base/folder,out/folder)
    seen = {'fonts','checks'}
    cards = []
    for s in items:
        slug = s['slug']
        if not re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*',slug) or slug in seen:
            raise ValueError('Invalid or duplicate slug: '+slug)
        seen.add(slug)
        for key in ('github','download'):
            if not s[key].startswith('https://github.com/'):
                raise ValueError(key)
        path = '/'+slug+'/'
        name, sub, summary = map(esc,[s['name'],s['subtitle'],s['summary']])
        download = f'<a class="primary get" href="{esc(s["download"])}">تحميل المهارة ZIP ↓</a>'
        thanks = f"""<div class="thanks" hidden role="status">شكراً لاختيارك المهارة!<div class="actions">{cta}<button class="share" data-path="{path}">شارك المهارة</button></div><span class="status"></span></div>"""
        cards.append(f"""<article class="hero">{art}<div><small>{sub}</small><h2>{name}</h2><p>{summary}</p>
<div class="actions"><a href="{path}">التفاصيل والتنصيب ←</a>{download}</div>{thanks}</div></article>""")
        body = f"""<a href="/">→ مكتبة المهارات</a><section class="hero detail">{art}<div><h1>{name}</h1><small>{sub}</small><p>{esc(s['description'])}</p>
<div class="actions">{download}<a href="{esc(s['github'])}">المصدر على GitHub ↖</a></div>{thanks}</div></section>
<h2>المراحل</h2><section class="cards">"""
        for i,(title,desc) in enumerate(s['features'],1):
            body += f'<article><small>{i:02}</small><h3>{esc(title)}</h3><p>{esc(desc)}</p></article>'
        body += '</section>'
        if s.get('advisors'):
            body += '<h2>المستشارين</h2><div class="chips">'+chips(s['advisors'])+'</div>'
        body += '<h2>الأوامر</h2><p id="hint" hidden>اضغط على الأمر حتى تنسخه.</p><div class="chips commands">'+chips(s['commands'])+'</div><div role="status" id="notice"></div><h2>التنصيب</h2>'
        for platform, steps in s['install'].items():
            body += '<article class="install"><h3>'+esc(platform)+'</h3><ol>'+''.join('<li>'+step(x)+'</li>' for x in steps)+'</ol></article>'
        body += '<aside><strong>تنبيه</strong>'+chips(s['warnings'],'p')+'</aside>'
        page(path,s['name']+'، '+s['subtitle'],s['summary'],body,'majlis.jpg' if slug=='majlis-al-mustasharin' else 'cover.jpg')
    page('/','مكتبة مهارات الذكاء الاصطناعي','مهارات مجانية من فريق منصة سايبر ستور، مع شرح التنصيب والاستخدام.',
         '<section class="intro"><small>Cyber Store / SKILLS</small><h1>مهارات <em>الذكاء الاصطناعي</em></h1><p>مهارات مجانية من فريق منصة سايبر ستور. اختار مهارتك وشوف شلون تستخدمها.</p></section><div class="catalog">'+''.join(cards)+'</div>')
    page('/404.html','الصفحة غير موجودة','مكتبة المهارات','<h1>الصفحة غير موجودة</h1><a href="/">رجوع للمكتبة</a>')

if __name__ == '__main__':
    generate(json.loads((base/'skills.json').read_text(encoding='utf8')))
    # Isolate preview frames from earlier cached deployments.
    import hashlib
    check = out / 'checks/mobile.html'
    source = check.read_text(encoding='utf8')
    for route in ('/', '/majlis-al-mustasharin/'):
        page_file = out / route.strip('/') / 'index.html'
        if page_file.exists():
            revision = hashlib.sha256(page_file.read_bytes()).hexdigest()[:12]
            source = source.replace(f'src="{route}"',f'src="{route}?preview={revision}"')
    check.write_text(source,encoding='utf8')

# Génère le blog de nassasalah.com : /blog/, les articles, le flux RSS et le sitemap.
import json, os, re, html, datetime
from posts import POSTS

SITE = 'https://nassasalah.com'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('BLOG_OUT') or os.path.dirname(HERE) if os.path.basename(HERE) == '_blog' else '/home/claude/build/nassasalah.com'
APPSTORE = 'https://apps.apple.com/fr/app/nassa-salah/id6829453048'
PLAY = 'https://play.google.com/store/apps/details?id=com.nassasalah.app'
SOCIAL = [('YouTube', 'https://www.youtube.com/@NASSASALAH'), ('TikTok', 'https://www.tiktok.com/@nassa.salah'),
          ('Instagram', 'https://www.instagram.com/nassasalah/'), ('Facebook', 'https://www.facebook.com/profile.php?id=61597904997088')]
LOGO = '/assets/787bbc9d5331.png'
V = '?v=1'
MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']

def dims(src):
    from PIL import Image
    return Image.open(OUT + src).size


def date_fr(d):
    y, m, j = map(int, d.split('-'))
    return f"{j}{'er' if j == 1 else ''} {MOIS[m-1]} {y}"

def esc(s):
    return html.escape(s, quote=True)

ORG = {"@type": "Organization", "@id": SITE + "/#organisation", "name": "NASSA SALAH", "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + LOGO, "width": 256, "height": 256},
       "email": "nassa.qassim@gmail.com", "sameAs": [u for _, u in SOCIAL] + [APPSTORE, PLAY]}

def header():
    return f'''<header class="top"><div class="in">
<a class="brand" href="/" aria-label="NASSA SALAH, retour à l'accueil"><img src="{LOGO}" alt="Logo NASSA SALAH" width="42" height="42"><span>NASSA SALAH</span></a>
<nav aria-label="Navigation principale"><a href="/">L'appli</a><a href="/blog/">Le blog</a><a href="/#faq">FAQ</a><a class="cta" href="/#telecharger">Télécharger</a></nav>
</div></header>'''

def badges():
    return f'''<div class="badges"><a href="{APPSTORE}" rel="noopener" aria-label="Télécharger NASSA SALAH dans l'App Store"><svg width="22" height="22" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.9-3.2-.8-1.6 0-3.1 1-4 2.4-1.7 3-.4 7.3 1.2 9.7.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8s1.9.8 3.2.8c1.3 0 2.2-1.2 3-2.4.9-1.4 1.3-2.7 1.3-2.8-.1 0-2.5-1-2.5-3.8zM14 5.3c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1.1.1 2.1-.6 2.8-1.4z"/></svg><span>Télécharger dans<b>l'App Store</b></span></a>
<a href="{PLAY}" rel="noopener" aria-label="Télécharger NASSA SALAH sur Google Play"><svg width="20" height="22" viewBox="0 0 24 26" aria-hidden="true"><path fill="#34A853" d="M1 1.5 13.6 13 1 24.5c-.4-.3-.6-.8-.6-1.4V2.9c0-.6.2-1.1.6-1.4z"/><path fill="#FBBC04" d="m17.8 17.2-4.2-4.2 4.2-4.2 4.8 2.7c1.4.8 1.4 2.2 0 3l-4.8 2.7z"/><path fill="#EA4335" d="M17.8 17.2 13.6 13 1 24.5c.5.4 1.2.4 2-.1l14.8-7.2z"/><path fill="#4285F4" d="M17.8 8.8 3 1.6c-.8-.5-1.5-.5-2-.1L13.6 13l4.2-4.2z"/></svg><span>Disponible sur<b>Google Play</b></span></a></div>'''

def social():
    return '<div class="social">' + ''.join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in SOCIAL) + '<a href="/">nassasalah.com</a></div>'

def footer():
    return f'''<footer><div class="in">
<div><b>NASSA SALAH</b>L'appli qui accompagne votre enfant dans la prière, chaque jour. Gratuite, sans publicité, sur iPhone, iPad et Android.</div>
<div><b>L'appli</b><a href="/">Le site</a><a href="/blog/">Le blog</a><a href="{APPSTORE}" rel="noopener">App Store</a><a href="{PLAY}" rel="noopener">Google Play</a></div>
<div><b>Suivez-nous</b>{''.join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in SOCIAL)}</div>
<div><b>Informations</b><a href="/mentions-legales.html">Mentions légales</a><a href="/confidentialite.html">Confidentialité</a><a href="mailto:nassa.qassim@gmail.com">Contact</a><a href="/blog/feed.xml">Flux RSS</a></div>
<div class="copy">© 2026 NASSA SALAH</div>
</div></footer>'''

def head(title, desc, url, image, kw, typ, extra_meta, ld):
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="keywords" content="{esc(kw)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="author" content="NASSA SALAH">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="fr" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<link rel="alternate" type="application/rss+xml" title="Le blog NASSA SALAH" href="{SITE}/blog/feed.xml">
<meta property="og:type" content="{typ}">
<meta property="og:site_name" content="NASSA SALAH">
<meta property="og:locale" content="fr_FR">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:image:width" content="{dims(image)[0]}">
<meta property="og:image:height" content="{dims(image)[1]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}{image}">
{extra_meta}<meta name="theme-color" content="#0B231C">
<meta name="apple-itunes-app" content="app-id=6829453048">
<link rel="icon" href="{LOGO}">
<link rel="apple-touch-icon" href="{LOGO}">
<link rel="preload" href="/assets/fonts/cormorant-garamond-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/blog/blog.css{V}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>'''

def page_post(p):
    url = f"{SITE}/blog/{p['slug']}.html"
    words = len(re.sub('<[^>]+>', ' ', p['body']).split())
    faq_ld = {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in p['faq']]}
    ld = {"@context": "https://schema.org", "@graph": [
        ORG,
        {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "NASSA SALAH", "inLanguage": "fr-FR", "publisher": {"@id": ORG["@id"]}},
        {"@type": "BlogPosting", "@id": url + "#article", "mainEntityOfPage": url, "headline": p['h1_plain'], "name": p['title'],
         "description": p['desc'], "image": [SITE + i for i in p['images']], "datePublished": p['date'] + "T08:00:00+01:00",
         "dateModified": p['date'] + "T08:00:00+01:00", "inLanguage": "fr-FR", "articleSection": p['section'], "keywords": p['kw'],
         "wordCount": words, "author": {"@id": ORG["@id"]}, "publisher": {"@id": ORG["@id"]},
         "isPartOf": {"@type": "Blog", "@id": SITE + "/blog/#blog", "name": "Le blog NASSA SALAH"},
         "about": [{"@type": "Thing", "name": t} for t in p['about']],
         "mentions": {"@type": "MobileApplication", "name": "NASSA SALAH", "operatingSystem": "iOS, Android",
                      "applicationCategory": "EducationalApplication", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
                      "installUrl": [APPSTORE, PLAY]}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": p['h1_plain'], "item": url}]},
        faq_ld]}
    extra = (f'<meta property="article:published_time" content="{p["date"]}T08:00:00+01:00">\n'
             f'<meta property="article:modified_time" content="{p["date"]}T08:00:00+01:00">\n'
             f'<meta property="article:section" content="{esc(p["section"])}">\n' +
             ''.join(f'<meta property="article:tag" content="{esc(t)}">\n' for t in p['tags']))
    faq_html = '<section class="faq" id="faq"><h2>Questions <em>fréquentes</em></h2>' + ''.join(
        f'<details><summary>{esc(q)}</summary><p>{a}</p></details>' for q, a in p['faq']) + '</section>'
    body = p['body'].replace('{{BADGES}}', badges()).replace('{{SOCIAL}}', social()).replace('{{FAQ}}', faq_html)
    return head(p['title'], p['desc'], url, p['images'][0], p['kw'], 'article', extra, ld) + f'''
<body>
{header()}
<main>
<article itemscope itemtype="https://schema.org/BlogPosting">
<div class="hero"><div class="in">
<nav class="crumbs" aria-label="Fil d'Ariane"><a href="/">Accueil</a> › <a href="/blog/">Blog</a> › {esc(p['crumb'])}</nav>
<span class="kicker">{esc(p['section'])}</span>
<h1 itemprop="headline">{p['h1']}</h1>
<p class="lead">{p['lead']}</p>
<p class="meta">Par l'équipe NASSA SALAH · <time datetime="{p['date']}" itemprop="datePublished">{date_fr(p['date'])}</time> · {max(1, round(words / 220))} min de lecture</p>
</div></div>
<div class="cover"><img src="{p['images'][0]}" alt="{esc(p['cover_alt'])}" width="{dims(p['images'][0])[0]}" height="{dims(p['images'][0])[1]}" fetchpriority="high" itemprop="image"></div>
<div class="wrap" itemprop="articleBody">
{body}
</div>
</article>
</main>
{footer()}
</body>
</html>
'''

def page_index():
    url = SITE + '/blog/'
    title = 'Le blog NASSA SALAH : la prière, l\'islam et l\'arabe expliqués aux enfants'
    desc = 'Conseils, guides et histoires pour aider votre enfant à apprendre la prière, les ablutions, l\'arabe et sa religion, avec Qassim, Tasnim et Jeddi.'
    ld = {"@context": "https://schema.org", "@graph": [ORG, {"@type": "Blog", "@id": url + "#blog", "url": url, "name": "Le blog NASSA SALAH",
          "description": desc, "inLanguage": "fr-FR", "publisher": {"@id": ORG["@id"]},
          "blogPost": [{"@type": "BlogPosting", "headline": p['h1_plain'], "url": f"{SITE}/blog/{p['slug']}.html",
                        "datePublished": p['date'], "image": SITE + p['images'][0]} for p in POSTS]},
          {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"},
                                                          {"@type": "ListItem", "position": 2, "name": "Blog", "item": url}]}]}
    cards = ''.join(f'''<a class="card" href="/blog/{p['slug']}.html"><img src="{p['images'][0]}" alt="{esc(p['cover_alt'])}" width="{dims(p['images'][0])[0]}" height="{dims(p['images'][0])[1]}" loading="lazy"><div><span>{esc(p['section'])} · {date_fr(p['date'])}</span><h2>{esc(p['h1_plain'])}</h2><p>{esc(p['desc'])}</p></div></a>'''
                    for p in sorted(POSTS, key=lambda x: x['date'], reverse=True))
    return head(title, desc, url, POSTS[0]['images'][0], 'blog islam enfant, apprendre la prière enfant, éducation musulmane, NASSA SALAH', 'website', '', ld) + f'''
<body>
{header()}
<main>
<div class="hero"><div class="in" style="padding-bottom:34px">
<nav class="crumbs" aria-label="Fil d'Ariane"><a href="/">Accueil</a> › Blog</nav>
<span class="kicker">Le blog NASSA SALAH</span>
<h1>La prière, l'islam et l'arabe, <em>expliqués aux enfants.</em></h1>
<p class="lead">Un nouvel article chaque semaine : des conseils simples pour les parents, des guides pas à pas et les histoires de Qassim, Tasnim et Jeddi.</p>
{social()}
</div></div>
<section class="cards" aria-label="Articles">{cards}</section>
</main>
{footer()}
</body>
</html>
'''

def rss():
    items = ''.join(f'''<item><title>{esc(p['h1_plain'])}</title><link>{SITE}/blog/{p['slug']}.html</link><guid>{SITE}/blog/{p['slug']}.html</guid><pubDate>{datetime.datetime.strptime(p['date'], '%Y-%m-%d').strftime('%a, %d %b %Y 08:00:00 +0100')}</pubDate><description>{esc(p['desc'])}</description><enclosure url="{SITE}{p['images'][0]}" type="image/jpeg" length="0"/></item>'''
                    for p in sorted(POSTS, key=lambda x: x['date'], reverse=True))
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Le blog NASSA SALAH</title><link>{SITE}/blog/</link><atom:link href="{SITE}/blog/feed.xml" rel="self" type="application/rss+xml"/><description>Apprendre la prière, l'islam et l'arabe aux enfants avec Qassim, Tasnim et Jeddi.</description><language>fr-FR</language>{items}</channel></rss>
'''

def sitemap():
    p = OUT + '/sitemap.xml'
    s = open(p).read()
    s = re.sub(r'\s*<url><loc>https://nassasalah\.com/blog/[^<]*</loc>.*?</url>', '', s, flags=re.S)
    add = f'<url><loc>{SITE}/blog/</loc><lastmod>{max(x["date"] for x in POSTS)}</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>'
    for x in POSTS:
        add += f'<url><loc>{SITE}/blog/{x["slug"]}.html</loc><lastmod>{x["date"]}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority>' + ''.join(
            f'<image:image><image:loc>{SITE}{i}</image:loc></image:image>' for i in x['images']) + '</url>'
    if 'xmlns:image' not in s:
        s = s.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"')
    s = s.replace('</urlset>', add + '</urlset>')
    open(p, 'w').write(s)

os.makedirs(OUT + '/blog', exist_ok=True)
open(OUT + '/blog/blog.css', 'w').write(open(os.path.join(HERE, 'blog.css')).read())
for p in POSTS:
    open(f"{OUT}/blog/{p['slug']}.html", 'w').write(page_post(p))
open(OUT + '/blog/index.html', 'w').write(page_index())
open(OUT + '/blog/feed.xml', 'w').write(rss())
sitemap()
print('ok', [p['slug'] for p in POSTS])

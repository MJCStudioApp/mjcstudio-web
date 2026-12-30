"""Prueba de la web con una dirección por idioma (18/12/2026).

Uso:  (cd docs && python3 -m http.server 8000) y, en otra terminal,
      python3 tools/prueba_idiomas.py [http://localhost:8000] [--viejo http://localhost:8001]
Con --viejo (la web anterior servida en otro puerto) compara además el texto visible de cada página e idioma.
Comprueba: anchos 320/360/390/820/1280 en las 20 páginas (sin desbordes ni errores de consola), lang,
canonical = propia URL, hreflang recíproco y x-default, selector de 44 px, enlaces internos (200),
tiendas por país, sitemap, redirecciones de los enlaces antiguos sin bucles y el aviso de idioma.
"""
import sys, re, json, urllib.request, xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright

args = [a for a in sys.argv[1:]]
OLD = None
if '--viejo' in args:
    i = args.index('--viejo'); OLD = args[i + 1]; del args[i:i + 2]
BASE = (args[0] if args else 'http://localhost:8000').rstrip('/')
SITE = 'https://mjcstudio.com'
LANGS = ['es', 'en', 'fr', 'de', 'pt']
PATHS = {'home': {'es': '/', 'en': '/en/', 'fr': '/fr/', 'de': '/de/', 'pt': '/pt/'},
         'priv': {'es': '/privacidad/', 'en': '/en/privacy/', 'fr': '/fr/confidentialite/', 'de': '/de/datenschutz/', 'pt': '/pt/privacidade/'},
         'sup': {'es': '/soporte/', 'en': '/en/support/', 'fr': '/fr/assistance/', 'de': '/de/support/', 'pt': '/pt/apoio/'},
         'ron': {'es': '/rondalia/', 'en': '/en/rondalia/', 'fr': '/fr/rondalia/', 'de': '/de/rondalia/', 'pt': '/pt/rondalia/'}}
OLDP = {'home': '/', 'priv': '/privacidad/', 'sup': '/soporte/'}
HL = {'es': 'es', 'en': 'en', 'fr': 'fr', 'de': 'de', 'pt': 'pt-PT'}
CC = {'es': 'es', 'en': 'us', 'fr': 'fr', 'de': 'de', 'pt': 'pt'}
fails = []; n_ok = 0


def ok(cond, msg):
    global n_ok
    if cond: n_ok += 1
    else: fails.append(msg); print('✗', msg)


def status(path):
    try:
        return urllib.request.urlopen(BASE + path).status
    except urllib.error.HTTPError as e:
        return e.code


with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])

    # 1) Cada página e idioma, en 5 anchos
    internal = set()
    for key, P in PATHS.items():
        for lg in LANGS:
            for w in (320, 360, 390, 820, 1280):
                ctx = br.new_context(viewport={'width': w, 'height': 800}, locale='es-ES')
                pg = ctx.new_page(); errs = []
                pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                pg.on('pageerror', lambda e: errs.append(str(e)))
                pg.on('requestfailed', lambda r: errs.append('falla ' + r.url))
                pg.goto(BASE + P[lg]); pg.wait_for_load_state('load')
                tag = f'{P[lg]} @{w}'
                ok(pg.url == BASE + P[lg], f'{tag}: ha redirigido a {pg.url}')
                ok(not errs, f'{tag}: errores {errs}')
                sw = pg.evaluate('document.documentElement.scrollWidth'); iw = pg.evaluate('innerWidth')
                ok(sw <= iw, f'{tag}: desborde {sw} > {iw}')
                wide = pg.evaluate('''() => [...document.querySelectorAll('main *, header *, footer *')].filter(e => { if (e.closest('.shots')) return false; const r = e.getBoundingClientRect(); return r.width && r.right > innerWidth + 1; }).slice(0, 3).map(e => e.tagName + '.' + e.className)''')
                ok(not wide, f'{tag}: elementos fuera {wide}')
                if w != 360: ctx.close(); continue
                # metadatos (una vez por página)
                info = pg.evaluate('''() => ({lang: document.documentElement.lang, canon: document.querySelector('link[rel=canonical]').href,
                    alts: Object.fromEntries([...document.querySelectorAll('link[rel=alternate][hreflang]')].map(l => [l.hreflang, l.getAttribute('href')])),
                    ogurl: document.querySelector('meta[property="og:url"]').content, title: document.title,
                    desc: document.querySelector('meta[name=description]').content,
                    dl: document.querySelectorAll('[data-l]').length,
                    sel: [...document.querySelectorAll('nav.langs a')].map(a => ({h: a.getAttribute('href'), cur: a.getAttribute('aria-current'), w: a.getBoundingClientRect().width, ht: a.getBoundingClientRect().height})),
                    links: [...document.querySelectorAll('a[href^="/"]')].map(a => a.getAttribute('href')),
                    play: [...document.querySelectorAll('a[href*="play.google.com"]')].map(a => a.href),
                    apple: [...document.querySelectorAll('a[href*="apps.apple.com"]')].map(a => a.href),
                    langs: [...new Set([...document.querySelectorAll('[lang]')].map(e => e.getAttribute('lang')))] })''')
                ok(info['lang'] == ('pt-PT' if lg == 'pt' else lg), f'{tag}: lang {info["lang"]}')
                ok(info['canon'] == SITE + P[lg] and info['ogurl'] == SITE + P[lg], f'{tag}: canonical {info["canon"]}')
                exp = {l: SITE + P[l] for l in LANGS}; exp['x-default'] = SITE + P['es']
                ok(info['alts'] == exp, f'{tag}: hreflang {info["alts"]}')
                ok(info['dl'] == 0, f'{tag}: quedan bloques data-l')
                ok(len(info['sel']) == 5 and all(s['w'] >= 44 and s['ht'] >= 44 for s in info['sel']), f'{tag}: selector < 44 px {info["sel"]}')
                ok([s['h'] for s in info['sel']] == [P[l] for l in LANGS], f'{tag}: selector a otra página {info["sel"]}')
                ok([s['cur'] for s in info['sel']].count('true') == 1 and info['sel'][LANGS.index(lg)]['cur'] == 'true', f'{tag}: aria-current')
                internal.update(h.split('#')[0] for h in info['links'])
                for h in info['links']:  # enlaces internos del mismo idioma (salvo el selector)
                    if h.split('#')[0] in [P[l] for l in LANGS]: continue
                    ok(h.split('#')[0] in [PATHS[k][lg] for k in PATHS] or h.startswith('/img/'), f'{tag}: enlace interno de otro idioma {h}')
                if key == 'home':
                    ok(len(info['play']) == 4 and all(f'hl={HL[lg]}' in u for u in info['play']), f'{tag}: Google Play {info["play"]}')
                    ok(len(info['apple']) == 4 and all(f'apps.apple.com/{CC[lg]}/' in u for u in info['apple']), f'{tag}: App Store {info["apple"]}')
                if key == 'ron':  # WEB-016: página propia de Rondalia
                    r = pg.evaluate('''() => ({n: document.querySelectorAll('.glist li').length, q: document.querySelectorAll('.faq h3').length,
                        ld: JSON.parse(document.querySelector('script[type="application/ld+json"]').textContent),
                        txt: document.querySelector('main').innerText, btn: [...document.querySelectorAll('.rpage .btn')].map(b => b.getBoundingClientRect().height),
                        img: [...document.querySelectorAll('main img')].filter(i => { i.loading = 'eager'; return true }).map(i => i.getAttribute('src'))})''')
                    ok(r['n'] == 24 and r['q'] == 5, f'{tag}: {r["n"]} juegos, {r["q"]} preguntas')
                    ok(r['ld']['@type'] == 'MobileApplication' and r['ld']['url'] == SITE + P[lg] and 'aggregateRating' not in r['ld'], f'{tag}: datos estructurados')
                    ok(not re.search('(?i)impostor|gratis|gratuit|kostenlos|grátis|para siempre|\\bfree\\b(?!-for-all)', r['txt']), f'{tag}: palabra que no debe salir')
                    ok(all(h >= 44 for h in r['btn']) and len(r['btn']) == 4, f'{tag}: botones < 44 px {r["btn"]}')
                    ok(all(status(x) == 200 for x in r['img']), f'{tag}: imagen que falta {r["img"]}')
                    ok(len(info['play']) == 2 and all(f'hl={HL[lg]}' in u for u in info['play']), f'{tag}: Google Play {info["play"]}')
                    ok(len(info['apple']) == 2 and all(f'apps.apple.com/{CC[lg]}/' in u for u in info['apple']), f'{tag}: App Store {info["apple"]}')
                    ok(len(info['title']) <= 70 and len(info['desc']) <= 160, f'{tag}: título {len(info["title"])} o descripción {len(info["desc"])} largos')
                if key == 'home':
                    ok(P[lg] != '' and PATHS['ron'][lg] in info['links'], f'{tag}: la portada no enlaza la página de Rondalia')
                    t = pg.evaluate('document.querySelector("main").innerText')
                    ok(not re.search(r'(Más de|More than|Plus de|Über|Mais de) 20\b', t) and re.search('24 (juegos|games|jeux|Spiele|jogos)', t), f'{tag}: cifra de juegos')
                ok(len(info['title']) > 10 and len(info['desc']) > 50, f'{tag}: título o descripción vacíos')
                ctx.close()
                if OLD and key in OLDP:  # mismo texto visible que la web anterior en ese idioma
                    c2 = br.new_context(viewport={'width': 360, 'height': 800}); a = c2.new_page()
                    a.goto(OLD + OLDP[key] + '?lang=' + lg); a.wait_for_load_state('load')
                    t_old = a.evaluate('document.querySelector("main").innerText')
                    f_old = a.evaluate('document.querySelector("footer").innerText'); m_old = a.evaluate('document.querySelector("nav.menu").innerText')
                    c2.close(); c3 = br.new_context(viewport={'width': 360, 'height': 800}, locale='es-ES'); b = c3.new_page()
                    b.goto(BASE + P[lg]); b.wait_for_load_state('load')
                    t_new = b.evaluate('document.querySelector("main").innerText')
                    f_new = b.evaluate('document.querySelector("footer").innerText'); m_new = b.evaluate('document.querySelector("nav.menu").innerText')
                    c3.close()
                    ok(t_old == t_new, f'{P[lg]}: el texto visible cambia')
                    ok(f_old == f_new and m_old == m_new, f'{P[lg]}: pie o menú cambian')
    for h in sorted(internal):
        ok(status(h) == 200, f'enlace interno {h} da {status(h)}')
    # hreflang recíproco (si A apunta a B, B apunta a A), leído del HTML servido
    alts = {}
    for key, P in PATHS.items():
        for lg in LANGS:
            html = urllib.request.urlopen(BASE + P[lg]).read().decode()
            alts[SITE + P[lg]] = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', html))
    for u, a in alts.items():
        for hl, v in a.items():
            if hl == 'x-default': continue
            ok(v in alts and u in alts[v].values(), f'hreflang no recíproco {u} → {v}')

    # 2) Enlaces antiguos: redirigen o responden, sin bucles
    REDIR = [('/?lang=en', '/en/'), ('/?lang=fr', '/fr/'), ('/?lang=de', '/de/'), ('/?lang=pt', '/pt/'), ('/?lang=es', '/?lang=es'),
             ('/?lang=pt#lexpedition-pt', '/pt/#lexpedition-pt'), ('/#rondalia-en', '/en/#rondalia-en'), ('/?lang=xx', '/?lang=xx'),
             ('/?lang=toString', '/?lang=toString'),
             ('/privacy', '/privacidad/'), ('/privacy/', '/privacidad/'), ('/privacy-policy', '/privacidad/'), ('/support', '/soporte/'),
             ('/contact', '/soporte/'), ('/privacidad', '/privacidad/'), ('/soporte', '/soporte/'),
             ('/privacy?lang=en', '/en/privacy/'), ('/privacy-policy/?lang=pt', '/pt/privacidade/'), ('/support?lang=de', '/de/support/'),
             ('/contact?lang=fr', '/fr/assistance/'), ('/privacidad/?lang=fr', '/fr/confidentialite/'), ('/soporte/?lang=en', '/en/support/'),
             ('/en', '/en/'), ('/pt/apoio', '/pt/apoio/')]
    for src, dst in REDIR:
        ctx = br.new_context(locale='es-ES'); pg = ctx.new_page(); navs = []
        pg.on('framenavigated', lambda f: navs.append(f.url) if f == pg.main_frame else None)
        pg.goto(BASE + src); pg.wait_for_timeout(700)
        ok(pg.url == BASE + dst, f'{src} → {pg.url} (esperado {dst})')
        ok(len(navs) <= 3, f'{src}: {len(navs)} navegaciones {navs}')
        ctx.close()
    for p in ['/privacidad/', '/soporte/', '/', '/privacy/', '/privacy-policy/', '/support/', '/contact/']:
        ok(status(p) == 200, f'{p} no da 200')

    # 3) El selector recuerda la elección; la portada la respeta y se puede volver
    ctx = br.new_context(locale='es-ES'); pg = ctx.new_page()
    pg.goto(BASE + '/'); pg.click('nav.langs a[data-set=en]'); pg.wait_for_url(BASE + '/en/')
    ok(pg.evaluate('localStorage.getItem("mjc-lang-sel")') == 'en', 'el selector no guarda la elección')
    pg.goto(BASE + '/'); pg.wait_for_timeout(500); ok(pg.url == BASE + '/en/', f'/ con EN elegido → {pg.url}')
    pg.goto(BASE + '/?lang=es'); pg.wait_for_timeout(500); ok(pg.url == BASE + '/?lang=es', '?lang=es no deja ver el español')
    pg.goto(BASE + '/privacidad/'); pg.wait_for_timeout(300)
    ok(pg.url == BASE + '/privacidad/', '/privacidad/ no debe redirigir por la elección')
    ok(pg.locator('.lnote').count() == 1 and pg.locator('.lnote a.go').get_attribute('href') == '/en/privacy/', 'aviso con la elección (EN) en /privacidad/')
    pg.goto(BASE + '/en/'); pg.click('nav.langs a[data-set=es]'); pg.wait_for_url(BASE + '/')
    pg.goto(BASE + '/'); pg.wait_for_timeout(500); ok(pg.url == BASE + '/', 'tras volver a ES, / sigue en español')
    ok(pg.locator('.lnote').count() == 0, 'aviso con ES elegido')
    keys = pg.evaluate('Object.keys(localStorage)'); ok(keys == ['mjc-lang-sel'], f'localStorage guarda otras cosas {keys}')
    ctx.close()

    # 4) Aviso de idioma del navegador: discreto, sin redirigir, en su idioma
    MSG = {'en': 'This page is also available in English.', 'fr': 'Cette page existe aussi en français.', 'de': 'Diese Seite gibt es auch auf Deutsch.',
           'pt': 'Esta página também está em português.', 'es': 'Esta página también está en español.'}
    for loc, page_ in [('en-US', '/'), ('fr-FR', '/soporte/'), ('de-DE', '/en/'), ('pt-PT', '/privacidad/'), ('es-ES', '/fr/'), ('ca-ES', '/de/support/')]:
        l2 = 'es' if loc.startswith('ca') else loc[:2]
        for w in (320, 1280):
            ctx = br.new_context(locale=loc, viewport={'width': w, 'height': 800}); pg = ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(BASE + page_); pg.wait_for_timeout(300)
            ok(pg.url == BASE + page_, f'aviso {loc} {page_}: ha redirigido')
            ok(pg.locator('.lnote').count() == 1 and MSG[l2] in pg.locator('.lnote').inner_text(), f'aviso {loc} {page_}: no sale')
            bb = [pg.locator('.lnote .go').bounding_box(), pg.locator('.lnote .stay').bounding_box()]
            ok(all(b['height'] >= 44 for b in bb), f'aviso {loc}: botones < 44 px')
            ok(pg.evaluate('document.documentElement.scrollWidth') <= w, f'aviso {loc} @{w}: desborde')
            ok(not errs, f'aviso {loc}: errores {errs}')
            if w == 320:
                pg.screenshot(path=f'/tmp/aviso-{loc}.png')
                pg.click('.lnote .stay'); ok(pg.locator('.lnote').count() == 0, 'el aviso no se cierra')
                pg.reload(); pg.wait_for_timeout(300); ok(pg.locator('.lnote').count() == 0, f'aviso {loc}: vuelve tras «Seguir en…»')
            ctx.close()
    for loc in ('es-ES', 'gl-ES'):
        ctx = br.new_context(locale=loc); pg = ctx.new_page(); pg.goto(BASE + '/'); pg.wait_for_timeout(300)
        ok(pg.locator('.lnote').count() == 0, f'aviso con {loc} en /'); ctx.close()
    for loc, page_ in [('it-IT', '/'), ('ja-JP', '/privacidad/'), ('nl-NL', '/de/')]:  # otros idiomas: se sugiere el inglés
        ctx = br.new_context(locale=loc); pg = ctx.new_page(); pg.goto(BASE + page_); pg.wait_for_timeout(300)
        ok(pg.url == BASE + page_, f'{loc} {page_}: ha redirigido')
        ok(pg.locator('.lnote').count() == 1 and MSG['en'] in pg.locator('.lnote').inner_text(), f'{loc} {page_}: no sugiere el inglés'); ctx.close()
    for loc in ('it-IT', 'ja-JP'):
        ctx = br.new_context(locale=loc); pg = ctx.new_page(); pg.goto(BASE + '/en/'); pg.wait_for_timeout(300)
        ok(pg.locator('.lnote').count() == 0, f'aviso con {loc} en /en/'); ctx.close()
    br.close()

# 5) sitemap
sm = ET.fromstring(urllib.request.urlopen(BASE + '/sitemap.xml').read())
ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9', 'x': 'http://www.w3.org/1999/xhtml'}
locs = [u.find('s:loc', ns).text for u in sm.findall('s:url', ns)]
ok(sorted(locs) == sorted(SITE + P[l] for P in PATHS.values() for l in LANGS), f'sitemap: {locs}')
ok(all(len(u.findall('x:link', ns)) == 6 for u in sm.findall('s:url', ns)), 'sitemap: alternates')
ok(status('/robots.txt') == 200 and status('/404.html') == 200, 'robots o 404')


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + .05) / (lb + .05)


for a, b, what in [('#1F2A55', '#E3A93B', 'idioma elegido'), ('#FFFFFF', '#1F2A55', 'selector / botón'), ('#1F2A55', '#FFFFFF', 'aviso')]:
    ok(ratio(a, b) >= 4.5, f'contraste {what} {ratio(a, b):.2f}')
print(f'\n{n_ok} comprobaciones ✓, {len(fails)} ✗')
sys.exit(1 if fails else 0)

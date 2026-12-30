# Genera la web estática de MJCStudio (portada, privacidad y soporte) en 5 idiomas (es, en, fr, de, pt), una dirección por idioma.
import os
OUT = os.path.join(os.path.dirname(__file__), 'docs')
LANGS = ['es', 'en', 'fr', 'de', 'pt']
UPDATED = {'es': 'Última actualización: 6 de diciembre de 2026', 'en': 'Last updated: 6 December 2026',
           'fr': 'Dernière mise à jour : 6 décembre 2026', 'de': 'Letzte Aktualisierung: 6. Dezember 2026', 'pt': 'Última atualização: 6 de dezembro de 2026'}
MENU = {'home': {'es': 'Inicio', 'en': 'Home', 'fr': 'Accueil', 'de': 'Start', 'pt': 'Início'},
        'priv': {'es': 'Privacidad', 'en': 'Privacy', 'fr': 'Confidentialité', 'de': 'Datenschutz', 'pt': 'Privacidade'},
        'sup': {'es': 'Soporte', 'en': 'Support', 'fr': 'Assistance', 'de': 'Support', 'pt': 'Apoio'}}
# 17/12/2026 (SEO): el título lleva lo que se busca (marcas y «juegos en grupo», como el nombre en las tiendas); el titular de la portada va en OG (vista previa al compartir)
TITLES = {'home': {'es': 'Rondalia: juegos en grupo · Lexpedition: vocabulario de idiomas · MJCStudio', 'en': 'Rondalia: group party games · Lexpedition: language vocabulary · MJCStudio',
                   'fr': 'Rondalia : jeux en groupe · Lexpedition : vocabulaire de langues · MJCStudio', 'de': 'Rondalia: Gruppenspiele · Lexpedition: Wortschatz für Sprachprüfungen · MJCStudio', 'pt': 'Rondalia: jogos em grupo · Lexpedition: vocabulário de línguas · MJCStudio'},
          'priv': {'es': 'Política de privacidad · MJCStudio', 'en': 'Privacy policy · MJCStudio',
                   'fr': 'Politique de confidentialité · MJCStudio', 'de': 'Datenschutzerklärung · MJCStudio', 'pt': 'Política de privacidade · MJCStudio'},
          'sup': {'es': 'Soporte · MJCStudio', 'en': 'Support · MJCStudio', 'fr': 'Assistance · MJCStudio', 'de': 'Support · MJCStudio', 'pt': 'Apoio · MJCStudio'}}


OG_HOME = 'MJCStudio · Juega con los tuyos. Aprende idiomas.'
DESC = {'es': 'Rondalia: juegos en grupo para la familia y los amigos, con un solo móvil y sin internet. Lexpedition: vocabulario de inglés, alemán, francés y español, del A1 al C2. Sin anuncios.',
        'en': 'Rondalia: group party games for family and friends, on just one phone, no internet needed. Lexpedition: English, German, French and Spanish vocabulary, from A1 to C2. No ads.',
        'fr': 'Rondalia : des jeux en groupe pour la famille et les amis, avec un seul téléphone et sans internet. Lexpedition : vocabulaire d’anglais, d’allemand, de français et d’espagnol, du A1 au C2. Sans pub.',
        'de': 'Rondalia: Gruppenspiele für Familie und Freunde, mit nur einem Handy und ohne Internet. Lexpedition: Wortschatz für Englisch, Deutsch, Französisch und Spanisch, von A1 bis C2. Ohne Werbung.',
        'pt': 'Rondalia: jogos em grupo para a família e os amigos, com um só telemóvel e sem internet. Lexpedition: vocabulário de inglês, alemão, francês e espanhol, do A1 ao C2. Sem anúncios.'}

# 18/12/2026 (SEO): una dirección por idioma. El español se queda en la raíz (x-default); cada página lleva solo su idioma.
SITE = 'https://mjcstudio.com'
PATHS = {'home': {'es': '/', 'en': '/en/', 'fr': '/fr/', 'de': '/de/', 'pt': '/pt/'},
         'priv': {'es': '/privacidad/', 'en': '/en/privacy/', 'fr': '/fr/confidentialite/', 'de': '/de/datenschutz/', 'pt': '/pt/privacidade/'},
         'sup': {'es': '/soporte/', 'en': '/en/support/', 'fr': '/fr/assistance/', 'de': '/de/support/', 'pt': '/pt/apoio/'},
         'ron': {l: ('/rondalia/' if l == 'es' else f'/{l}/rondalia/') for l in ('es', 'en', 'fr', 'de', 'pt')}}  # WEB-016: página propia de Rondalia
URLS = {k: SITE + v['es'] for k, v in PATHS.items()}  # español (x-default)
HTML_LANG = {'es': 'es', 'en': 'en', 'fr': 'fr', 'de': 'de', 'pt': 'pt-PT'}
OG_LOCALE = {'es': 'es_ES', 'en': 'en_US', 'fr': 'fr_FR', 'de': 'de_DE', 'pt': 'pt_PT'}
LANG_NAME = {'es': 'Español', 'en': 'English', 'fr': 'Français', 'de': 'Deutsch', 'pt': 'Português'}
NAV_LABEL = {'es': 'Idioma', 'en': 'Language', 'fr': 'Langue', 'de': 'Sprache', 'pt': 'Idioma'}
ON = {'es': 'en', 'en': 'on', 'fr': 'sur', 'de': 'auf', 'pt': 'no'}  # «MJCStudio en X» (solo aria-label)
# Redirección de los enlaces antiguos (?lang=xx, y en la portada #rondalia-xx y la elección guardada del selector).
# Solo en las páginas en español y en los alias: las de /en/, /fr/, /de/ y /pt/ nunca redirigen (sin bucles).
REDIR_JS = ('<script>(function(){var A={%s},q=null,h=location.hash||"";'
            'try{q=new URLSearchParams(location.search).get("lang")}catch(e){}'
            'if(q&&A.hasOwnProperty(q)){location.replace(A[q]+h);return}%s})();</script>')
HOME_EXTRA = ('if(q==="es")return;var m=/^#(?:rondalia|lexpedition)-(en|fr|de|pt)$/.exec(h);if(m){location.replace(A[m[1]]+h);return}'
              'var s=null;try{s=localStorage.getItem("mjc-lang-sel")}catch(e){}if(s&&A.hasOwnProperty(s))location.replace(A[s]+h);')


def redir_js(key, home=False):
    amap = ','.join(f'{l}:"{PATHS[key][l]}"' for l in LANGS if l != 'es')
    return REDIR_JS % (amap, HOME_EXTRA if home else '')


def page(key, lg, body):
    P = PATHS[key]
    title, desc = (ron.TITLE[lg], ron.DESC[lg]) if key == 'ron' else (TITLES[key][lg], DESC[lg])
    links = [('home', PATHS['home'][lg]), ('priv', PATHS['priv'][lg]), ('sup', PATHS['sup'][lg])]
    menu = ''.join(f'<a href="{h}"{" class=on" if k == key else ""}>{MENU[k][lg]}</a>' for k, h in links)
    langs = ''.join(f'<a href="{P[l]}" hreflang="{l}" lang="{HTML_LANG[l]}" title="{LANG_NAME[l]}" data-set="{l}"'
                    + (' aria-current="true"' if l == lg else '') + f'>{l.upper()}</a>' for l in LANGS)
    alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{P[l]}">\n' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{P["es"]}">\n'
    url = SITE + P[lg]
    ogt = (OG_HOME if lg == 'es' else 'MJCStudio · ' + T[lg]['h1']) if key == 'home' else title
    oglocs = f'<meta property="og:locale" content="{OG_LOCALE[lg]}">' + ''.join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[l]}">' for l in LANGS if l != lg)
    head_js = redir_js(key, key == 'home') + '\n' if lg == 'es' else ''
    foot = {'es': '© 2026 MJCStudio · Desarrollador independiente · España',
            'en': '© 2026 MJCStudio · Independent developer · Spain',
            'fr': '© 2026 MJCStudio · Développeur indépendant · Espagne',
            'de': '© 2026 MJCStudio · Unabhängiger Entwickler · Spanien',
            'pt': '© 2026 MJCStudio · Programador independente · Espanha'}[lg]
    on = ON[lg]
    return f'''<!doctype html>
<html lang="{HTML_LANG[lg]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{head_js}<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{alts}<meta property="og:type" content="website">
<meta property="og:site_name" content="MJCStudio">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{ogt}">
<meta property="og:description" content="{desc}">
{oglocs}
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/site.css">
{ron.jsonld(lg, url, SITE) if key == "ron" else ""}</head>
<body>
<header><div class="wrap" style="max-width:860px;margin:0 auto">
<a class="logo" href="{PATHS['home'][lg]}"><img src="/img/mjcstudio.png" alt="MJCStudio" height="64"></a>
<nav class="langs" aria-label="{NAV_LABEL[lg]}">{langs}</nav>
</div><div class="wrap" style="max-width:860px;margin:0 auto;padding:0"><nav class="menu">{menu}</nav></div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap"><span>{foot}</span> · <a href="{PATHS['priv'][lg]}">{MENU["priv"][lg]}</a> · <a href="{PATHS['sup'][lg]}">{MENU["sup"][lg]}</a> · <a href="https://x.com/MJCStudioApp" rel="noopener" aria-label="MJCStudio {on} X">𝕏 @MJCStudioApp</a> · <a href="https://www.instagram.com/mjcstudio.app/" rel="noopener" aria-label="MJCStudio {on} Instagram">📷 mjcstudio.app</a> · <a href="https://x.com/Rondalia" rel="noopener" aria-label="Rondalia {on} X">𝕏 @Rondalia</a> · <a href="https://www.instagram.com/rondalia.app/" rel="noopener" aria-label="Rondalia {on} Instagram">📷 rondalia.app</a> · <a href="https://www.tiktok.com/@rondalia.app" rel="noopener" aria-label="Rondalia {on} TikTok">🎵 TikTok rondalia.app</a></div></footer>
<script src="/lang.js"></script>
</body>
</html>
'''


def alias(key):
    """Alias antiguo (/privacy, /support…): lleva a la página en español, o a la del idioma si trae ?lang=xx."""
    t = SITE + PATHS[key]['es']
    return (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>MJCStudio</title><link rel="canonical" href="{t}">'
            f'{redir_js(key)}<meta http-equiv="refresh" content="0;url={PATHS[key]["es"]}"><a href="{PATHS[key]["es"]}">{t}</a></html>\n')


# ---------- PORTADA ----------
home = {
'es': '''<h1>Apps para aprender y jugar</h1>
<p class="lead">Somos MJCStudio, un pequeño estudio independiente de desarrollo de software y aplicaciones, con sede en España. Hacemos apps sencillas, sin anuncios y sin recoger datos, aptas para toda la familia.</p>
<div class="apps">
<div class="app"><img src="img/rondalia.png" alt=""><div><h3>Rondalia</h3><p>Juegos para jugar en grupo con un solo móvil: preguntas, palabra prohibida, abecedario, mímica, banderas y más. Para todas las edades, sin internet.</p><span class="tag">Próximamente en Google Play y App Store</span></div></div>
<div class="app"><img src="img/lexpedition.png" alt=""><div><h3>Lexpedition</h3><p>Aprende el vocabulario difícil de los exámenes de idiomas (niveles A1–C2) navegando en una expedición: verbos con partícula, expresiones y colocaciones.</p><span class="tag">Próximamente en Google Play y App Store</span></div></div>
</div>
<h2>Nuestro compromiso</h2>
<ul><li>Sin anuncios.</li><li>Sin cuentas ni registro.</li><li>No recogemos datos personales: todo se guarda en tu móvil.</li><li>Sin suscripciones: el contenido extra es opcional y se paga una sola vez.</li></ul>
<p>¿Dudas o ideas? Escríbenos a <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>.</p>''',
'en': '''<h1>Apps to learn and play</h1>
<p class="lead">We are MJCStudio, a small independent software and app development studio based in Spain. We make simple, family-friendly apps with no ads and no data collection.</p>
<div class="apps">
<div class="app"><img src="img/rondalia.png" alt=""><div><h3>Rondalia</h3><p>Party games for a group with just one phone: trivia, forbidden word, alphabet, charades, flags and more. For all ages, works offline.</p><span class="tag">Coming soon to Google Play and the App Store</span></div></div>
<div class="app"><img src="img/lexpedition.png" alt=""><div><h3>Lexpedition</h3><p>Learn the tricky vocabulary of language exams (levels A1–C2) on a sailing expedition: phrasal verbs, idioms and collocations.</p><span class="tag">Coming soon to Google Play and the App Store</span></div></div>
</div>
<h2>Our promise</h2>
<ul><li>No ads.</li><li>No accounts or sign-up.</li><li>We don't collect personal data: everything stays on your device.</li><li>No subscriptions: extra content is optional and paid for once.</li></ul>
<p>Questions or ideas? Write to <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>.</p>''',
'fr': '''<h1>Des applis pour apprendre et jouer</h1>
<p class="lead">Nous sommes MJCStudio, un petit studio indépendant de développement de logiciels et d'applications, basé en Espagne. Nous créons des applis simples, sans publicité et sans collecte de données, pour toute la famille.</p>
<div class="apps">
<div class="app"><img src="img/rondalia.png" alt=""><div><h3>Rondalia</h3><p>Des jeux à plusieurs avec un seul téléphone : questions, mot interdit, abécédaire, mime, drapeaux et plus encore. Pour tous les âges, sans internet.</p><span class="tag">Bientôt sur Google Play et l'App Store</span></div></div>
<div class="app"><img src="img/lexpedition.png" alt=""><div><h3>Lexpedition</h3><p>Apprends le vocabulaire difficile des examens de langues (niveaux A1–C2) au fil d'une expédition en mer : verbes à particule, expressions et collocations.</p><span class="tag">Bientôt sur Google Play et l'App Store</span></div></div>
</div>
<h2>Notre engagement</h2>
<ul><li>Pas de publicité.</li><li>Pas de compte ni d'inscription.</li><li>Aucune donnée personnelle collectée : tout reste sur ton appareil.</li><li>Sans abonnement : le contenu en plus est facultatif et se paie une seule fois.</li></ul>
<p>Une question, une idée ? Écris-nous à <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>.</p>''',
'de': '''<h1>Apps zum Lernen und Spielen</h1>
<p class="lead">Wir sind MJCStudio, ein kleines unabhängiges Studio für Software- und App-Entwicklung aus Spanien. Wir machen einfache, familienfreundliche Apps ohne Werbung und ohne Datensammlung.</p>
<div class="apps">
<div class="app"><img src="img/rondalia.png" alt=""><div><h3>Rondalia</h3><p>Gruppenspiele mit nur einem Handy: Quizfragen, verbotenes Wort, ABC-Spiel, Pantomime, Flaggen und mehr. Für jedes Alter, ohne Internet.</p><span class="tag">Bald bei Google Play und im App Store</span></div></div>
<div class="app"><img src="img/lexpedition.png" alt=""><div><h3>Lexpedition</h3><p>Lerne den schwierigen Wortschatz von Sprachprüfungen (Niveaus A1–C2) auf einer Segelexpedition: Partikelverben, Redewendungen und Kollokationen.</p><span class="tag">Bald bei Google Play und im App Store</span></div></div>
</div>
<h2>Unser Versprechen</h2>
<ul><li>Keine Werbung.</li><li>Kein Konto, keine Anmeldung.</li><li>Wir sammeln keine personenbezogenen Daten: Alles bleibt auf deinem Gerät.</li><li>Kein Abo: Zusatzinhalte sind optional und werden nur einmal bezahlt.</li></ul>
<p>Fragen oder Ideen? Schreib uns an <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>.</p>'''}

# ---------- PRIVACIDAD ----------
priv = {
'es': '''<h1>Política de privacidad</h1>
<p class="updated">{u}</p>
<div class="box"><p>Esta política se aplica a las apps de <strong>MJCStudio</strong> en Google Play y App Store: <strong>Rondalia</strong> y <strong>Lexpedition</strong>. En pocas palabras: <strong>no recogemos datos personales</strong>, no mostramos anuncios y no usamos herramientas de seguimiento.</p></div>
<h2>1. Responsable</h2>
<p>MJCStudio, desarrollador independiente con sede en España. Contacto: <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>.</p>
<h2>2. Qué datos tratamos</h2>
<ul>
<li><strong>Ninguno en nuestros servidores.</strong> Las apps no tienen cuentas ni registro y no envían información a MJCStudio ni a terceros.</li>
<li><strong>Datos guardados solo en tu dispositivo:</strong> los nombres o apodos que escribas para los jugadores o perfiles (y, si lo indicas, su año de nacimiento para ajustar la dificultad), puntuaciones, progreso, ajustes (idioma, tema, sonido) y qué compras has desbloqueado. Se guardan en la memoria local de la app y nunca salen del móvil o tableta. Puedes borrarlos desde los ajustes de la app o desinstalándola.</li>
<li><strong>Sin publicidad, sin analítica y sin seguimiento.</strong> No usamos cookies, identificadores publicitarios ni servicios de estadísticas. El único componente de terceros es el sistema de compras de la tienda (Google Play Billing o StoreKit de Apple).</li>
<li><strong>Permisos:</strong> las apps no piden acceso a la cámara, el micrófono, la ubicación, los contactos ni las fotos. Solo si activas el <strong>recordatorio diario</strong>, piden permiso para mostrar notificaciones: el recordatorio lo programa el propio dispositivo (los días, la hora y el nombre del jugador o perfil se guardan solo en él), sin servidores y sin notificaciones enviadas desde internet. Puedes quitarlo en la app o en los ajustes del dispositivo.</li>
</ul>
<h2>3. Compras</h2>
<p>Las compras dentro de la app (compras únicas para desbloquear contenido) las gestionan <strong>Google Play</strong> o el <strong>App Store de Apple</strong>. MJCStudio no recibe tus datos de pago; la tienda solo confirma a la app que la compra existe para desbloquear el contenido. Consulta también la política de privacidad de Google o Apple.</p>
<h2>4. Si nos escribes</h2>
<p>Si usas «Escríbenos» o «Enviar comentarios», se abre tu aplicación de correo con un mensaje que puede incluir la versión de la app, el idioma y el modelo del dispositivo, para ayudarnos a resolver el problema. Tú decides si lo envías. Usamos tu dirección de correo y tu mensaje solo para responderte y los borramos cuando ya no son necesarios, o antes si nos lo pides.</p>
<h2>5. Si compartes una tabla de puntos</h2>
<p>En Rondalia, «Compartir» prepara un texto con los nombres, puestos y puntos de la partida y abre el menú de compartir de tu dispositivo (o lo copia, para que lo pegues donde quieras). Tú eliges con qué app y con quién lo compartes, y solo ocurre cuando tú lo pides. MJCStudio no recibe ese texto ni guarda copia.</p>
<h2>6. Menores</h2>
<p>Las apps son aptas para menores. No recogemos datos de niños. Los enlaces externos (correo, ficha de la tienda), «Compartir» y las compras están protegidos por una pregunta para adultos. Una persona adulta que la responda bien puede elegir que no se vuelva a hacer en ese dispositivo, y volver a activarla en los ajustes de la app.</p>
<h2>7. Tus derechos</h2>
<p>Como no guardamos datos tuyos, normalmente no hay nada que consultar ni borrar en nuestro lado. Si nos has escrito, puedes pedir el acceso o la eliminación de ese correo en <a href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>. También puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es">www.aepd.es</a>).</p>
<h2>8. Cambios</h2>
<p>Si cambiamos esta política, publicaremos la nueva versión en esta página con su fecha.</p>''',
'en': '''<h1>Privacy policy</h1>
<p class="updated">{u}</p>
<div class="box"><p>This policy applies to <strong>MJCStudio</strong>'s apps on Google Play and the App Store: <strong>Rondalia</strong> and <strong>Lexpedition</strong>. In short: <strong>we do not collect personal data</strong>, we show no ads and we use no tracking tools.</p></div>
<h2>1. Who we are</h2>
<p>MJCStudio, an independent developer based in Spain. Contact: <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>.</p>
<h2>2. What data we process</h2>
<ul>
<li><strong>None on our servers.</strong> The apps have no accounts or sign-up and send no information to MJCStudio or to third parties.</li>
<li><strong>Data stored only on your device:</strong> the names or nicknames you type for players or profiles (and, if you add it, their birth year to adjust difficulty), scores, progress, settings (language, theme, sound) and which purchases you have unlocked. They are kept in the app's local storage and never leave your phone or tablet. You can delete them from the app settings or by uninstalling the app.</li>
<li><strong>No ads, no analytics and no tracking.</strong> We use no cookies, advertising identifiers or statistics services. The only third-party component is the store's purchase system (Google Play Billing or Apple StoreKit).</li>
<li><strong>Permissions:</strong> the apps do not ask for access to your camera, microphone, location, contacts or photos. Only if you turn on the <strong>daily reminder</strong> do they ask for permission to show notifications: the reminder is scheduled by the device itself (the days, the time and the player’s or profile’s name are stored only on it), with no servers and no notifications sent over the internet. You can turn it off in the app or in your device settings.</li>
</ul>
<h2>3. Purchases</h2>
<p>In-app purchases (one-time purchases to unlock content) are handled by <strong>Google Play</strong> or <strong>Apple's App Store</strong>. MJCStudio never receives your payment details; the store only tells the app that the purchase exists so it can unlock the content. Please also see Google's or Apple's privacy policy.</p>
<h2>4. If you write to us</h2>
<p>If you use "Write to us" or "Send feedback", your email app opens with a message that may include the app version, language and device model, to help us solve the problem. You decide whether to send it. We use your email address and message only to reply and delete them when no longer needed, or sooner if you ask.</p>
<h2>5. If you share a score table</h2>
<p>In Rondalia, “Share” prepares a text with the names, ranks and points of the game and opens your device’s share menu (or copies it so you can paste it wherever you like). You choose the app and who you share it with, and it only happens when you ask. MJCStudio does not receive that text or keep a copy.</p>
<h2>6. Children</h2>
<p>The apps are suitable for children. We do not collect data from children. External links (email, store page), “Share” and purchases are protected by a question for adults. An adult who answers it correctly can choose not to be asked again on that device, and can turn it back on in the app’s settings.</p>
<h2>7. Your rights</h2>
<p>As we keep no data about you, there is normally nothing to access or delete on our side. If you have written to us, you can ask for access to or deletion of that email at <a href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>. You may also complain to the Spanish Data Protection Agency (<a href="https://www.aepd.es">www.aepd.es</a>) or your local authority.</p>
<h2>8. Changes</h2>
<p>If we change this policy, we will publish the new version on this page with its date.</p>''',
'fr': '''<h1>Politique de confidentialité</h1>
<p class="updated">{u}</p>
<div class="box"><p>Cette politique s'applique aux applis de <strong>MJCStudio</strong> sur Google Play et l'App Store : <strong>Rondalia</strong> et <strong>Lexpedition</strong>. En bref : <strong>nous ne collectons aucune donnée personnelle</strong>, nous n'affichons pas de publicité et n'utilisons aucun outil de suivi.</p></div>
<h2>1. Responsable</h2>
<p>MJCStudio, développeur indépendant basé en Espagne. Contact : <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>.</p>
<h2>2. Données traitées</h2>
<ul>
<li><strong>Aucune sur nos serveurs.</strong> Les applis n'ont ni compte ni inscription et n'envoient aucune information à MJCStudio ni à des tiers.</li>
<li><strong>Données enregistrées uniquement sur ton appareil :</strong> les noms ou pseudos saisis pour les joueurs ou profils (et, si tu l'indiques, leur année de naissance pour adapter la difficulté), les scores, la progression, les réglages (langue, thème, son) et les achats que tu as débloqués. Ils restent dans le stockage local de l'appli et ne quittent jamais ton téléphone ou ta tablette. Tu peux les effacer depuis les réglages de l'appli ou en la désinstallant.</li>
<li><strong>Ni publicité, ni statistiques, ni suivi.</strong> Pas de cookies, d'identifiants publicitaires ni de services d'analyse. Le seul composant tiers est le système d'achat de la boutique (Google Play Billing ou StoreKit d'Apple).</li>
<li><strong>Autorisations :</strong> les applis ne demandent pas l'accès à l'appareil photo, au micro, à la localisation, aux contacts ni aux photos. Seulement si tu actives le <strong>rappel quotidien</strong>, elles demandent l'autorisation d'afficher des notifications : le rappel est programmé par l'appareil lui-même (les jours, l'heure et le nom du joueur ou du profil restent uniquement dessus), sans serveur et sans notification envoyée par internet. Tu peux le désactiver dans l'appli ou dans les réglages de l'appareil.</li>
</ul>
<h2>3. Achats</h2>
<p>Les achats intégrés (achats uniques pour débloquer du contenu) sont gérés par <strong>Google Play</strong> ou l'<strong>App Store d'Apple</strong>. MJCStudio ne reçoit jamais tes données de paiement ; la boutique indique seulement à l'appli que l'achat existe afin de débloquer le contenu. Consulte aussi la politique de confidentialité de Google ou d'Apple.</p>
<h2>4. Si tu nous écris</h2>
<p>Avec « Écris-nous » ou « Envoyer un avis », ton appli de messagerie s'ouvre avec un message pouvant contenir la version de l'appli, la langue et le modèle de l'appareil, pour nous aider à résoudre le problème. Tu choisis de l'envoyer ou non. Nous utilisons ton adresse e-mail et ton message uniquement pour te répondre et les supprimons quand ils ne sont plus nécessaires, ou avant si tu le demandes.</p>
<h2>5. Si tu partages un tableau de scores</h2>
<p>Dans Rondalia, « Partager » prépare un texte avec les noms, les rangs et les points de la partie et ouvre le menu de partage de ton appareil (ou le copie pour que tu le colles où tu veux). Tu choisis l'appli et les personnes avec qui tu le partages, et cela n'arrive que quand tu le demandes. MJCStudio ne reçoit pas ce texte et n'en garde aucune copie.</p>
<h2>6. Enfants</h2>
<p>Les applis conviennent aux enfants. Nous ne collectons aucune donnée sur les enfants. Les liens externes (e-mail, page de la boutique), « Partager » et les achats sont protégés par une question réservée aux adultes. Un adulte qui y répond correctement peut choisir de ne plus la voir sur cet appareil, et la réactiver dans les réglages de l’appli.</p>
<h2>7. Tes droits</h2>
<p>Comme nous ne conservons aucune donnée te concernant, il n'y a en général rien à consulter ni à effacer de notre côté. Si tu nous as écrit, tu peux demander l'accès à cet e-mail ou sa suppression à <a href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>. Tu peux aussi saisir l'autorité espagnole de protection des données (<a href="https://www.aepd.es">www.aepd.es</a>) ou la CNIL.</p>
<h2>8. Modifications</h2>
<p>Si nous modifions cette politique, nous publierons la nouvelle version sur cette page avec sa date.</p>''',
'de': '''<h1>Datenschutzerklärung</h1>
<p class="updated">{u}</p>
<div class="box"><p>Diese Erklärung gilt für die Apps von <strong>MJCStudio</strong> bei Google Play und im App Store: <strong>Rondalia</strong> und <strong>Lexpedition</strong>. Kurz gesagt: <strong>Wir erheben keine personenbezogenen Daten</strong>, zeigen keine Werbung und nutzen keine Tracking-Tools.</p></div>
<h2>1. Verantwortlicher</h2>
<p>MJCStudio, unabhängiger Entwickler mit Sitz in Spanien. Kontakt: <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>.</p>
<h2>2. Welche Daten verarbeitet werden</h2>
<ul>
<li><strong>Keine auf unseren Servern.</strong> Die Apps haben kein Konto und keine Anmeldung und senden keine Informationen an MJCStudio oder Dritte.</li>
<li><strong>Nur auf deinem Gerät gespeicherte Daten:</strong> die Namen oder Spitznamen, die du für Spieler oder Profile eingibst (und, falls angegeben, ihr Geburtsjahr für den Schwierigkeitsgrad), Punkte, Fortschritt, Einstellungen (Sprache, Design, Ton) und welche Käufe du freigeschaltet hast. Sie liegen im lokalen Speicher der App und verlassen dein Handy oder Tablet nie. Du kannst sie in den Einstellungen der App oder durch Deinstallieren löschen.</li>
<li><strong>Keine Werbung, keine Analyse und kein Tracking.</strong> Keine Cookies, keine Werbe-IDs und keine Statistikdienste. Einziger Drittanbieter-Baustein ist das Kaufsystem des Stores (Google Play Billing oder StoreKit von Apple).</li>
<li><strong>Berechtigungen:</strong> Die Apps fragen nicht nach Zugriff auf Kamera, Mikrofon, Standort, Kontakte oder Fotos. Nur wenn du die <strong>tägliche Erinnerung</strong> einschaltest, fragen sie nach der Erlaubnis, Mitteilungen anzuzeigen: Die Erinnerung plant das Gerät selbst (Tage, Uhrzeit und der Name des Spielers oder Profils bleiben nur darauf), ohne Server und ohne Mitteilungen über das Internet. Du kannst sie in der App oder in den Geräteeinstellungen ausschalten.</li>
</ul>
<h2>3. Käufe</h2>
<p>In-App-Käufe (Einmalkäufe zum Freischalten von Inhalten) werden von <strong>Google Play</strong> oder dem <strong>App Store von Apple</strong> abgewickelt. MJCStudio erhält niemals deine Zahlungsdaten; der Store teilt der App nur mit, dass der Kauf besteht, damit die Inhalte freigeschaltet werden. Bitte beachte auch die Datenschutzerklärung von Google bzw. Apple.</p>
<h2>4. Wenn du uns schreibst</h2>
<p>Über „Schreib uns“ oder „Feedback senden“ öffnet sich deine E-Mail-App mit einer Nachricht, die App-Version, Sprache und Gerätemodell enthalten kann, damit wir das Problem lösen können. Du entscheidest, ob du sie sendest. Deine E-Mail-Adresse und Nachricht nutzen wir nur für die Antwort und löschen sie, wenn sie nicht mehr gebraucht werden, oder früher auf Wunsch.</p>
<h2>5. Wenn du eine Punktetabelle teilst</h2>
<p>In Rondalia erstellt „Teilen“ einen Text mit den Namen, Plätzen und Punkten der Partie und öffnet das Teilen-Menü deines Geräts (oder kopiert ihn, damit du ihn einfügen kannst, wo du willst). Du wählst die App und mit wem du ihn teilst, und es geschieht nur, wenn du es möchtest. MJCStudio erhält diesen Text nicht und speichert keine Kopie.</p>
<h2>6. Kinder</h2>
<p>Die Apps sind für Kinder geeignet. Wir erheben keine Daten von Kindern. Externe Links (E-Mail, Store-Seite), „Teilen“ und Käufe sind durch eine Frage für Erwachsene geschützt. Ein Erwachsener, der sie richtig beantwortet, kann festlegen, dass sie auf diesem Gerät nicht mehr gestellt wird, und sie in den Einstellungen der App wieder einschalten.</p>
<h2>7. Deine Rechte</h2>
<p>Da wir keine Daten über dich speichern, gibt es bei uns normalerweise nichts einzusehen oder zu löschen. Wenn du uns geschrieben hast, kannst du Auskunft über diese E-Mail oder ihre Löschung unter <a href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a> verlangen. Du kannst dich auch bei der spanischen Datenschutzbehörde (<a href="https://www.aepd.es">www.aepd.es</a>) oder deiner örtlichen Aufsichtsbehörde beschweren.</p>
<h2>8. Änderungen</h2>
<p>Wenn wir diese Erklärung ändern, veröffentlichen wir die neue Fassung mit Datum auf dieser Seite.</p>''',
'pt': '''<h1>Política de privacidade</h1>
<p class="updated">{u}</p>
<div class="box"><p>Esta política aplica-se às apps da <strong>MJCStudio</strong> no Google Play e na App Store: <strong>Rondalia</strong> e <strong>Lexpedition</strong>. Em poucas palavras: <strong>não recolhemos dados pessoais</strong>, não mostramos anúncios e não usamos ferramentas de seguimento.</p></div>
<h2>1. Responsável</h2>
<p>MJCStudio, programador independente com sede em Espanha. Contacto: <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>.</p>
<h2>2. Que dados tratamos</h2>
<ul>
<li><strong>Nenhum nos nossos servidores.</strong> As apps não têm contas nem registo e não enviam informação à MJCStudio nem a terceiros.</li>
<li><strong>Dados guardados apenas no teu dispositivo:</strong> os nomes ou alcunhas que escreves para os jogadores ou perfis (e, se o indicares, o ano de nascimento para ajustar a dificuldade), pontuações, progresso, definições (idioma, tema, som) e que compras desbloqueaste. Ficam na memória local da app e nunca saem do telemóvel ou tablet. Podes apagá-los nas definições da app ou desinstalando-a.</li>
<li><strong>Sem publicidade, sem análise e sem seguimento.</strong> Não usamos cookies, identificadores publicitários nem serviços de estatísticas. O único componente de terceiros é o sistema de compras da loja (Google Play Billing ou StoreKit da Apple).</li>
<li><strong>Permissões:</strong> as apps não pedem acesso à câmara, ao microfone, à localização, aos contactos nem às fotografias. Só se ativares o <strong>lembrete diário</strong> é que pedem autorização para mostrar notificações: o lembrete é programado pelo próprio dispositivo (os dias, a hora e o nome do jogador ou perfil ficam guardados só nele), sem servidores e sem notificações enviadas pela internet. Podes desativá-lo na app ou nas definições do dispositivo.</li>
</ul>
<h2>3. Compras</h2>
<p>As compras dentro da app (compras únicas para desbloquear conteúdo) são geridas pelo <strong>Google Play</strong> ou pela <strong>App Store da Apple</strong>. A MJCStudio nunca recebe os teus dados de pagamento; a loja apenas confirma à app que a compra existe para desbloquear o conteúdo. Consulta também a política de privacidade da Google ou da Apple.</p>
<h2>4. Se nos escreveres</h2>
<p>Se usares «Escreve-nos» ou «Enviar comentário», abre-se a tua app de e-mail com uma mensagem que pode incluir a versão da app, o idioma e o modelo do dispositivo, para nos ajudar a resolver o problema. Tu decides se a envias. Usamos o teu endereço de e-mail e a tua mensagem apenas para te responder e apagamo-los quando deixam de ser necessários, ou antes, se nos pedires.</p>
<h2>5. Se partilhares uma tabela de pontos</h2>
<p>Na Rondalia, «Partilhar» prepara um texto com os nomes, os lugares e os pontos da partida e abre o menu de partilha do teu dispositivo (ou copia-o para o colares onde quiseres). Tu escolhes a app e com quem o partilhas, e só acontece quando o pedes. A MJCStudio não recebe esse texto nem guarda nenhuma cópia.</p>
<h2>6. Menores</h2>
<p>As apps são adequadas para menores. Não recolhemos dados de crianças. As ligações externas (e-mail, página da loja), «Partilhar» e as compras estão protegidas por uma pergunta para adultos. Um adulto que lhe responda corretamente pode escolher que não volte a ser feita nesse dispositivo, e voltar a ativá-la nas definições da app.</p>
<h2>7. Os teus direitos</h2>
<p>Como não guardamos dados teus, normalmente não há nada para consultar nem apagar do nosso lado. Se nos escreveste, podes pedir o acesso a esse e-mail ou a sua eliminação em <a href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a>. Podes também apresentar reclamação à autoridade espanhola de proteção de dados (<a href="https://www.aepd.es">www.aepd.es</a>) ou à Comissão Nacional de Proteção de Dados (<a href="https://www.cnpd.pt">www.cnpd.pt</a>).</p>
<h2>8. Alterações</h2>
<p>Se alterarmos esta política, publicaremos a nova versão nesta página com a respetiva data.</p>'''}
priv = {l: v.replace('{u}', UPDATED[l]) for l, v in priv.items()}

# ---------- SOPORTE ----------
sup = {
'es': '''<h1>Soporte</h1>
<p class="lead">¿Algo no funciona, tienes una idea o quieres avisarnos de una pregunta con un error? Escríbenos y te respondemos lo antes posible.</p>
<div class="box">
<p>General: <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a><br>
Rondalia: <a class="mail" href="mailto:rondalia@mjcstudio.com">rondalia@mjcstudio.com</a><br>
Lexpedition: <a class="mail" href="mailto:lexpedition@mjcstudio.com">lexpedition@mjcstudio.com</a></p>
<p>Si puedes, indica la app, su versión (está en Ajustes › Acerca de) y el modelo de tu móvil.</p></div>
<h2>Preguntas frecuentes</h2>
<p><strong>He cambiado de móvil, ¿cómo recupero la compra?</strong><br>Entra en Ajustes de la app y pulsa «Restaurar compra» con la misma cuenta de Google o Apple con la que compraste.</p>
<p><strong>¿Cómo cambio el idioma?</strong><br>En Ajustes › Idioma. La primera vez la app usa el idioma de tu móvil.</p>
<p><strong>¿Cómo borro mis datos?</strong><br>Todo se guarda solo en tu dispositivo. Puedes borrarlo desde los ajustes de la app o desinstalándola. Más detalles en la <a href="../privacidad/">política de privacidad</a>.</p>
<p><strong>¿Necesito internet?</strong><br>No para jugar o estudiar. Solo para comprar o restaurar la compra.</p>''',
'en': '''<h1>Support</h1>
<p class="lead">Something not working, an idea, or a question with a mistake? Write to us and we'll reply as soon as we can.</p>
<div class="box">
<p>General: <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a><br>
Rondalia: <a class="mail" href="mailto:rondalia@mjcstudio.com">rondalia@mjcstudio.com</a><br>
Lexpedition: <a class="mail" href="mailto:lexpedition@mjcstudio.com">lexpedition@mjcstudio.com</a></p>
<p>If you can, tell us the app, its version (in Settings › About) and your device model.</p></div>
<h2>FAQ</h2>
<p><strong>I changed phones. How do I get my purchase back?</strong><br>Open the app's Settings and tap "Restore purchase" with the same Google or Apple account you used to buy.</p>
<p><strong>How do I change the language?</strong><br>In Settings › Language. The first time, the app uses your phone's language.</p>
<p><strong>How do I delete my data?</strong><br>Everything is stored only on your device. You can delete it from the app settings or by uninstalling the app. More in the <a href="../privacidad/">privacy policy</a>.</p>
<p><strong>Do I need internet?</strong><br>Not to play or study. Only to buy or restore the purchase.</p>''',
'fr': '''<h1>Assistance</h1>
<p class="lead">Un souci, une idée ou une question avec une erreur ? Écris-nous, nous répondons dès que possible.</p>
<div class="box">
<p>Général : <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a><br>
Rondalia : <a class="mail" href="mailto:rondalia@mjcstudio.com">rondalia@mjcstudio.com</a><br>
Lexpedition : <a class="mail" href="mailto:lexpedition@mjcstudio.com">lexpedition@mjcstudio.com</a></p>
<p>Si possible, indique l'appli, sa version (dans Réglages › À propos) et le modèle de ton appareil.</p></div>
<h2>Questions fréquentes</h2>
<p><strong>J'ai changé de téléphone, comment récupérer mon achat ?</strong><br>Ouvre les Réglages de l'appli et touche « Restaurer l'achat » avec le même compte Google ou Apple que lors de l'achat.</p>
<p><strong>Comment changer la langue ?</strong><br>Dans Réglages › Langue. La première fois, l'appli utilise la langue de ton téléphone.</p>
<p><strong>Comment effacer mes données ?</strong><br>Tout est enregistré uniquement sur ton appareil. Tu peux l'effacer depuis les réglages de l'appli ou en la désinstallant. Plus d'infos dans la <a href="../privacidad/">politique de confidentialité</a>.</p>
<p><strong>Faut-il internet ?</strong><br>Non pour jouer ou étudier. Seulement pour acheter ou restaurer l'achat.</p>''',
'de': '''<h1>Support</h1>
<p class="lead">Etwas funktioniert nicht, du hast eine Idee oder einen Fehler in einer Frage gefunden? Schreib uns, wir antworten so schnell wie möglich.</p>
<div class="box">
<p>Allgemein: <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a><br>
Rondalia: <a class="mail" href="mailto:rondalia@mjcstudio.com">rondalia@mjcstudio.com</a><br>
Lexpedition: <a class="mail" href="mailto:lexpedition@mjcstudio.com">lexpedition@mjcstudio.com</a></p>
<p>Wenn möglich, nenne die App, ihre Version (unter Einstellungen › Über) und dein Gerätemodell.</p></div>
<h2>Häufige Fragen</h2>
<p><strong>Ich habe ein neues Handy. Wie bekomme ich meinen Kauf zurück?</strong><br>Öffne die Einstellungen der App und tippe auf „Kauf wiederherstellen“, mit demselben Google- oder Apple-Konto wie beim Kauf.</p>
<p><strong>Wie ändere ich die Sprache?</strong><br>Unter Einstellungen › Sprache. Beim ersten Start nutzt die App die Sprache deines Handys.</p>
<p><strong>Wie lösche ich meine Daten?</strong><br>Alles wird nur auf deinem Gerät gespeichert. Du kannst es in den Einstellungen der App oder durch Deinstallieren löschen. Mehr dazu in der <a href="../privacidad/">Datenschutzerklärung</a>.</p>
<p><strong>Brauche ich Internet?</strong><br>Nicht zum Spielen oder Lernen. Nur zum Kaufen oder Wiederherstellen.</p>''',
'pt': '''<h1>Apoio</h1>
<p class="lead">Alguma coisa não funciona, tens uma ideia ou encontraste uma pergunta com um erro? Escreve-nos e respondemos o mais depressa possível.</p>
<div class="box">
<p>Geral: <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a><br>
Rondalia: <a class="mail" href="mailto:rondalia@mjcstudio.com">rondalia@mjcstudio.com</a><br>
Lexpedition: <a class="mail" href="mailto:lexpedition@mjcstudio.com">lexpedition@mjcstudio.com</a></p>
<p>Se puderes, indica a app, a versão (está em Definições › Acerca de) e o modelo do teu telemóvel.</p></div>
<h2>Perguntas frequentes</h2>
<p><strong>Mudei de telemóvel. Como recupero a compra?</strong><br>Abre as Definições da app e toca em «Restaurar compra» com a mesma conta Google ou Apple com que compraste.</p>
<p><strong>Como mudo o idioma?</strong><br>Em Definições › Idioma. Da primeira vez, a app usa o idioma do teu telemóvel.</p>
<p><strong>Como apago os meus dados?</strong><br>Tudo fica guardado apenas no teu dispositivo. Podes apagá-lo nas definições da app ou desinstalando-a. Mais detalhes na <a href="../privacidad/">política de privacidade</a>.</p>
<p><strong>Preciso de internet?</strong><br>Não para jogar ou estudar. Só para comprar ou restaurar a compra.</p>'''}

import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from home_mk import home, T
import rondalia_mk as ron
CONTENT = {'home': home, 'priv': priv, 'sup': sup, 'ron': {l: ron.body(l) for l in LANGS}}
for key, content in CONTENT.items():
    for lg in LANGS:
        body = content[lg].replace('src="img/', 'src="/img/').replace('href="../privacidad/"', f'href="{PATHS["priv"][lg]}"')
        d = os.path.join(OUT, PATHS[key][lg].strip('/'))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(key, lg, body))
for path, key in [('privacy', 'priv'), ('privacy-policy', 'priv'), ('support', 'sup'), ('contact', 'sup')]:
    os.makedirs(os.path.join(OUT, path), exist_ok=True)
    open(os.path.join(OUT, path, 'index.html'), 'w', encoding='utf-8').write(alias(key))
open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8').write('User-agent: *\nAllow: /\n\nSitemap: https://mjcstudio.com/sitemap.xml\n')
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for key in PATHS:
    alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{PATHS[key][l]}"/>' for l in LANGS) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{PATHS[key]["es"]}"/>'
    for lg in LANGS:
        sm.append(f'<url><loc>{SITE}{PATHS[key][lg]}</loc>{alt}</url>')
open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(sm) + '\n</urlset>\n')
print('ok')

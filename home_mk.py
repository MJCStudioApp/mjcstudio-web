# Textos de marketing de la portada (es, en, fr, de)

# Logo de Rondalia (sin fondo, con la rota en el centro): sustituye al emoji 🎡 de la nota del nombre
ROTA = '<svg class="rota-ico" viewBox="0 0 512 512" width="22" height="22" aria-hidden="true" focusable="false"><circle cx="256" cy="106" r="52" fill="#3B63F5"/><circle cx="385.9" cy="181" r="52" fill="#0FA595"/><circle cx="385.9" cy="331" r="52" fill="#F2A516"/><circle cx="256" cy="406" r="52" fill="#F2692E"/><circle cx="126.1" cy="331" r="52" fill="#F0437E"/><circle cx="126.1" cy="181" r="52" fill="#7351F0"/><circle cx="256" cy="256" r="74" fill="#EFE6D2"/><circle cx="256" cy="256" r="63.6" fill="none" stroke="#A4471F" stroke-width="9.2"/><circle cx="256" cy="256" r="50.3" fill="none" stroke="#A4471F" stroke-width="3.3"/><g stroke="#A4471F" stroke-width="6.6" stroke-linecap="round"><line x1="315.2" y1="256" x2="196.8" y2="256"/><line x1="297.9" y1="297.9" x2="214.1" y2="214.1"/><line x1="256" y1="315.2" x2="256" y2="196.8"/><line x1="214.1" y1="297.9" x2="297.9" y2="214.1"/></g><circle cx="256" cy="256" r="14.8" fill="#EFE6D2" stroke="#A4471F" stroke-width="7.9"/></svg>'

def block(t, lg):
    shots = lambda *p: '<div class="shots">' + ''.join(f'<img src="img/{a}-{lg}.jpg" alt="{alt}" loading="lazy" width="270" height="436">' for a, alt in p) + '</div>'
    feats = lambda items: '<div class="feats">' + ''.join(f'<div class="feat"><span class="fi">{i}</span><div><strong>{h}</strong><br>{d}</div></div>' for i, h, d in items) + '</div>'
    def store(app, aid, cls):  # 1/12/2026: las dos apps, en producción en Google Play y en la App Store (fuera la beta)
        b = STORE[lg]
        cc = {'es': 'es', 'en': 'us', 'fr': 'fr', 'de': 'de', 'pt': 'pt'}[lg]
        hl = {'es': 'es', 'en': 'en', 'fr': 'fr', 'de': 'de', 'pt': 'pt-PT'}[lg]  # 18/12/2026: Google Play en el idioma de la página
        return (f'<div class="store"><h3>📱 {b["h"]}</h3><p>{b["p"]}</p>'
                f'<div class="cta"><a class="btn {cls}" href="https://play.google.com/store/apps/details?id=com.mjcstudio.{app}&amp;hl={hl}" rel="noopener">{b["gp"]}</a>'
                f'<a class="btn {cls}" href="https://apps.apple.com/{cc}/app/id{aid}" rel="noopener">{b["b"]}</a></div></div>')
    def dl(app, aid, cls):  # 17/12/2026: descarga a la vista nada más llegar a la app (el bloque «Descárgala ya» sigue al final)
        b = STORE[lg]
        cc = {'es': 'es', 'en': 'us', 'fr': 'fr', 'de': 'de', 'pt': 'pt'}[lg]
        hl = {'es': 'es', 'en': 'en', 'fr': 'fr', 'de': 'de', 'pt': 'pt-PT'}[lg]  # 18/12/2026: Google Play en el idioma de la página
        return (f'<div class="cta dl"><a class="btn {cls}" href="https://play.google.com/store/apps/details?id=com.mjcstudio.{app}&amp;hl={hl}" rel="noopener">{b["gp"]}</a>'
                f'<a class="btn {cls}" href="https://apps.apple.com/{cc}/app/id{aid}" rel="noopener">{b["b"]}</a></div>')
    chips = lambda items: '<div class="chips">' + ''.join(f'<span>{c}</span>' for c in items) + '</div>'
    groups = lambda gs: '<div class="ggrp">' + ''.join(f'<div class="gg"><h4>{h}</h4>{chips(c)}</div>' for h, c in gs) + '</div>'  # 6.28: juegos por tipo, como en la app
    return f'''<section class="hero">
<h1>{t['h1']}</h1>
<p class="lead">{t['lead']}</p>
<div class="apps picks">
<div class="app"><img src="img/rondalia.png" alt="" width="64" height="64"><div><h2>Rondalia</h2><p>{t['h_r']}</p><a class="btn r" href="#rondalia-{lg}">{t['b1']}</a></div></div>
<div class="app"><img src="img/lexpedition.png" alt="" width="64" height="64"><div><h2>Lexpedition</h2><p>{t['h_l']}</p><a class="btn l" href="#lexpedition-{lg}">{t['b2']}</a></div></div>
</div>
</section>

<section class="appsec" id="rondalia-{lg}">
<div class="apphead"><img src="img/rondalia.png" alt="" width="72" height="72"><div><h2>Rondalia</h2><p class="kicker">{t['r_k']}</p></div></div>
<p>{t['r_p']}</p>
{dl('rondalia', '6829351479', 'r')}
<h3 class="modes-h">{t['r_mh']}</h3>
<div class="modes">{feats(t['r_m'])}</div>
{feats(t['r_f'])}
{shots(('ron-inicio', t['r_a1']), ('ron-tres', t['r_a4']), ('ron-cuantos', t['r_aq']), ('ron-verdad', t['r_a3']), ('ron-ojo', t['r_a2']))}
<h3>{t['r_gh']}</h3>
{groups(t['r_gg'])}
<div class="cta"><a class="btn ghost more" href="{MORE[lg][0]}">{MORE[lg][1]}</a></div>
<p class="note">{t['r_n']}</p>
<p class="note">{ROTA} {ORIGIN[lg]}</p>
<p class="note">{FOLLOW[lg]['r']} <a href="https://x.com/Rondalia" rel="noopener">𝕏 @Rondalia</a> · <a href="https://www.instagram.com/rondalia.app/" rel="noopener">📷 rondalia.app</a> · <a href="https://www.tiktok.com/@rondalia.app" rel="noopener">🎵 TikTok rondalia.app</a></p>
{store('rondalia', '6829351479', 'r')}
</section>

<section class="appsec" id="lexpedition-{lg}">
<div class="apphead"><img src="img/lexpedition.png" alt="" width="72" height="72"><div><h2>Lexpedition</h2><p class="kicker">{t['l_k']}</p></div></div>
<p>{t['l_p']}</p>
{dl('lexpedition', '6829351766', 'l')}
{chips(t['l_langs'])}
{feats(t['l_f'])}
{shots(('lex-usuarios', t['l_a3']), ('lex-carta', t['l_a1']), ('lex-huecos', t['l_a4']), ('lex-progreso', t['l_a2']))}
<p class="note">{t['l_n']}</p>
{store('lexpedition', '6829351766', 'l')}
</section>

<section class="about">
<h2>{t['ab_h']}</h2>
<p>{t['about']}</p>
</section>

<section class="promise">
<h2>{t['c_h']}</h2>
<ul>{''.join(f'<li>{x}</li>' for x in t['c'])}</ul>
<p>{t['mail']} <a class="mail" href="mailto:soporte@mjcstudio.com">soporte@mjcstudio.com</a></p>
<p>{FOLLOW[lg]['p']} <a href="https://x.com/MJCStudioApp" rel="noopener">𝕏 @MJCStudioApp</a> · <a href="https://www.instagram.com/mjcstudio.app/" rel="noopener">📷 mjcstudio.app</a> · <a href="https://x.com/Rondalia" rel="noopener">𝕏 @Rondalia</a> · <a href="https://www.instagram.com/rondalia.app/" rel="noopener">📷 rondalia.app</a> · <a href="https://www.tiktok.com/@rondalia.app" rel="noopener">🎵 TikTok rondalia.app</a></p>
</section>

<section class="idea">
<h2>💡 {IDEA[lg]['h']}</h2>
<p>{IDEA[lg]['p']}</p>
<div class="cta"><a class="btn ghost" href="mailto:soporte@mjcstudio.com?subject={IDEA[lg]['s']}">{IDEA[lg]['b']}</a></div>
</section>'''


ORIGIN = {
 'es': '<strong>¿Por qué «Rondalia»?</strong> Por «ronda»: una ronda de juegos, el mismo o diferentes, uno detrás de otro, en la misma partida. La «o» del logo es una <em>rota</em>, la rueda de juego que los antiguos romanos grababan en las escaleras de foros y templos; en Rondalia es la rueda que elige el siguiente juego. Y, otro guiño romano, <em>alia</em> significa en latín «otras cosas»: en cada ronda, otro juego. Casi dos mil años después, jugar sigue siendo lo mismo: a tu manera, por tu cuenta o en compañía.',
 'en': '<strong>Why “Rondalia”?</strong> It comes from the Spanish “ronda”, a round: a round of games, the same one or different ones, one after another, in the same session. The “o” in the logo is a <em>rota</em>, the game wheel the ancient Romans carved into the steps of forums and temples; in Rondalia, it’s the wheel that picks the next game. And, another Roman nod, <em>alia</em> means “other things” in Latin: every round, another game. Nearly two thousand years later, play is still the same: your way, on your own or with others.',
 'fr': '<strong>Pourquoi « Rondalia » ?</strong> Le nom vient de l’espagnol « ronda », la ronde : une ronde de jeux, le même ou des jeux différents, l’un après l’autre, dans la même partie. Le « o » du logo est une <em>rota</em>, la roue de jeu que les Romains gravaient sur les marches des forums et des temples ; dans Rondalia, c’est la roue qui choisit le jeu suivant. Et, autre clin d’œil romain, <em>alia</em> veut dire « d’autres choses » en latin : à chaque ronde, un autre jeu. Près de deux mille ans plus tard, jouer reste pareil : à ta façon, seul ou à plusieurs.',
 'de': '<strong>Warum „Rondalia“?</strong> Der Name kommt vom spanischen „ronda“, der Runde: eine Runde Spiele, dasselbe oder verschiedene, eins nach dem anderen, in derselben Partie. Das „o“ im Logo ist eine <em>Rota</em>, das Spielrad, das die alten Römer in die Stufen von Foren und Tempeln ritzten; in Rondalia ist es das Rad, das das nächste Spiel auswählt. Und, noch ein Augenzwinkern aus Rom: <em>alia</em> heißt auf Latein „andere Dinge“ – jede Runde ein anderes Spiel. Fast zweitausend Jahre später ist Spielen dasselbe geblieben: ganz wie du willst, allein oder zusammen.',
 'pt': '<strong>Porquê «Rondalia»?</strong> Vem de «ronda»: uma ronda de jogos, o mesmo ou diferentes, uns atrás dos outros, na mesma partida. O «o» do logótipo é uma <em>rota</em>, a roda de jogo que os antigos romanos gravavam nos degraus dos fóruns e templos; na Rondalia, é a roda que escolhe o jogo seguinte. E, outra piscadela romana, <em>alia</em> quer dizer «outras coisas» em latim: em cada ronda, outro jogo. Quase dois mil anos depois, jogar continua igual: à tua maneira, sozinho ou em companhia.',
}

FOLLOW = {
 'es': dict(p='Síguenos en X, Instagram y TikTok para conocer las novedades:', r='Novedades, juegos nuevos y sets de temporada en'),
 'en': dict(p='Follow us on X, Instagram and TikTok for news:', r='News, new games and seasonal sets on'),
 'fr': dict(p='Suis-nous sur X, Instagram et TikTok pour les nouveautés :', r='Nouveautés, nouveaux jeux et sets de saison sur'),
 'de': dict(p='Folge uns auf X, Instagram und TikTok für Neuigkeiten:', r='Neuigkeiten, neue Spiele und Saison-Sets auf'),
 'pt': dict(p='Segue-nos no X, no Instagram e no TikTok para saberes as novidades:', r='Novidades, jogos novos e coleções da época em'),
}

IDEA = {
 'es': dict(h='Sugiere una app', p='¿Echas en falta alguna app para aprender o jugar? Cuéntanos tu idea: leemos todas las propuestas.', b='Enviar mi idea', s='Idea%20para%20una%20app'),
 'en': dict(h='Suggest an app', p='Is there an app for learning or playing that you wish existed? Tell us your idea: we read every suggestion.', b='Send my idea', s='App%20idea'),
 'fr': dict(h='Propose une appli', p="Il te manque une appli pour apprendre ou jouer ? Raconte-nous ton idée : nous lisons toutes les propositions.", b='Envoyer mon idée', s='Id%C3%A9e%20d%27appli'),
 'de': dict(h='App vorschlagen', p='Fehlt dir eine App zum Lernen oder Spielen? Erzähl uns deine Idee – wir lesen jeden Vorschlag.', b='Idee senden', s='App-Idee'),
 'pt': dict(h='Sugere uma app', p='Falta-te alguma app para aprender ou jogar? Conta-nos a tua ideia: lemos todas as sugestões.', b='Enviar a minha ideia', s='Ideia%20para%20uma%20app'),
}

STORE = {
 'es': dict(h='Descárgala ya', p='En Google Play para Android y en la App Store para iPhone y iPad, sin anuncios.', gp='Descargar en Google Play', b='Descargar en la App Store'),
 'en': dict(h='Download it now', p='On Google Play for Android and on the App Store for iPhone and iPad, with no ads.', gp='Get it on Google Play', b='Download on the App Store'),
 'fr': dict(h='Télécharge-la maintenant', p="Sur Google Play pour Android et sur l'App Store pour iPhone et iPad, sans pub.", gp='Disponible sur Google Play', b="Télécharger sur l'App Store"),
 'de': dict(h='Jetzt herunterladen', p='Bei Google Play für Android und im App Store für iPhone und iPad, ohne Werbung.', gp='Jetzt bei Google Play', b='Im App Store laden'),
 'pt': dict(h='Descarrega-a já', p='No Google Play para Android e na App Store para iPhone e iPad, sem anúncios.', gp='Disponível no Google Play', b='Descarregar na App Store'),
}


T = {}
T['es'] = dict(
 h1='Juega con los tuyos. Aprende idiomas.',
 lead='Dos apps para el móvil y la tableta: sin anuncios, sin cuentas y sin internet.',
 h_r='Una ronda de juegos para la sobremesa: en familia, con amigos o tú solo, con un solo móvil.', h_l='El vocabulario que más cuesta de tu examen de idiomas, con cinco minutos al día.',
 ab_h='Quiénes somos',
 about='Somos MJCStudio, un pequeño estudio independiente de desarrollo de software y aplicaciones, con sede en España. Todo empezó como un hobby en casa, en familia. Hacemos apps cuidadas, sin anuncios y sin recoger datos, para pasar buenos ratos juntos y aprender sin darse cuenta.',
 b1='🎲 Ver los juegos', b2='⛵ Ver cómo funciona',
 r_k='Una ronda de juegos, a tu manera',
 r_p='Cualquier rato es bueno para jugar: la sobremesa, un viaje en coche, la espera en un restaurante, una tarde de lluvia o una reunión con amigos. Saca el móvil y empieza la partida, en familia, con amigos o tú solo. Un solo móvil que se va pasando, o una tableta en el centro de la mesa, sin internet, sin cuentas y sin que nadie tenga que leer instrucciones: abuelos, padres y peques juegan juntos, cada uno a su nivel.',
 r_f=[('👨‍👩‍👧‍👦', 'Cada uno a su nivel', 'Cuatro niveles de dificultad, del 1 al 4. En la misma partida, el peque recibe su pregunta y el abuelo la suya.'),
      ('🎲', 'Más de 15 juegos, un solo marcador', 'Desde preguntas y mímica hasta el abecedario, banderas o palabra prohibida. Cambiad de juego cuando queráis o dejad que «La rueda elige» decida en cada turno: el marcador suma los puntos de todos. ¿No sabéis a qué jugar? «Ayúdame a elegir» os propone juegos con tres preguntas rápidas.'),
      ('🎡', 'La rueda elige', '¿Sin ganas de decidir? Gira la rueda y toca un juego distinto en cada turno, por rondas. Tú eliges cuáles entran, y la rueda suena como una ruleta.'),
      ('🤝', 'Nuevo: todos juntos', '¿Con niños pequeños o sin ganas de competir? Elegid «Todos juntos»: un solo equipo, sin nombres, con el nivel que queráis. Responded entre todos y superad el reto: 20 aciertos antes de 5 fallos.'),
      ('👥', 'Todos los que seáis', 'Guarda hasta 50 jugadores y jugad todos a la vez, sin límite por juego. En las partidas grandes, El despistado tiene varios despistados que se descubren ronda a ronda.'),
      ('✈️', 'Sin internet', 'En el coche, en el avión, en la playa o en el pueblo sin cobertura: Rondalia no necesita conexión ni gasta datos. Todo va dentro de la app.'),
      ('📺', 'También en la tele', 'Duplica la pantalla del móvil o la tableta en la tele y jugad todos viéndola en grande.'),
      ('⚔️', 'Duelo para dos', '¿Sois dos? En Palabrea, Cálculo, Adivina el número y Llega al número jugáis a la vez con la pantalla dividida, cada uno con el reto de su nivel. Gana quien sume más puntos.'),
      ('📚', 'Más de 6.000 retos', 'Más de 2.000 preguntas por idioma, cientos de palabras, mímicas y categorías, y todo el contenido revisado para que sea apto para niños. En Ajustes ves cuánto contenido tiene cada juego.'),
      ('🧒', 'También para jugar solo', 'Preguntas, Abecedario, Letra al vuelo, Palabrea, Adivina la palabra, Cálculo, Banderas, Adivina el número y Llega al número sirven para practicar y aprender con un solo jugador. Con el reto de partida y tu récord de aciertos seguidos, siempre hay algo que superar.'),
      ('🏆', 'Marcador y turnos', 'La app lleva los puntos, los turnos y el tiempo, para que vosotros solo os preocupéis de pasarlo bien, en familia o con amigos. Elegid partida exprés, corta, larga o sin límite (con mucha gente, la exprés sale sola): al acabar, el marcador dice cómo ha quedado.'),
      ('💬', 'Para conoceros mejor', 'No todo es competir: ¿Qué prefieres?, Conocernos e Historia encadenada abren conversaciones para descubrir gustos, recuerdos y anécdotas de los demás.'),
      ('🌱', 'En crecimiento', 'Rondalia se actualiza con juegos nuevos, más preguntas y sets para las fechas especiales del año, con su propio estilo visual. La app te avisa de cada versión nueva y te cuenta sus novedades, y desde ella puedes sugerirnos juegos.')],
 r_a1='Pantalla de inicio de Rondalia', r_a2='Juego del Abecedario en Rondalia',
 r_gh='Los juegos',
 r_g=['❓ Preguntas', '🤐 Palabra prohibida', '🔤 Abecedario', '🎭 Mímica', '🚩 Banderas', '➗ Cálculo', '🔢 Adivina el número', '🎯 Llega al número', '⚡ Letra al vuelo', '🔠 Palabrea', '🎈 Adivina la palabra', '🤔 ¿Qué elegiría?', '🤷 El despistado', '⚖️ ¿Qué prefieres?', '💬 Conocernos', '📖 Historia encadenada', '🔐 Descifra el código'],
 r_n='En español, inglés, francés, alemán y portugués, con preguntas adaptadas a cada país.',
 l_k='Rumbo fijo: aprobar tu examen',
 l_p='Lexpedition convierte la preparación de tu examen oficial de idiomas en una travesía por el mar, y el puerto de destino es el aprobado. Cada lección es una isla que conquistar y cada expresión que dominas es una milla menos hasta la meta. Con cinco o diez minutos al día llegarás al examen con el vocabulario que más se resiste.',
 l_langs=['🇬🇧 Inglés', '🇩🇪 Alemán', '🇫🇷 Francés', '🇪🇸 Español', 'Niveles A1 · A2 · B1 · B2 · C1 · C2'],
 l_f=[('🌍', 'Cuatro idiomas para estudiar', 'Prepara inglés, alemán, francés o español, del nivel A1 al C2 del Marco Común Europeo (inglés, desde A2). Puedes estudiar varios a la vez. Más de 3.000 expresiones y palabras, con al menos 30 por ruta y nivel.'),
      ('🧩', 'Lo que más cuesta', 'Verbos con partícula o preposición (phrasal verbs, trennbare Verben…), expresiones idiomáticas y colocaciones, con frases de ejemplo reales.'),
      ('⚓', 'Verbos irregulares y vocabulario', 'En la bahía de entrada de la carta, dos rutas para empezar: los verbos irregulares más usados (go – went – gone, hacer – hice – hecho…) y vocabulario frecuente por temas, con frases de ejemplo y su traducción.'),
      ('🗺️', 'Una carta de navegación', 'Elige tu rumbo entre islas misteriosas, despeja la niebla y planta tu bandera. Asciende de Grumete a Almirante.'),
      ('🧠', 'Repaso inteligente', 'Tarjetas, elegir la opción, completar huecos y unir parejas, con repetición espaciada para que no se olvide lo aprendido.'),
      ('🌱', 'Motivación diaria', 'Un test diario por ruta con nota, racha, meta de XP, misiones e insignias. Ideal para crear el hábito.'),
      ('✈️', 'Sin conexión', 'En el metro, en el avión o donde no haya cobertura: Lexpedition funciona sin internet y sin gastar datos. Todo el vocabulario va dentro de la app.'),
      ('🗣️', 'En tu idioma', 'La app habla español, inglés, francés o alemán, y los significados pueden salir traducidos a tu idioma o como definición.')],
 l_a1='Carta de navegación de Lexpedition', l_a2='Progreso, rango y récords en Lexpedition', l_a4='Huecos en Lexpedition: escribe lo que falta y toca «Comprobar»',
 l_n='Para cualquier edad: desde niños que preparan su primer certificado hasta adultos. Funciona en móvil y tableta, con varios perfiles en el mismo dispositivo.',
 c_h='Características',
 c=['Sin anuncios.', 'Sin cuentas ni registro.', 'Funcionan sin conexión: sin datos móviles ni cobertura.', 'Para móvil y tableta: Android, iPhone y iPad.', 'No recogemos datos personales: todo se guarda en tu dispositivo.', 'Aptas para menores: compras y enlaces protegidos con una pregunta para adultos.', 'Sin suscripciones: el contenido extra es opcional y se paga una sola vez.'],
 mail='¿Dudas o ideas? Escríbenos a')
T['en'] = dict(
 h1='Play together. Learn languages.',
 lead='Two apps for phone and tablet: no ads, no accounts and no internet needed.',
 h_r='A round of games for the table: with family, with friends or on your own, on just one phone.', h_l='The trickiest vocabulary for your language exam, in five minutes a day.',
 ab_h='Who we are',
 about="We are MJCStudio, a small independent software and app development studio based in Spain. It all started as a hobby at home, as a family. We make carefully crafted apps with no ads and no data collection, for great times together and learning without noticing.",
 b1='🎲 See the games', b2='⛵ See how it works',
 r_k='A round of games, played your way',
 r_p="Any moment is a good moment to play: after a meal, on a car trip, waiting at a restaurant, on a rainy afternoon or with friends. Bring out your phone and start playing, with family, with friends or on your own. One phone passed around, or a tablet in the middle of the table, no internet, no accounts and no rules to read: grandparents, parents and kids play together, each at their own level.",
 r_f=[('👨‍👩‍👧‍👦', 'Everyone at their level', 'Four difficulty levels, from 1 to 4. In the same game, the little one gets their question and grandpa gets his.'),
      ('🎲', 'More than 15 games, one scoreboard', 'From quiz and charades to the alphabet wheel, flags or forbidden words. Switch games whenever you like or let “Spin the wheel” decide each turn: the scoreboard adds up the points from all of them. Not sure what to play? “Help me choose” asks three quick questions and suggests games.'),
      ('🎡', 'The wheel picks', 'Tired of deciding? Spin the wheel and get a different game every turn, in rounds. You choose which games go in, and the wheel clicks like a roulette.'),
      ('🤝', 'New: all together', 'Playing with young kids, or just not in the mood to compete? Choose “All together”: one team, no names, at the level you pick. Answer together and beat the challenge: 20 correct answers before 5 misses.'),
      ('👥', 'Everyone can play', 'Save up to 50 players and play all together, with no limit per game. In big games, The Clueless One has several clueless ones, found round by round.'),
      ('✈️', 'No internet needed', 'In the car, on a plane, at the beach or anywhere without signal: Rondalia needs no connection and uses no data. Everything is built into the app.'),
      ('📺', 'On the TV too', 'Mirror your phone or tablet screen to the TV and everyone plays on the big screen.'),
      ('⚔️', 'A duel for two', 'Just the two of you? In Wordsmithing, Mental Math, Guess the Number and Reach the Number you play at the same time on a split screen, each with a challenge at your own level. Whoever scores more points wins.'),
      ('📚', 'More than 6,000 challenges', 'Over 2,000 questions per language, hundreds of words, charades and categories, all checked to be child-friendly. Settings shows how much content each game has.'),
      ('🧒', 'Solo play too', 'Quiz, Alphabet Wheel, Letter Rush, Wordsmithing, Guess the Word, Mental Math, Flags, Guess the Number and Reach the Number are great for practising and learning on your own. With the game challenge and your record of correct answers in a row, there\'s always something to beat.'),
      ('🏆', 'Scores and turns', 'The app keeps the score, turns and time, so all you have to do is have fun, with family or friends. Pick an express, short or long game, or no limit (with lots of people, express is the default): at the end, the scoreboard shows how it went.'),
      ('💬', 'Get to know each other better', 'It is not all about winning: Would You Rather?, Get to Know You and Story Chain spark conversations to discover the tastes, memories and stories of the people around you.'),
      ('🌱', 'Growing', 'Rondalia gets updates with new games, more questions and sets for special times of the year, each with its own visual style. The app lets you know about each new version and what is new, and you can suggest games from it.')],
 r_a1='Rondalia home screen', r_a2='Alphabet Wheel in Rondalia',
 r_gh='The games',
 r_g=['❓ Quiz', '🤐 Forbidden Words', '🔤 Alphabet Wheel', '🎭 Charades', '🚩 Flags', '➗ Mental Math', '🔢 Guess the Number', '🎯 Reach the Number', '⚡ Letter Rush', '🔠 Wordsmithing', '🎈 Guess the Word', '🤔 What Would They Pick?', '🤷 The Clueless One', '⚖️ Would You Rather?', '💬 Get to Know You', '📖 Story Chain', '🔐 Codeburst'],
 r_n='In English, Spanish, French, German and Portuguese, with questions adapted to each country.',
 l_k='Set your course for passing your exam',
 l_p='Lexpedition turns preparing for your official language exam into a voyage across the sea, and the destination port is a pass. Each lesson is an island to conquer and every expression you master is one mile closer to the goal. With five or ten minutes a day you will reach exam day with the vocabulary that resists the most.',
 l_langs=['🇬🇧 English', '🇩🇪 German', '🇫🇷 French', '🇪🇸 Spanish', 'Levels A1 · A2 · B1 · B2 · C1 · C2'],
 l_f=[('🌍', 'Four languages to study', 'Prepare English, German, French or Spanish, from A1 to C2 of the Common European Framework (English from A2). You can study several at once. Over 3,000 expressions and words, with at least 30 per route and level.'),
      ('🧩', 'The hard stuff', 'Phrasal verbs, verbs with prepositions (trennbare Verben…), idioms and collocations, with real example sentences.'),
      ('⚓', 'Irregular verbs and vocabulary', 'In the entry bay of the sea chart, two routes to start with: the most common irregular verbs (go – went – gone, gehen – ging – gegangen…) and everyday vocabulary by topic, with example sentences and translations.'),
      ('🗺️', 'A sea chart', 'Choose your course among mystery islands, clear the fog and plant your flag. Rise from Deckhand to Admiral.'),
      ('🧠', 'Smart review', 'Flashcards, multiple choice, fill the gaps and match pairs, with spaced repetition so you don\'t forget.'),
      ('🌱', 'Daily motivation', 'One daily test per route with a score, streaks, XP goal, missions and badges. Perfect to build the habit.'),
      ('✈️', 'Study offline', 'On the train, on a plane or anywhere without signal: Lexpedition works without internet and uses no data. All the vocabulary is built into the app.'),
      ('🗣️', 'In your language', 'The app speaks English, Spanish, French or German, and meanings can be shown as translations or definitions.')],
 l_a1='Lexpedition sea chart', l_a2='Progress, rank and records in Lexpedition', l_a4='Gaps in Lexpedition: type what’s missing and tap “Check”',
 l_n='For every age: from children preparing their first certificate to adults. Works on phones and tablets, with several profiles on the same device.',
 c_h='Features',
 c=['No ads.', 'No accounts or sign-up.', 'They work offline: no mobile data or signal needed.', 'For phones and tablets: Android, iPhone and iPad.', "We don't collect personal data: everything stays on your device.", 'Child-friendly: purchases and links are protected by a question for adults.', 'No subscriptions: extra content is optional and paid for once.'],
 mail='Questions or ideas? Write to')
T['fr'] = dict(
 h1='Joue avec tes proches. Apprends des langues.',
 lead='Deux applis pour téléphone et tablette : sans pub, sans compte et sans internet.',
 h_r='Une ronde de jeux pour la table : en famille, entre amis ou en solo, avec un seul téléphone.', h_l='Le vocabulaire le plus difficile de ton examen de langue, en cinq minutes par jour.',
 ab_h='Qui sommes-nous ?',
 about="Nous sommes MJCStudio, un petit studio indépendant de développement de logiciels et d'applications, basé en Espagne. Tout a commencé comme un passe-temps à la maison, en famille. Nous créons des applis soignées, sans publicité et sans collecte de données, pour passer de bons moments ensemble et apprendre sans s'en rendre compte.",
 b1='🎲 Voir les jeux', b2='⛵ Voir comment ça marche',
 r_k='Une ronde de jeux, à ta façon',
 r_p="Tous les moments sont bons pour jouer : après le repas, en voiture, en attendant au restaurant, un après-midi de pluie ou entre amis. Sors ton téléphone et la partie commence, en famille, entre amis ou en solo. Un seul téléphone qui passe de main en main, ou une tablette au centre de la table, sans internet, sans compte et sans règles à lire : grands-parents, parents et enfants jouent ensemble, chacun à son niveau.",
 r_f=[('👨‍👩‍👧‍👦', 'Chacun à son niveau', 'Quatre niveaux de difficulté, de 1 à 4. Dans la même partie, le petit a sa question et le grand-père la sienne.'),
      ('🎲', 'Plus de 15 jeux, un seul score', 'Du quiz et du mime à la roue de l\'alphabet, aux drapeaux ou aux mots interdits. Changez de jeu quand vous voulez ou laissez « La roue décide » choisir à chaque tour : le tableau des scores additionne tous les points. Vous ne savez pas à quoi jouer ? « Aide-moi à choisir » pose trois questions rapides et vous propose des jeux.'),
      ('🎡', 'La roue décide', 'Pas envie de choisir ? Lancez la roue : un jeu différent à chaque tour, par manches. Vous choisissez les jeux en lice, et la roue cliquette comme une roulette.'),
      ('🤝', 'Nouveau : tous ensemble', 'Avec de jeunes enfants ou sans envie de compétition ? Choisissez « Tous ensemble » : une seule équipe, sans prénoms, au niveau de votre choix. Répondez ensemble et relevez le défi : 20 bonnes réponses avant 5 erreurs.'),
      ('👥', 'Autant de joueurs que vous voulez', 'Enregistre jusqu\'à 50 joueurs et jouez tous ensemble, sans limite par jeu. Dans les grandes parties, Le Distrait compte plusieurs distraits, démasqués manche après manche.'),
      ('✈️', 'Sans internet', 'En voiture, en avion, à la plage ou à la campagne sans réseau : Rondalia fonctionne sans connexion et sans consommer de données. Tout est déjà dans l\'appli.'),
      ('📺', 'Aussi sur la télé', 'Duplique l\'écran du téléphone ou de la tablette sur la télé et jouez tous en grand.'),
      ('⚔️', 'Un duel à deux', 'Vous êtes deux ? Dans Motine, Calcul mental, Devine le nombre et Atteins le nombre, jouez en même temps sur écran partagé, chacun avec un défi à son niveau. Le plus de points gagne.'),
      ('📚', 'Plus de 6 000 défis', 'Plus de 2 000 questions par langue, des centaines de mots, de mimes et de catégories, tout vérifié pour convenir aux enfants. Les Réglages montrent le contenu de chaque jeu.'),
      ('🧒', 'Aussi pour jouer seul', 'Quiz, Roue de l\'alphabet, Lettre éclair, Motine, Devine le mot, Calcul mental, Drapeaux, Devine le nombre et Atteins le nombre permettent de s\'entraîner et d\'apprendre en solo. Avec le défi de partie et ton record de bonnes réponses d\'affilée, il y a toujours quelque chose à battre.'),
      ('🏆', 'Score et tours', 'L\'appli compte les points, les tours et le temps : vous n\'avez plus qu\'à vous amuser, en famille ou entre amis. Partie express, courte, longue ou sans limite (à beaucoup, l\'express est choisie d\'office) : à la fin, le tableau des scores donne le résultat.'),
      ('💬', 'Pour mieux se connaître', 'Il n\'y a pas que la compétition : Tu préfères ?, Faisons connaissance et Histoire à la chaîne lancent des conversations pour découvrir les goûts, les souvenirs et les anecdotes des autres.'),
      ('🌱', 'En croissance', 'Rondalia reçoit des mises à jour avec de nouveaux jeux, plus de questions et des packs pour les moments forts de l\'année, chacun avec son propre style visuel. L\'appli te prévient à chaque nouvelle version et te présente ses nouveautés, et tu peux nous y proposer des jeux.')],
 r_a1="Écran d'accueil de Rondalia", r_a2="Roue de l'alphabet dans Rondalia",
 r_gh='Les jeux',
 r_g=['❓ Quiz', '🤐 Mots interdits', "🔤 Roue de l'alphabet", '🎭 Mime', '🚩 Drapeaux', '➗ Calcul mental', '🔢 Devine le nombre', '🎯 Atteins le nombre', '⚡ Lettre éclair', '🔠 Motine', '🎈 Devine le mot', '🤔 Devine son choix', '🤷 Le Distrait', '⚖️ Tu préfères ?', '💬 Faisons connaissance', '📖 Histoire à la chaîne', '🔐 Le code caché'],
 r_n="En français, espagnol, anglais, allemand et portugais, avec des questions adaptées à chaque pays.",
 l_k='Cap sur la réussite de ton examen',
 l_p="Lexpedition transforme la préparation de ton examen officiel de langue en une traversée en mer, et le port d'arrivée, c'est la réussite. Chaque leçon est une île à conquérir et chaque expression maîtrisée est un mille de moins vers le but. Avec cinq ou dix minutes par jour, tu arriveras à l'examen avec le vocabulaire qui résiste le plus.",
 l_langs=['🇬🇧 Anglais', '🇩🇪 Allemand', '🇫🇷 Français', '🇪🇸 Espagnol', 'Niveaux A1 · A2 · B1 · B2 · C1 · C2'],
 l_f=[('🌍', 'Quatre langues à étudier', 'Prépare l\'anglais, l\'allemand, le français ou l\'espagnol, du niveau A1 au C2 du Cadre européen commun (anglais à partir du A2). Tu peux en étudier plusieurs. Plus de 3 000 expressions et mots, avec au moins 30 par parcours et par niveau.'),
      ('🧩', 'Ce qui coûte le plus', 'Verbes à particule ou à préposition (phrasal verbs, trennbare Verben…), expressions idiomatiques et collocations, avec de vraies phrases d\'exemple.'),
      ('⚓', 'Verbes irréguliers et vocabulaire', 'Dans la baie d\'entrée de la carte marine, deux routes pour commencer : les verbes irréguliers les plus courants (faire – je fais – fait, go – went – gone…) et le vocabulaire courant par thèmes, avec des phrases d\'exemple et leur traduction.'),
      ('🗺️', 'Une carte marine', 'Choisis ton cap parmi des îles mystérieuses, dissipe le brouillard et plante ton drapeau. Grimpe de Mousse à Amiral.'),
      ('🧠', 'Révision intelligente', 'Cartes, choix multiple, textes à trous et paires, avec répétition espacée pour ne pas oublier.'),
      ('🌱', 'Motivation quotidienne', 'Un test du jour par route, noté, série, objectif d\'XP, missions et badges. Idéal pour prendre l\'habitude.'),
      ('✈️', 'Hors connexion', 'Dans le métro, en avion ou sans réseau : Lexpedition fonctionne sans internet et ne consomme pas de données. Tout le vocabulaire est déjà dans l\'appli.'),
      ('🗣️', 'Dans ta langue', 'L\'appli parle français, espagnol, anglais ou allemand, et les sens s\'affichent en traduction ou en définition.')],
 l_a1='Carte marine de Lexpedition', l_a2='Progrès, grade et records dans Lexpedition', l_a4='Trous dans Lexpedition : écris ce qui manque et touche « Vérifier »',
 l_n="Pour tous les âges : des enfants qui préparent leur premier diplôme aux adultes. Fonctionne sur téléphone et tablette, avec plusieurs profils sur le même appareil.",
 c_h='Caractéristiques',
 c=['Pas de publicité.', 'Pas de compte ni d\'inscription.', 'Elles fonctionnent hors connexion : ni données mobiles ni réseau.', 'Pour téléphone et tablette : Android, iPhone et iPad.', 'Aucune donnée personnelle collectée : tout reste sur ton appareil.', 'Adapté aux enfants : achats et liens protégés par une question pour adultes.', 'Sans abonnement : le contenu en plus est facultatif et se paie une seule fois.'],
 mail='Une question, une idée ? Écris-nous à')
T['de'] = dict(
 h1='Zusammen spielen. Sprachen lernen.',
 lead='Zwei Apps für Handy und Tablet: ohne Werbung, ohne Konto und ohne Internet.',
 h_r='Eine Runde Spiele für den Tisch: mit der Familie, mit Freunden oder allein – mit nur einem Handy.', h_l='Der schwierigste Wortschatz für deine Sprachprüfung, in fünf Minuten am Tag.',
 ab_h='Wer wir sind',
 about='Wir sind MJCStudio, ein kleines unabhängiges Studio für Software- und App-Entwicklung aus Spanien. Alles begann als Hobby zu Hause, in der Familie. Wir machen liebevoll gestaltete Apps ohne Werbung und ohne Datensammlung – für schöne Stunden miteinander und Lernen ganz nebenbei.',
 b1='🎲 Spiele ansehen', b2='⛵ So funktioniert’s',
 r_k='Eine Runde Spiele – wie du willst',
 r_p='Jeder Moment ist gut, um zu spielen: nach dem Essen, auf der Autofahrt, beim Warten im Restaurant, an einem Regennachmittag oder mit Freunden. Handy raus – und los geht\'s, mit der Familie, mit Freunden oder allein. Ein Handy, das herumgereicht wird, oder ein Tablet in der Mitte des Tisches, ohne Internet, ohne Konto und ohne Anleitung lesen: Großeltern, Eltern und Kinder spielen zusammen, jeder auf seinem Niveau.',
 r_f=[('👨‍👩‍👧‍👦', 'Jeder auf seinem Niveau', 'Vier Schwierigkeitsstufen, von 1 bis 4. Im selben Spiel bekommt das Kind seine Frage und der Opa seine.'),
      ('🎲', 'Über 15 Spiele, eine Punktetabelle', 'Von Quiz und Pantomime bis Buchstabenrad, Flaggen oder verbotene Wörter. Wechselt das Spiel, wann ihr wollt, oder lasst „Das Rad entscheidet“ in jeder Runde wählen: Die Punktetabelle zählt alles zusammen. Ihr wisst nicht, was ihr spielen sollt? „Hilf mir wählen“ stellt drei kurze Fragen und schlägt Spiele vor.'),
      ('🎡', 'Das Rad entscheidet', 'Keine Lust zu entscheiden? Dreht das Rad und bekommt in jeder Runde ein anderes Spiel. Ihr wählt, welche Spiele dabei sind, und das Rad klickt wie ein Roulette.'),
      ('🤝', 'Neu: alle zusammen', 'Mit kleinen Kindern oder einfach ohne Lust auf Wettkampf? Wählt „Alle zusammen“: ein Team, ohne Namen, auf der Stufe, die ihr wollt. Antwortet gemeinsam und schafft die Herausforderung: 20 richtige Antworten vor 5 Fehlern.'),
      ('👥', 'Alle spielen mit', 'Speichere bis zu 50 Spieler und spielt alle zusammen, ohne Begrenzung pro Spiel. In großen Runden gibt es bei Der Ahnungslose mehrere Ahnungslose, die Runde für Runde entlarvt werden.'),
      ('✈️', 'Ohne Internet', 'Im Auto, im Flugzeug, am Strand oder im Funkloch: Rondalia braucht keine Verbindung und kein Datenvolumen. Alles steckt schon in der App.'),
      ('📺', 'Auch auf dem Fernseher', 'Spiegle den Bildschirm von Handy oder Tablet auf den Fernseher und alle spielen auf dem großen Bildschirm.'),
      ('⚔️', 'Duell zu zweit', 'Nur ihr zwei? In Wörteln, Kopfrechnen, Zahlenraten und Triff die Zahl spielt ihr gleichzeitig auf geteiltem Bildschirm, jeder mit einer Aufgabe auf seinem Niveau. Wer mehr Punkte holt, gewinnt.'),
      ('📚', 'Über 6.000 Aufgaben', 'Über 2.000 Fragen pro Sprache, Hunderte Wörter, Pantomimen und Kategorien – alles kindgerecht geprüft. In den Einstellungen siehst du, wie viel Inhalt jedes Spiel hat.'),
      ('🧒', 'Auch allein spielbar', 'Quiz, Buchstabenrad, Buchstabenblitz, Wörteln, Wörterraten, Kopfrechnen, Flaggen, Zahlenraten und Triff die Zahl eignen sich zum Üben und Lernen mit nur einem Spieler. Mit der Herausforderung und deinem Rekord an richtigen Antworten in Folge gibt es immer etwas zu schlagen.'),
      ('🏆', 'Punkte und Runden', 'Die App zählt Punkte, Runden und Zeit – ihr müsst nur noch Spaß haben, mit der Familie oder mit Freunden. Blitzpartie, kurze oder lange Partie oder ohne Limit (mit vielen Leuten ist die Blitzpartie vorausgewählt): Am Ende zeigt die Punktetabelle, wie es ausgegangen ist.'),
      ('💬', 'Einander besser kennenlernen', 'Es geht nicht nur ums Gewinnen: Was wäre dir lieber?, Kennenlernen und Kettengeschichte bringen Gespräche in Gang, in denen ihr Vorlieben, Erinnerungen und Anekdoten der anderen entdeckt.'),
      ('🌱', 'Wachsende App', 'Rondalia bekommt Updates mit neuen Spielen, mehr Fragen und Paketen für besondere Zeiten im Jahr, jeweils mit eigenem Stil. Die App sagt dir bei jeder neuen Version Bescheid und zeigt, was neu ist, und du kannst uns darin Spiele vorschlagen.')],
 r_a1='Startbildschirm von Rondalia', r_a2='Buchstabenrad in Rondalia',
 r_gh='Die Spiele',
 r_g=['❓ Quiz', '🤐 Verbotene Wörter', '🔤 Buchstabenrad', '🎭 Pantomime', '🚩 Flaggen', '➗ Kopfrechnen', '🔢 Zahlenraten', '🎯 Triff die Zahl', '⚡ Buchstabenblitz', '🔠 Wörteln', '🎈 Wörterraten', '🤔 Rate die Wahl', '🤷 Der Ahnungslose', '⚖️ Was wäre dir lieber?', '💬 Kennenlernen', '📖 Kettengeschichte', '🔐 Code-Detektiv'],
 r_n='Auf Deutsch, Spanisch, Englisch, Französisch und Portugiesisch, mit Fragen für jedes Land.',
 l_k='Kurs auf deine bestandene Prüfung',
 l_p='Lexpedition macht aus der Vorbereitung auf deine offizielle Sprachprüfung eine Reise übers Meer – und der Zielhafen ist das Bestehen. Jede Lektion ist eine Insel, die du eroberst, und jeder Ausdruck, den du beherrschst, ist eine Seemeile näher am Ziel. Mit fünf bis zehn Minuten am Tag gehst du mit genau dem Wortschatz in die Prüfung, der am schwersten fällt.',
 l_langs=['🇬🇧 Englisch', '🇩🇪 Deutsch', '🇫🇷 Französisch', '🇪🇸 Spanisch', 'Niveaus A1 · A2 · B1 · B2 · C1 · C2'],
 l_f=[('🌍', 'Vier Sprachen zum Lernen', 'Bereite dich auf Englisch, Deutsch, Französisch oder Spanisch vor, von A1 bis C2 des Gemeinsamen Europäischen Referenzrahmens (Englisch ab A2). Auch mehrere gleichzeitig. Über 3.000 Ausdrücke und Wörter, mindestens 30 pro Route und Niveau.'),
      ('🧩', 'Das, was am schwersten fällt', 'Partikelverben und Verben mit Präposition (phrasal verbs, trennbare Verben…), Redewendungen und Kollokationen, mit echten Beispielsätzen.'),
      ('⚓', 'Unregelmäßige Verben und Wortschatz', 'In der Einstiegsbucht der Seekarte warten zwei Routen für den Anfang: die wichtigsten unregelmäßigen Verben (gehen – ging – gegangen, go – went – gone …) und häufiger Wortschatz nach Themen, mit Beispielsätzen und Übersetzung.'),
      ('🗺️', 'Eine Seekarte', 'Wähle deinen Kurs zwischen geheimnisvollen Inseln, vertreibe den Nebel und hisse deine Flagge. Steige vom Schiffsjungen zum Admiral auf.'),
      ('🧠', 'Kluges Wiederholen', 'Karteikarten, Auswahl, Lücken füllen und Paare bilden – mit verteilter Wiederholung, damit nichts vergessen wird.'),
      ('🌱', 'Tägliche Motivation', 'Ein Tagestest pro Route mit Note, Serie, XP-Ziel, Missionen und Abzeichen. Ideal, um dranzubleiben.'),
      ('✈️', 'Offline lernen', 'In der U-Bahn, im Flugzeug oder im Funkloch: Lexpedition funktioniert ohne Internet und verbraucht kein Datenvolumen. Der ganze Wortschatz steckt schon in der App.'),
      ('🗣️', 'In deiner Sprache', 'Die App spricht Deutsch, Spanisch, Englisch oder Französisch, und Bedeutungen erscheinen als Übersetzung oder Definition.')],
 l_a1='Seekarte in Lexpedition', l_a2='Fortschritt, Rang und Rekorde in Lexpedition', l_a4='Lücken in Lexpedition: schreib, was fehlt, und tippe auf „Prüfen“',
 l_n='Für jedes Alter: von Kindern vor ihrem ersten Zertifikat bis zu Erwachsenen. Läuft auf Handy und Tablet, mit mehreren Profilen auf einem Gerät.',
 c_h='Funktionen',
 c=['Keine Werbung.', 'Für Handy und Tablet: Android, iPhone und iPad.', 'Kein Konto, keine Anmeldung.', 'Funktionieren offline: ohne mobile Daten und ohne Netz.', 'Wir sammeln keine personenbezogenen Daten: Alles bleibt auf deinem Gerät.', 'Kindgerecht: Käufe und Links sind durch eine Frage für Erwachsene geschützt.', 'Kein Abo: Zusatzinhalte sind optional und werden nur einmal bezahlt.'],
 mail='Fragen oder Ideen? Schreib uns an')

T['pt'] = dict(
 h1='Joga com os teus. Aprende línguas.',
 lead='Duas apps para telemóvel e tablet: sem anúncios, sem contas e sem internet.',
 h_r='Uma ronda de jogos para a mesa: em família, com amigos ou sozinho, com um só telemóvel.', h_l='O vocabulário mais difícil do teu exame de línguas, em cinco minutos por dia.',
 ab_h='Quem somos',
 about='Somos a MJCStudio, um pequeno estúdio independente de desenvolvimento de software e aplicações, sediado em Espanha. Tudo começou como um passatempo em casa, em família. Fazemos apps cuidadas, sem anúncios e sem recolher dados, para passar bons momentos juntos e aprender sem dar por isso.',
 b1='🎲 Ver os jogos', b2='⛵ Ver como funciona',
 r_k='Uma ronda de jogos, à tua maneira',
 r_p='Qualquer momento é bom para jogar: depois do jantar, numa viagem de carro, à espera num restaurante, numa tarde de chuva ou com amigos. Pega no telemóvel e começa a partida, em família, com amigos ou sozinho. Um só telemóvel que vai passando de mão em mão, ou um tablet no centro da mesa, sem internet, sem contas e sem ninguém ter de ler instruções: avós, pais e pequenos jogam juntos, cada um ao seu nível.',
 r_f=[('👨‍👩‍👧‍👦', 'Cada um ao seu nível', 'Quatro níveis de dificuldade, do 1 ao 4. Na mesma partida, o pequeno recebe a sua pergunta e o avô a dele.'),
      ('🎲', 'Mais de 15 jogos, uma só pontuação', 'Das perguntas e da mímica ao abecedário, às bandeiras ou à palavra proibida. Mudem de jogo quando quiserem ou deixem que «A roda escolhe» decida em cada vez: a pontuação soma os pontos de todos. Não sabem a que jogar? «Ajuda-me a escolher» faz três perguntas rápidas e propõe jogos.'),
      ('🎡', 'A roda escolhe', 'Sem vontade de decidir? Rodem a roda e calha um jogo diferente em cada vez, por rondas. Vocês escolhem quais entram, e a roda soa como uma roleta.'),
      ('🤝', 'Novo: todos juntos', 'Com crianças pequenas ou sem vontade de competir? Escolham «Todos juntos»: uma só equipa, sem nomes, no nível que quiserem. Respondam juntos e superem o desafio: 20 respostas certas antes de 5 falhas.'),
      ('👥', 'Todos os que forem', 'Guarda até 50 jogadores e joguem todos juntos, sem limite por jogo. Nas partidas grandes, O distraído tem vários distraídos, que se descobrem ronda a ronda.'),
      ('✈️', 'Sem internet', 'No carro, no avião, na praia ou na aldeia sem rede: a Rondalia não precisa de ligação nem gasta dados. Está tudo dentro da app.'),
      ('📺', 'Também na televisão', 'Espelha o ecrã do telemóvel ou do tablet na televisão e joguem todos em grande.'),
      ('⚔️', 'Duelo a dois', 'São dois? Na Palavreia, no Cálculo, no Adivinha o número e no Chega ao número jogam ao mesmo tempo com o ecrã dividido, cada um com o desafio do seu nível. Ganha quem somar mais pontos.'),
      ('📚', 'Mais de 6000 desafios', 'Mais de 2000 perguntas por idioma, adaptadas a Portugal, centenas de palavras, mímicas e categorias, e todo o conteúdo revisto para ser adequado a crianças. Nas Definições vês quanto conteúdo tem cada jogo.'),
      ('🧒', 'Também para jogar sozinho', 'Perguntas, Abecedário, Letra a voar, Palavreia, Adivinha a palavra, Cálculo, Bandeiras, Adivinha o número e Chega ao número servem para praticar e aprender com um só jogador. Com o desafio de partida e o teu recorde de respostas certas seguidas, há sempre algo para superar.'),
      ('🏆', 'Pontuação e vezes', 'A app conta os pontos, as vezes e o tempo, para que vocês só tenham de se divertir, em família ou com amigos. Escolham partida expressa, curta, longa ou sem limite (com muita gente, a expressa vem escolhida): no fim, a pontuação mostra como ficou.'),
      ('💬', 'Para se conhecerem melhor', 'Nem tudo é competir: O que preferes?, Conhecermo-nos e História encadeada abrem conversas para descobrir gostos, memórias e histórias dos outros.'),
      ('🌱', 'Em crescimento', 'A Rondalia recebe atualizações com jogos novos, mais perguntas e coleções para as datas especiais do ano, com o seu próprio estilo visual. A app avisa-te de cada versão nova e conta-te as novidades, e podes sugerir-nos jogos a partir dela.')],
 r_a1='Ecrã inicial da Rondalia', r_a2='Jogo do Abecedário na Rondalia',
 r_gh='Os jogos',
 r_g=['❓ Perguntas', '🤐 Palavra proibida', '🔤 Abecedário', '🎭 Mímica', '🚩 Bandeiras', '➗ Cálculo', '🔢 Adivinha o número', '🎯 Chega ao número', '⚡ Letra a voar', '🔠 Palavreia', '🎈 Adivinha a palavra', '🤔 O que escolheria?', '🤷 O distraído', '⚖️ O que preferes?', '💬 Conhecermo-nos', '📖 História encadeada', '🔐 Decifra o código'],
 r_n='Em português, espanhol, inglês, francês e alemão, com perguntas adaptadas a cada país.',
 l_k='Rumo certo: passar no teu exame',
 l_p='A Lexpedition transforma a preparação do teu exame oficial de línguas numa travessia pelo mar, e o porto de chegada é a aprovação. Cada lição é uma ilha para conquistar e cada expressão que dominas é uma milha a menos até à meta. Com cinco ou dez minutos por dia, chegarás ao exame com o vocabulário que mais resiste.',
 l_langs=['🇬🇧 Inglês', '🇩🇪 Alemão', '🇫🇷 Francês', '🇪🇸 Espanhol', 'Níveis A1 · A2 · B1 · B2 · C1 · C2'],
 l_f=[('🌍', 'Quatro línguas para estudar', 'Prepara inglês, alemão, francês ou espanhol, do nível A1 ao C2 do Quadro Europeu Comum de Referência (inglês a partir do A2). Podes estudar várias ao mesmo tempo. Mais de 3.000 expressões e palavras, com pelo menos 30 por rota e nível.'),
      ('🧩', 'O que mais custa', 'Verbos com partícula ou preposição (phrasal verbs, trennbare Verben…), expressões idiomáticas e colocações, com frases de exemplo reais.'),
      ('⚓', 'Verbos irregulares e vocabulário', 'Na baía de entrada da carta, duas rotas para começar: os verbos irregulares mais usados (go – went – gone, hacer – hice – hecho…) e vocabulário frequente por temas, com frases de exemplo e a sua tradução.'),
      ('🗺️', 'Uma carta de navegação', 'Escolhe o teu rumo entre ilhas misteriosas, dissipa o nevoeiro e planta a tua bandeira. Sobe de Grumete a Almirante.'),
      ('🧠', 'Revisão inteligente', 'Cartões, escolher a opção, completar espaços e juntar pares, com repetição espaçada para não esqueceres o que aprendeste.'),
      ('🌱', 'Motivação diária', 'Um teste diário por rota com nota, sequência, meta de XP, missões e medalhas. Ideal para criar o hábito.'),
      ('✈️', 'Sem ligação', 'No metro, no avião ou onde não haja rede: a Lexpedition funciona sem internet e sem gastar dados. Todo o vocabulário está dentro da app.'),
      ('🗣️', 'Na tua língua', 'A app está em espanhol, inglês, francês ou alemão, e os significados podem aparecer traduzidos ou como definição.')],
 l_a1='Carta de navegação da Lexpedition', l_a2='Progresso, posto e recordes na Lexpedition', l_a4='Lacunas na Lexpedition: escreve o que falta e confirma a resposta',
 l_n='Para qualquer idade: de crianças que preparam o primeiro certificado a adultos. Funciona no telemóvel e no tablet, com vários perfis no mesmo dispositivo.',
 c_h='Características',
 c=['Sem anúncios.', 'Sem contas nem registo.', 'Funcionam sem ligação: sem dados móveis nem rede.', 'Para telemóvel e tablet: Android, iPhone e iPad.', 'Não recolhemos dados pessoais: tudo fica guardado no teu dispositivo.', 'Adequadas a menores: compras e ligações protegidas com uma pergunta para adultos.', 'Sem subscrições: o conteúdo extra é opcional e paga-se uma só vez.'],
 mail='Dúvidas ou ideias? Escreve-nos para')



# 6.25: cinco formas (Solo, Duelo, Todos contra todos, Todos juntos, Por equipos)
# 6.16: las cuatro formas de jugar, juntas y arriba (antes repartidas entre «Nuevo: todos juntos», «Todos los que seáis», «Duelo para dos» y «También para jugar solo»)
MODES4 = {
 'es': ('5 formas de jugar, en la misma app', [
   ('👤', 'Solo', 'Para practicar o pasar el rato: Preguntas, Banderas, Cálculo, Palabrea, Adivina la palabra y más, con tu récord de aciertos seguidos y retos con vidas.'),
   ('⚔️', 'Duelo para dos', 'Pantalla dividida, cada uno en su lado y a su nivel: pulsador en Preguntas y Banderas (responde quien pulse antes), una palabra para cada uno en Adivina la palabra, y Cálculo, Palabrea, Adivina el número y Llega al número. Gana quien sume más.'),
   ('🏆', 'Todos contra todos', 'De 3 en adelante, cada uno con sus puntos y sin límite por juego: guarda hasta 50 jugadores y jugad por turnos o todos a la vez, con un solo marcador. En las partidas grandes, El despistado tiene varios despistados.'),
   ('👥', 'Todos juntos', '¿Con niños pequeños o sin ganas de competir? Un solo equipo, sin nombres: ganáis o perdéis juntos contra un reto, como 20 aciertos antes de 5 fallos. Y si sois dos, Palabra prohibida y Mímica se juegan en equipo.'),
   ('🆚', 'Por equipos', 'Equipo contra equipo: 2 o más equipos, del tamaño que queráis. Se turnan los equipos y, dentro de cada uno, sus jugadores; los puntos son del equipo. Con 2 equipos, también en duelo.')]),
 'en': ('5 ways to play, in one app', [
   ('👤', 'Solo', 'To practise or pass the time: Quiz, Flags, Mental Math, Wordsmithing, Guess the Word and more, with your record of correct answers in a row and challenges with lives.'),
   ('⚔️', 'A duel for two', 'Split screen, each on your own side and at your own level: a buzzer in Quiz and Flags (whoever buzzes first answers), a word each in Guess the Word, plus Mental Math, Wordsmithing, Guess the Number and Reach the Number. The higher score wins.'),
   ('🏆', 'Free-for-all', '3 or more, each with their own points and no limit per game: save up to 50 players and play taking turns or all at once, with one scoreboard. In big games, The Clueless One has several clueless players.'),
   ('👥', 'All together', 'Playing with little ones or not in the mood to compete? One team, no names: you win or lose together against a challenge, such as 20 right before 5 wrong. And with two of you, Forbidden Words and Charades are played as a team.'),
   ('🆚', 'Teams', 'Team against team: 2 or more teams, any size you like. Teams take turns and, within each team, so do its players; points go to the team. With 2 teams, you can also duel.')]),
 'fr': ('5 façons de jouer, dans la même appli', [
   ('👤', 'Solo', 'Pour s’entraîner ou passer le temps : Quiz, Drapeaux, Calcul mental, Motine, Devine le mot et plus encore, avec ton record de bonnes réponses d’affilée et des défis avec des vies.'),
   ('⚔️', 'Un duel à deux', 'Écran partagé, chacun de son côté et à son niveau : un buzzer au Quiz et aux Drapeaux (le premier qui appuie répond), un mot chacun à Devine le mot, et aussi Calcul mental, Motine, Devine le nombre et Atteins le nombre. Le meilleur score gagne.'),
   ('🏆', 'Chacun pour soi', 'À partir de 3, chacun ses points et sans limite par jeu : enregistre jusqu’à 50 joueurs et jouez à tour de rôle ou tous en même temps, avec un seul tableau des scores. Dans les grandes parties, Le Distrait a plusieurs distraits.'),
   ('👥', 'Tous ensemble', 'Avec de jeunes enfants ou sans envie de compétition ? Une seule équipe, sans prénoms : vous gagnez ou perdez ensemble face à un défi, comme 20 bonnes réponses avant 5 erreurs. Et à deux, Mots interdits et Mime se jouent en équipe.'),
   ('🆚', 'En équipes', 'Équipe contre équipe : 2 équipes ou plus, de la taille que vous voulez. Les équipes jouent à tour de rôle et, dans chaque équipe, ses joueurs aussi ; les points vont à l’équipe. À 2 équipes, aussi en duel.')]),
 'de': ('5 Arten zu spielen, in einer App', [
   ('👤', 'Allein', 'Zum Üben oder Zeitvertreib: Quiz, Flaggen, Kopfrechnen, Wörteln, Wörterraten und mehr, mit deinem Rekord an richtigen Antworten in Folge und Herausforderungen mit Leben.'),
   ('⚔️', 'Duell zu zweit', 'Geteilter Bildschirm, jeder auf seiner Seite und seiner Stufe: Buzzer bei Quiz und Flaggen (wer zuerst drückt, antwortet), ein eigenes Wort bei Wörterraten, dazu Kopfrechnen, Wörteln, Zahlenraten und Triff die Zahl. Wer mehr Punkte hat, gewinnt.'),
   ('🏆', 'Jeder gegen jeden', 'Ab 3, jeder mit seinen Punkten und ohne Grenze pro Spiel: Speichere bis zu 50 Spieler und spielt reihum oder alle gleichzeitig, mit einer Punktetabelle. In großen Runden hat Der Ahnungslose mehrere Ahnungslose.'),
   ('👥', 'Alle zusammen', 'Mit kleinen Kindern oder ohne Lust auf Wettkampf? Ein Team, ohne Namen: Ihr gewinnt oder verliert gemeinsam gegen eine Herausforderung, etwa 20 richtige vor 5 Fehlern. Und zu zweit spielt ihr Verbotene Wörter und Pantomime im Team.'),
   ('🆚', 'In Teams', 'Team gegen Team: 2 oder mehr Teams, so groß ihr wollt. Die Teams sind abwechselnd dran und in jedem Team reihum seine Spieler; die Punkte gehen ans Team. Mit 2 Teams auch als Duell.')]),
 'pt': ('5 formas de jogar, na mesma app', [
   ('👤', 'Sozinho', 'Para praticar ou passar o tempo: Perguntas, Bandeiras, Cálculo, Palavreia, Adivinha a palavra e mais, com o teu recorde de respostas certas seguidas e desafios com vidas.'),
   ('⚔️', 'Duelo a dois', 'Ecrã dividido, cada um no seu lado e no seu nível: botão de resposta em Perguntas e Bandeiras (responde quem carregar primeiro), uma palavra para cada um em Adivinha a palavra, e ainda Cálculo, Palavreia, Adivinha o número e Chega ao número. Ganha quem somar mais.'),
   ('🏆', 'Todos contra todos', 'A partir de 3, cada um com os seus pontos e sem limite por jogo: guarda até 50 jogadores e joguem à vez ou todos ao mesmo tempo, com uma só pontuação. Nas partidas grandes, há vários distraídos.'),
   ('👥', 'Todos juntos', 'Com crianças pequenas ou sem vontade de competir? Uma só equipa, sem nomes: ganham ou perdem juntos contra um desafio, como 20 certas antes de 5 falhas. E se forem dois, Palavra proibida e Mímica jogam-se em equipa.'),
   ('🆚', 'Por equipas', 'Equipa contra equipa: 2 ou mais equipas, do tamanho que quiserem. As equipas jogam à vez e, dentro de cada uma, os seus jogadores; os pontos são da equipa. Com 2 equipas, também em duelo.')])}
for _lg, (_h, _m) in MODES4.items():
    T[_lg]['r_mh'] = _h; T[_lg]['r_m'] = _m
    T[_lg]['r_f'] = [f for f in T[_lg]['r_f'] if f[0] not in ('🤝', '👥', '⚔️', '🧒')]

# 6.26 / 9.5: juego nuevo en Rondalia y varios usuarios, a la vista, en Lexpedition
NEW626 = {'es': {'chip': '⚡ ¿Verdad o broma?', 'nf': ('⚡', 'Nuevo: ¿Verdad o broma?', 'Una pregunta y dos respuestas, una lógica y otra disparatada: toca la lógica antes de que se acabe el tiempo. Solo, en grupo o en duelo, cada uno a su nivel.'), 'a3r': '¿Verdad o broma? en duelo, con la pantalla dividida', 'a3l': '«¿Quién va a estudiar?»: varios usuarios en Lexpedition', 'lf': ('👨\u200d👩\u200d👧', 'Una app, varios alumnos', 'Un usuario para cada persona de casa, cada uno con su idioma, su nivel, su progreso, su racha y sus ajustes. Al abrir la app eliges quién va a estudiar. Todo en el mismo móvil o tableta, sin cuentas ni registro.'), 'lp': ' Y sirve para toda la familia: cada persona estudia con su propio usuario.', 'duel': ('Adivina el número y Llega al número. Gana quien sume más.', 'Adivina el número, Llega al número y ¿Verdad o broma? Gana quien sume más.')}, 'en': {'chip': '⚡ Truth or Bluff', 'nf': ('⚡', 'New: Truth or Bluff', 'One question, two answers, one sensible and one silly: tap the sensible one before time runs out. Solo, in a group or in a duel, each at their own level.'), 'a3r': 'Truth or Bluff duel on a split screen', 'a3l': '“Who is studying?”: several users in Lexpedition', 'lf': ('👨\u200d👩\u200d👧', 'One app, several learners', 'A user for everyone at home, each with their own language, level, progress, streak and settings. When you open the app, pick who is studying. All on the same phone or tablet, with no accounts or sign-up.'), 'lp': ' And it works for the whole family: everyone studies with their own user.', 'duel': ('Guess the Number and Reach the Number. The higher score wins.', 'Guess the Number, Reach the Number and Truth or Bluff. The higher score wins.')}, 'fr': {'chip': '⚡ Vrai ou farfelu ?', 'nf': ('⚡', 'Nouveau : Vrai ou farfelu ?', 'Une question, deux réponses, l’une logique et l’autre farfelue : touche la logique avant la fin du temps. Seul, à plusieurs ou en duel, chacun à son niveau.'), 'a3r': 'Vrai ou farfelu ? en duel sur écran partagé', 'a3l': 'Choix de l’utilisateur : plusieurs élèves dans Lexpedition', 'lf': ('👨\u200d👩\u200d👧', 'Une appli, plusieurs élèves', 'Un utilisateur pour chaque personne à la maison, chacun avec sa langue, son niveau, ses progrès, sa série et ses réglages. À l’ouverture, tu choisis qui va étudier. Le tout sur le même téléphone ou la même tablette, sans compte ni inscription.'), 'lp': ' Et elle sert à toute la famille : chacun étudie avec son propre utilisateur.', 'duel': ('Devine le nombre et Atteins le nombre. Le meilleur score gagne.', 'Devine le nombre, Atteins le nombre et Vrai ou farfelu ? Le meilleur score gagne.')}, 'de': {'chip': '⚡ Echt oder Quatsch?', 'nf': ('⚡', 'Neu: Echt oder Quatsch?', 'Eine Frage, zwei Antworten, eine sinnvolle und eine verrückte: Tippe die sinnvolle, bevor die Zeit abläuft. Allein, in der Runde oder im Duell, jeder auf seiner Stufe.'), 'a3r': 'Echt oder Quatsch? im Duell auf geteiltem Bildschirm', 'a3l': 'Nutzerauswahl: mehrere Lernende in Lexpedition', 'lf': ('👨\u200d👩\u200d👧', 'Eine App, mehrere Lernende', 'Ein Nutzer für jede Person zu Hause, jeder mit eigener Sprache, eigenem Niveau, Fortschritt, eigener Serie und eigenen Einstellungen. Beim Öffnen wählst du, wer lernt. Alles auf demselben Handy oder Tablet, ohne Konto.'), 'lp': ' Und sie passt für die ganze Familie: Jeder lernt mit seinem eigenen Nutzer.', 'duel': ('Zahlenraten und Triff die Zahl. Wer mehr Punkte hat, gewinnt.', 'Zahlenraten, Triff die Zahl und Echt oder Quatsch? Wer mehr Punkte hat, gewinnt.')}, 'pt': {'chip': '⚡ Verdade ou disparate?', 'nf': ('⚡', 'Novo: Verdade ou disparate?', 'Uma pergunta e duas respostas, uma lógica e outra disparatada: toca na lógica antes de o tempo acabar. Sozinho, em grupo ou em duelo, cada um no seu nível.'), 'a3r': 'Verdade ou disparate? em duelo, com o ecrã dividido', 'a3l': 'Escolha do utilizador: vários alunos na Lexpedition', 'lf': ('👨\u200d👩\u200d👧', 'Uma app, vários alunos', 'Um utilizador para cada pessoa lá de casa, cada um com a sua língua, o seu nível, progresso, série e definições. Ao abrir a app escolhes quem vai estudar. Tudo no mesmo telemóvel ou tablet, sem contas nem registo.'), 'lp': ' E serve para toda a família: cada pessoa estuda com o seu próprio utilizador.', 'duel': ('Adivinha o número e Chega ao número. Ganha quem somar mais.', 'Adivinha o número, Chega ao número e Verdade ou disparate? Ganha quem somar mais.')}}
for _lg, _d in NEW626.items():
    _t = T[_lg]
    _t['r_g'] = _t['r_g'] + [_d['chip']]
    _i = next(i for i, f in enumerate(_t['r_f']) if f[0] == '🎡')
    _t['r_f'] = _t['r_f'][:_i + 1] + [_d['nf']] + _t['r_f'][_i + 1:]
    _t['r_a3'] = _d['a3r']; _t['l_a3'] = _d['a3l']
    _t['l_f'] = [_d['lf']] + _t['l_f']
    _t['l_p'] += _d['lp']
    _a, _b = _d['duel']
    _m = [(i, h, x.replace(_a, _b)) for i, h, x in _t['r_m']]
    assert _m != list(_t['r_m']), 'duelo sin cambiar: ' + _lg
    _t['r_m'] = _m

# 6.27: modo rápido (primero en la lista) y su captura; «¿Verdad o broma?» deja de anunciarse como nuevo
QUICK627 = {
 'es': ('Nuevo: modo rápido', 'Decid cuántos sois y el nivel, y la rueda elige el juego, o lo elegís vosotros: sin escribir nombres ni tocar ajustes. Para jugar con nombres, nivel propio y las cinco formas de jugar, pasad a «Personalizado» con un toque.', 'Modo rápido de Rondalia: cuántos jugáis, nivel, «Ayúdame a elegir», «La rueda elige» y «Elige tú»', 'Nuevo: '),
 'en': ('New: quick mode', 'Say how many you are and the level, and the wheel picks the game, or you choose it yourselves: no names to type, no settings. For names, individual levels and the five ways to play, switch to “Custom” with one tap.', 'Rondalia quick mode: number of players, level, “Help me choose”, “Wheel picks” and “You pick”', 'New: '),
 'fr': ('Nouveau : mode rapide', 'Dites combien vous êtes et le niveau, et la roue choisit le jeu, ou vous le choisissez vous-mêmes : ni prénoms à écrire ni réglages. Pour les prénoms, le niveau de chacun et les cinq façons de jouer, passez en « Personnalisé » d’un geste.', 'Mode rapide de Rondalia : nombre de joueurs, niveau, « Aide-moi à choisir », « La roue choisit » et « À toi de choisir »', 'Nouveau : '),
 'de': ('Neu: Schnellmodus', 'Sagt, wie viele ihr seid und die Stufe, und das Rad wählt das Spiel – oder ihr wählt es selbst: ohne Namen und Einstellungen. Für Namen, eigene Stufen und die fünf Spielarten wechselt ihr mit einem Tipp zu „Individuell“.', 'Schnellmodus von Rondalia: Spielerzahl, Stufe, „Hilf mir wählen“, „Das Rad wählt“ und „Du wählst“', 'Neu: '),
 'pt': ('Novo: modo rápido', 'Digam quantos são e o nível, e a roda escolhe o jogo, ou escolhem vocês: sem escrever nomes nem mexer em definições. Para nomes, nível de cada um e as cinco formas de jogar, passem para «Personalizado» com um toque.', 'Modo rápido da Rondalia: número de jogadores, nível, «Ajuda-me a escolher», «A roda escolhe» e «Escolhe tu»', 'Novo: ')}
for _lg, (_h, _d, _alt, _new) in QUICK627.items():
    _t = T[_lg]
    assert any(f[1].startswith(_new) for f in _t['r_f']), 'sin «Nuevo» anterior: ' + _lg
    _t['r_f'] = [('⚡', _h, _d)] + [(i, h[len(_new):] if h.startswith(_new) else h, x) for i, h, x in _t['r_f']]
    _t['r_aq'] = _alt

# 6.28: la lista de juegos, agrupada por tipo como en la app (Inicio, «Elegir juego», Ayuda):
# cuatro grupos con puntos y el de charla, sin puntos. Mismo orden y nombres que hg10() en rondalia/src/_body.html
IDS628 = ['trivial', 'tabu', 'rosca', 'mimica', 'band', 'calc', 'num', 'meta', 'letra', 'pal', 'adi', 'elegir', 'impostor', 'pref', 'conocer', 'hist', 'code', 'ndb']  # orden de r_g
GRP628 = [('know', ['trivial', 'band', 'rosca', 'ndb']), ('word', ['tabu', 'letra', 'pal', 'adi']), ('num', ['calc', 'num', 'meta']),
          ('act', ['mimica', 'impostor', 'elegir', 'code']), ('talk', ['pref', 'conocer', 'hist'])]
GT628 = {'es': {'know': '🧠 Saber cosas', 'word': '🔤 Palabras', 'num': '🔢 Números', 'act': '🎭 Actuar y adivinar', 'talk': '💬 Charlar y conocernos · sin puntos'},
         'en': {'know': '🧠 Trivia', 'word': '🔤 Words', 'num': '🔢 Numbers', 'act': '🎭 Act and guess', 'talk': '💬 Chat and get to know each other · no points'},
         'fr': {'know': '🧠 Culture générale', 'word': '🔤 Mots', 'num': '🔢 Nombres', 'act': '🎭 Mimer et deviner', 'talk': '💬 Discuter et mieux se connaître · sans points'},
         'de': {'know': '🧠 Wissen', 'word': '🔤 Wörter', 'num': '🔢 Zahlen', 'act': '🎭 Darstellen und raten', 'talk': '💬 Plaudern und kennenlernen · ohne Punkte'},
         'pt': {'know': '🧠 Saber coisas', 'word': '🔤 Palavras', 'num': '🔢 Números', 'act': '🎭 Representar e adivinhar', 'talk': '💬 Conversar e conhecermo-nos · sem pontos'}}
for _lg, _t in T.items():
    assert len(_t['r_g']) == len(IDS628), 'juegos: ' + _lg
    _by = dict(zip(IDS628, _t['r_g']))
    _t['r_gg'] = [(GT628[_lg][k], [_by[i] for i in ids]) for k, ids in GRP628]
    assert sorted(sum((ids for _, ids in GRP628), [])) == sorted(IDS628)

# 6.29: ruta de mega retos (primero en la lista); el modo rápido deja de anunciarse como nuevo
MEGA629 = {
 'es': ('Nuevo: ruta de mega retos', 'Siete etapas contra el reloj para jugar a solas: cada una se abre al superar la anterior y puedes repetirla para mejorar tu marca. Sin rachas que castigan ni cuentas atrás falsas.', 'Nuevo: '),
 'en': ('New: mega challenge route', 'Seven stages against the clock to play solo: each one opens when you clear the previous one, and you can replay it to beat your best. No punishing streaks, no fake countdowns.', 'New: '),
 'fr': ('Nouveau : route des méga-défis', 'Sept étapes contre la montre pour jouer en solo : chacune s’ouvre quand on réussit la précédente et peut être rejouée pour battre son record. Sans séries qui punissent ni faux comptes à rebours.', 'Nouveau : '),
 'de': ('Neu: Route der Mega-Aufgaben', 'Sieben Etappen gegen die Uhr zum Alleinspielen: Jede öffnet sich, wenn du die vorige schaffst, und lässt sich wiederholen, um deine Bestzeit zu verbessern. Ohne bestrafende Serien und falsche Countdowns.', 'Neu: '),
 'pt': ('Novo: rota de mega desafios', 'Sete etapas contra o relógio para jogar sozinho: cada uma abre ao superar a anterior e pode repetir-se para melhorar a tua marca. Sem sequências que castigam nem contagens decrescentes falsas.', 'Novo: '),
}
for _lg, (_h, _d, _new) in MEGA629.items():
    _t = T[_lg]
    assert _t['r_f'][0][1].startswith(_new), 'sin «Nuevo» anterior: ' + _lg
    _t['r_f'] = [('🏁', _h, _d)] + [(i, h[len(_new):] if (h.startswith(_new) and n == 0) else h, x) for n, (i, h, x) in enumerate(_t['r_f'])]

# 6.30: tres juegos nuevos (¿Paras o arriesgas? y el grupo Memoria), «más de 20» y captura de Ojo de lince
NEW630 = {
 'es': ('Nuevo: tres juegos más', '¿Paras o arriesgas?: toca las respuestas correctas y plántate antes de fallar. Y en el grupo Memoria, Rastro de luz (recuerda las luces) y Ojo de lince (¿qué ha cambiado?).', 'Nuevo: ', ['✋ ¿Paras o arriesgas?', '💡 Rastro de luz', '🔎 Ojo de lince'], '👀 Memoria', 'Ojo de lince en Rondalia: encuentra lo que ha cambiado', ('Más de 15 juegos', 'Más de 20 juegos')),
 'en': ('New: three more games', 'Stick or Risk?: tap the right answers and stop before you miss. And in the Memory games group, Glow Path (remember the lights) and Spot the Change (what has changed?).', 'New: ', ['✋ Stick or Risk?', '💡 Glow Path', '🔎 Spot the Change'], '👀 Memory', 'Spot the Change in Rondalia: find what has changed', ('More than 15 games', 'More than 20 games')),
 'fr': ('Nouveau : trois jeux de plus', 'Tu t’arrêtes ? : touche les bonnes réponses et arrête-toi avant l’erreur. Et dans le groupe Mémoire, Piste lumineuse (retiens les lumières) et Œil de lynx (qu’est-ce qui a changé ?).', 'Nouveau : ', ['✋ Tu t’arrêtes ?', '💡 Piste lumineuse', '🔎 Œil de lynx'], '👀 Mémoire', 'Œil de lynx dans Rondalia : trouve ce qui a changé', ('Plus de 15 jeux', 'Plus de 20 jeux')),
 'de': ('Neu: drei weitere Spiele', 'Stopp oder weiter?: Tippe die richtigen Antworten an und hör rechtzeitig auf. Und in der Gruppe Gedächtnis: Lichtspur (merk dir die Lichter) und Scharfer Blick (was hat sich verändert?).', 'Neu: ', ['✋ Stopp oder weiter?', '💡 Lichtspur', '🔎 Scharfer Blick'], '👀 Gedächtnis', 'Scharfer Blick in Rondalia: Finde, was sich verändert hat', ('Über 15 Spiele', 'Über 20 Spiele')),
 'pt': ('Novo: mais três jogos', 'Paras ou arriscas?: toca nas respostas certas e para antes de errares. E no grupo Memória, Rasto de luz (lembra-te das luzes) e Olho de lince (o que mudou?).', 'Novo: ', ['✋ Paras ou arriscas?', '💡 Rasto de luz', '🔎 Olho de lince'], '👀 Memória', 'Olho de lince na Rondalia: descobre o que mudou', ('Mais de 15 jogos', 'Mais de 20 jogos')),
}
for _lg, (_h, _d, _new, _chips, _mem, _alt, (_a, _b)) in NEW630.items():
    _t = T[_lg]
    assert _t['r_f'][0][1].startswith(_new), 'sin «Nuevo» anterior: ' + _lg
    assert any(h.startswith(_a) for i, h, x in _t['r_f']), 'sin cifra: ' + _lg
    _t['r_f'] = [('👀', _h, _d)] + [(i, (h[len(_new):][:1].upper() + h[len(_new)+1:] if n == 0 else h).replace(_a, _b), x) for n, (i, h, x) in enumerate(_t['r_f'])]
    _gg = list(_t['r_gg'])
    _gg[0] = (_gg[0][0], _gg[0][1] + [_chips[0]])
    _gg.insert(4, (_mem, _chips[1:]))  # tras «Actuar y adivinar», como en la app
    _t['r_gg'] = _gg
    _t['r_a2'] = _alt

# 6.34: juego nuevo «A la de tres» (en el grupo de charla, el último, como en la app) y ☕ Entre mayores en los cuatro juegos de charla.
# Primero en la lista como «Nuevo:»; los tres juegos de la 6.30 dejan de anunciarse como nuevos. «Más de 20 juegos» sigue siendo cierto (22).
NEW634 = {
 'es': ('Nuevo: A la de tres', 'Sale una pregunta «¿Quién de la mesa…?» y, a la de tres, todos señaláis a la vez a quien mejor encaja; después, si queréis, contáis por qué. Con 3 o más, también votando en secreto. Sin puntos, solo para decir cosas bonitas y reír juntos.', 'Nuevo: ', '👉 A la de tres',
        ('Para conoceros mejor', 'No todo es competir: ¿Qué prefieres?, Conocernos, Historia encadenada y A la de tres abren conversaciones para descubrir gustos, recuerdos y anécdotas de los demás. Con ☕ Entre mayores, también temas de trabajo, crianza y recuerdos de antes.')),
 'en': ('New: Point on Three', 'A “Who at the table…?” question comes up and, on three, everyone points at once at whoever fits best; then, if you like, you say why. With 3 or more, you can also vote in secret. No points: just kind words and shared laughs.', 'New: ', '👉 Point on Three',
        ('Get to know each other better', 'It is not all about winning: Would You Rather?, Get to Know You, Story Chain and Point on Three spark conversations to discover the tastes, memories and stories of the people around you. With ☕ Grown-ups’ table, also topics like work, parenting and memories from back in the day.')),
 'fr': ('Nouveau : Pointez à trois', 'Une question « Qui, autour de la table… ? » s’affiche et, à trois, tout le monde pointe en même temps la personne qui correspond le mieux ; ensuite, si vous voulez, vous dites pourquoi. À 3 ou plus, on peut aussi voter en secret. Sans points : juste des mots gentils et des rires partagés.', 'Nouveau : ', '👉 Pointez à trois',
        ('Pour mieux se connaître', 'Il n\'y a pas que la compétition : Tu préfères ?, Faisons connaissance, Histoire à la chaîne et Pointez à trois lancent des conversations pour découvrir les goûts, les souvenirs et les anecdotes des autres. Avec ☕ Entre grands, aussi des sujets comme le travail, les enfants et les souvenirs d’autrefois.')),
 'de': ('Neu: Auf drei zeigen', 'Eine Frage „Wer am Tisch …?“ erscheint, und auf drei zeigen alle gleichzeitig auf die Person, die am besten passt; danach erzählt ihr, wenn ihr mögt, warum. Ab 3 könnt ihr auch geheim abstimmen. Ohne Punkte: nur nette Worte und gemeinsames Lachen.', 'Neu: ', '👉 Auf drei zeigen',
        ('Einander besser kennenlernen', 'Es geht nicht nur ums Gewinnen: Was wäre dir lieber?, Kennenlernen, Kettengeschichte und Auf drei zeigen bringen Gespräche in Gang, in denen ihr Vorlieben, Erinnerungen und Anekdoten der anderen entdeckt. Mit ☕ Unter Großen auch Themen wie Arbeit, Kinder und Erinnerungen von früher.')),
 'pt': ('Novo: Aponta ao três', 'Sai uma pergunta «Quem da mesa…?» e, ao três, todos apontam ao mesmo tempo para quem encaixa melhor; depois, se quiserem, contam porquê. Com 3 ou mais, também se pode votar em segredo. Sem pontos: só para dizer coisas bonitas e rir juntos.', 'Novo: ', '👉 Aponta ao três',
        ('Para se conhecerem melhor', 'Nem tudo é competir: O que preferes?, Conhecermo-nos, História encadeada e Aponta ao três abrem conversas para descobrir gostos, memórias e histórias dos outros. Com ☕ Entre graúdos, também temas como o trabalho, os filhos e as memórias de antigamente.')),
}
for _lg, (_h, _d, _new, _chip, (_th, _tx)) in NEW634.items():
    _t = T[_lg]
    assert _t['r_f'][0][1].startswith(_new), 'sin «Nuevo» anterior: ' + _lg
    _t['r_f'] = [('👉', _h, _d)] + [(i, (h[len(_new):] if n == 0 else h), x) for n, (i, h, x) in enumerate(_t['r_f'])]
    _i = [n for n, f in enumerate(_t['r_f']) if f[0] == '💬']
    assert len(_i) == 1, 'charla: ' + _lg
    _t['r_f'][_i[0]] = ('💬', _th, _tx)
    _gg = list(_t['r_gg'])
    _k = [n for n, (g, ids) in enumerate(_gg) if g.startswith('💬')]
    assert len(_k) == 1, 'grupo de charla: ' + _lg
    _gg[_k[0]] = (_gg[_k[0]][0], _gg[_k[0]][1] + [_chip])
    _t['r_gg'] = _gg

# 6.34: captura de «A la de tres» en la fila de imágenes de Rondalia
ALT634 = {'es': 'A la de tres: «¿Quién de la mesa…?»', 'en': 'Point on Three: “Who at the table…?”', 'fr': 'Pointez à trois : « Qui, autour de la table… ? »', 'de': 'Auf drei zeigen: „Wer am Tisch …?“', 'pt': 'Aponta ao três: «Quem da mesa…?»'}
for _lg, _a in ALT634.items():
    T[_lg]['r_a4'] = _a

# 6.39: juego nuevo «Parejas» (cuarto del grupo Memoria, el último, como en la app). Primero en la lista como «Nuevo:»;
# «A la de tres» (6.34) deja de anunciarse como nuevo. La partida exprés va en «Marcador y turnos» (arriba, en cada idioma).
NEW639 = {
 'es': ('Nuevo: Parejas', 'El juego de memoria de toda la vida: destapa dos cartas y encuentra las parejas. En el nivel 4, parejas de saber (monumentos, inventos, expresiones…). A solas, en grupo o en duelo, cada uno a su nivel.', 'Nuevo: ', '🃏 Parejas'),
 'en': ('New: Find the Pairs', 'The classic memory game: flip two cards and find the matching pairs. At level 4, knowledge pairs (landmarks, inventions, idioms…). On your own, in a group or as a duel, each at their own level.', 'New: ', '🃏 Find the Pairs'),
 'fr': ('Nouveau : Chasse aux paires', 'Le jeu de mémoire de toujours : retourne deux cartes et trouve les paires. Au niveau 4, des paires de culture (monuments, inventions, expressions…). Seul, à plusieurs ou en duel, chacun à son niveau.', 'Nouveau : ', '🃏 Chasse aux paires'),
 'de': ('Neu: Paare finden', 'Das Gedächtnisspiel, das alle kennen: Deck zwei Karten auf und finde die Paare. Auf Level 4 Wissenspaare (Wahrzeichen, Erfindungen, Redewendungen …). Allein, in der Gruppe oder im Duell, jeder auf seiner Stufe.', 'Neu: ', '🃏 Paare finden'),
 'pt': ('Novo: Caça aos pares', 'O jogo de memória de sempre: vira duas cartas e encontra os pares. No nível 4, pares de saber (monumentos, invenções, expressões…). Sozinho, em grupo ou em duelo, cada um no seu nível.', 'Novo: ', '🃏 Caça aos pares'),
}
for _lg, (_h, _d, _new, _chip) in NEW639.items():
    _t = T[_lg]
    assert _t['r_f'][0][1].startswith(_new), 'sin «Nuevo» anterior: ' + _lg
    _t['r_f'] = [('🃏', _h, _d)] + [(i, (h[len(_new):] if n == 0 else h), x) for n, (i, h, x) in enumerate(_t['r_f'])]
    _gg = list(_t['r_gg'])
    _k = [n for n, (g, ids) in enumerate(_gg) if g.startswith('👀')]
    assert len(_k) == 1, 'grupo Memoria: ' + _lg
    _gg[_k[0]] = (_gg[_k[0]][0], _gg[_k[0]][1] + [_chip])
    _t['r_gg'] = _gg

# 6.41: juego nuevo «Disimula en la mesa» (último del grupo Actuar y adivinar, como en la app). Primero en la lista como «Nuevo:»;
# «Parejas» (6.39) deja de anunciarse como nuevo. «Más de 20 juegos» sigue siendo cierto (24).
NEW641 = {
 'es': ('Nuevo: Disimula en la mesa', 'Cada uno recibe una misión secreta y la hace durante la comida sin que se note, mientras los demás intentan descubrirla. No hay turnos: la partida sigue en marcha mientras charláis o jugáis a otros juegos, y al final se destapan todas las misiones. De 2 en adelante.', 'Nuevo: ', '🤫 Disimula en la mesa'),
 'en': ('New: Act Casual at the Table', 'Everyone gets a secret mission and carries it out during the meal without anyone noticing, while the others try to work it out. No turns: it keeps running while you chat or play other games, and at the end every mission is revealed. For 2 or more.', 'New: ', '🤫 Act Casual at the Table'),
 'fr': ('Nouveau : À table, fais comme si !', 'Chacun reçoit une mission secrète et l’accomplit pendant le repas, l’air de rien, pendant que les autres essaient de la découvrir. Pas de tours : la partie continue pendant que vous discutez ou jouez à autre chose et, à la fin, toutes les missions sont dévoilées. À partir de 2.', 'Nouveau : ', '🤫 À table, fais comme si !'),
 'de': ('Neu: Unauffällig am Tisch', 'Jeder bekommt eine geheime Mission und erfüllt sie beim Essen, ohne dass es jemand merkt – und die anderen versuchen, sie herauszufinden. Niemand ist an der Reihe: Das Spiel läuft weiter, während ihr plaudert oder etwas anderes spielt, und am Ende werden alle Missionen aufgedeckt. Ab 2 Personen.', 'Neu: ', '🤫 Unauffällig am Tisch'),
 'pt': ('Novo: Disfarça à mesa', 'Cada um recebe uma missão secreta e cumpre-a durante a refeição sem dar nas vistas, enquanto os outros tentam descobri-la. Não há vezes: a partida continua enquanto conversam ou jogam a outros jogos e, no fim, todas as missões são reveladas. A partir de 2.', 'Novo: ', '🤫 Disfarça à mesa'),
}
for _lg, (_h, _d, _new, _chip) in NEW641.items():
    _t = T[_lg]
    assert _t['r_f'][0][1].startswith(_new), 'sin «Nuevo» anterior: ' + _lg
    _t['r_f'] = [('🤫', _h, _d)] + [(i, (h[len(_new):] if n == 0 else h), x) for n, (i, h, x) in enumerate(_t['r_f'])]
    _gg = list(_t['r_gg'])
    _k = [n for n, (g, ids) in enumerate(_gg) if g.startswith('🎭')]
    assert len(_k) == 1, 'grupo Actuar y adivinar: ' + _lg
    _gg[_k[0]] = (_gg[_k[0]][0], _gg[_k[0]][1] + [_chip])
    _t['r_gg'] = _gg

# 6.42: «Con tablero» de El despistado (WEB-012). La web no tiene apartado propio del juego: la frase va en «Todos contra todos» (formas de jugar, r_m), que ya lo nombra.
CON642 = {'es': ' Y ahora, también con tablero: 12 palabras a la vista y una es la secreta.',
          'en': ' And it now comes with a board too: 12 words in view and one is the secret word.',
          'fr': ' Et il se joue aussi avec plateau : 12 mots sous les yeux, dont le mot secret.',
          'de': ' Neu auch mit Tafel: 12 Wörter liegen offen, eines davon ist das geheime.',
          'pt': ' E agora também com tabuleiro: 12 palavras à vista e uma é a secreta.'}
for _lg, _x in CON642.items():
    _t = T[_lg]
    _k = [n for n, f in enumerate(_t['r_m']) if f[0] == '🏆']
    assert len(_k) == 1, 'todos contra todos: ' + _lg
    _i, _h, _d = _t['r_m'][_k[0]]
    _t['r_m'][_k[0]] = (_i, _h, _d + _x)

# 6.44: entrada única (RON-088). El modo rápido y «Personalizado» ya no existen: su apartado pasa a ser el Inicio nuevo, primero en la lista como «Nuevo:», y
# «Disimula en la mesa» deja de anunciarse como nuevo. «Ayúdame a elegir» (tres preguntas) son ahora los planes. Imagen nueva: «¿Cuántos sois?» (ron-cuantos-*), en lugar de ron-rapido-*.
NEW644 = {
 'es': ('Nuevo: decid cuántos sois y a jugar', 'Tocad cuántos sois y lo que os apetece (reír, picaros, charlar…), y ya tenéis juego. También podéis elegirlo vosotros o dejar que elija la rueda. Con nombres y un nivel para cada uno, o sin escribir nada.', 'Nuevo: ', 'Primer paso en Rondalia: «¿Cuántos sois?»',
        ('«Ayúdame a elegir» os propone juegos con tres preguntas rápidas.', 'Tocad un plan y veréis sus juegos.')),
 'en': ('New: say how many you are and play', 'Tap how many of you there are and what you’re in the mood for (a laugh, a contest, a chat…), and you’ve got a game. Or choose it yourselves, or let the wheel pick. With names and a level for each person, or without typing a thing.', 'New: ', 'First step in Rondalia: “How many of you are there?”',
        ('“Help me choose” asks three quick questions and suggests games.', 'Tap a plan and see its games.')),
 'fr': ('Nouveau : dites combien vous êtes et jouez', 'Touchez combien vous êtes et ce qui vous tente (rire, se défier, papoter…), et le jeu est trouvé. Vous pouvez aussi le choisir vous-mêmes ou laisser faire la roue. Avec un prénom et un niveau pour chacun, ou sans rien écrire.', 'Nouveau : ', 'Première étape dans Rondalia : « Vous êtes combien ? »',
        ('« Aide-moi à choisir » pose trois questions rapides et vous propose des jeux.', 'Touchez une idée et voyez ses jeux.')),
 'de': ('Neu: Anzahl wählen – und los', 'Tippt an, wie viele ihr seid und worauf ihr Lust habt (Lachen, Wettstreit, Plaudern …) – schon habt ihr ein Spiel. Oder ihr wählt es selbst oder lasst das Rad entscheiden. Mit Namen und eigener Stufe für jeden – oder ohne etwas einzugeben.', 'Neu: ', 'Erster Schritt in Rondalia: „Wie viele seid ihr?“',
        ('„Hilf mir wählen“ stellt drei kurze Fragen und schlägt Spiele vor.', 'Tippt auf eine Idee und seht ihre Spiele.')),
 'pt': ('Novo: digam quantos são e a jogar', 'Toquem em quantos são e no que vos apetece (rir, ir ao despique, conversar…) e já têm jogo. Também o podem escolher vocês ou deixar que a roda escolha. Com nomes e um nível para cada um, ou sem escrever nada.', 'Novo: ', 'Primeiro passo na Rondalia: «Quantos são?»',
        ('«Ajuda-me a escolher» faz três perguntas rápidas e propõe jogos.', 'Toquem num plano e vejam os seus jogos.')),
}
for _lg, (_h, _d, _new, _alt, _wz) in NEW644.items():
    _t = T[_lg]
    assert _t['r_f'][0][1].startswith(_new), 'sin «Nuevo» anterior: ' + _lg
    _r = [(i, (h[len(_new):] if n == 0 else h), x) for n, (i, h, x) in enumerate(_t['r_f'])]
    _k = [n for n, (i, h, x) in enumerate(_r) if x == QUICK627[_lg][1]]
    assert len(_k) == 1, 'modo rápido: ' + _lg
    del _r[_k[0]]
    _n = [n for n, (i, h, x) in enumerate(_r) if _wz[0] in x]
    assert len(_n) == 1, 'asistente: ' + _lg
    _i, _h2, _x = _r[_n[0]]; _r[_n[0]] = (_i, _h2, _x.replace(*_wz))
    _t['r_f'] = [('🚪', _h, _d)] + _r
    _t['r_aq'] = _alt

for _t in T.values():
    _t['r_f'] = [(i, h[:1].upper() + h[1:], x) for i, h, x in _t['r_f']]

# WEB-016 (30/12/2026): la cifra exacta (24) en la portada y enlace a la página propia de Rondalia
JUEGOS24 = {'es': ('Más de 20 juegos', '24 juegos'), 'en': ('More than 20 games', '24 games'), 'fr': ('Plus de 20 jeux', '24 jeux'),
            'de': ('Über 20 Spiele', '24 Spiele'), 'pt': ('Mais de 20 jogos', '24 jogos')}
for _lg, (_a, _b) in JUEGOS24.items():
    _t = T[_lg]
    assert sum(h.startswith(_a) for i, h, x in _t['r_f']) == 1, 'cifra de juegos: ' + _lg
    _t['r_f'] = [(i, h.replace(_a, _b), x) for i, h, x in _t['r_f']]
MORE = {'es': ('/rondalia/', 'Los 24 juegos, uno a uno →'), 'en': ('/en/rondalia/', 'All 24 games, one by one →'), 'fr': ('/fr/rondalia/', 'Les 24 jeux, un par un →'),
        'de': ('/de/rondalia/', 'Alle 24 Spiele im Einzelnen →'), 'pt': ('/pt/rondalia/', 'Os 24 jogos, um a um →')}

home = {l: block(T[l], l) for l in T}

# Página propia de Rondalia, una por idioma (WEB-016, 30/12/2026): lo que un buscador o un asistente de IA puede citar.
# GAMES: nombres y descripción de una línea tal como salen en la app (6.44). Si cambia la lista de juegos, se actualiza aquí.
import json
from home_mk import STORE, T

GAMES = {
 'es': [
  ('know', 'Saber cosas', [
   ('Preguntas', 'Preguntas por categorías.'),
   ('Banderas', 'Adivina el país o la capital.'),
   ('Abecedario', 'Una definición por cada letra.'),
   ('¿Verdad o broma?', 'Toca la respuesta lógica, ¡rápido!'),
   ('¿Paras o arriesgas?', 'Acierta… y plántate a tiempo.'),
  ]),
  ('word', 'Palabras', [
   ('Palabra prohibida', 'Explica la palabra sin decir las prohibidas.'),
   ('Letra al vuelo', 'Di algo de la categoría con esa letra.'),
   ('Palabrea', 'Forma palabras con letras sueltas.'),
   ('Adivina la palabra', 'Descubre la palabra letra a letra.'),
  ]),
  ('num', 'Números', [
   ('Cálculo', 'Cálculo mental.'),
   ('Adivina el número', 'Más alto o más bajo.'),
   ('Llega al número', 'Combina números para llegar al objetivo.'),
  ]),
  ('act', 'Actuar y adivinar', [
   ('Mímica', 'Representa sin hablar.'),
   ('El despistado', 'Descubre quién no sabe la palabra.'),
   ('¿Qué elegiría?', 'Adivina qué elegiría cada uno.'),
   ('Descifra el código', 'Adivina la clave secreta con pistas de colores.'),
   ('Disimula en la mesa', 'Misiones secretas sin que te pillen.'),
  ]),
  ('mem', 'Memoria', [
   ('Rastro de luz', 'Recuerda las casillas que se encienden.'),
   ('Ojo de lince', 'Descubre qué ha cambiado.'),
   ('Parejas', 'Destapa dos cartas y encuentra las parejas.'),
  ]),
  ('talk', 'Charlar y conocernos', [
   ('¿Qué prefieres?', 'Dilemas para charlar.'),
   ('Conocernos', 'Preguntas para hablar en la mesa.'),
   ('Historia encadenada', 'Cuento con palabras al azar.'),
   ('A la de tres', '¿Quién de la mesa…? Señalad a la vez.'),
  ]),
 ],
 'en': [
  ('know', 'Trivia', [
   ('Quiz', 'Questions by category.'),
   ('Flags', 'Guess the country or the capital.'),
   ('Alphabet Wheel', 'One clue for every letter.'),
   ('Truth or Bluff', 'Tap the sensible answer, fast!'),
   ('Stick or Risk?', 'Risk it or bank it in time.'),
  ]),
  ('word', 'Words', [
   ('Forbidden Words', 'Explain the word without the forbidden ones.'),
   ('Letter Rush', 'Say something in the category with that letter.'),
   ('Wordsmithing', 'Make words from loose letters.'),
   ('Guess the Word', 'Uncover the word letter by letter.'),
  ]),
  ('num', 'Numbers', [
   ('Mental Math', 'Mental arithmetic.'),
   ('Guess the Number', 'Higher or lower.'),
   ('Reach the Number', 'Combine numbers to hit the target.'),
  ]),
  ('act', 'Act and guess', [
   ('Charades', 'Act it out without talking.'),
   ('The Clueless One', "Find who doesn't know the word."),
   ('What Would They Pick?', 'Guess what each player would choose.'),
   ('Codeburst', 'Find the secret code with color clues.'),
   ('Act Casual at the Table', 'Secret missions: don’t get caught.'),
  ]),
  ('mem', 'Memory games', [
   ('Glow Path', 'Remember the squares that light up.'),
   ('Spot the Change', 'Look closely, then find what changed.'),
   ('Find the Pairs', 'Flip two cards and find the matching pairs.'),
  ]),
  ('talk', 'Chat and get to know each other', [
   ('Would You Rather?', 'Dilemmas to talk about.'),
   ('Get to Know You', 'Questions for the dinner table.'),
   ('Story Chain', 'A story with random words.'),
   ('Point on Three', 'Who at the table…? Point together.'),
  ]),
 ],
 'fr': [
  ('know', 'Culture générale', [
   ('Quiz', 'Questions par catégories.'),
   ('Drapeaux', 'Devine le pays ou la capitale.'),
   ("Roue de l'alphabet", 'Une définition par lettre.'),
   ('Vrai ou farfelu\xa0?', 'Touche la réponse logique, vite\xa0!'),
   ('Tu t’arrêtes\xa0?', 'Risque ou mets à l’abri.'),
  ]),
  ('word', 'Mots', [
   ('Mots interdits', 'Fais deviner sans dire les mots interdits.'),
   ('Lettre éclair', 'Dis un mot de la catégorie avec cette lettre.'),
   ('Motine', 'Forme des mots avec des lettres.'),
   ('Devine le mot', 'Découvre le mot lettre par lettre.'),
  ]),
  ('num', 'Nombres', [
   ('Calcul mental', 'Calculs de tête.'),
   ('Devine le nombre', 'Plus grand ou plus petit.'),
   ('Atteins le nombre', 'Combine les nombres pour toucher la cible.'),
  ]),
  ('act', 'Mimer et deviner', [
   ('Mime', 'Fais deviner sans parler.'),
   ('Le Distrait', 'Trouve qui ne connaît pas le mot.'),
   ('Devine son choix', 'Devine ce que chacun choisirait.'),
   ('Le code caché', 'Trouve le code secret grâce aux couleurs.'),
   ('À table, fais comme si\xa0!', 'Des missions secrètes, sans te faire repérer.'),
  ]),
  ('mem', 'Mémoire', [
   ('Piste lumineuse', 'Retiens les cases qui s’allument.'),
   ('Œil de lynx', 'Trouve ce qui a changé.'),
   ('Chasse aux paires', 'Retourne deux cartes et trouve les paires.'),
  ]),
  ('talk', 'Discuter et mieux se connaître', [
   ('Tu préfères\xa0?', 'Des dilemmes pour discuter.'),
   ('Faisons connaissance', 'Des questions pour parler à table.'),
   ('Histoire à la chaîne', 'Une histoire avec des mots au hasard.'),
   ('Pointez à trois', 'Qui, autour de la table…\xa0? Pointez ensemble.'),
  ]),
 ],
 'de': [
  ('know', 'Wissen', [
   ('Quiz', 'Fragen nach Kategorien.'),
   ('Flaggen', 'Errate das Land oder die Hauptstadt.'),
   ('Buchstabenrad', 'Eine Erklärung für jeden Buchstaben.'),
   ('Echt oder Quatsch?', 'Tippe schnell die sinnvolle Antwort!'),
   ('Stopp oder weiter?', 'Riskieren oder rechtzeitig aufhören.'),
  ]),
  ('word', 'Wörter', [
   ('Verbotene Wörter', 'Erkläre das Wort ohne die verbotenen Wörter.'),
   ('Buchstabenblitz', 'Sag etwas aus der Kategorie mit diesem Buchstaben.'),
   ('Wörteln', 'Bilde Wörter aus Buchstaben.'),
   ('Wörterraten', 'Decke das Wort Buchstabe für Buchstabe auf.'),
  ]),
  ('num', 'Zahlen', [
   ('Kopfrechnen', 'Rechnen im Kopf.'),
   ('Zahlenraten', 'Größer oder kleiner.'),
   ('Triff die Zahl', 'Kombiniere Zahlen bis zum Ziel.'),
  ]),
  ('act', 'Darstellen und raten', [
   ('Pantomime', 'Stell es ohne Worte dar.'),
   ('Der Ahnungslose', 'Finde, wer das Wort nicht kennt.'),
   ('Rate die Wahl', 'Errate, was jeder wählen würde.'),
   ('Code-Detektiv', 'Finde den Geheimcode mit Farbhinweisen.'),
   ('Unauffällig am Tisch', 'Geheime Missionen – lass dich nicht erwischen.'),
  ]),
  ('mem', 'Gedächtnis', [
   ('Lichtspur', 'Merk dir die Felder, die aufleuchten.'),
   ('Scharfer Blick', 'Finde, was sich verändert hat.'),
   ('Paare finden', 'Deck zwei Karten auf und finde die Paare.'),
  ]),
  ('talk', 'Plaudern und kennenlernen', [
   ('Was wäre dir lieber?', 'Zwickmühlen zum Reden.'),
   ('Kennenlernen', 'Fragen für den Esstisch.'),
   ('Kettengeschichte', 'Eine Geschichte mit Zufallswörtern.'),
   ('Auf drei zeigen', 'Wer am Tisch …? Zeigt alle zugleich.'),
  ]),
 ],
 'pt': [
  ('know', 'Saber coisas', [
   ('Perguntas', 'Perguntas por categorias.'),
   ('Bandeiras', 'Adivinha o país ou a capital.'),
   ('Abecedário', 'Uma definição para cada letra.'),
   ('Verdade ou disparate?', 'Toca na resposta lógica, depressa!'),
   ('Paras ou arriscas?', 'Arrisca ou guarda a tempo.'),
  ]),
  ('word', 'Palavras', [
   ('Palavra proibida', 'Explica a palavra sem dizer as proibidas.'),
   ('Letra a voar', 'Diz algo da categoria com essa letra.'),
   ('Palavreia', 'Forma palavras com letras soltas.'),
   ('Adivinha a palavra', 'Descobre a palavra letra a letra.'),
  ]),
  ('num', 'Números', [
   ('Cálculo', 'Cálculo mental.'),
   ('Adivinha o número', 'Mais alto ou mais baixo.'),
   ('Chega ao número', 'Combina números até chegar ao objetivo.'),
  ]),
  ('act', 'Representar e adivinhar', [
   ('Mímica', 'Representa sem falar.'),
   ('O distraído', 'Descobre quem não sabe a palavra.'),
   ('O que escolheria?', 'Adivinha o que cada um escolheria.'),
   ('Decifra o código', 'Descobre o código secreto com pistas de cores.'),
   ('Disfarça à mesa', 'Missões secretas sem te apanharem.'),
  ]),
  ('mem', 'Memória', [
   ('Rasto de luz', 'Lembra-te das casas que se acendem.'),
   ('Olho de lince', 'Descobre o que mudou.'),
   ('Caça aos pares', 'Vira duas cartas e encontra os pares.'),
  ]),
  ('talk', 'Conversar e conhecermo-nos', [
   ('O que preferes?', 'Dilemas para conversar.'),
   ('Conhecermo-nos', 'Perguntas para conversar à mesa.'),
   ('História encadeada', 'Uma história com palavras ao acaso.'),
   ('Aponta ao três', 'Quem da mesa…? Apontem ao mesmo tempo.'),
  ]),
 ],
}

TITLE = {'es': 'Juegos para jugar en familia con un solo móvil | Rondalia', 'en': 'Family party games on one phone, no ads | Rondalia',
         'fr': 'Jeux en famille avec un seul téléphone, sans pub | Rondalia', 'de': 'Spiele für die Familie auf einem Handy, ohne Werbung | Rondalia',
         'pt': 'Jogos em família num só telemóvel, sem anúncios | Rondalia'}
DESC = {'es': '24 juegos para la sobremesa, en familia o con amigos, con un solo móvil: sin internet, sin anuncios y sin cuentas. Para Android, iPhone y iPad.',
        'en': '24 games for family and friends on one phone: no internet, no ads, no accounts. For Android, iPhone and iPad.',
        'fr': '24 jeux en famille ou entre amis avec un seul téléphone : sans internet, sans pub, sans compte. Pour Android, iPhone et iPad.',
        'de': '24 Spiele für Familie und Freunde auf einem Handy: ohne Internet, ohne Werbung, ohne Konto. Für Android, iPhone und iPad.',
        'pt': '24 jogos para a família e os amigos num só telemóvel: sem internet, sem anúncios e sem contas. Para Android, iPhone e iPad.'}
H1 = {'es': '24 juegos para jugar en familia o con amigos con un solo móvil', 'en': '24 games for family and friends on just one phone',
      'fr': '24 jeux en famille ou entre amis avec un seul téléphone', 'de': '24 Spiele für Familie und Freunde auf nur einem Handy',
      'pt': '24 jogos para a família e os amigos num só telemóvel'}
FACTS = {'es': ['24 juegos', '1 móvil o tableta', 'Sin internet', 'Sin anuncios ni suscripciones', 'Sin cuentas ni datos personales', '4 niveles', '5 idiomas', 'Android, iPhone y iPad'],
         'en': ['24 games', '1 phone or tablet', 'No internet', 'No ads, no subscriptions', 'No accounts, no personal data', '4 levels', '5 languages', 'Android, iPhone and iPad'],
         'fr': ['24 jeux', '1 téléphone ou tablette', 'Sans internet', 'Sans pub ni abonnement', 'Sans compte ni données personnelles', '4 niveaux', '5 langues', 'Android, iPhone et iPad'],
         'de': ['24 Spiele', '1 Handy oder Tablet', 'Ohne Internet', 'Ohne Werbung und Abo', 'Ohne Konto und persönliche Daten', '4 Stufen', '5 Sprachen', 'Android, iPhone und iPad'],
         'pt': ['24 jogos', '1 telemóvel ou tablet', 'Sem internet', 'Sem anúncios nem subscrições', 'Sem contas nem dados pessoais', '4 níveis', '5 idiomas', 'Android, iPhone e iPad']}
HEAD = {'es': ('Los 24 juegos', 'Preguntas frecuentes'), 'en': ('The 24 games', 'Frequently asked questions'), 'fr': ('Les 24 jeux', 'Questions fréquentes'),
        'de': ('Die 24 Spiele', 'Häufige Fragen'), 'pt': ('Os 24 jogos', 'Perguntas frequentes')}
# Grupo de charla: se avisa de que no puntúa, como en la portada
NOPTS = {'es': ' · sin puntos', 'en': ' · no points', 'fr': ' · sans points', 'de': ' · ohne Punkte', 'pt': ' · sem pontos'}
ICO = {'know': '🧠', 'word': '🔤', 'num': '🔢', 'act': '🎭', 'mem': '👀', 'talk': '💬'}
FAQ = {
 'es': [('¿A qué podemos jugar en familia con un solo móvil?', 'Rondalia reúne 24 juegos: preguntas, mímica, palabras prohibidas, misiones secretas, memoria y charla. El móvil se pasa de mano en mano.'),
        ('¿Funciona sin internet?', 'Sí. Todo va dentro de la app: en el coche, en el avión o en el pueblo sin cobertura.'),
        ('¿Tiene anuncios o suscripción?', 'No. Sin anuncios, sin suscripciones y sin cuentas. No recoge datos personales.'),
        ('¿Sirve para niños y abuelos a la vez?', 'Sí. Cada jugador tiene su nivel, del 1 al 4, en la misma partida.'),
        ('¿Cuántos pueden jugar?', 'Desde una persona a solas hasta un grupo grande: todos contra todos, todos juntos o por equipos.')],
 'en': [('What can we play as a family with one phone?', 'Rondalia has 24 games: trivia, charades, forbidden words, secret missions, memory and conversation. You pass the phone around.'),
        ('Does it work without internet?', 'Yes. Everything is built into the app: in the car, on a plane or with no signal.'),
        ('Are there ads or a subscription?', 'No. No ads, no subscriptions, no accounts, and no personal data collected.'),
        ('Can kids and grandparents play together?', 'Yes. Each player has their own level, from 1 to 4, in the same game.'),
        ('How many people can play?', 'From one person on their own to a big group: free-for-all, all together or in teams.')],
 'fr': [('À quoi jouer en famille avec un seul téléphone ?', 'Rondalia réunit 24 jeux : quiz, mimes, mots interdits, missions secrètes, mémoire et discussion. Le téléphone passe de main en main.'),
        ('Ça marche sans internet ?', 'Oui. Tout est dans l’appli : en voiture, en avion ou sans réseau.'),
        ('Y a-t-il de la pub ou un abonnement ?', 'Non. Ni publicité, ni abonnement, ni compte, et aucune collecte de données personnelles.'),
        ('Enfants et grands-parents peuvent-ils jouer ensemble ?', 'Oui. Chaque joueur a son niveau, de 1 à 4, dans la même partie.'),
        ('À combien peut-on jouer ?', 'De une personne seule à un grand groupe : chacun pour soi, tous ensemble ou en équipes.')],
 'de': [('Was kann die Familie mit nur einem Handy spielen?', 'Rondalia bietet 24 Spiele: Quiz, Pantomime, verbotene Wörter, geheime Missionen, Gedächtnis und Gesprächsspiele. Das Handy geht von Hand zu Hand.'),
        ('Funktioniert das ohne Internet?', 'Ja. Alles steckt in der App: im Auto, im Flugzeug oder im Funkloch.'),
        ('Gibt es Werbung oder ein Abo?', 'Nein. Keine Werbung, kein Abo, kein Konto und keine Erhebung persönlicher Daten.'),
        ('Können Kinder und Großeltern zusammen spielen?', 'Ja. Jeder hat seine eigene Stufe von 1 bis 4, in derselben Runde.'),
        ('Wie viele können mitspielen?', 'Von einer Person allein bis zur großen Gruppe: jeder gegen jeden, alle zusammen oder in Teams.')],
 'pt': [('O que jogar em família com um só telemóvel?', 'A Rondalia junta 24 jogos: perguntas, mímica, palavras proibidas, missões secretas, memória e conversa. O telemóvel passa de mão em mão.'),
        ('Funciona sem internet?', 'Sim. Está tudo dentro da app: no carro, no avião ou sem rede.'),
        ('Tem anúncios ou subscrição?', 'Não. Sem anúncios, sem subscrições, sem contas e sem recolha de dados pessoais.'),
        ('Dá para crianças e avós jogarem juntos?', 'Sim. Cada jogador tem o seu nível, do 1 ao 4, na mesma partida.'),
        ('Quantos podem jogar?', 'Desde uma pessoa sozinha até um grupo grande: todos contra todos, todos juntos ou por equipas.')],
}
APP_ID = '6829351479'
CC = {'es': 'es', 'en': 'us', 'fr': 'fr', 'de': 'de', 'pt': 'pt'}
GHL = {'es': 'es', 'en': 'en', 'fr': 'fr', 'de': 'de', 'pt': 'pt-PT'}


def links(lg):
    return (f'https://play.google.com/store/apps/details?id=com.mjcstudio.rondalia&hl={GHL[lg]}', f'https://apps.apple.com/{CC[lg]}/app/id{APP_ID}')


def cta(lg, cls='cta dl'):
    gp, ap = links(lg)
    b = STORE[lg]
    return (f'<div class="{cls}"><a class="btn r" href="{gp.replace("&", "&amp;")}" rel="noopener">{b["gp"]}</a>'
            f'<a class="btn r" href="{ap}" rel="noopener">{b["b"]}</a></div>')


def body(lg):
    groups = ''.join(f'<h3>{ICO[k]} {t}{NOPTS[lg] if k == "talk" else ""}</h3><ul class="glist">' + ''.join(f'<li><strong>{n}</strong>: {h}</li>' for n, h in items) + '</ul>'
                     for k, t, items in GAMES[lg])
    faq = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ[lg])
    t = T[lg]
    shots = ''.join(f'<img src="img/{a}-{lg}.jpg" alt="{alt}" loading="lazy" width="270" height="436">'
                    for a, alt in (('ron-inicio', t['r_a1']), ('ron-cuantos', t['r_aq']), ('ron-verdad', t['r_a3']), ('ron-ojo', t['r_a2'])))
    return f'''<section class="rpage">
<div class="apphead"><img src="img/rondalia.png" alt="" width="72" height="72"><p class="rname">Rondalia</p></div>
<h1>{H1[lg]}</h1>
<p class="lead">{DESC[lg]}</p>
{cta(lg)}
<ul class="facts">{''.join(f'<li>{x}</li>' for x in FACTS[lg])}</ul>
<div class="shots">{shots}</div>
<h2>{HEAD[lg][0]}</h2>
{groups}
<h2>{HEAD[lg][1]}</h2>
<div class="faq">{faq}</div>
<div class="store"><h3>📱 {STORE[lg]["h"]}</h3><p>{STORE[lg]["p"]}</p>{cta(lg, "cta")}</div>
</section>'''


def jsonld(lg, url, site):
    d = {'@context': 'https://schema.org', '@type': 'MobileApplication', 'name': 'Rondalia', 'description': DESC[lg], 'url': url,
         'operatingSystem': 'Android, iOS', 'applicationCategory': 'GameApplication', 'inLanguage': ['es', 'en', 'fr', 'de', 'pt'],
         'image': site + '/img/rondalia.png', 'installUrl': list(links(lg)),
         'publisher': {'@type': 'Organization', 'name': 'MJCStudio', 'url': site + '/'}}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>\n'

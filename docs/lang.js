/* 18/12/2026: una dirección por idioma (/, /en/, /fr/, /de/, /pt/).
   - El selector son enlaces reales; al tocarlo se recuerda la elección (única cosa que se guarda: "mjc-lang-sel").
   - Aviso discreto si el idioma elegido (o, si no hay elección, el del navegador) es otro de los 5; con el navegador en un
     idioma que no es de los 5 (italiano, japonés…), se sugiere el inglés. Nunca redirige solo.
   - La redirección de enlaces antiguos (?lang=xx) y de la elección guardada en la portada va en el <head> de las páginas en español. */
(function () {
  var K = 'mjc-lang-sel', L = ['es', 'en', 'fr', 'de', 'pt'], d = document;
  var P = (d.documentElement.getAttribute('lang') || 'es').slice(0, 2);
  function put(l) { try { localStorage.setItem(K, l) } catch (e) {} }
  function get() { try { return localStorage.getItem(K) } catch (e) { return null } }
  try { localStorage.removeItem('mjc-lang') } catch (e) {} // la web anterior guardaba aquí el idioma del navegador, sin elegirlo
  d.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('[data-set]') : null;
    if (a) put(a.getAttribute('data-set'));
  });

  var s = get(), pref = s;
  if (L.indexOf(pref) < 0) {
    pref = ((navigator.languages && navigator.languages[0]) || navigator.language || '').slice(0, 2).toLowerCase();
    if (pref === 'ca' || pref === 'gl' || pref === 'eu') pref = 'es';
    else if (pref && L.indexOf(pref) < 0) pref = 'en'; // 18/12/2026 (Carlos): otros idiomas, se les sugiere el inglés
  }
  if (L.indexOf(pref) < 0 || pref === P) return;
  var alt = d.querySelector('link[rel="alternate"][hreflang="' + pref + '"]'), main = d.querySelector('main');
  if (!alt || !main) return;

  var N = {
    es: { es: 'español', en: 'inglés', fr: 'francés', de: 'alemán', pt: 'portugués' },
    en: { es: 'Spanish', en: 'English', fr: 'French', de: 'German', pt: 'Portuguese' },
    fr: { es: 'espagnol', en: 'anglais', fr: 'français', de: 'allemand', pt: 'portugais' },
    de: { es: 'Spanisch', en: 'Englisch', fr: 'Französisch', de: 'Deutsch', pt: 'Portugiesisch' },
    pt: { es: 'espanhol', en: 'inglês', fr: 'francês', de: 'alemão', pt: 'português' }
  };
  var T = {
    es: ['Esta página también está en español.', 'Ver en español', 'Seguir en '],
    en: ['This page is also available in English.', 'View in English', 'Stay in '],
    fr: ['Cette page existe aussi en français.', 'Voir en français', 'Rester en '],
    de: ['Diese Seite gibt es auch auf Deutsch.', 'Auf Deutsch ansehen', 'Auf %s bleiben'],
    pt: ['Esta página também está em português.', 'Ver em português', 'Continuar em ']
  }[pref];
  var stay = T[2].indexOf('%s') >= 0 ? T[2].replace('%s', N[pref][P]) : T[2] + N[pref][P];

  var box = d.createElement('aside'), p = d.createElement('p'), go = d.createElement('a'), st = d.createElement('button');
  box.className = 'lnote'; box.setAttribute('lang', pref === 'pt' ? 'pt-PT' : pref); box.setAttribute('aria-label', T[0]);
  p.textContent = '🌐 ' + T[0];
  go.href = alt.getAttribute('href').replace(/^https?:\/\/[^\/]+/, '') + (location.hash || ''); go.className = 'go'; go.setAttribute('hreflang', pref);
  go.setAttribute('data-set', pref); go.textContent = T[1];
  st.type = 'button'; st.className = 'stay'; st.setAttribute('data-set', P); st.textContent = stay;
  st.addEventListener('click', function () { box.parentNode && box.parentNode.removeChild(box) });
  var w = d.createElement('div'); w.className = 'lbtns'; w.appendChild(go); w.appendChild(st);
  box.appendChild(p); box.appendChild(w);
  main.parentNode.insertBefore(box, main);
})();

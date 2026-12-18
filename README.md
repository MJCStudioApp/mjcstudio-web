# mjcstudio.com

Web de MJCStudio (Rondalia y Lexpedition), publicada con GitHub Pages desde la carpeta `docs/`.

- `gen.py` + `home_mk.py`: generan las páginas en 5 idiomas (`python3 gen.py`), **una dirección por idioma** (18/12/2026):
  - es (x-default): `/`, `/privacidad/`, `/soporte/`
  - en: `/en/`, `/en/privacy/`, `/en/support/` · fr: `/fr/`, `/fr/confidentialite/`, `/fr/assistance/`
  - de: `/de/`, `/de/datenschutz/`, `/de/support/` · pt: `/pt/`, `/pt/privacidade/`, `/pt/apoio/`
  - Enlaces antiguos: `?lang=xx` (en cualquier página en español) lleva a la del idioma; `/privacy`, `/privacy-policy`, `/support` y `/contact` llevan a la página en español (o a la del idioma con `?lang=xx`). Las páginas de `/en/`, `/fr/`, `/de/` y `/pt/` nunca redirigen.
  - `docs/lang.js`: el selector recuerda la elección (`mjc-lang-sel`, lo único que se guarda) y muestra un aviso discreto de idioma, sin redirigir (con el navegador en un idioma que no es de los 5, sugiere el inglés).
- `docs/`: la web publicada (`img/`, `sitemap.xml` con `hreflang`, `robots.txt`).
- `tools/prueba_idiomas.py`: prueba completa (anchos, idiomas, hreflang, canonical, redirecciones, aviso); ver su cabecera.
- `docs/CNAME`: dominio propio `mjcstudio.com`.

DNS en IONOS (el correo con ImprovMX no se toca):
- A `@` → 185.199.108.153 · 185.199.109.153 · 185.199.110.153 · 185.199.111.153
- CNAME `www` → mjcstudioapp.github.io

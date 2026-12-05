"""Genera site/index.html (inglés) y site/es/index.html (español) desde scripts/landing-fuente.html."""
import re, os
raiz = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(raiz, 'landing-fuente.html')).read()
def solo(txt, quita):
    return re.sub(rf'<(span|tspan) class="{quita}">[^<]*</\1>', '', txt)
en = solo(t, 'es')
es = solo(t, 'en').replace('<html lang="en" data-lang="en">', '<html lang="es" data-lang="es">')
for a, b in [('Tino: your personal agent</title>', 'Tino: tu agente personal</title>'),
             ('content="Tino is a personal agent that works 24/7 on your goals. It remembers, watches and prepares your day. You decide."', 'content="Tino es un agente personal que trabaja 24/7 por tus metas. Recuerda, vigila y prepara tu día. Tú decides."'),
             ('content="Tino: your personal agent"', 'content="Tino: tu agente personal"'),
             ('content="A persistent personal agent that never forgets your goals. It works 24/7 and you decide."', 'content="Un agente personal persistente que no olvida tus metas. Trabaja 24/7 y tú decides."'),
             ('href="fonts/', 'href="../fonts/'), ('href="favicon.svg', 'href="../favicon.svg'), ('href="estilo.css', 'href="../estilo.css'),
             ('href="./" hreflang="en" lang="en" data-l="en" aria-current="page"', 'href="../" hreflang="en" lang="en" data-l="en"'),
             ('href="es/" hreflang="es" lang="es" data-l="es"', 'href="./" hreflang="es" lang="es" data-l="es" aria-current="page"')]:
    assert a in es, a
    es = es.replace(a, b)
sitio = os.path.join(raiz, '..', 'site')
open(os.path.join(sitio, 'index.html'), 'w').write(en)
os.makedirs(os.path.join(sitio, 'es'), exist_ok=True)
open(os.path.join(sitio, 'es', 'index.html'), 'w').write(es)

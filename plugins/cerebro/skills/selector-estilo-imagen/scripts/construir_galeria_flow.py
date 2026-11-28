#!/usr/bin/env python3
"""Construye galeria-flow.html: una sola página con todos los estilos para Google Flow y Nano Banana.

Pestañas: Imagen (selector-estilo-imagen), Flyer (selector-flyer) y Video (galería de selector-animacion).
Uso: python3 -I scripts/construir_galeria_flow.py   (gratis; corre antes los construir_galeria.py de cada skill)
"""
import importlib.util
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = RAIZ.parent


def modulo(ruta):
    spec = importlib.util.spec_from_file_location(ruta.parent.parent.name.replace("-", "_"), ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def partes(skill):
    m = modulo(SKILLS / skill / "scripts" / "construir_galeria.py")
    datos = json.loads((SKILLS / skill / "estilos.json").read_text(encoding="utf-8"))
    pagina = m.galeria(datos)
    estilo = re.search(r"<style>(.*?)</style>", pagina, re.S).group(1)
    cuerpo = pagina[pagina.index('<div class="barra">'):pagina.index("<footer>")]
    pie = pagina[pagina.index("<footer>") + 8:pagina.index("</footer>")]
    if skill != RAIZ.name:
        cuerpo = cuerpo.replace('src="muestras/', f'src="../{skill}/muestras/')
    return estilo, cuerpo, pie, len(datos["estilos"])


def main():
    estilo, imagen, pie_imagen, n_imagen = partes("selector-estilo-imagen")
    _, flyer, pie_flyer, n_flyer = partes("selector-flyer")
    extra = """
  .pestanas { max-width: 1240px; margin: 0 auto; padding: 0 16px; display: flex; gap: 8px; flex-wrap: wrap; }
  .pestana { font: inherit; font-size: 15px; font-weight: 600; border: 1px solid var(--borde); background: var(--tarjeta);
    color: var(--texto); border-radius: 10px; padding: 8px 14px; cursor: pointer; }
  .pestana[aria-selected="true"] { background: var(--texto); color: var(--fondo); border-color: var(--texto); }
  .panel { padding-top: 8px; }
  .barra input[type=search] { font: inherit; font-size: 14px; padding: 6px 12px; border-radius: 999px; border: 1px solid var(--borde);
    background: var(--tarjeta); color: var(--texto); min-width: 0; flex: 1 1 160px; max-width: 260px; }
  .panel footer { padding-top: 20px; }
  .video { width: 100%; height: 80vh; border: 1px solid var(--borde); border-radius: 14px; background: var(--tarjeta); }
"""
    html = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Estilos para Google Flow</title>
<style>{estilo}{extra}</style>
</head>
<body>
<header>
  <h1>Estilos para Google Flow y Nano Banana</h1>
  <p>Todos los estilos en un solo lugar: {n_imagen} de imagen, {n_flyer} de flyer y los de video. Cada tarjeta trae su ejemplo, para qué sirve y el prompt base, que sirve igual en Google Flow y en la API de Gemini (Nano Banana). Elige uno y díselo a Claude por su nombre o su código.</p>
</header>
<div class="pestanas" role="tablist">
  <button type="button" class="pestana" role="tab" data-panel="imagen" aria-selected="true">Imagen · {n_imagen}</button>
  <button type="button" class="pestana" role="tab" data-panel="flyer" aria-selected="false">Flyer · {n_flyer}</button>
  <button type="button" class="pestana" role="tab" data-panel="video" aria-selected="false">Video</button>
</div>
<div class="panel" id="imagen" role="tabpanel">{imagen}<footer>{pie_imagen}</footer></div>
<div class="panel oculto" id="flyer" role="tabpanel">{flyer}<footer>{pie_flyer}</footer></div>
<div class="panel oculto" id="video" role="tabpanel">
  <section><p class="nota">Estilos de animación con código y de video con IA desde una imagen (galería de <code>selector-animacion</code>). <a href="../selector-animacion/galeria.html" target="_blank">Abrir en otra pestaña</a>.</p>
  <iframe class="video" src="../selector-animacion/galeria.html" title="Estilos de animación y video" loading="lazy"></iframe></section>
</div>
<div id="aviso" role="status"></div>
<script>
  const aviso = document.getElementById('aviso');
  function avisar(t) {{ aviso.textContent = t; aviso.classList.add('ver'); clearTimeout(avisar.t); avisar.t = setTimeout(() => aviso.classList.remove('ver'), 2600); }}
  async function copiar(t) {{ try {{ await navigator.clipboard.writeText(t); return true; }} catch (e) {{ return false; }} }}
  document.querySelectorAll('.copiar').forEach(b => b.addEventListener('click', async () => {{
    avisar(await copiar(b.dataset.texto) ? 'Prompt copiado' : 'Selecciona el texto y cópialo a mano');
  }}));
  document.querySelectorAll('.elegir').forEach(b => b.addEventListener('click', async () => {{
    const a = b.closest('article');
    document.querySelectorAll('article.elegido').forEach(x => x.classList.remove('elegido'));
    a.classList.add('elegido');
    const frase = `Usa el estilo ${{a.dataset.id}} ${{a.dataset.nombre}}`;
    avisar(await copiar(frase) ? `Copiado: «${{frase}}». Pégalo en el chat con Claude.` : `Dile a Claude: «${{frase}}»`);
  }}));
  document.querySelectorAll('.panel').forEach(panel => {{
    const buscar = panel.querySelector('#buscar');
    if (!buscar) return;
    buscar.removeAttribute('id');
    let familia = 'todas';
    function filtrar() {{
      const q = buscar.value.trim().toLowerCase();
      panel.querySelectorAll('section[data-familia]').forEach(s => {{
        let visibles = 0;
        s.querySelectorAll('article').forEach(a => {{
          const ok = (familia === 'todas' || a.dataset.familia === familia) && (!q || a.textContent.toLowerCase().includes(q));
          a.classList.toggle('oculto', !ok); if (ok) visibles++;
        }});
        s.classList.toggle('oculto', visibles === 0);
      }});
    }}
    panel.querySelectorAll('.filtro').forEach(b => b.addEventListener('click', () => {{
      panel.querySelectorAll('.filtro').forEach(x => x.classList.remove('activo'));
      b.classList.add('activo'); familia = b.dataset.f; filtrar();
    }}));
    buscar.addEventListener('input', filtrar);
  }});
  function mostrar(id) {{
    if (!document.getElementById(id)) id = 'imagen';
    document.querySelectorAll('.panel').forEach(p => p.classList.toggle('oculto', p.id !== id));
    document.querySelectorAll('.pestana').forEach(t => t.setAttribute('aria-selected', t.dataset.panel === id));
  }}
  document.querySelectorAll('.pestana').forEach(t => t.addEventListener('click', () => {{ mostrar(t.dataset.panel); history.replaceState(null, '', '#' + t.dataset.panel); }}));
  mostrar(location.hash.slice(1));
  window.addEventListener('hashchange', () => mostrar(location.hash.slice(1)));
</script>
</body>
</html>
"""
    (RAIZ / "galeria-flow.html").write_text(html, encoding="utf-8")
    # Atajo para abrir directo en la pestaña Flyer: `open` del Mac descarta el #fragmento de una ruta.
    (RAIZ / "galeria-flow-flyer.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>Estilos para Google Flow</title>'
        '<meta http-equiv="refresh" content="0; url=galeria-flow.html#flyer">'
        '<a href="galeria-flow.html#flyer">Abrir la galería en la pestaña Flyer</a>\n',
        encoding="utf-8",
    )
    print(f"galeria-flow.html lista: {n_imagen} de imagen, {n_flyer} de flyer y video")


if __name__ == "__main__":
    main()

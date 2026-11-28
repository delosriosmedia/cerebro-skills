#!/usr/bin/env python3
"""Construye galeria.html y la ficha de la biblioteca de prompts desde estilos.json.

Uso: python3 -I scripts/construir_galeria.py
Gratis: solo lee estilos.json y las muestras que ya existen.
"""
import html
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BIBLIOTECA = RAIZ.parent / "prompts" / "biblioteca" / "imagen-estilos-google-flow.md"


def cargar():
    return json.loads((RAIZ / "estilos.json").read_text(encoding="utf-8"))


def muestra_de(estilo):
    for ext in ("jpg", "png", "webp"):
        ruta = RAIZ / "muestras" / f"{estilo['id']}.{ext}"
        if ruta.exists():
            return f"muestras/{ruta.name}"
    return None


def pedido(estilo):
    return f"Imagen en estilo {estilo['nombre']}: <tu escena>"


def tarjeta(e):
    src = muestra_de(e)
    if src:
        media = f'<img loading="lazy" src="{src}" alt="Ejemplo del estilo {html.escape(e["nombre"])}">'
    else:
        media = '<div class="vacio">Ejemplo pendiente</div>'
    video = f' · también en video ({e["video"]})' if e.get("video") else ""
    return f"""
<article data-familia="{e['familia']}" data-id="{e['id']}" data-nombre="{html.escape(e['nombre'])}">
  <div class="media">{media}</div>
  <div class="cuerpo">
    <span class="num">{e['id']}{video}</span>
    <h2>{html.escape(e['nombre'])}</h2>
    <p class="produce">{html.escape(e['que_se_ve'])}</p>
    <p class="ideal">Sirve para: {html.escape(e['ideal'])}</p>
    <details><summary>Prompt base</summary><pre>{html.escape(e['prompt'])}</pre>
      <button type="button" class="copiar" data-texto="{html.escape(e['prompt'], quote=True)}">Copiar prompt</button></details>
    <p class="pedido">Pídelo así: «{html.escape(pedido(e))}»</p>
    <button type="button" class="elegir">Elegir este estilo</button>
  </div>
</article>"""


def galeria(datos):
    familias = datos["familias"]
    filtros = '<button type="button" class="filtro activo" data-f="todas">Todas</button>' + "".join(
        f'<button type="button" class="filtro" data-f="{f["id"]}">{html.escape(f["titulo"])}</button>' for f in familias
    )
    secciones = []
    for f in familias:
        tarjetas = "".join(tarjeta(e) for e in datos["estilos"] if e["familia"] == f["id"])
        secciones.append(
            f'<section data-familia="{f["id"]}"><h3>{html.escape(f["titulo"])}</h3>'
            f'<p class="nota">{html.escape(f["texto"])}</p><div class="rejilla">{tarjetas}</div></section>'
        )
    m = datos["muestra"]
    total = len(datos["estilos"])
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Estilos de imagen</title>
<style>
  :root {{
    --fondo: #f6f5f2; --tarjeta: #ffffff; --texto: #1c1b19; --suave: #5f5d58;
    --borde: #e3e0d9; --acento: #b45309; --etiqueta: #fdf3e7; --media: #e9e6df; --codigo: #f1efe9;
  }}
  @media (prefers-color-scheme: dark) {{
    :root {{
      --fondo: #141414; --tarjeta: #1e1e1e; --texto: #f1f0ec; --suave: #a9a7a1;
      --borde: #2e2e2e; --acento: #f0a35e; --etiqueta: #2f2416; --media: #111; --codigo: #171717;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--fondo); color: var(--texto);
    font: 16px/1.5 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
  header, section, footer {{ max-width: 1240px; margin: 0 auto; padding: 0 16px; }}
  header {{ padding-top: 32px; }}
  h1 {{ margin: 0 0 6px; font-size: 28px; letter-spacing: -0.01em; }}
  header p {{ margin: 0 0 12px; color: var(--suave); max-width: 72ch; }}
  .barra {{ position: sticky; top: 0; z-index: 2; background: var(--fondo); padding: 10px 16px;
    max-width: 1240px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
  .filtro, .copiar, .elegir {{ font: inherit; font-size: 14px; border: 1px solid var(--borde); background: var(--tarjeta);
    color: var(--texto); border-radius: 999px; padding: 6px 12px; cursor: pointer; }}
  .filtro.activo {{ background: var(--acento); color: #fff; border-color: var(--acento); }}
  #buscar {{ font: inherit; font-size: 14px; padding: 6px 12px; border-radius: 999px; border: 1px solid var(--borde);
    background: var(--tarjeta); color: var(--texto); min-width: 0; flex: 1 1 160px; max-width: 260px; }}
  h3 {{ margin: 28px 0 2px; font-size: 20px; }}
  .nota {{ margin: 0 0 12px; color: var(--suave); font-size: 14px; }}
  .rejilla {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 18px; }}
  article {{ background: var(--tarjeta); border: 1px solid var(--borde); border-radius: 14px;
    overflow: hidden; display: flex; flex-direction: column; }}
  article.elegido {{ outline: 3px solid var(--acento); }}
  .media {{ aspect-ratio: 3 / 4; background: var(--media); }}
  .media img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
  .vacio {{ height: 100%; display: grid; place-items: center; color: var(--suave); font-size: 14px; }}
  .cuerpo {{ padding: 14px; display: flex; flex-direction: column; gap: 6px; flex: 1; }}
  .num {{ font-size: 12px; font-weight: 600; color: var(--acento); letter-spacing: .06em; }}
  h2 {{ margin: 0; font-size: 18px; }}
  .produce, .ideal {{ margin: 0; font-size: 14px; }}
  .ideal {{ color: var(--suave); }}
  details {{ font-size: 13px; }}
  summary {{ cursor: pointer; color: var(--acento); }}
  pre {{ white-space: pre-wrap; background: var(--codigo); border-radius: 8px; padding: 8px; margin: 6px 0;
    font: 12px/1.45 ui-monospace, SFMono-Regular, Menlo, monospace; }}
  .pedido {{ margin: auto 0 0; padding: 8px 10px; background: var(--etiqueta); border-radius: 8px; font-size: 13px; }}
  .elegir {{ border-radius: 8px; }}
  #aviso {{ position: fixed; left: 50%; bottom: 20px; transform: translateX(-50%); background: var(--texto); color: var(--fondo);
    padding: 10px 16px; border-radius: 10px; font-size: 14px; opacity: 0; transition: opacity .2s; max-width: calc(100% - 32px); }}
  #aviso.ver {{ opacity: 1; }}
  footer {{ padding: 28px 16px 40px; color: var(--suave); font-size: 14px; }}
  a {{ color: var(--acento); }}
  .oculto {{ display: none !important; }}
</style>
</head>
<body>
<header>
  <h1>Estilos de imagen para Google Flow</h1>
  <p>{total} estilos para generar imágenes con Nano Banana o Imagen en Google Flow. Desde IM-09, todos los ejemplos muestran la misma escena para comparar solo el estilo: una mujer con sombrero de paja y una taza de café junto a una bicicleta vieja, en una calle colorida de un pueblo andino colombiano. Los ocho estilos de dibujo muestran la escena de su video. Elige uno y díselo a Claude por su nombre o su código; también puedes describir otro estilo en palabras.</p>
</header>
<div class="barra">{filtros}<input id="buscar" type="search" placeholder="Buscar estilo" aria-label="Buscar estilo"></div>
{''.join(secciones)}
<footer>
  <p>Variables del prompt base: <code>{{sujeto}}</code> qué aparece, <code>{{escenario}}</code> dónde ocurre, <code>{{formato}}</code> relación de aspecto (por ejemplo 9:16 vertical) y <code>{{texto}}</code> el titular, cuando el estilo lo lleva. La ficha completa está en <code>prompts/biblioteca/imagen-estilos-google-flow.md</code>.</p>
  <p>IM-01 a IM-08 vienen de la galería de video (estilos IA-01 a IA-08, carrusel de @ai.withphil). Los demás estilos los investigó y redactó Claude el 2026-11-28.</p>
</footer>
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
  let familia = 'todas';
  const buscar = document.getElementById('buscar');
  function filtrar() {{
    const q = buscar.value.trim().toLowerCase();
    document.querySelectorAll('section[data-familia]').forEach(s => {{
      let visibles = 0;
      s.querySelectorAll('article').forEach(a => {{
        const ok = (familia === 'todas' || a.dataset.familia === familia) && (!q || a.textContent.toLowerCase().includes(q));
        a.classList.toggle('oculto', !ok); if (ok) visibles++;
      }});
      s.classList.toggle('oculto', visibles === 0);
    }});
  }}
  document.querySelectorAll('.filtro').forEach(b => b.addEventListener('click', () => {{
    document.querySelectorAll('.filtro').forEach(x => x.classList.remove('activo'));
    b.classList.add('activo'); familia = b.dataset.f; filtrar();
  }}));
  buscar.addEventListener('input', filtrar);
</script>
</body>
</html>
"""


def biblioteca(datos):
    m = datos["muestra"]
    partes = [
        "# Estilos de imagen para Google Flow",
        "",
        "## Para qué sirve",
        "",
        f"Plantillas para generar una imagen fija en {len(datos['estilos'])} estilos con Google Flow (Nano Banana o Imagen). Sirven para piezas sueltas y también como imagen de partida de los estilos de video de `selector-animacion`. La galería de `selector-estilo-imagen` muestra el resultado de cada una con la misma escena.",
        "",
        "Estado: **por probar** en Google Flow. IM-01 a IM-08 adaptan a imagen fija los prompts de video de `video-estilos-animacion-artesanal.md`; los demás los redactó Claude el 2026-11-28 con las descripciones de técnica más usadas en guías públicas de prompts de imagen.",
        "",
        "## Cómo usarlas",
        "",
        "1. **Estilo primero.** El prompt nombra la técnica en la primera frase y la repite al final; así el modelo mantiene el estilo y deja la foto realista de lado.",
        "2. **Sujeto y escenario concretos.** Una acción o pose clara y un lugar con dos o tres detalles.",
        "3. **Formato al final.** 1:1, 3:4, 9:16 o 16:9, según la pieza.",
        "4. **Varias variantes.** Pedir de 2 a 4 variantes en Flow y elegir; para una serie, pasar la imagen elegida como referencia con «same style as Image 1».",
        "5. **Texto dentro de la imagen.** Solo en los estilos que lo llevan (IM-18); para títulos largos, Nano Banana Pro escribe mejor.",
        "",
        "## Variables a reemplazar",
        "",
        "| Variable | Qué significa | Ejemplo de la galería |",
        "| --- | --- | --- |",
        f"| `{{sujeto}}` | Persona, objeto o personaje principal | {m['sujeto']} |",
        f"| `{{escenario}}` | Dónde ocurre | {m['escenario']} |",
        f"| `{{formato}}` | Relación de aspecto | {m['formato']} |",
        f"| `{{texto}}` | Titular dentro de la imagen (solo IM-18) | {m['texto']} |",
        "",
        "## Prompts",
    ]
    for f in datos["familias"]:
        partes += ["", f"### {f['titulo']}"]
        for e in datos["estilos"]:
            if e["familia"] != f["id"]:
                continue
            video = f" Versión en video: {e['video']} en `video-estilos-animacion-artesanal.md`." if e.get("video") else ""
            partes += [
                "",
                f"#### {e['id']} · {e['nombre']}",
                "",
                f"{e['que_se_ve']} Sirve para: {e['ideal'].rstrip('.').lower()}.{video}",
                "",
                "```text",
                e["prompt"],
                "```",
            ]
    partes += [
        "",
        "## Herramienta o modelo recomendado",
        "",
        "Google Flow con Nano Banana 2.1 para la mayoría; Nano Banana Pro cuando la imagen lleva texto o mucho detalle. Por API, los mismos prompts funcionan con `gemini-3.1-flash-image` y `gemini-3-pro-image`.",
        "",
        "## Fuente",
        "",
        "- IM-01 a IM-08: [@ai.withphil · 8 hand-animated cartoon styles](https://www.instagram.com/p/Df68uJLCHBX/) · Instagram · guardado el 2026-11-25.",
        "- IM-09 a IM-42: investigación de Claude a pedido de Angel, 2026-11-28.",
        "",
    ]
    return "\n".join(partes)


def main():
    datos = cargar()
    (RAIZ / "galeria.html").write_text(galeria(datos), encoding="utf-8")
    BIBLIOTECA.write_text(biblioteca(datos), encoding="utf-8")
    faltan = [e["id"] for e in datos["estilos"] if not muestra_de(e)]
    print(f"galeria.html y {BIBLIOTECA.name} listos; {len(datos['estilos'])} estilos; sin ejemplo: {len(faltan)}")


if __name__ == "__main__":
    main()

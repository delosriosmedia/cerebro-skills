---
name: selector-estilo-imagen
description: Úsala cada vez que Angel vaya a generar una imagen con Google Flow (Nano Banana o Imagen), o cuando se cargue la skill google-flow. Antes de escribir el prompt, abre la galería de 42 estilos de imagen con su ejemplo, pregunta cuál usar y completa el prompt base de ese estilo.
---

# Selector de estilos de imagen para Google Flow

Angel elige el estilo mirando el resultado. Esta skill abre una galería con 42 estilos de imagen, cada uno con un ejemplo de la misma escena, para qué sirve, su prompt base y la frase para pedirlo. Le pregunta cuál quiere y arma el prompt para Google Flow con ese estilo.

## Cuándo se activa

- El hook `hooks/selector-estilo-imagen.sh` del plugin abre la galería una vez por sesión en dos momentos:
  - Al cargar la skill `google-flow` o al usar por primera vez una herramienta del conector de Google Flow (evento PreToolUse).
  - Cuando el mensaje de Angel menciona Google Flow, Nano Banana, la API de imágenes de Gemini (por ejemplo `gemini-3-pro-image`) o Imagen 4, o pide generar una imagen con IA.
- El hook abre `galeria-flow.html`: todos los estilos en una página con tres pestañas (Imagen, Flyer y Video). El hook `selector-flyer.sh` abre la misma página en la pestaña Flyer.
- También a pedido: «muéstrame los estilos de imagen».

## Pasos

1. **Galería.** Abrir `galeria-flow.html` de esta carpeta (o `galeria.html`, solo imagen) en el navegador (`open <ruta>/galeria.html` en el Mac). El hook ya la abre la primera vez de la sesión; después, abrirla si Angel la pide. En un hilo en la nube, entregarla como archivo o artifact.
2. **Pregunta.** Con la herramienta de preguntas (AskUserQuestion), preguntar qué estilo usar. Recomendar de uno a tres según la pieza (para qué sirve cada uno está en la galería) y ofrecer «Otro estilo» para describirlo en palabras. Angel también puede pulsar «Elegir este estilo» en la galería y pegar la frase que copia.
3. **Prompt.** Tomar el prompt base del estilo en `prompts/biblioteca/imagen-estilos-google-flow.md` y reemplazar `{sujeto}`, `{escenario}`, `{formato}` y, si aplica, `{texto}` con lo que pidió Angel. Mantener la primera y la última frase del estilo tal cual.
4. **Generar.** Seguir la skill `google-flow` (modelo, variantes y descarga). Si la imagen se genera por API de pago en lugar de Flow, mostrar antes modelo, cantidad y costo estimado y esperar el sí de Angel.
5. **Serie.** Para varias imágenes en el mismo estilo, pasar la primera elegida como referencia con «same style as Image 1».
6. **Aprendizaje.** Si Angel cuenta por qué eligió o descartó un estilo, o ajusta un prompt que funcionó mejor, ofrecer guardarlo en `estilos.json` y como criterio en `prompts/criterios/prompts-imagen.md`.

## Los estilos

| Familia | Estilos |
| --- | --- |
| Dibujo y pintura a mano | IM-01 Van Gogh Oil, IM-02 Ink Wash, IM-03 Surreal Cut-Out, IM-04 Rotoscope, IM-05 Manuscript, IM-06 Comic 3D, IM-07 Needle Felt, IM-08 Colored Pencil, IM-09 Acuarela suelta, IM-10 Gouache de cuento, IM-11 Carboncillo, IM-12 Claroscuro barroco |
| Grabado e impresión | IM-13 Ukiyo-e, IM-14 Linograbado, IM-15 Risografía, IM-16 Serigrafía pop, IM-17 Póster art déco, IM-18 Póster suizo |
| Ilustración digital | IM-19 Vector plano editorial, IM-20 Línea clara, IM-21 Anime de los 90, IM-22 Pixel art 16 bits, IM-23 Sticker, IM-24 Línea de un trazo, IM-25 Synthwave |
| 3D y miniatura | IM-26 Plastilina, IM-27 Diorama isométrico, IM-28 3D cartoon, IM-29 Papel en capas, IM-30 Tilt-shift, IM-31 Cristal y cromo |
| Fotografía | IM-32 Película de 35 mm, IM-33 Fotograma de cine, IM-34 Retrato editorial, IM-35 Producto comercial, IM-36 Reportaje en blanco y negro, IM-37 Flash directo, IM-38 Doble exposición, IM-39 Neón nocturno |
| Técnico y explicativo | IM-40 Plano técnico, IM-41 Corte isométrico, IM-42 Collage mixto |

IM-01 a IM-08 son los estilos de dibujo de la galería de video (`selector-animacion`, IA-01 a IA-08): una imagen hecha aquí sirve como imagen de partida para animarla allá.

## Archivos

| Archivo | Qué es |
| --- | --- |
| `estilos.json` | Fuente única: nombre, familia, qué se ve, para qué sirve y prompt base de cada estilo, más la escena de ejemplo |
| `galeria.html` | Galería de imagen con filtro por familia, buscador, botón para copiar el prompt y botón para elegir el estilo |
| `galeria-flow.html` | Página única con todos los estilos en pestañas: Imagen, Flyer (`selector-flyer`) y Video (`selector-animacion`); `galeria-flow-flyer.html` la abre en la pestaña Flyer |
| `scripts/construir_galeria_flow.py` | Rehace `galeria-flow.html` con las galerías de imagen y flyer; correrlo después de cambiar cualquiera de las dos |
| `muestras/IM-NN.jpg` | Ejemplo de cada estilo con la misma escena |
| `scripts/construir_galeria.py` | Rehace `galeria.html` y la ficha de la biblioteca desde `estilos.json` (gratis) |
| `scripts/generar_muestras.py` | Genera los ejemplos con la API de Gemini; sin `--confirmar` solo muestra modelo, cantidad y costo |

Para sumar un estilo: agregarlo en `estilos.json`, generar su ejemplo con la aprobación de Angel (`--solo IM-NN --confirmar`) y correr `construir_galeria.py`.

## Fuente

Pedido de Angel el 2026-11-28 en el proyecto iScraper: una galería de más de 30 estilos de imagen para Google Flow, al estilo de la galería de video, que se abra sola cuando se use Google Flow. IM-01 a IM-08: [@ai.withphil · 8 hand-animated cartoon styles](https://www.instagram.com/p/Df68uJLCHBX/) · Instagram · guardado el 2026-11-25; sus muestras provisionales son cuadros de ese carrusel, con crédito a su autor.

---
name: selector-flyer
description: Úsala cuando Angel pida diseñar un flyer, volante, afiche, póster, cartel o invitación, sobre todo para generarlo con Google Flow. Abre la galería de 36 estilos de flyer con su ejemplo, pregunta cuál usar y completa el prompt base con los textos de Angel.
---

# Selector de estilos de flyer

Angel elige el diseño mirando el resultado. Esta skill abre una galería con 36 estilos de flyer y aporta el lenguaje visual; la composición y la tipografía las decide la dirección de arte de `composicion-grafica`. Cada uno trae un ejemplo con el mismo evento, para qué sirve, su prompt base y la frase para pedirlo. Le pregunta cuál quiere y arma el prompt para Google Flow con sus textos.

## Cuándo se activa

- El hook `hooks/selector-flyer.sh` del plugin abre la galería una vez por sesión cuando el mensaje habla de un flyer, volante, afiche, póster, cartel, pendón o invitación.
- Si el mismo pedido también activa `selector-estilo-imagen` (por mencionar Google Flow), manda esta skill: el flyer es la pieza y el estilo de imagen queda como acento opcional.

## Pasos

1. **Galería.** Abrir `galeria.html` de esta carpeta en el navegador (`open <ruta>/galeria.html` en el Mac). En un hilo en la nube, entregarla como archivo o artifact.
2. **Textos.** Pedir o deducir los textos: título, subtítulo, fecha, lugar y llamado a la acción. Cada uno corto. Si el usuario los escribió largos, proponer la versión corta y conservar los datos tal cual.
3. **Pregunta.** Con AskUserQuestion, preguntar qué estilo usar. Recomendar de uno a tres según el propósito (la columna «Sirve para») y ofrecer «Combinar dos» y «Otro estilo». El estilo es el lenguaje visual de la pieza: material, acabado, época y paleta.
4. **Dirección de arte.** Antes de escribir un prompt, cargar `composicion-grafica` y seguir su `references/direccion-de-arte.md`. Por cada camino: una idea propia del encargo, el recurso que integra texto e imagen, el sistema tipográfico con fuentes nombradas, el color por roles y quién pone cada letra (Flow o código). Dos caminos con la misma composición y distinto estilo cuentan como uno.
5. **Prompt.** El prompt base de `prompts/biblioteca/flyer-estilos-google-flow.md` aporta solo el acabado del estilo. La composición, la posición y el tratamiento de cada texto salen de la dirección de arte del paso 4. Nunca se manda el prompt base relleno con la lista de textos: da siempre la misma pila centrada con letra por defecto. Las palabras de letra del prompt base («brush-lettered headline», «bold serif», «chunky letters») tampoco deciden la tipografía: el titular se compone con la fuente elegida en el muestrario y se adjunta como referencia. Si el encargo pide «más gente», se resuelve con un grupo protagonista grande y la comunidad sugerida en profundidad, para que las caras se lean en el celular.
6. **Generar.** Seguir la skill `google-flow` con su conector y el modelo que elija Angel. Antes de generar, mostrar el modelo, la cantidad y los créditos de Flow, y esperar el sí de Angel si cuesta.
7. **Revisar antes de mostrar.** Leer el texto letra por letra, incluidas las tildes. Pasar la pieza por la puerta de `direccion-de-arte.md` (lo que delata IA y la rúbrica) y por `experto-color` (60-30-10). Lo que no pasa se corrige antes de enseñarlo. Para imprimir, el texto final va por código con fuentes reales, porque la imagen de Flow sirve como maqueta.

## Los estilos

| Familia | Estilos |
| --- | --- |
| Tendencias 2026 | FL-01 Collage cortado, FL-02 Zine fotocopiado, FL-03 Tipografía líquida, FL-04 Hecho a mano, FL-05 Degradado eléctrico, FL-06 Neobrutalismo, FL-07 Cromo Y2K, FL-08 Risografía, FL-09 Anti-diseño, FL-10 Groovy setentero |
| Clásicos del diseño gráfico | FL-11 Suizo, FL-12 Bauhaus, FL-13 Constructivista, FL-14 Art déco, FL-15 Art nouveau, FL-16 Psicodélico de los 60, FL-17 Pop art, FL-18 Memphis, FL-19 Minimalista, FL-20 Portada de revista |
| Por tipo de flyer | FL-21 Concierto duotono, FL-22 Fiesta de neón, FL-23 Gastronómico, FL-24 Oferta comercial, FL-25 Conferencia tech, FL-26 Infográfico, FL-27 Tipográfico puro, FL-28 Ilustración plana, FL-29 Cartel de cine, FL-30 Lujo |
| Gráfica popular y de nicho | FL-31 Cartel chicha, FL-32 Picó champetero, FL-33 Tipos de madera, FL-34 Kawaii, FL-35 Orgánico y natural, FL-36 Glitch y punk |

## Archivos

| Archivo | Qué es |
| --- | --- |
| `estilos.json` | Fuente única: nombre, familia, qué se ve, para qué sirve y prompt base de cada estilo, más el flyer de ejemplo |
| `galeria.html` | Galería con filtro por familia, buscador, botón para copiar el prompt y botón para elegir el estilo |
| `muestras/FL-NN.jpg` | Ejemplo de cada estilo con el mismo evento |
| `scripts/construir_galeria.py` | Rehace `galeria.html` y la ficha de la biblioteca desde `estilos.json` (gratis) |
| `scripts/generar_muestras.py` | Alternativa por API de Gemini; sin `--confirmar` solo muestra modelo, cantidad y costo |

## Fuente

Pedido de Angel el 2026-11-28 en el proyecto iScraper: investigar estilos, conceptos y tendencias para generar flyers. Tendencias tomadas de Creative Bloq, Vistaprint, Adobe Express y Manypixels (2026); consejos de texto de Google para Nano Banana Pro. Enlaces en `prompts/biblioteca/flyer-estilos-google-flow.md`.

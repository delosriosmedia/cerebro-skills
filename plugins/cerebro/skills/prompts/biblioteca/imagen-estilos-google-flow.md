# Estilos de imagen para Google Flow

## Para qué sirve

Plantillas para generar una imagen fija en 42 estilos con Google Flow (Nano Banana o Imagen). Sirven para piezas sueltas y también como imagen de partida de los estilos de video de `selector-animacion`. La galería de `selector-estilo-imagen` muestra el resultado de cada una con la misma escena.

Estado: **por probar** en Google Flow. IM-01 a IM-08 adaptan a imagen fija los prompts de video de `video-estilos-animacion-artesanal.md`; los demás los redactó Claude el 2026-11-28 con las descripciones de técnica más usadas en guías públicas de prompts de imagen.

## Cómo usarlas

1. **Estilo primero.** El prompt nombra la técnica en la primera frase y la repite al final; así el modelo mantiene el estilo y deja la foto realista de lado.
2. **Sujeto y escenario concretos.** Una acción o pose clara y un lugar con dos o tres detalles.
3. **Formato al final.** 1:1, 3:4, 9:16 o 16:9, según la pieza.
4. **Varias variantes.** Pedir de 2 a 4 variantes en Flow y elegir; para una serie, pasar la imagen elegida como referencia con «same style as Image 1».
5. **Texto dentro de la imagen.** Solo en los estilos que lo llevan (IM-18); para títulos largos, Nano Banana Pro escribe mejor.

## Variables a reemplazar

| Variable | Qué significa | Ejemplo de la galería |
| --- | --- | --- |
| `{sujeto}` | Persona, objeto o personaje principal | a young woman with a straw hat holding a cup of coffee, standing next to an old bicycle |
| `{escenario}` | Dónde ocurre | a colorful small-town street in the Colombian Andes, green mountains behind |
| `{formato}` | Relación de aspecto | 3:4 vertical |
| `{texto}` | Titular dentro de la imagen (solo IM-18) | CAFÉ DE ALTURA |

## Prompts

### Dibujo y pintura a mano

#### IM-01 · Van Gogh Oil

Óleo empastado con pinceladas direccionales y cielo en remolino azul y amarillo. Sirve para: retratos, homenajes, piezas emotivas. Versión en video: IA-01 en `video-estilos-animacion-artesanal.md`.

```text
Oil painting in the style of Van Gogh: thick impasto, visible directional brushstrokes, swirling blue and yellow sky. {sujeto} in {escenario}. Every surface, including skin and clothes, keeps the paint texture. Warm lamplight against a deep night blue. {formato}. Oil on canvas texture throughout.
```

#### IM-02 · Ink Wash

Tinta china negra y gris sobre papel de arroz, bordes húmedos y mucho espacio vacío. Sirve para: historias tranquilas, naturaleza, tradición. Versión en video: IA-02 en `video-estilos-animacion-artesanal.md`.

```text
1960s Chinese ink wash painting on rice paper: black and grey sumi ink, soft wet edges, visible paper fibres, generous empty space. {sujeto} in {escenario}. Background mountains and mist as pale washes; one small red seal stamp in a corner. {formato}. Hand-brushed ink on rice paper throughout.
```

#### IM-03 · Surreal Cut-Out

Recorte de papel de los 70 con plumilla, paisaje orgánico extraño y paleta apagada. Sirve para: ideas raras, ciencia ficción, intros llamativas. Versión en video: IA-03 en `video-estilos-animacion-artesanal.md`.

```text
1970s surreal sci-fi cut-out illustration: flat paper cut-out shapes with visible paper joints, fine pen hatching, muted blue, ochre and red palette, strange organic landscape. {sujeto} in {escenario}, reimagined as a dreamlike alien world. {formato}. Hand-drawn, hand-cut paper look throughout.
```

#### IM-04 · Rotoscope

Personas y poses reales calcadas con contornos de tinta y rellenos planos de paleta corta. Sirve para: escenas cotidianas con tono de sueño. Versión en video: IA-04 en `video-estilos-animacion-artesanal.md`.

```text
Rotoscope illustration: realistic proportions traced by hand, wobbling ink outlines, flat colour fills in a limited palette, rain and reflections as flat painted shapes. {sujeto} in {escenario}. Moody evening light. {formato}. Traced, hand-drawn look throughout.
```

#### IM-05 · Manuscript

Página iluminada medieval: nudos celtas, pan de oro y pigmentos sobre vitela. Sirve para: mitos, historias, marcas con herencia. Versión en video: IA-05 en `video-estilos-animacion-artesanal.md`.

```text
Illuminated medieval manuscript page: Celtic knotwork border, gold leaf that catches the light, rich green, red and ochre pigments on aged vellum. {sujeto} in {escenario}, drawn as flat figures inside the page. {formato}. Hand-illuminated manuscript look throughout.
```

#### IM-06 · Comic 3D

3D estilizado impreso como cómic: contorno grueso, puntos de semitono, color corrido. Sirve para: acción, deportes, energía. Versión en video: IA-06 en `video-estilos-animacion-artesanal.md`.

```text
Stylized 3D render printed as a comic book: bold ink outlines, halftone dot shading, slightly misregistered colour plates, speed lines. {sujeto} in {escenario}, dynamic low angle. {formato}. Printed comic book texture throughout.
```

#### IM-07 · Needle Felt

Miniatura de lana afieltrada en un set macro con poca profundidad de campo. Sirve para: ternura, productos artesanales, infancia. Versión en video: IA-07 en `video-estilos-animacion-artesanal.md`.

```text
Needle-felted wool miniature on a handmade macro set: visible wool fibres, felt props, tiny handmade imperfections, shallow depth of field, soft warm practical lighting. {sujeto} in {escenario}, all made of felt. Macro lens. {formato}.
```

#### IM-08 · Colored Pencil

Lápiz de color suave con grano de papel y achurado liviano en tonos pastel. Sirve para: recuerdos, mensajes cálidos, cuentos. Versión en video: IA-08 en `video-estilos-animacion-artesanal.md`.

```text
Coloured pencil drawing: soft crayon strokes, visible paper grain, light cross-hatching, gentle pastel palette, white paper showing through. {sujeto} in {escenario}. {formato}. Hand-drawn coloured pencil on paper throughout.
```

#### IM-09 · Acuarela suelta

Manchas de acuarela que se funden, bordes que sangran y papel blanco que respira. Sirve para: viajes, gastronomía, invitaciones, blogs.

```text
Loose watercolor illustration: transparent washes that bleed into each other, soft blooms, pencil underdrawing visible, lots of white cold-press paper. {sujeto} in {escenario}. Fresh, airy palette. {formato}. Watercolor on textured paper throughout.
```

#### IM-10 · Gouache de cuento

Gouache mate de libro infantil, formas redondas y colores planos cálidos. Sirve para: cuentos, material educativo, marcas familiares.

```text
Children's picture book illustration in matte gouache: rounded simple shapes, flat opaque colour with dry-brush texture, warm limited palette, gentle storybook charm. {sujeto} in {escenario}. {formato}. Painted gouache on paper throughout.
```

#### IM-11 · Carboncillo

Boceto en carboncillo con trazos rápidos, difuminado con el dedo y papel crema. Sirve para: retratos íntimos, bocetos de concepto, piezas sobrias.

```text
Charcoal sketch on cream paper: expressive quick strokes, smudged soft shadows, white chalk highlights, unfinished edges fading into the paper. {sujeto} in {escenario}. {formato}. Charcoal and chalk texture throughout.
```

#### IM-12 · Claroscuro barroco

Óleo clásico con luz lateral dura, fondo oscuro y tonos tierra. Sirve para: retratos solemnes, premios, piezas de prestigio.

```text
Baroque chiaroscuro oil painting: strong single side light, deep dark background, earthy browns and golds, fine glazing, cracked varnish texture. {sujeto} in {escenario}, rendered like an old master portrait. {formato}. Classical oil painting throughout.
```

### Grabado e impresión

#### IM-13 · Ukiyo-e

Grabado japonés en madera: contornos finos, colores planos y nubes estilizadas. Sirve para: paisajes, viajes, piezas con aire oriental.

```text
Japanese ukiyo-e woodblock print: fine black key lines, flat areas of indigo, vermilion and pale green, stylized clouds and waves, wood grain visible in the colour fields, washi paper texture. {sujeto} in {escenario}. {formato}. Woodblock print texture throughout.
```

#### IM-14 · Linograbado

Tinta negra con marcas de gubia, alto contraste y uno o dos colores. Sirve para: afiches, etiquetas artesanales, causas sociales.

```text
Linocut print: bold carved black ink, visible gouge marks, high contrast, one extra colour in terracotta, slightly uneven ink coverage on off-white paper. {sujeto} in {escenario}. {formato}. Hand-printed linocut throughout.
```

#### IM-15 · Risografía

Dos o tres tintas fluorescentes superpuestas, grano y registro corrido. Sirve para: fanzines, eventos culturales, merch.

```text
Risograph print in fluorescent pink, teal and yellow: overlapping translucent ink layers, grainy texture, slight misregistration, flat graphic shapes. {sujeto} in {escenario}. {formato}. Riso printed on uncoated paper throughout.
```

#### IM-16 · Serigrafía pop

Pop art de serigrafía: colores saturados planos y puntos ampliados. Sirve para: promociones, piezas atrevidas, producto como ícono.

```text
1960s pop art screen print: saturated flat colours, enlarged Ben-Day dots, thick black outlines, slightly offset colour layers. {sujeto} in {escenario}. {formato}. Silkscreen poster texture throughout.
```

#### IM-17 · Póster art déco

Afiche de viaje de los años 30: geometría elegante, degradados suaves y dorado. Sirve para: turismo, hoteles, eventos de gala.

```text
1930s Art Deco travel poster: elegant geometric forms, sunburst rays, smooth airbrushed gradients, gold, teal and cream palette, strong vertical composition, space for a title at the top. {sujeto} in {escenario}. {formato}. Lithographic poster texture throughout.
```

#### IM-18 · Póster suizo

Diseño suizo: retícula, figuras geométricas, foto recortada y tipografía grotesca. Sirve para: conferencias, marcas de tecnología, carteles de eventos.

```text
Swiss International Style poster: strict grid, bold geometric shapes, a cut-out photograph of {sujeto}, large sans-serif headline "{texto}", red, black and off-white palette, generous white space. Setting hinted by {escenario}. {formato}.
```

### Ilustración digital

#### IM-19 · Vector plano editorial

Ilustración vectorial plana con formas simples, grano sutil y paleta corta. Sirve para: blogs, presentaciones, carruseles explicativos.

```text
Flat vector editorial illustration: simple geometric shapes, no outlines, subtle grain texture, limited palette of five harmonious colours, clean negative space. {sujeto} in {escenario}. {formato}.
```

#### IM-20 · Línea clara

Cómic europeo de línea clara: contorno uniforme, colores planos y fondos detallados. Sirve para: historias de viaje, aventuras, ilustración narrativa.

```text
Ligne claire European comic illustration: clean uniform black outlines, flat bright colours without shading, detailed backgrounds, crisp daylight. {sujeto} in {escenario}. {formato}.
```

#### IM-21 · Anime de los 90

Fotograma de anime en celuloide: sombras de dos tonos y fondo pintado a mano. Sirve para: piezas juveniles, nostalgia, música.

```text
1990s cel-shaded anime still: two-tone cel shading, hand-painted watercolor background, soft film grain, warm sunset light, slight chromatic blur. {sujeto} in {escenario}. {formato}. Original character design.
```

#### IM-22 · Pixel art 16 bits

Escena de videojuego de 16 bits con píxeles visibles y paleta limitada. Sirve para: gaming, tecnología con humor, nostalgia.

```text
16-bit pixel art scene: crisp visible pixels, limited 32-colour palette, dithered shading, side view like a retro game level. {sujeto} in {escenario}. {formato}. Pixel-perfect, no anti-aliasing.
```

#### IM-23 · Sticker

Personaje u objeto como pegatina con borde blanco grueso y sombra suave. Sirve para: stickers de whatsapp, merch, mascotas de marca.

```text
Die-cut sticker illustration: {sujeto}, bold clean outlines, vibrant flat colours with soft cel shading, thick white border around the shape, subtle drop shadow, plain light grey background. A small hint of {escenario} inside the sticker. {formato}.
```

#### IM-24 · Línea de un trazo

Dibujo de una sola línea continua sobre fondo liso, con un acento de color. Sirve para: logos, invitaciones, piezas minimalistas.

```text
Minimalist continuous single-line drawing: one unbroken black line forms {sujeto}, one soft colour blob as accent, plain warm off-white background, lots of empty space. Only a hint of {escenario}. {formato}.
```

#### IM-25 · Synthwave

Atardecer retro de los 80: sol rayado, cuadrícula neón y degradado magenta. Sirve para: música, eventos nocturnos, tecnología retro.

```text
1980s synthwave artwork: striped retro sun on the horizon, neon magenta and cyan grid, purple gradient sky, chrome highlights, VHS scanlines. {sujeto} in {escenario}, reimagined at dusk. {formato}.
```

### 3D y miniatura

#### IM-26 · Plastilina

Personajes y escenario de plastilina con huellas de dedos y luz suave. Sirve para: explicativos amables, publicidad con humor.

```text
Claymation scene: everything sculpted in plasticine with visible fingerprints and tool marks, rounded chunky shapes, soft studio lighting, shallow depth of field. {sujeto} in {escenario}. {formato}. Handmade clay look throughout.
```

#### IM-27 · Diorama isométrico

Escena en miniatura sobre un bloque isométrico, como una maqueta de juguete. Sirve para: mostrar un lugar, un negocio o un proceso completo.

```text
Isometric 3D diorama: a cut-out square block of land floating on a soft pastel background, {escenario} in miniature with {sujeto} as a tiny figure, soft global illumination, clean low-poly details, toy-like materials. 45-degree isometric camera. {formato}.
```

#### IM-28 · 3D cartoon

Render 3D estilizado de caricatura: personaje expresivo de proporciones redondeadas, piel suave y luz cinematográfica. Sirve para: mascotas, historias familiares, publicidad emotiva.

```text
Stylized 3D cartoon render: expressive original character with rounded, slightly exaggerated proportions, soft subsurface skin, detailed fabric, warm cinematic rim light, rich depth of field. {sujeto} in {escenario}. {formato}.
```

#### IM-29 · Papel en capas

Escena de papel cortado en capas con sombras reales entre ellas. Sirve para: portadas, temporadas, causas ambientales.

```text
Layered paper-cut art: multiple stacked layers of coloured cardstock, real soft shadows between layers, clean cut edges, shadow-box depth, gentle top light. {sujeto} in {escenario}. {formato}. Handmade papercraft throughout.
```

#### IM-30 · Tilt-shift

Foto real que parece maqueta: desenfoque arriba y abajo y colores saturados. Sirve para: ciudades, eventos, turismo con encanto.

```text
Tilt-shift miniature photograph: high viewpoint looking down, strong blur at the top and bottom of the frame, a thin sharp band in the middle, saturated toy-like colours, bright sunlight. {sujeto} in {escenario}. {formato}.
```

#### IM-31 · Cristal y cromo

Render 3D de vidrio esmerilado y cromo, con refracciones y fondo degradado. Sirve para: tecnología, apps, íconos y portadas de producto digital.

```text
Premium 3D render in frosted glass and polished chrome: soft refractions, iridescent edges, floating objects, smooth gradient background in blue and violet, studio lighting, clean minimal composition. {sujeto} reimagined as glass sculpture, hint of {escenario}. {formato}.
```

### Fotografía

#### IM-32 · Película de 35 mm

Foto analógica con grano, colores cálidos y luz natural de tarde. Sirve para: lifestyle, marcas personales, nostalgia auténtica.

```text
35mm analog film photograph, warm colour negative stock: natural grain, soft highlights, gentle halation, golden hour light, candid moment, 50mm lens. {sujeto} in {escenario}. {formato}.
```

#### IM-33 · Fotograma de cine

Plano de película anamórfica: formato ancho, destellos horizontales y color graduado. Sirve para: portadas de video, campañas, narrativa visual.

```text
Cinematic film still shot on anamorphic lens: wide composition, horizontal lens flares, shallow depth of field, teal and amber colour grade, atmospheric haze, dramatic motivated lighting. {sujeto} in {escenario}. {formato}.
```

#### IM-34 · Retrato editorial

Retrato de estudio de revista: fondo liso de color, luz suave y pose segura. Sirve para: perfiles, equipos, prensa y marca personal.

```text
Editorial studio portrait for a magazine: seamless coloured paper backdrop in muted terracotta, large softbox key light, subtle rim light, sharp eyes, natural skin texture, confident pose, 85mm lens. {sujeto}; wardrobe and props hint at {escenario}. {formato}.
```

#### IM-35 · Producto comercial

Foto publicitaria de producto con luz de estudio, reflejos limpios y fondo de color. Sirve para: tiendas, anuncios, catálogos.

```text
High-end commercial product photograph: {sujeto} as the hero product centered on a pedestal, controlled studio lighting with soft reflections, colour-matched background, small props that evoke {escenario}, crisp focus, 100mm macro lens. {formato}.
```

#### IM-36 · Reportaje en blanco y negro

Foto documental en blanco y negro con grano fuerte, contraste y momento espontáneo. Sirve para: historias reales, documentales, causas sociales.

```text
Black and white documentary photograph: high-contrast silver gelatin look, heavy grain, candid decisive moment, natural light, 35mm lens, honest and unposed. {sujeto} in {escenario}. {formato}.
```

#### IM-37 · Flash directo

Foto con flash de cámara compacta: sombra dura detrás, colores intensos y aire de los 2000. Sirve para: moda, fiestas, contenido juvenil.

```text
Direct on-camera flash photograph, early 2000s point-and-shoot look: harsh flash, hard shadow behind the subject, saturated colours, slightly overexposed skin, date stamp in the corner. {sujeto} in {escenario} at night. {formato}.
```

#### IM-38 · Doble exposición

Silueta de una persona llena con un paisaje, fundidos sobre fondo claro. Sirve para: portadas, carteles de cine, ideas de identidad.

```text
Double exposure photograph: the silhouette of {sujeto} filled with {escenario}, seamless blend, light clean background, soft monochrome with one warm accent colour. {formato}.
```

#### IM-39 · Neón nocturno

Calle de noche con lluvia, letreros de neón y reflejos magenta y cian. Sirve para: música urbana, tecnología, campañas nocturnas.

```text
Neon-lit night photograph in the rain: glowing magenta and cyan signs, wet reflective pavement, light mist, shallow depth of field, cinematic contrast. {sujeto} in {escenario} at night. {formato}.
```

### Técnico y explicativo

#### IM-40 · Plano técnico

Plano azul de ingeniería con líneas blancas, cotas y notas a mano. Sirve para: explicar cómo está hecho algo, producto, ingeniería.

```text
Technical blueprint drawing: white precise line work on deep Prussian blue paper, orthographic front and side views, dimension lines, small handwritten annotations, grid and title block. Subject: {sujeto}. Setting hint: {escenario}. {formato}.
```

#### IM-41 · Corte isométrico

Vista en corte de un objeto o edificio que muestra sus capas por dentro, con etiquetas. Sirve para: infografías, procesos, anatomía de producto.

```text
Isometric cutaway illustration: {sujeto} sliced open to reveal its inner layers and parts, clean vector rendering with soft shading, thin leader lines with short labels, white background, {escenario} as a small context element. {formato}.
```

#### IM-42 · Collage mixto

Fotos recortadas, papel rasgado, cinta, garabatos y bloques de color. Sirve para: carruseles, portadas editoriales, moodboards.

```text
Mixed media collage: cut-out photographs, torn paper edges, masking tape, hand-drawn marker scribbles, halftone textures and bold colour blocks, layered editorial composition. {sujeto} in {escenario}. {formato}. Physical paper collage look throughout.
```

## Herramienta o modelo recomendado

Google Flow con Nano Banana 2.1 para la mayoría; Nano Banana Pro cuando la imagen lleva texto o mucho detalle. Por API, los mismos prompts funcionan con `gemini-3.1-flash-image` y `gemini-3-pro-image`.

## Fuente

- IM-01 a IM-08: [@ai.withphil · 8 hand-animated cartoon styles](https://www.instagram.com/p/Df68uJLCHBX/) · Instagram · guardado el 2026-11-25.
- IM-09 a IM-42: investigación de Claude a pedido de Angel, 2026-11-28.

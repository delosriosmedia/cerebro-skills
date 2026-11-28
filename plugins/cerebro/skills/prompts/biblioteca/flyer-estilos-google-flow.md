# Estilos de flyer para Google Flow

## Para qué sirve

Plantillas para diseñar un flyer completo, con imagen y textos, en 36 estilos con Google Flow. La galería de `selector-flyer` muestra el resultado de cada una con el mismo evento.

Estado: **por probar** en Google Flow. Los redactó Claude el 2026-11-28 a partir de tendencias de diseño gráfico 2026 (textura hecha a mano, collage, tipografía expresiva, color eléctrico) y de movimientos clásicos del cartel.

## Cómo usarlas

1. **Textos cortos y entre comillas.** Cada texto del flyer va entre comillas dobles y con pocas palabras; el prompt cierra con «All text spelled exactly as written».
2. **Jerarquía en el orden.** Título, subtítulo, fecha, lugar y llamado a la acción, en ese orden de tamaño.
3. **Nano Banana Pro para el texto.** Escribe tildes y frases cortas con más precisión; revisar letra por letra antes de publicar.
4. **Combinar.** Dos estilos se mezclan nombrando el segundo como acento (por ejemplo, Suizo con color Risografía).
5. **Composición y color.** Antes de publicar, revisar la pieza con `composicion-grafica` (ruta del ojo, jerarquía) y `experto-color` (60-30-10).

## Variables a reemplazar

| Variable | Qué significa | Ejemplo de la galería |
| --- | --- | --- |
| `{titulo}` | Titular principal | FESTIVAL DEL CAFÉ |
| `{subtitulo}` | Bajada o complemento | de altura |
| `{fecha}` | Fecha y hora | 14 DIC · 4 PM |
| `{lugar}` | Lugar o canal | Plaza principal |
| `{cta}` | Llamado a la acción | Entrada libre |
| `{tema}` | Imagen o motivo central (en inglés) | coffee cups, coffee beans and Andean mountains |
| `{formato}` | Relación de aspecto | 3:4 vertical |

## Prompts

### Tendencias 2026

#### FL-01 · Collage cortado

Fotos recortadas y desplazadas en franjas, papel rasgado, cinta y letras de recorte. Sirve para: festivales, lanzamientos, marcas jóvenes.

```text
Event flyer in a distorted cut-up collage style: photographs of {tema} sliced into offset strips, torn paper edges, masking tape, ransom-note cut-out letters mixed with a bold grotesque headline "{titulo}", small text "{subtitulo}", "{fecha}", "{lugar}", "{cta}". High energy, layered, off-white paper background with one bright accent colour. {formato}. All text spelled exactly as written.
```

#### FL-02 · Zine fotocopiado

Blanco y negro de fotocopiadora, grano, garabatos y titulares escritos a máquina. Sirve para: eventos culturales, música independiente, talleres.

```text
DIY photocopied zine flyer: high-contrast black and white xerox texture, toner noise, a grainy photo of {tema}, handwritten marker notes and arrows, typewriter text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", big hand-cut headline "{titulo}", one fluorescent pink highlight. {formato}. All text spelled exactly as written.
```

#### FL-03 · Tipografía líquida

El titular se estira, ondula y se deforma como si fuera líquido; la tipografía es la imagen. Sirve para: fiestas, música electrónica, marcas atrevidas.

```text
Typography-led flyer where the headline "{titulo}" is warped, stretched and melting like liquid across the whole page, chunky display font, vibrant two-colour palette, small clean text "{subtitulo}", "{fecha}", "{lugar}", "{cta}" in a neat sans-serif at the bottom, subtle {tema} motif. {formato}. All text spelled exactly as written.
```

#### FL-04 · Hecho a mano

Letras a pincel o marcador, dibujos sueltos y papel con textura; se nota la mano humana. Sirve para: cafés, mercados, emprendimientos artesanales.

```text
Hand-made flyer: brush-lettered headline "{titulo}", loose ink and marker doodles of {tema}, visible paper texture, imperfect lines, warm earthy palette, handwritten "{subtitulo}", "{fecha}", "{lugar}", "{cta}". Friendly and human, clearly drawn by hand. {formato}. All text spelled exactly as written.
```

#### FL-05 · Degradado eléctrico

Fondo de aura con degradados intensos y difusos, tipografía limpia y grande encima. Sirve para: tecnología, bienestar, eventos nocturnos elegantes.

```text
Modern flyer with an electric gradient aura background: blurred glowing orbs of violet, orange and electric blue, fine grain, large clean sans-serif headline "{titulo}", light text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", a minimal glass-like {tema} icon. Lots of breathing room. {formato}. All text spelled exactly as written.
```

#### FL-06 · Neobrutalismo

Bloques de color plano, bordes negros gruesos, sombras duras y tipografía pesada. Sirve para: startups, cursos, promociones directas.

```text
Neo-brutalist flyer: flat saturated colour blocks in yellow, pink and lime, thick black outlines, hard offset drop shadows, heavy bold sans-serif headline "{titulo}", boxed labels "{subtitulo}", "{fecha}", "{lugar}", a button-like sticker "{cta}", simple flat {tema} illustration. {formato}. All text spelled exactly as written.
```

#### FL-07 · Cromo Y2K

Letras de cromo líquido en 3D, brillos, estrellas y fondo plateado o negro. Sirve para: moda, fiestas, música urbana.

```text
Y2K chrome flyer: liquid metallic 3D chrome headline "{titulo}" with reflections, sparkles and star flares, iridescent accents, holographic background, small futuristic text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", chrome {tema} object. Early-2000s energy. {formato}. All text spelled exactly as written.
```

#### FL-08 · Risografía

Dos o tres tintas fluorescentes superpuestas, grano y registro corrido. Sirve para: ferias de arte, librerías, eventos comunitarios.

```text
Risograph printed flyer in fluorescent pink and teal: overlapping translucent ink layers, grain, slight misregistration, flat illustration of {tema}, bold headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", "{cta}". Printed on uncoated paper. {formato}. All text spelled exactly as written.
```

#### FL-09 · Anti-diseño

Caos controlado: textos encimados, tamaños extremos, rotaciones y colores que chocan a propósito. Sirve para: moda, arte contemporáneo, público joven.

```text
Anti-design flyer with controlled chaos: overlapping text layers, extreme size contrast, rotated words, clashing acid green and red, raw default-looking fonts, headline "{titulo}" huge and cropped by the edge, text "{subtitulo}", "{fecha}", "{lugar}", "{cta}" still readable, distorted photo of {tema}. {formato}. All text spelled exactly as written.
```

#### FL-10 · Groovy setentero

Letras redondas y onduladas, rayos de sol y tonos naranja, mostaza y café. Sirve para: fiestas temáticas, comida, nostalgia.

```text
1970s groovy flyer: bubbly wavy retro headline "{titulo}", concentric rainbow stripes and sunburst, orange, mustard, brown and cream palette, {tema} drawn in a retro cartoon style, rounded text "{subtitulo}", "{fecha}", "{lugar}", "{cta}". Light paper grain. {formato}. All text spelled exactly as written.
```

### Clásicos del diseño gráfico

#### FL-11 · Suizo

Retícula estricta, tipografía grotesca alineada a la izquierda y una foto o forma fuerte. Sirve para: conferencias, arquitectura, marcas serias.

```text
Swiss International Style flyer: strict modular grid, flush-left grotesque typography, headline "{titulo}" very large, small text "{subtitulo}", "{fecha}", "{lugar}", "{cta}" aligned to the grid, one cut-out photo of {tema}, red, black and off-white, generous white space. {formato}. All text spelled exactly as written.
```

#### FL-12 · Bauhaus

Círculos, triángulos y barras en rojo, amarillo y azul con tipografía geométrica. Sirve para: diseño, educación, eventos de arte.

```text
Bauhaus poster flyer: bold geometric shapes (circles, triangles, bars) in red, yellow, blue and black on cream, geometric sans-serif headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", {tema} abstracted into simple geometry. Balanced asymmetric composition. {formato}. All text spelled exactly as written.
```

#### FL-13 · Constructivista

Diagonales fuertes, rojo y negro, fotomontaje y tipografía en bloque. Sirve para: causas, convocatorias, mensajes urgentes.

```text
Russian constructivist flyer: dynamic diagonal composition, red and black on aged paper, photomontage of {tema}, heavy condensed block letters "{titulo}" on a slanted band, text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", strong arrows and circles. {formato}. All text spelled exactly as written.
```

#### FL-14 · Art déco

Simetría, rayos de sol, líneas finas doradas y tipografía alta y elegante. Sirve para: galas, bodas, hoteles, bares de cócteles.

```text
Art Deco flyer: symmetrical layout, sunburst rays, fine gold line ornaments, deep emerald and black with gold, tall elegant Art Deco headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", stylized {tema} in the centre. {formato}. All text spelled exactly as written.
```

#### FL-15 · Art nouveau

Marcos orgánicos con flores y curvas, colores suaves y letras ornamentales. Sirve para: bienestar, floristerías, eventos románticos.

```text
Art Nouveau poster flyer: ornate organic frame of flowing vines and flowers, muted sage, terracotta and gold, decorative hand-lettered headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", {tema} in a graceful illustrated centre panel. Lithograph texture. {formato}. All text spelled exactly as written.
```

#### FL-16 · Psicodélico de los 60

Letras que se derriten y llenan todo el espacio, colores complementarios que vibran. Sirve para: conciertos, festivales de música.

```text
1960s psychedelic concert poster flyer: swirling melting lettering "{titulo}" that fills the page, vibrating complementary colours (magenta, orange, lime), organic patterns, {tema} woven into the swirls, text "{subtitulo}", "{fecha}", "{lugar}", "{cta}" in a small readable band. {formato}. All text spelled exactly as written.
```

#### FL-17 · Pop art

Puntos de cómic, colores primarios, contornos negros y globos de texto. Sirve para: promociones, comida rápida, eventos divertidos.

```text
Pop art flyer: comic Ben-Day dots, primary colours, thick black outlines, a speech bubble with "{titulo}", explosive starburst with "{cta}", text "{subtitulo}", "{fecha}", "{lugar}", {tema} drawn in comic style. {formato}. All text spelled exactly as written.
```

#### FL-18 · Memphis

Formas sueltas, zigzags, confeti y colores pastel con negro de los 80. Sirve para: cumpleaños, tiendas, contenidos juveniles.

```text
Memphis design flyer from the 1980s: scattered squiggles, zigzags, confetti, dots and geometric shapes, pastel pink, mint, yellow with black accents, playful bold headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", flat {tema} illustration. {formato}. All text spelled exactly as written.
```

#### FL-19 · Minimalista

Mucho espacio en blanco, un solo objeto y tipografía pequeña muy cuidada. Sirve para: marcas premium, galerías, lanzamientos sobrios.

```text
Minimalist flyer: vast white space, a single small photo of {tema} placed off-centre, refined thin sans-serif headline "{titulo}", tiny text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", one subtle accent colour, perfect alignment. {formato}. All text spelled exactly as written.
```

#### FL-20 · Portada de revista

Foto a sangre, cabecera grande en serif y titulares de portada alrededor. Sirve para: marca personal, entrevistas, lanzamientos de temporada.

```text
Editorial magazine cover flyer: full-bleed photo of {tema}, large elegant serif masthead "{titulo}", cover lines "{subtitulo}", "{fecha}", "{lugar}", a small corner badge "{cta}", fashion magazine layout, rich colour grade. {formato}. All text spelled exactly as written.
```

### Por tipo de flyer

#### FL-21 · Concierto duotono

Foto en duotono de dos colores intensos y tipografía condensada enorme. Sirve para: conciertos, dj sets, lanzamientos de música.

```text
Concert flyer: dramatic duotone photo of {tema} in hot pink and deep blue, huge condensed uppercase headline "{titulo}", line-up style text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", gritty texture. {formato}. All text spelled exactly as written.
```

#### FL-22 · Fiesta de neón

Letreros de neón que brillan sobre un fondo oscuro, humo y reflejos. Sirve para: discotecas, fiestas nocturnas, bares.

```text
Nightclub party flyer: glowing neon tube lettering "{titulo}" on a dark brick wall, magenta and cyan glow, haze and reflections, neon outline of {tema}, text "{subtitulo}", "{fecha}", "{lugar}", "{cta}" in bright sans-serif. {formato}. All text spelled exactly as written.
```

#### FL-23 · Gastronómico

Foto apetitosa del plato como protagonista, ingredientes que vuelan y precio destacado. Sirve para: restaurantes, cafés, menús del día.

```text
Food flyer: mouth-watering close-up of {tema} as the hero, ingredients floating around, warm appetising lighting, rich dark background, bold headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", a round price-tag style badge "{cta}". {formato}. All text spelled exactly as written.
```

#### FL-24 · Oferta comercial

Producto recortado, gran cifra de descuento, sellos y colores de alto contraste. Sirve para: tiendas, descuentos, temporadas de venta.

```text
Retail sale flyer: cut-out product shot of {tema}, huge discount-style headline "{titulo}", bright red and yellow high-contrast palette, starburst stickers, text "{subtitulo}", "{fecha}", "{lugar}", a strong call-to-action button "{cta}". Clean and punchy. {formato}. All text spelled exactly as written.
```

#### FL-25 · Conferencia tech

Fondo oscuro, líneas y nodos, degradado de acento y jerarquía clara de datos. Sirve para: charlas, webinars, eventos de tecnología.

```text
Tech conference flyer: dark navy background, subtle grid and network lines, glowing accent gradient, abstract 3D {tema} shape, clean modern sans-serif headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", a pill button "{cta}", clear information hierarchy. {formato}. All text spelled exactly as written.
```

#### FL-26 · Infográfico

Íconos, pasos numerados y bloques de datos ordenados en secciones. Sirve para: talleres, programas, explicar un proceso.

```text
Infographic flyer: clear sections with numbered steps and flat icons about {tema}, headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", consistent icon style, two-colour palette, clean grid and dividers. {formato}. All text spelled exactly as written.
```

#### FL-27 · Tipográfico puro

Solo texto: el titular gigante ocupa el flyer y el color hace el resto. Sirve para: anuncios rápidos, frases, convocatorias.

```text
Pure typographic flyer, no images: headline "{titulo}" set huge and tightly kerned, filling most of the page, strong contrast of weights, solid bold background colour, small text "{subtitulo}", "{fecha}", "{lugar}", "{cta}". Only a tiny {tema} glyph as accent. {formato}. All text spelled exactly as written.
```

#### FL-28 · Ilustración plana

Escena ilustrada con personajes y formas simples; el texto se integra a la ilustración. Sirve para: eventos familiares, salud, educación.

```text
Flat illustrated flyer: friendly flat vector scene of people enjoying {tema}, simple shapes, soft grain, harmonious five-colour palette, headline "{titulo}" integrated in the scene, text "{subtitulo}", "{fecha}", "{lugar}", "{cta}". {formato}. All text spelled exactly as written.
```

#### FL-29 · Cartel de cine

Imagen clave dramática, título con efecto y bloque de créditos abajo. Sirve para: estrenos, lanzamientos, eventos con historia.

```text
Movie poster style flyer: dramatic cinematic key art of {tema}, moody lighting and atmosphere, bold title treatment "{titulo}", tagline "{subtitulo}", release-style line "{fecha} · {lugar}", small credit block at the bottom with "{cta}". {formato}. All text spelled exactly as written.
```

#### FL-30 · Lujo

Negro profundo, detalles dorados, serif fina y mucho aire. Sirve para: galas, joyería, cenas exclusivas.

```text
Luxury flyer: deep black background, thin gold foil lines and monogram frame, elegant high-contrast serif headline "{titulo}", spaced small caps "{subtitulo}", "{fecha}", "{lugar}", "{cta}", a single refined photo of {tema} with soft spotlight. {formato}. All text spelled exactly as written.
```

### Gráfica popular y de nicho

#### FL-31 · Cartel chicha

Letras fluorescentes sobre negro, mayúsculas de pincel y contornos de colores, como los afiches populares de Lima. Sirve para: fiestas populares, conciertos de cumbia, gráfica callejera.

```text
Peruvian chicha street poster flyer: fluorescent pink, yellow, green and orange hand-painted block letters on a black background, letters with contrasting colour outlines, headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", a small {tema} silhouette. Screen-printed look. {formato}. All text spelled exactly as written.
```

#### FL-32 · Picó champetero

Pintura de picó del Caribe colombiano: colores saturados, brillos, letras con sombra y escena tropical. Sirve para: fiestas, champeta, eventos de la costa.

```text
Colombian Caribbean picó sound-system painting style flyer: saturated airbrushed colours, tropical sunset scene with {tema}, glossy 3D lettering "{titulo}" with drop shadows and highlights, text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", sparkles and speaker motifs. Vibrant popular art. {formato}. All text spelled exactly as written.
```

#### FL-33 · Tipos de madera

Cartel de feria impreso con tipos de madera: varias fuentes apiladas, papel envejecido y tinta irregular. Sirve para: ferias, mercados campesinos, marcas tradicionales.

```text
Vintage letterpress wood-type poster flyer: stacked lines of mixed wood type fonts in different sizes, red and black ink on aged cream paper, uneven ink texture, headline "{titulo}", lines "{subtitulo}", "{fecha}", "{lugar}", "{cta}", small woodcut of {tema}, decorative rules. {formato}. All text spelled exactly as written.
```

#### FL-34 · Kawaii

Personajes tiernos con cara, stickers, pastel y tipografía redonda. Sirve para: repostería, niños, tiendas de regalos.

```text
Kawaii flyer: cute smiling characters made from {tema}, sticker-style elements with white borders, pastel pink, mint and butter yellow, rounded bubbly headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", little sparkles and hearts. {formato}. All text spelled exactly as written.
```

#### FL-35 · Orgánico y natural

Formas suaves, tonos tierra, hojas y fotografía cálida con textura de papel. Sirve para: productos naturales, yoga, ferias ecológicas.

```text
Organic eco flyer: soft blob shapes, earthy palette of sage, sand and terracotta, botanical leaves, warm natural photo of {tema}, gentle serif headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", "{cta}", recycled paper texture. {formato}. All text spelled exactly as written.
```

#### FL-36 · Glitch y punk

Fotocopia rota, cortes de señal, semitono grueso y titular con cinta adhesiva. Sirve para: rock, skate, eventos alternativos.

```text
Punk glitch flyer: distorted digital glitch slices and RGB split over a coarse halftone photo of {tema}, safety pins and duct tape, scratched black and acid yellow palette, ripped headline "{titulo}", text "{subtitulo}", "{fecha}", "{lugar}", "{cta}". {formato}. All text spelled exactly as written.
```

## Herramienta o modelo recomendado

Google Flow con Nano Banana Pro, en 3:4 o 4:5 para redes y 9:16 para historias. Por API, `gemini-3-pro-image`.

## Fuente

Investigación de Claude a pedido de Angel, 2026-11-28: [Creative Bloq · tendencias 2026](https://www.creativebloq.com/design/graphic-design/texture-warmth-and-tactile-rebellion-the-big-graphic-design-trends-for-2026), [Vistaprint · tendencias 2026](https://www.vistaprint.com/hub/graphic-design-trends), [Adobe Express · tendencias 2026](https://www.adobe.com/express/learn/blog/graphic-design-trends-2026), [Manypixels · tendencias 2026](https://www.manypixels.co/blog/graphic-design/trends) y [Google · consejos para Nano Banana Pro](https://blog.google/products/gemini/prompting-tips-nano-banana-pro/).

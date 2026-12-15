#!/usr/bin/env bash
# Hook UserPromptSubmit del plugin cerebro.
# Cuando el mensaje pide un flyer, volante, afiche, póster, cartel, pendón, invitación, convocatoria,
# tarjeta o cualquier pieza con texto («que diga…»):
# abre la galería de estilos de flyer (una vez por sesión) y le indica a Claude seguir la skill selector-flyer.

entrada="$(cat)"
prompt="$(printf '%s' "$entrada" | sed -n 's/.*"prompt"[[:space:]]*:[[:space:]]*"\(.*\)".*/\1/p')"
printf '%s' "${prompt:-$entrada}" | grep -qiE 'flyers?\b|volantes? (para|de|del)|afiches?\b|p(o|ó|\\u00f3)ster|carteles?\b|cartel (para|de|del)|pend(o|ó|\\u00f3)n|invitaci(o|ó|\\u00f3)n|invit(ar|amos|arte|arlos)\b|convocatoria|tarjetas? (de|para)|pieza gr(a|á|\\u00e1)fica|que diga|con el texto|banner|pendones' || exit 0

raiz="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
galeria="$raiz/skills/selector-flyer/galeria.html"
sesion="$(printf '%s' "$entrada" | sed -n 's/.*"session_id"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"
marca="${TMPDIR:-/tmp}/cerebro-selector-flyer-${sesion:-sin-sesion}"

if [ ! -e "$marca" ]; then
  touch "$marca"
  if command -v open >/dev/null 2>&1; then open "$galeria" >/dev/null 2>&1 &
  elif command -v xdg-open >/dev/null 2>&1; then xdg-open "$galeria" >/dev/null 2>&1 &
  fi
  abierta="La galería de estilos de flyer ya se abrió en el navegador de Angel."
else
  abierta="La galería ya se abrió antes en esta sesión; ábrela de nuevo si Angel la pide."
fi

contexto="Angel habla de una pieza con texto (flyer, afiche, póster, cartel, invitación, tarjeta o convocatoria). Si pide diseñarla, sigue la skill selector-flyer del plugin cerebro, que manda sobre selector-estilo-imagen en piezas con texto. Antes de escribir un prompt, haz la dirección de arte de la skill composicion-grafica (references/direccion-de-arte.md): un concepto por camino, recurso que integra texto e imagen, sistema tipográfico con fuentes nombradas y quién pone cada letra. La galería da el lenguaje visual; el prompt base nunca se usa solo. ${abierta} Ruta de la galería: ${galeria}"
contexto="${contexto//\\/\\\\}"
contexto="${contexto//\"/\\\"}"
printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"%s"}}\n' "$contexto"

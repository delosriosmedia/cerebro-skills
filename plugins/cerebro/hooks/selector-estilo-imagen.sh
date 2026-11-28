#!/usr/bin/env bash
# Hook del plugin cerebro para la skill selector-estilo-imagen.
# UserPromptSubmit: el mensaje menciona Google Flow, Nano Banana, la API de imágenes de Gemini, Imagen 4 o pide generar una imagen con IA.
# PreToolUse: Claude carga la skill google-flow o usa por primera vez una herramienta del conector de Google Flow.
# En ambos casos abre galeria-flow.html (imagen, flyer y video en pestañas), una vez por sesión, y le indica a Claude seguir la skill.

entrada="$(cat)"
evento="$(printf '%s' "$entrada" | sed -n 's/.*"hook_event_name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"

if [ "$evento" = "PreToolUse" ]; then
  printf '%s' "$entrada" | grep -qiE '"skill"[[:space:]]*:[[:space:]]*"[^"]*google-flow|"tool_name"[[:space:]]*:[[:space:]]*"mcp__[^"]*google[-_ ]?flow' || exit 0
  motivo="Claude va a usar Google Flow (skill google-flow o su conector)."
else
  prompt="$(printf '%s' "$entrada" | sed -n 's/.*"prompt"[[:space:]]*:[[:space:]]*"\(.*\)".*/\1/p')"
  texto="${prompt:-$entrada}"
  printf '%s' "$texto" | grep -qiE 'google[ -]?flow|labs\.google|flow\.google|nano[ -]?banana|nanobanana|gemini[- ][0-9.]*[- ]?(pro[- ]|flash[- ])?image|gemini.{0,40}(api|imagen|imágenes|im\\u00e1genes)|imagen[ -]?4|estilos? de imagen|(genera|generar|crea|crear|haz|hacer)[a-z]* (una |unas |la |las |)(imagen|imágenes|im\\u00e1genes|ilustraci)[a-z]* con (ia|flow|gemini)' || exit 0
  evento="UserPromptSubmit"
  motivo="Angel mencionó Google Flow, Nano Banana o la API de imágenes de Gemini."
fi

raiz="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
galeria="$raiz/skills/selector-estilo-imagen/galeria-flow.html"
sesion="$(printf '%s' "$entrada" | sed -n 's/.*"session_id"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"
abrir="$galeria"
marca="${TMPDIR:-/tmp}/cerebro-galeria-flow-${sesion:-sin-sesion}"

if [ "$evento" = "PreToolUse" ] && [ -e "$marca" ]; then
  exit 0  # en llamadas siguientes al conector no repite el aviso
fi

if [ ! -e "$marca" ]; then
  touch "$marca"
  if command -v open >/dev/null 2>&1; then open "$abrir" >/dev/null 2>&1 &
  elif command -v xdg-open >/dev/null 2>&1; then xdg-open "$abrir" >/dev/null 2>&1 &
  fi
  abierta="La galería con todos los estilos (pestañas Imagen, Flyer y Video) ya se abrió en el navegador de Angel."
else
  abierta="La galería ya se abrió antes en esta sesión; ábrela de nuevo si Angel la pide."
fi

contexto="${motivo} Antes de escribir el prompt de la imagen, sigue la skill selector-estilo-imagen del plugin cerebro (o selector-flyer si la pieza es un flyer, afiche o invitación): pregunta con AskUserQuestion qué estilo usar (IM-01 a IM-42 de imagen, FL-01 a FL-36 de flyer), recomienda de uno a tres según la pieza y ofrece Otro estilo; luego completa el prompt base del estilo elegido. Si Angel ya nombró un estilo, úsalo sin preguntar. ${abierta} Ruta de la galería: ${galeria}"
contexto="${contexto//\\/\\\\}"
contexto="${contexto//\"/\\\"}"
printf '{"hookSpecificOutput":{"hookEventName":"%s","additionalContext":"%s"}}\n' "$evento" "$contexto"

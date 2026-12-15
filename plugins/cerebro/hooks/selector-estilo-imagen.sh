#!/usr/bin/env bash
# Hook del plugin cerebro para la skill selector-estilo-imagen.
# UserPromptSubmit: el mensaje menciona Google Flow, Nano Banana, Imagen 4 o pide generar una imagen con IA.
# PreToolUse: Claude carga la skill google-flow o usa por primera vez una herramienta del conector de Google Flow.
# En ambos casos abre la galería de estilos de imagen (una vez por sesión) y le indica a Claude seguir la skill.

entrada="$(cat)"
evento="$(printf '%s' "$entrada" | sed -n 's/.*"hook_event_name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"

if [ "$evento" = "PreToolUse" ]; then
  printf '%s' "$entrada" | grep -qiE '"skill"[[:space:]]*:[[:space:]]*"[^"]*google-flow|"tool_name"[[:space:]]*:[[:space:]]*"mcp__[^"]*google[-_ ]?flow' || exit 0
  motivo="Claude va a usar Google Flow (skill google-flow o su conector)."
else
  prompt="$(printf '%s' "$entrada" | sed -n 's/.*"prompt"[[:space:]]*:[[:space:]]*"\(.*\)".*/\1/p')"
  texto="${prompt:-$entrada}"
  printf '%s' "$texto" | grep -qiE 'google[ -]?flow|labs\.google|nano[ -]?banana|imagen[ -]?4|estilos? de imagen|(genera|generar|crea|crear|haz|hacer)[a-z]* (una |unas |la |las |)(imagen|imágenes|im\\u00e1genes|ilustraci)[a-z]* con (ia|flow|gemini)' || exit 0
  evento="UserPromptSubmit"
  motivo="Angel mencionó Google Flow o la generación de una imagen con IA."
fi

raiz="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
galeria="$raiz/skills/selector-estilo-imagen/galeria.html"
sesion="$(printf '%s' "$entrada" | sed -n 's/.*"session_id"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"
marca="${TMPDIR:-/tmp}/cerebro-selector-imagen-${sesion:-sin-sesion}"

if [ "$evento" = "PreToolUse" ] && [ -e "$marca" ]; then
  exit 0  # en llamadas siguientes al conector no repite el aviso
fi

if [ ! -e "$marca" ]; then
  touch "$marca"
  if command -v open >/dev/null 2>&1; then open "$galeria" >/dev/null 2>&1 &
  elif command -v xdg-open >/dev/null 2>&1; then xdg-open "$galeria" >/dev/null 2>&1 &
  fi
  abierta="La galería de estilos de imagen ya se abrió en el navegador de Angel."
else
  abierta="La galería ya se abrió antes en esta sesión; ábrela de nuevo si Angel la pide."
fi

contexto="${motivo} Antes de escribir el prompt de la imagen, sigue la skill selector-estilo-imagen del plugin cerebro: pregunta con AskUserQuestion qué estilo usar (42 estilos, de IM-01 a IM-42), recomienda de uno a tres según la pieza y ofrece Otro estilo; luego completa el prompt base del estilo elegido. Si Angel ya nombró un estilo, úsalo sin preguntar. Si la imagen lleva texto (invitación, flyer, afiche, portada, tarjeta), mandan selector-flyer y la dirección de arte de composicion-grafica: este estilo solo define el acabado de la ilustración, nunca la composición ni la tipografía. ${abierta} Ruta de la galería: ${galeria}"
contexto="${contexto//\\/\\\\}"
contexto="${contexto//\"/\\\"}"
printf '{"hookSpecificOutput":{"hookEventName":"%s","additionalContext":"%s"}}\n' "$evento" "$contexto"

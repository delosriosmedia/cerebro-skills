#!/usr/bin/env bash
# Hook UserPromptSubmit del plugin cerebro.
# Cuando el mensaje pide un flyer, volante, afiche, póster, cartel, pendón o invitación:
# abre la galería de estilos de flyer (una vez por sesión) y le indica a Claude seguir la skill selector-flyer.

entrada="$(cat)"
prompt="$(printf '%s' "$entrada" | sed -n 's/.*"prompt"[[:space:]]*:[[:space:]]*"\(.*\)".*/\1/p')"
printf '%s' "${prompt:-$entrada}" | grep -qiE 'flyers?\b|volantes? (para|de|del)|afiches?\b|p(o|ó|\\u00f3)ster|carteles?\b|cartel (para|de|del)|pend(o|ó|\\u00f3)n|invitaci(o|ó|\\u00f3)n (para|de|del)' || exit 0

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

contexto="Angel habla de un flyer, afiche, póster, cartel o invitación. Si pide diseñarlo, sigue la skill selector-flyer del plugin cerebro: reúne los textos, pregunta con AskUserQuestion qué estilo usar (36 estilos, de FL-01 a FL-36), recomienda de uno a tres según el propósito y ofrece combinar dos u otro estilo; luego completa el prompt base. Esta skill manda sobre selector-estilo-imagen para piezas con texto. ${abierta} Ruta de la galería: ${galeria}"
contexto="${contexto//\\/\\\\}"
contexto="${contexto//\"/\\\"}"
printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"%s"}}\n' "$contexto"

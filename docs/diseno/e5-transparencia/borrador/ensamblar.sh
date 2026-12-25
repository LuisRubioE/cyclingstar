#!/usr/bin/env bash
# Ensambla el borrador de docs/transparencia.md: las secciones NN-*.md en orden numérico (el §0,
# 00-cabecera.md, la primera si existe). De cada sección quita lo que el redactor dejó para el
# ensamblador detrás del bloque de cierre: «Propuesto para el glosario» y «Dudas para el
# ensamblador» (el esqueleto, «Formato de cada fichero»). Eso no se pierde: está en dudas.md.
# Uso: ./ensamblar.sh [salida] [--comprobar]
#   --comprobar: además ejecuta comprobar.py (la tabla §B, los cierres y la trazabilidad).
set -euo pipefail
cd "$(dirname "$0")"
out="transparencia-v0.md"
comprobar=0
for a in "$@"; do
  case "$a" in
    --comprobar) comprobar=1 ;;
    *) out="$a" ;;
  esac
done
tmp="$out.tmp"
: > "$tmp"
[ -f 00-cabecera.md ] && { cat 00-cabecera.md; printf '\n'; } >> "$tmp"
for f in $(ls [0-9][0-9]-*.md | grep -v '^00-' | sort); do
  awk '
    /^\*\*(Propuesto para el glosario|Dudas para el ensamblador)/ { exit }
    /^[[:space:]]*$/ { nb++; next }
    { for (i = 0; i < nb; i++) print ""; nb = 0; print }
  ' "$f" >> "$tmp"
  printf '\n' >> "$tmp"
done
# Sin la línea en blanco del final.
sed -e :a -e '/^\n*$/{$d;N;ba' -e '}' "$tmp" > "$out"
rm -f "$tmp"
wc -l "$out"
if [ "$comprobar" = 1 ]; then python3 comprobar.py; fi

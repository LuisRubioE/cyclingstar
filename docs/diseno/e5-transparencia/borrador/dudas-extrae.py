#!/usr/bin/env python3
"""Saca de cada sección lo que el redactor dejó para el ensamblador («Propuesto para el glosario»
y «Dudas para el ensamblador») y lo escribe, tal cual y por sección, en la salida estándar.
Se ejecuta desde borrador/."""
import glob, re
for f in sorted(glob.glob('[0-9][0-9]-*.md')):
    if f.startswith('00-'): continue
    L = open(f, encoding='utf-8').read().rstrip('\n').split('\n')
    i = next((k for k, l in enumerate(L) if re.match(r'^\*\*(Propuesto para el glosario|Dudas para el ensamblador)', l)), None)
    if i is None: continue
    cola = [l for l in L[i:]]
    while cola and not cola[-1].strip(): cola.pop()
    print(f'### `{f}`\n')
    print('\n'.join(cola))
    print()

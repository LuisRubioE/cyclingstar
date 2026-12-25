#!/usr/bin/env python3
"""Comprueba el borrador contra el esqueleto y el veredicto. Se ejecuta desde borrador/.

1. Cada fila de la tabla §B de 00-esqueleto.md tiene su fichero, que empieza por «## N. <título de
   §B>» y acaba con una línea «---» y el bloque de cierre: cuatro líneas seguidas, cada una con su
   rótulo en negrita.
2. Cada injerto (I-nn), objeción (O-nn) y hueco (H-nn) de ../juicios/veredicto.json sale en el
   bloque de cierre de alguna sección, y en el de cada sección a la que lo manda la tabla §D del
   esqueleto (las secciones que §D nombra y que no tienen cierre propio, como el §0, no cuentan).
3. Los tamaños contra el techo de §B, contando el fichero sin lo que el ensamblado retira.
Sale con 1 si algo de 1 o de 2 falla; los tamaños solo se avisan.
"""
import glob, json, os, re, sys

ROTULOS = ('Injertos aplicados', 'Objeciones resueltas', 'Huecos rellenados', 'Decisiones de esta sección')
RETIRA = re.compile(r'^\*\*(Propuesto para el glosario|Dudas para el ensamblador)')
mal = 0
esq = open('00-esqueleto.md', encoding='utf-8').read()
filas = re.findall(r'^\|\s*§\s*(\d+)\s*\|([^|]*)\|\s*`?(?:borrador/)?(\d\d-[\w.-]+\.md)`?\s*\|\s*([\d.]+)', esq, re.M)
print(f'tabla §B: {len(filas)} filas')
tot_obj = tot_real = 0
cierres = {}  # número de sección -> texto de sus cuatro líneas de cierre
for n, titulo, fichero, lineas in filas:
    n = int(n)
    obj = int(lineas.replace('.', ''))
    tot_obj += obj
    if not os.path.exists(fichero):
        print(f'  FALTA {fichero} (§{n} {titulo.strip()})'); mal += 1; continue
    L = open(fichero, encoding='utf-8').read().rstrip('\n').split('\n')
    corte = next((i for i, l in enumerate(L) if RETIRA.match(l)), len(L))
    L = L[:corte]
    while L and not L[-1].strip(): L.pop()
    tot_real += len(L)
    avisos = []
    if L[0].strip() != f'## {n}. {titulo.strip()}':
        avisos.append(f'el título no es el de §B: {L[0][:70]!r}')
    cortes = [i for i, l in enumerate(L) if l.strip() == '---']
    if not cortes:
        avisos.append('sin línea «---»'); cierre = []
    else:
        cierre = [l for l in L[cortes[-1] + 1:] if l.strip()]
    if len(cierre) != 4 or any(not c.startswith(f'**{r}') for c, r in zip(cierre, ROTULOS)):
        avisos.append(f'el cierre no son las cuatro líneas con su rótulo ({len(cierre)} líneas: ' + ', '.join(c[:24] for c in cierre) + ')')
    cierres[n] = '\n'.join(cierre)
    tam = f'{len(L)} líneas contra {obj}'
    if len(L) > obj * 1.15: print(f'  (tamaño) {fichero}: {tam}')
    if avisos:
        print(f'  {fichero}: ' + '; '.join(avisos)); mal += 1
print(f'líneas: {tot_real} escritas contra {tot_obj} de techo')
sueltos = sorted(set(glob.glob('[0-9][0-9]-*.md')) - {f for _, _, f, _ in filas} - set(glob.glob('00-*.md')))
if sueltos: print('  ficheros de sección que no están en la tabla §B:', sueltos); mal += 1

def esta(i, texto):
    return re.search(rf'(?<![\w-]){re.escape(i)}(?!\d)', texto) is not None

v = json.load(open('../juicios/veredicto.json', encoding='utf-8'))
todo = '\n'.join(cierres.values())
ids_v = {}
for clave in ('injertos', 'objeciones', 'huecos'):
    ids = [x.get('id') for x in v.get(clave, []) if isinstance(x, dict)]
    ids_v[clave] = ids
    faltan = [i for i in ids if i and not esta(i, todo)]
    print(f'{clave}: {len(ids)} en el veredicto, {len(faltan)} sin bloque de cierre' + (': ' + ', '.join(faltan) if faltan else ''))
    mal += len(faltan)

# La tabla §D: cada id, a qué secciones va.
destinos = {}
for linea in esq.split('\n'):
    m = re.match(r'^\|\s*([IOH]-\d+)\s*\|(.*)\|\s*$', linea)
    if not m: continue
    celdas = [c.strip() for c in m.group(2).split('|')]
    # La celda de las secciones es la que solo tiene «§n», «§n.m» y comas.
    for c in celdas:
        if re.fullmatch(r'(§\d+(\.\d+)?(,\s*|\s+y\s+)?)+', c):
            destinos[m.group(1)] = sorted({int(x) for x in re.findall(r'§(\d+)', c)})
            break
    else:
        print(f'  (aviso) no encuentro la celda de secciones de {m.group(1)}')
todos = [i for ids in ids_v.values() for i in ids]
sin_fila = [i for i in todos if i not in destinos]
if sin_fila: print('  ids del veredicto sin fila en §D del esqueleto: ' + ', '.join(sin_fila)); mal += 1
de_mas = [i for i in destinos if i not in todos]
if de_mas: print('  ids de §D que no están en el veredicto: ' + ', '.join(de_mas)); mal += 1
huecos_dest = []
for i, secs in sorted(destinos.items(), key=lambda kv: (kv[0][0], int(kv[0][2:]))):
    for s in secs:
        if s in cierres and not esta(i, cierres[s]):
            huecos_dest.append(f'{i}→§{s}')
print(f'§D: {len(destinos)} ids con destino; {len(huecos_dest)} destinos sin su id en el cierre' + (': ' + ', '.join(huecos_dest) if huecos_dest else ''))
mal += len(huecos_dest)
sys.exit(1 if mal else 0)

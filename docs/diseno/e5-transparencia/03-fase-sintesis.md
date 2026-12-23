# E5 · Fase 4: la síntesis (veredicto, esqueleto, glosario, decisiones y redacción)

La síntesis produce el borrador de `docs/transparencia.md` en `borrador/`, como hizo E4 en
`docs/diseno/e4-cuenta/borrador/` (mira su `00-esqueleto.md`, su `00-decisiones.md` y una o dos
secciones como modelo de densidad; no hace falta leerlo entero). Se hace en tres pasos: UN arquitecto
escribe el veredicto, el esqueleto, el glosario y las decisiones cerradas; UN redactor escribe todas
las secciones, obedeciendo al esqueleto; y el orquestador las ensambla en
`borrador/transparencia-v0.md`. En modo ahorro no hay página de opciones: las decisiones de gusto van
al documento con sus alternativas escritas.

## 4a. El arquitecto

Lee `00-encargo.md` (con su §9, que manda), los tres mapas con su anexo, las dos propuestas y los dos
juicios (`juicios/*.md` y `juicios/*.json`). Escribe cuatro ficheros:

1. `juicios/veredicto.json`, en el formato de `docs/diseno/e4-cuenta/juicios/veredicto.json`: los
   dos juicios resumidos; la base (si los dos jueces coinciden, esa; si no, por suma de las
   puntuaciones de los dos, y si aún empatan, la que sume más en el eje `verdad`; dilo con el
   cálculo); la lista ÚNICA de injertos con id `I-nn`, origen, destino en el esqueleto y estado
   `pendiente`; las objeciones a la base fundidas y numeradas `O-nn`; los huecos `H-nn`; las
   contradicciones de hecho entre propuestas `X-nn` con la resolución de los jueces y su evidencia; y
   las decisiones del dueño con sus alternativas.
2. `borrador/00-glosario.md`: el vocabulario ÚNICO del documento final: cada tabla y columna, cada
   ruta de la API, cada constante con su valor, cada tipo TypeScript, cada clase de cambio de la
   regla, cada campo de una nota, cada frase del catálogo (por su id), cada aviso (por su id), cada
   pantalla y componente con su fichero, cada test, cada PR del plan, y los términos de pantalla en
   inglés. Una línea de definición por entrada. Si el redactor necesita algo nuevo, lo añade al final
   de su sección en un bloque «Propuesto para el glosario».
3. `borrador/00-decisiones.md`: cada contradicción de hecho o de diseño entre las propuestas, cerrada
   con una decisión `D-nn` y su evidencia (qué lleva nota y qué no; dónde se guarda una nota y su
   relación con `docs/balance.md`; el candado; el pasado; si una nota avisa; de qué etapas hay
   explicación; qué se congela al correr y qué se calcula al leer; cada frase dudosa del catálogo;
   cómo se cumple «ir a verlo» sin acta y sin URL de momento; lo que se le pide al motor y el diseño
   sin ello; las clases de la regla y su criterio; qué es «entrar»; los dos tiempos y el hecho que
   los separa; la antelación; el orden del plan…), y las decisiones del dueño `DD-nn` con su valor
   por defecto. Las del 23 de diciembre (`00-encargo.md` §9.1) van al principio como `D-00a` en
   adelante y mandan sobre todo lo demás. El redactor NO reabre estas decisiones.
4. `borrador/00-esqueleto.md`: la lista completa de secciones de `docs/transparencia.md`, en el orden
   final, con numeración `§N`, y para cada una: título, fichero `borrador/NN-<nombre>.md`, tamaño
   objetivo en líneas, qué contiene (con las tablas, constantes, tipos y textos que tiene que
   escribir enteros), de qué secciones de qué propuesta sale, qué injertos recibe, qué objeciones
   resuelve y qué huecos rellena. Una tabla `§B` con una fila por sección (`| §N | título |
borrador/NN-x.md | líneas |`), que es la que lee el ensamblado. El total objetivo es de **700 a
   1.200 líneas**, en un solo lote.

La estructura debe cubrir como mínimo: la cabecera y el resumen (los escribe el orquestador al final:
resérvale el §0); lo que ya existe y lo que el encargo daba por hecho (el inventario honesto de
`00-encargo.md` §2, con lo que los mapas corrigieron); los principios; **las notas de versión** (qué
lleva nota, la forma, dónde se guarda, el candado, dónde se lee, una nota de ejemplo entera sobre la
v91, el pasado, el aviso, E10); **«por qué perdí»** (el alcance, la estructura, el catálogo de frases
con su dato, su condición, su plantilla en inglés y adónde apunta, el cruce de las once palancas, lo
que se dice cuando el dato no existe, lo que se le pide al motor en su PR aparte y el diseño sin
ello, el velo y el coste); **la regla de entrada** (las clases con su criterio comprobable, qué es
«entrar», los dos tiempos, la antelación, la vuelta a medias, la urgencia, dónde vive la regla y la
frase de las condiciones); cómo encajan las tres; los datos y las migraciones; la API; las pantallas
(cada una dibujada en texto a 360 px, con sus estados y sus textos en inglés); las constantes; los
tests; **el plan por PR, tests primero**, como el §18 de `docs/cuenta.md` (cada PR con lo que entra,
sus tests antes que su código, su dependencia, su coste, lo que ve el dueño al acabarlo y su marcha
atrás); los riesgos y lo que se mide; las fronteras; los documentos y las pantallas de hoy que dicen
algo falso y hay que corregir; **las decisiones del dueño**, como el §20 de `docs/cuenta.md` (cada
una con su valor por defecto razonado, lo que cambia si elige otra cosa y cuándo hace falta la
respuesta); y los apéndices (los injertos y dónde cayeron, las objeciones y lo desestimado, y la
cobertura del encargo).

## 4b. El redactor

Lee `00-encargo.md`, `borrador/00-esqueleto.md`, `borrador/00-glosario.md`,
`borrador/00-decisiones.md`, `juicios/veredicto.json`, la propuesta base entera, y las secciones de
la otra propuesta y de los mapas que el esqueleto cita. Escribe un fichero por sección, en el orden
del esqueleto y guardando cada uno al terminarlo, en el registro de `docs/cuenta.md`: constantes con
su valor y su porqué, flujos con todos sus estados, pantallas dibujadas en texto con sus textos en
inglés, notas y frases enteras en inglés, tipos en TypeScript estricto, citas de línea al código de
hoy. Cada fichero empieza por `## N. <título>` y acaba con una línea `---` seguida de los bloques de
cierre: «Injertos aplicados» (por id), «Objeciones resueltas» (por id), «Huecos rellenados» (por id),
«Decisiones de esta sección» (lo que el esqueleto dejó abierto y has decidido, `N-a`, `N-b`…) y, si
hace falta, «Propuesto para el glosario». Nada de rayas ni guiones en medio de frase. Si al empezar
ya hay secciones escritas en `borrador/`, son de un intento anterior que se cortó: compruébalas
contra el esqueleto y continúa desde la primera que falte.

## 4c. El ensamblado

Lo hace el orquestador con `borrador/ensamblar.sh` (adaptado del de E4): concatena las secciones en
el orden de la tabla `§B` en `borrador/transparencia-v0.md`, quita los bloques «Propuesto para el
glosario» tras fundirlos en el glosario, comprueba que cada injerto, objeción y hueco del veredicto
está en el bloque de cierre de alguna sección, y anota en `borrador/dudas.md` las incoherencias entre
secciones.

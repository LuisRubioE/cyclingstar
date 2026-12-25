# E5 · Estado del proceso de diseño

Estado: **fase 4 hecha, fases 5 y 6 en marcha**, el 25 de diciembre de 2026 por la mañana. La
síntesis está escrita, revisada y ensamblada en `borrador/transparencia-v0.md`: diecisiete secciones
y 1.136 líneas, sobre la base `incremental` (67 a 65 en la suma de los dos jueces) con lo que el
jugador lee traído de `jugador`. Los dos refutadores, el corrector y el auditor corren desde la
mañana del 25, uno tras otro. El dueño contestó las cuatro preguntas de la fase 0 con «Usar
recomendaciones» y una quinta con un sí (`00-encargo.md` §9), y pidió no parar entre fases.

Empezado el 23 de diciembre de 2026 sobre `8e2eb4e` (`main`, «E4 PR 19»: E2 en producción y
encendido, E3 implementado, E4 implementado salvo su PR 15, y el motor v91). El documento final será
`docs/transparencia.md`. Este fichero se actualiza al terminar cada fase, con commit y push en la
rama `claude/charming-mendel-7mr051`, para poder retomar el trabajo si la sesión se corta.

## Hecho

- **Fase 0, el reconocimiento** (23 de diciembre de 2026): `00-encargo.md`, el brief de todos los
  agentes, con el encargo resumido en cuatro puntos y el inventario de lo que el código de hoy
  desmiente del encargo (§2). Lo principal:
  - `checkReplay` solo compara dos números de versión, no hay ningún sello en `stage_snapshots` y el
    snapshot no se le puede dar a un jugador, así que «verificable» no puede apoyarse en entregar la
    entrada de la etapa (§2.1).
  - «Por qué perdí» ya existe a trozos en cuatro sitios (`Your last race`, el parte del corredor con
    el km del descuelgue y de la pájara, la línea temporal y los sucesos congelados). Lo que falta es
    el cruce de la orden con lo hecho y su porqué, R23.6 de la táctica, que nadie hizo y que E2 dejó
    a E5 (§2.2 y §2.3).
  - No hay ninguna nota de versión ni ningún canal para ella, y las condiciones no dicen que el motor
    cambia (§2.3).
  - Producción, por `GET /health`: motor v91, día de juego 329, un día de juego cada 6 horas, y el
    primer cambio de temporada con E2 encendido, el 1 de enero de 2027 a las 07:18:31 UTC (§2.5).
- `00-fase-mapas.md`, las instrucciones de los tres cartógrafos.
- **Las respuestas del dueño** (23 de diciembre): «Usar recomendaciones» a las cuatro preguntas. El
  mundo de hoy se trata como mundo de pruebas, la regla de entrada es por clases, E5 puede pedir al
  motor ganchos que solo observan si los mapas demuestran que hacen falta y en un PR aparte, y
  «verificable» es que cada frase apunta a un momento guardado que el jugador puede ir a ver
  (`00-encargo.md` §9.1).
- **El ritmo de las versiones, medido con git** (`mapas/00-versiones-git.md`): las 91 versiones
  entraron en `main` en 63 veces entre el 30 de julio y el 2 de octubre de 2026, y desde la v91 (el
  2 de octubre a las 19:05 UTC, unas doce horas después de nacer el mundo de hoy) no ha habido
  ninguna subida en 81 días, aunque diez commits tocan `packages/engine/src`.
- **Fase 1, mapas 01 y 02** (23 de diciembre): `mapas/01-motor-y-replay.md` y
  `mapas/02-lo-que-se-cuenta.md`, 338 líneas cada uno. El orquestador los revisó: unas cincuenta
  citas abiertas contra el código, una comprobación mecánica de fichero y línea, las cuentas del
  calendario vueltas a correr y el guion de identidad del motor leído. En lo comprobado no apareció
  ningún error. Lo que cambian:
  - Mientras la versión no suba, el motor de hoy repite entera la etapa guardada (medido, 8 de 8), y
    los diez commits que tocaron el motor desde la v91 no cambiaron ninguna carrera (medido, 24 de
    24). Eso deja de valer en la primera subida de versión (mapa 01 §4 y §5).
  - Lo que decide la etapa de un corredor no sale del bucle: sus piernas del día, su apetito de
    atacar, el dado de la aduana. De 54 plantillas de suceso solo nueve llevan una causa, casi todas
    de equipo (mapa 01 §2 y §3).
  - El motor no lee la palanca `chasePolicy` ni dos de las seis formas de la cita, y la pantalla de
    órdenes las ofrece con su texto de efecto (mapa 01 §1; mapa 02 §2).
  - `How the stage unfolded` contradice a la etapa guardada en cuatro de las seis etapas congeladas,
    y al 58 % de los que llegan `What happened to you` les diría que rodaron en el pelotón (mapa 02
    §1).
  - Desde W4 `Report` es solo la tabla del resultado, la radio no se sirve y ninguna URL abre `Watch`
    en un km: hoy no hay adónde mandar al jugador a «verlo» (mapa 02 §4). Toca a la cuarta respuesta
    del dueño, y el brief lo dice en su §9.1.
  - Ninguna ruta de jugador dice con qué versión se corrió una etapa, y `Engine version` solo lo ve
    quien no ha entrado (mapa 02 §8).
  - El cambio de temporada cae en un hueco de 64 días de juego sin carreras, 16 reales, y ninguna
    carrera cruza (mapa 01 §7).
- **Fase 1, mapa 03** (23 y 24 de diciembre): `mapas/03-corpus.md`, con 27 citas textuales del
  dueño, 20 de documentos, la serie de la v66 a la v91 fila a fila y 14 contradicciones. A su agente
  lo cortó el límite de uso a las 21:50 UTC del 23, con el fichero ya entero y a media comprobación
  final. El orquestador terminó la revisión: las 252 comprobaciones de cita que el agente dejó
  escritas (251 cuadran, y la otra era una línea corrida, ya corregida) y 16 propias contra los
  ficheros y contra git. Corrigió además una frase de su §3.2 que confundía dos cuentas de doce. Lo
  que cambia:
  - El dueño solo ha dicho una frase sobre la regla, y es una objeción: «El motor no debe cambiar
    tanto una vez que el juego lo consideremos acabado, testeado, y hagamos el reset.» Las notas y el
    «por qué perdí» nacen en la agenda, no en una petición suya (mapa 03 §1 y §5).
  - Lo que sí ha pedido con sus palabras es entender lo que hizo su corredor: «algo habrá hecho, digo
    yo» (mapa 03, [DUEÑO 9] a [DUEÑO 17]).
  - La regla por clases no cubre la serie real: de las 26 versiones que van de la v66 a la v91, doce
    no caen en ninguna de sus dos clases y tres caen en las dos (mapa 03 §3.2).
  - El número de versión no mide lo que el jugador nota: nueve cambios que se ven no lo subieron
    (mapa 03 §3.3).
  - El mundo de hoy nació de un reinicio, el del 2 de octubre, y `Terms` no avisa de que el motor
    cambia (mapa 03, [DOC 16] y [DOC 18]).
- **El brief, corregido con los mapas**: trece afirmaciones de su §2 con los mapas 01 y 02, y cuatro
  cosas más con el 03 (`00-encargo.md` §2.7).
- **Las instrucciones de las propuestas, completas**: `01-fase-propuestas.md` lleva ya los 28 hechos
  que salen de las respuestas del dueño y de los tres mapas.
- **Fase 2, la propuesta `jugador`** (24 de diciembre): `propuestas/jugador.md`, 499 líneas y un plan
  de diez PR. Su idea: el jugador que pierde tiene tres preguntas y cada pieza contesta una. Dónde se
  le fue la etapa lo contesta un `Debrief` que sale del hueco de su corredor con el ganador en cada
  km, leído de la línea guardada y no de los sucesos. Si sirvieron sus órdenes lo contesta un cruce
  de las once columnas con cinco veredictos. Y si ha cambiado algo, las `Engine notes`, atadas a lo
  que el jugador nota y no a que suba la versión. Al motor le pide, en su PR aparte, las piernas del
  día y qué pasó en la cita. Todavía no la ha revisado ningún juez.
- **Una corrección más al mapa 03**, que encontró esa propuesta y comprobó el orquestador: el dueño
  sí contestó a la pregunta que le dejaba la v91, y la respuesta está en el código desde el 2 de
  octubre (`apps/web/src/domain/raceOrdersDraft.ts` l. 84 a 100).
- **Fase 2, la propuesta `incremental`** (24 de diciembre): `propuestas/incremental.md`, 532 líneas
  y un plan de once PR. Su idea: E5 cabe en lo que ya se guarda, sin tablas, columnas ni migraciones
  nuevas. Las notas son un fichero tipado del repositorio que viaja en el commit del cambio, con un
  candado de tres tests; uno de ellos, una huella del código del motor, obliga a declarar también el
  cambio que no sube la versión. «Por qué perdí» se calcula al leer, alrededor del último km en que
  el corredor iba a la altura del ganador, con un catálogo de 31 frases. Y la regla es un campo de
  la nota, con cinco clases que colocan las 26 versiones de la v66 a la v91; «entrar en el cambio de
  temporada» es desplegar dentro del hueco de 64 días de juego sin carreras.
- **Fase 3, los dos juicios** (24 de diciembre): `juicios/motor-coste.md` y `juicios/cobertura.md`,
  cada uno con su `.json`. Entre los dos repitieron 48 afirmaciones de las propuestas: 22 salieron
  ciertas, 20 a medias y 6 falsas. El juez del motor y del coste da `incremental` por 36 a 33: no
  pide migración, no toca el tick ni el motor, y su primer PR ya quita lo falso que hoy cuenta
  `Your last race`. El de la cobertura da `jugador` por 32 a 31: lo que el jugador lee está mejor
  contado ahí. No coinciden, así que manda la suma (`03-fase-sintesis.md`): la base es
  `incremental`, por 67 a 65. Los dos coinciden en qué pone cada una: de `incremental`, el armazón y
  el coste; de `jugador`, lo que el jugador lee (la clase del momento decidida por los relojes de
  grupo, todos los sucesos de su corredor, el km traducido al que `Watch` entiende y el «desde» en
  día de juego). Lo más grave que hallaron:
  - Las dos propuestas escribían reglas del motor que el código desmiente: quién disputa una cima y
    una meta volante, a quién nombra un suceso de ataque y dónde se cobra el negarse a relevar. El
    orquestador lo comprobó en `packages/engine/src/stage/simulate.ts`, y tienen razón los jueces.
  - `jugador` levantaba una columna nueva sobre una premisa falsa: que después no se puede saber si
    una orden venía de una hoja. La forma de la orden guardada lo dice.
  - `incremental` dejaba a medias dos peticiones del encargo: «qué hizo su corredor» se quedaba en
    una ventana de cuatro km alrededor de la decisión, y el «desde cuándo» era una fecha tecleada
    por quien fusiona.
- **Tres correcciones más a los mapas**, halladas por la propuesta `incremental`, repetidas por los
  jueces y comprobadas por el orquestador: la forma de la orden guardada sí separa hoja de no hoja
  (mapa 02 §2); de las siete metas del día el motor solo deriva algo de cuatro (mapa 01, punto 4 del
  resumen); y las cifras de la v91 que daba el mapa 03 eran las de después del arreglo. Están en
  `00-encargo.md` §2.7. Las propuestas y los juicios citan las líneas de los mapas tal como estaban
  en el commit `919a3f2`.
- **Fase 4, la síntesis** (24 y 25 de diciembre). El arquitecto dejó el veredicto
  (`juicios/veredicto.json`: 36 injertos, 43 objeciones, 19 huecos, 20 contradicciones de hecho y 14
  decisiones del dueño), el glosario, 54 decisiones `D-nn` y el esqueleto. El redactor escribió las
  diecisiete secciones; el límite de uso lo cortó tras la séptima y terminó al relanzar el flujo,
  sin perder nada. Lo que el diseño es:
  - **Sin tablas, columnas ni migraciones** en el diseño base (PR 1 a 8). Las notas son un registro
    tipado del repositorio, con un candado de cinco cierres, y nacen tres notas y diecisiete reglas
    de base, «así corre hoy».
  - **«Por qué perdí» es la página `Debrief`**, calculada al leer de cuatro tablas congeladas: seis
    bloques, el punto de giro decidido por los relojes de grupo, el cruce de las once palancas con
    cinco estados, y un recibo por frase que dice de qué registro sale y desde qué km verlo.
  - **La regla es por clases**, con tres preguntas de sí o no, y «entrar en el cambio de temporada»
    es desplegar dentro del hueco sin carreras. Mientras el mundo sea de pruebas, todo entra cuando
    esté, con su nota.
  - **Once PR**: ocho del diseño base (unos 12 días, estimados) y tres aparte (el enlace de `Watch`
    a un km, el aviso del navegador y el gancho del motor).
  - **Catorce decisiones del dueño**, DD-01 a DD-14, cada una con su valor por defecto.
- **La revisión del orquestador** (25 de diciembre): las diecisiete secciones leídas enteras, unas
  ciento veinte citas abiertas contra el código, y el ensamblado comprobado con
  `borrador/comprobar.py` (cada fila de la tabla §B con su fichero, cada injerto, objeción y hueco
  en el bloque de cierre de la sección a la que el esqueleto lo manda). Sus once hallazgos van al
  corrector en `refutaciones/hallazgos-orquestador.json`, y lo que hizo con cada duda del redactor,
  en `borrador/dudas.md`. Lo principal:
  - **Los puntos del sprint mezclan dos cosas** (grave). El resultado guarda juntos los puntos de
    las metas volantes y los de la línea de meta, y cuatro frases del cruce se los atribuían a la
    casilla `Points-jersey sprints`. El dato exacto, pancarta a pancarta, ya se guarda en la línea
    de la etapa y nadie lo usaba.
  - **Qué impide hoy fusionar y qué despliega**, que los mapas no habían podido comprobar: `main`
    solo tiene las reglas de no borrar y no reescribir, así que un PR en rojo se puede fusionar; el
    repositorio es público, así que una regla de checks obligatorios sí se aplicaría; y Railway
    despliega al fusionar y, con `Wait for CI`, salta un commit en rojo.
  - `debrief` colgaba de la última etapa acabada y tenía que hablar de la última empezada; en una
    cima solo paga quien puntúa; y a la etapa sin línea le faltaban tres frases.
- El entorno: un clon de `8e2eb4e` en `<scratchpad>/repo`, con `pnpm install --frozen-lockfile` y
  `pnpm exec tsc -b` hechos, y un test del motor en verde.

## Lo que queda

1. **Fases 5 y 6**: dos refutadores (contra el motor y el código; por cobertura y contra el dueño),
   un corrector y un auditor. En marcha.
2. **Fase 7**: la cabecera, el ensamblado en `docs/transparencia.md` y el PR en borrador.

## El coste, medido

| Agente                                                | Tokens  | Llamadas a herramientas | Minutos |
| ----------------------------------------------------- | ------- | ----------------------- | ------- |
| mapa 01                                               | 335.075 | 460                     | 102     |
| mapa 02                                               | 341.702 | 376                     | 63      |
| mapa 03, primer intento                               | 144.362 | 47                      | 5       |
| mapa 03, segundo intento                              | 329.187 | 182                     | 38      |
| propuesta `jugador`, y 13 minutos de la `incremental` | 581.511 | 264                     | 79      |
| propuesta `incremental`                               | 337.026 | 102                     | 51      |
| juez `motor-coste`                                    | 229.992 | 82                      | 33      |
| juez `cobertura`                                      | 339.518 | 101                     | 40      |
| arquitecto, y 24 minutos del redactor                 | 513.819 | 312                     | 111     |
| redactor, al relanzar                                 | 282.392 | 239                     | 53      |

El primer intento del mapa 03 se perdió: la cuenta llegó a su límite de uso de cinco horas a las
19:21 UTC del 23 de diciembre y el límite se levantó a las 20:50 UTC. Al segundo intento lo cortó
otro límite, el de uso del modelo, a las 21:50 UTC, cuarenta minutos después de abrirse la ventana
nueva; ese se repuso a las 12:00 UTC del 24. Esta vez no se perdió nada, porque el fichero ya estaba
entero. La ventana de las 13:00 a las 18:00 UTC del 24 se agotó a las 14:29 UTC, con una propuesta
entera y trece minutos de la otra. En la ventana de las 18:00 a las 23:00 UTC cupieron la propuesta
`incremental` y los dos jueces, sin ningún corte. La ventana siguiente empezó con el primer uso tras
la reposición, a las 18:20 UTC, y no en la hora en punto: el arquitecto acabó a las 22:04 y al
redactor lo cortó el límite a las 22:28, con siete secciones escritas. Se relanzó a las 04:11 UTC del
25 con el mismo flujo, que guardaba hecho lo del arquitecto, y acabó a las 05:04. Quedan cuatro
agentes.

**Lo que de verdad gasta**, medido en la transcripción de la propuesta `jugador`: 220 llamadas al
modelo, y en cada una se relee todo el contexto. Fueron 50 millones de tokens releídos, 0,9 millones
escritos y 0,39 millones de salida. La columna Tokens de la tabla es la cifra que da el flujo y se
queda muy corta. Un agente empieza con unos 64 mil tokens de sistema, y leer el brief, las
instrucciones y los mapas le sumaba otros 125 mil antes de hacer nada. De ahí salen dos cambios: las
copias de lectura sin el relleno de las tablas y pedir a los agentes que agrupen sus comandos. Con
los dos cambios, la propuesta `incremental` dio 95 llamadas al modelo y releyó 21 millones de
tokens, y los dos jueces dieron 63 y 100 llamadas y releyeron 11,6 y 22,2 millones. Los tres juntos
gastaron más o menos lo que la propuesta `jugador` sola, y cupieron en una sola ventana de cinco
horas.

## Decisiones del proceso

- **Modo ahorro desde el principio** (pedido del dueño): un solo agente a la vez, del mismo modelo
  que el orquestador; trece agentes en total (tres mapas, dos propuestas, dos jueces, un arquitecto,
  un redactor, dos refutadores, un corrector y un auditor), frente a los dieciocho de E4; documento
  de 700 a 1.200 líneas en un solo lote.
- **La sesión arrancó sobre otro repositorio** (`LuisRubioE/HIS`). El orquestador adjuntó
  `LuisRubioE/cyclingstar`, lo clonó en `/home/user/cyclingstar` y trabaja en la rama
  `claude/charming-mendel-7mr051`, que es el nombre de rama que la sesión asignó. `HIS` no se toca.
- **El clon empezó superficial y se completó el 23 de diciembre** (`git fetch --unshallow origin
main`), cuando el dueño pidió clonar el repositorio en la sesión. Desde entonces hay historia de
  git, y los mapas 01 y 02 ya la usaron.
- **Un corte por el límite de uso no debe perder trabajo.** Desde el mapa 03, cada agente crea su
  fichero pronto y lo va guardando, y sus instrucciones dicen que, si el fichero ya existe al
  empezar, es de un intento suyo anterior y se continúa desde él. Cada fase es un flujo que se puede
  relanzar desde el agente que se cortó.
- **Hay dos límites de uso, y tras un corte no se retoma solo.** El de cinco horas, cuya ventana empieza
  con el primer uso tras la reposición, y el del modelo, que se repone a las 12:00 UTC. Hasta el 25
  de diciembre el orquestador dejaba una comprobación programada tras cada reposición, para relanzar
  el flujo cortado. Ese día el dueño pidió lo contrario, textual: «A partir de ahora si el límite de
  uso te corta, no retomes hasta que yo te lo pida expresamente». Se borraron las tres comprobaciones
  que quedaban. Un flujo cortado se relanza desde el agente que se cortó, y solo cuando el dueño lo
  pida.
- **El dueño pidió no parar entre fases** (23 de diciembre, textual: «Cuando acabe eso sigue con lo
  siguiente, no pares por favor hasta llegar al límite»). Las fases se encadenan sin preguntarle, con
  los valores por defecto, y lo que sea decisión suya queda escrito en el documento final.
- **Menos paradas del orquestador, para gastar menos**: cada vez que el orquestador retoma la sesión
  relee todo su contexto, así que las fases 2 y 3 van en un solo flujo (dos propuestas y dos jueces),
  la 4 en otro (arquitecto y redactor) y las 5 y 6 en otro (dos refutadores, corrector y auditor). El
  orquestador revisa, da formato y sube a la rama entre flujo y flujo.
- **Los agentes escriben una vez y corrigen en el sitio.** El mapa 02 reescribió su borrador entero
  más de diez veces, que es un tercio de lo que gastó. Desde las propuestas, las instrucciones lo
  prohíben.
- **Los agentes leen copias sin relleno.** El formateador alinea las tablas con espacios y eso dobla
  el tamaño de los mapas (los documentos del diseño pasan de 533 KB a 330 KB sin él).
  `<scratchpad>/orquestador/compacta.py` deja en `<scratchpad>/lectura/` una copia de cada documento
  con el mismo texto y las mismas líneas; los agentes leen de ahí y escriben en el repositorio. Las
  propuestas van en otra carpeta, para que un proponente no tropiece con la otra.
- **Los jueces no leen los tres mapas enteros**: cada uno lee entero el de su foco y el resumen de
  los demás, y va a la sección concreta cuando comprueba una afirmación.
- **El orquestador comprueba en el código lo que los jueces dan por falso** antes de pasarlo a la
  síntesis, y le deja escrito al arquitecto lo que revisó: las sumas, que las listas del juez que
  eligió la otra base están escritas contra ella, y seis hechos comprobados.
- **Los commits terminan con los dos trailers tal como los da la sesión**, que es lo que pide el
  dueño. Fuera de esos trailers, ningún commit ni PR nombra un modelo.
- **El PR del diseño se abre en borrador al ensamblar**, como en E4. Hasta entonces, cada fase se
  empuja a la rama.
- **Las fases que no dependen de las respuestas del dueño no esperan**: los mapas se lanzaron a la
  vez que se le preguntaba. Las propuestas sí esperaron.

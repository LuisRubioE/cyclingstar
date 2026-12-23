# E5 · Fase 1: instrucciones comunes a los tres cartógrafos

Lee antes `00-encargo.md` entero, con su §2 (lo que el código de hoy desmiente del encargo) y su §9
(lo que el dueño ha contestado y lo que no). Un mapa no propone nada: dice **qué hay hoy**, con su
línea, y **qué falta**, con su prueba. Es la base de hechos que leerán las dos propuestas, los dos
jueces y los dos refutadores, así que un error aquí se multiplica por seis. Modelo de densidad y de
formato: `docs/diseno/e4-cuenta/mapas/03-datos-y-ausencia.md` y `04-documentos.md`.

## Estructura obligatoria

0. **Cabecera**: los ficheros leídos, con sus líneas, y el commit (`8e2eb4e`).
1. **Resumen** (10 a 25 líneas): los cinco a ocho hechos que más condicionan el diseño de E5, cada
   uno con su sección del mapa.
2. **Secciones numeradas** (`§1`, `§2`…), para que los demás citen «mapa 01 §4». Tablas donde haya
   que comparar o contar. Cada fila con fichero y línea.
3. **Lo que este mapa no ha podido comprobar**, y por qué.

Tamaño: **150 a 300 líneas**. Las reglas de escritura son las de `00-encargo.md` §7. Escribe solo tu
fichero. Trabaja en `<scratchpad>/<tu-mapa>/`, con el clon de `<scratchpad>/repo`, que ya está
instalado y compilado (no compiles ni instales en el repositorio de verdad). Lo que midas en local,
dilo con el comando y su salida resumida. **Producción, solo GET de lectura.**

**Antes de terminar**, vuelve a abrir cada fichero y línea que cites en tu resumen y en tus tablas y
comprueba que dice lo que escribes. Una cita mal copiada es el fallo más caro de esta fase.

**El `00-encargo.md` §2 es del orquestador y puede estar equivocado**: si lo que lees lo desmiente,
dilo en tu resumen con la línea.

## Los tres encargos

### Mapa 01 · El motor, el replay y las versiones (`mapas/01-motor-y-replay.md`)

- **La etapa de punta a punta.** Qué entra (`StageInput`: qué lleva de cada corredor y de sus
  órdenes), de qué se hace la semilla (`stageSeed`, los subflujos con nombre) y qué sale
  (`StageOutput`, campo a campo). Una tabla: cada campo de la salida, dónde se guarda (tabla y
  columna), quién lo lee y si el jugador lo ve. Lo que el motor calcula y nadie guarda (`tank`,
  `workUnits`, `customsRevisions` y lo que haya).
- **Los sucesos.** Cada `tipo` y `plantilla` de `RaceEvent` que el motor emite hoy, con las claves de
  sus `datos`, si se narra o es telemetría (`narra: 0`) y si dice algo de la suerte de UN corredor
  (se descolgó, reventó, atacó y le cazaron, se cayó, quedó encerrado en el sprint). Cuéntalos sobre
  etapas de verdad: las seis congeladas de `apps/api/src/__fixtures__/broadcast/` o unas cuantas
  corridas en el scratchpad. Di cuáles llevan una CAUSA y cuáles solo un hecho.
- **Lo que el motor decide y no cuenta.** Para las decisiones que deciden la etapa de un corredor
  (atacar o no en su cita, saltar a una rueda, perseguir, soltarse en un puerto, la pájara, la
  colocación en el sprint, quedar cortado en un abanico, trabajar para otro): dónde se decide, con
  qué variables (el apetito, los vetos, la aduana, el depósito, la carta del equipo) y qué de eso
  llega a `events`, a `efforts`, a la sonda o a ningún sitio. Es la lista de los «porqués» que hoy
  solo viven dentro del bucle. Para cada uno, si un gancho de observación como los tres de E2
  (`onEvent`, `onBanner`, `onTimeTrialRide`; `docs/retransmision.md` §5.2) podría sacarlo sin cambiar
  ninguna carrera, y lo que costó aquel precedente (los PR 4a y 4b de E2 y los bancos del CI,
  `.github/workflows/ci.yml`, el trabajo `benches`, l. 114 a 265).
- **`checkReplay` y volver a correr.** Qué hace, quién la llama, qué test prueba que la misma entrada
  y la misma semilla dan la misma carrera, y qué le pasa a cada pieza guardada con una subida de
  versión (la tabla de `docs/retransmision.md` §19.5 y la de `docs/balance.md` l. 18012 a 18019,
  comprobadas contra el código de hoy). Mide en el scratchpad cuánto tarda en volver a correrse una
  etapa de campo grande.
- **La versión.** La regla de cuándo sube (`Claude.md` l. 13 y la doctrina de E2), el test que la
  fija, y qué arrastra una subida en el código (la semilla, los tests re-sellados, los bancos).
- **Cómo entra hoy un cambio en producción.** Del PR fusionado al primer tick que corre con él
  (`docs/ops.md` l. 276 a 301, `railway.json`, `railway.tick.json`). Los precedentes de una entrada
  cuidada: congelar antes de desplegar y la transición de diez días de la v87 (`ops.md` l. 303 a 363,
  `packages/db/src/transicionE1.ts`, `raceRoutes.ts`), y los interruptores de entorno de E2
  (`apps/api/src/env.ts`). Qué haría falta para que un cambio del motor «empiece a valer el día de
  juego D» en lugar de al desplegar, dicho como hecho del código (el motor es una versión por
  proceso), sin proponer.
- **El cambio de temporada y el calendario.** Cuándo ocurre exactamente y qué hace
  (`packages/db/src/tick.ts`, `rollover.ts`), su fecha real en producción (`00-encargo.md` §2.5), si
  hay carreras que cruzan de una temporada a otra, cuántos días de juego de una temporada no tienen
  ninguna carrera en marcha, cuántas carreras hay a medias en un día cualquiera y cuánto dura la más
  larga en días reales. Calculado en el scratchpad sobre `SEASON_CALENDAR`.
- **Lo que se guarda y hasta cuándo.** Cuánto pesan el snapshot, la línea y el parte de una etapa, y
  si algo los borra (`packages/db/src/purge.ts`, el reinicio del mundo): una explicación de una etapa
  vieja necesita que sus datos sigan ahí.

### Mapa 02 · Lo que se cuenta hoy, de dato a pantalla (`mapas/02-lo-que-se-cuenta.md`)

Lee antes el mapa 01, que ya estará escrito, y no repitas su lectura del motor.

- **`Your last race`, de punta a punta.** De `getRiderLastRaceReport` a la ruta, al esquema
  (`lastRaceResponseSchema`) y a las dos pantallas que lo pintan (`LastRaceReport.tsx` y
  `LastRaceCard` en `Home.tsx`): cada campo, de dónde sale y el texto de pantalla tal cual. Las ocho
  frases del veredicto (`raceVerdict`) y cuándo sale cada una; con ejemplos, cuáles afirman algo que
  los datos no dicen.
- **Las órdenes.** Lo que el jugador puede poner (`RaceOrders.tsx`, palanca a palanca, con su rótulo
  de pantalla), lo que se guarda (`stage_orders`), lo que entra al motor (`StageInput`, en
  `stageRun.ts`), lo que el informe enseña y lo que se calla, y qué órdenes corre quien no pone
  ninguna. Las reglas de `orderAdvice`, una a una.
- **El parte.** De `rider_daily_log.parte` a su ruta y a `RaceEffortLog`: los textos, el velo y en qué
  pantalla vive.
- **`Report`, `Watch` y la radio, vistos desde UN corredor.** Qué dice cada uno del corredor propio,
  si `Watch` lo sigue o lo nombra siempre, y si una dirección puede abrir `Watch` o el acta en un km o
  en un segundo concreto (un enlace «míralo aquí»). Los momentos (`riderMomentsOf`).
- **La línea, por la red.** Qué manda la cabecera y qué los tramos, si la versión del motor de la
  etapa llega al cliente, y qué funciones puras existen ya para sacar de la línea los hechos de un
  corredor en el servidor (`reduce.ts`, `instant.ts`, `cut.ts`), con su coste si está medido.
- **El velo, para una ruta nueva.** Cómo declara una ruta su política (`spoiler`, `veil`), qué
  significan sus letras, qué tests la obligan (`spoilerRegistry.test.ts`, los canarios B1a y B1b) y
  qué tendría que declarar una ruta que explique una etapa y otra que liste notas de versión.
- **Los canales posibles de una nota**, como inventario y sin elegir: las noticias (`news`, sus
  `kind`, `renderNews`, `News.tsx`, el ámbito global y el personal), los avisos (el catálogo, lo que
  hay que tocar para añadir uno, el barrido de `apps/api/src/push/sweep.ts`, `notice_log`, los topes),
  la portada (`System status`, `While you were away`, `Welcome back`), `HowToPlay.tsx` (qué explica
  hoy del motor y si algo de eso ya no es verdad en la v91) y `Terms.tsx` con su `TERMS_VERSION`.
- **Lo que se ve hoy de una versión**, en cada pantalla y en cada ruta.
- **La puerta de E3.** Qué pide `docs/visual.md` §5.5 a una pantalla o a un componente nuevo, y qué
  componentes del sistema sirven tal cual (`Panel`, `Notice`, `Stat`, `PageHeader`, `EmptyState`…).
- **La navegación de hoy** (`docs/navegacion.md`, `App.tsx`), solo como inventario: de dónde cuelgan
  el informe, el parte y las noticias. Dónde vivirá lo nuevo es de E6.

Las capturas no son obligatorias. Si necesitas ver una pantalla, los scripts de
`docs/diseno/e4-cuenta/capturas/` levantan la API local con un mundo de PGlite; repítelo en tu
subdirectorio.

### Mapa 03 · El corpus (`mapas/03-corpus.md`)

- **`[DUEÑO n]`: las palabras del dueño**, con cita textual, fichero, línea y fecha o versión, sobre:
  las versiones y los cambios del motor (cuándo, cuánto, «no debe cambiar tanto»); no entender el
  resultado de una carrera o desconfiar de él («el resultado es casi lo mismo ponga lo que ponga
  ahí», «algo habrá hecho, digo yo»); para qué quiere el informe, el diario y la radio; contarle
  cosas al jugador; el reinicio, la beta y el lanzamiento; y lo que es justo o injusto. `docs/balance.md`
  nombra al dueño en 305 líneas, 140 de ellas de la l. 10.145 en adelante: de la l. 1 a la 10.144 ya
  está hecho en `docs/diseno/mapa-requisitos-duenio.md`, que se reutiliza citándolo; el resto se
  busca aquí. Y además `docs/agenda.md`, `docs/encargos.md`, `docs/epics.md`, `docs/tactica.md`,
  `docs/captacion.md`, `SPEC.md`, `MVP.md`, `docs/ops.md`, los corpus de E2, E3 y E4
  (`docs/diseno/e2-retransmision/mapas/05-dueno-docs.md`, `e3-visual/mapas/04-documentos.md`,
  `e4-cuenta/mapas/04-documentos.md` y `e4-cuenta/00-encargo.md` §9) y las decisiones del dueño
  durante las implementaciones (`docs/diseno/e2-retransmision/implementacion.md` y
  `e3-visual/implementacion.md`).
- **`[DOC n]`: lo que dicen los documentos** sin ser palabra del dueño, sobre las tres piezas: `SPEC.md`
  (§6.1, §6.15, §6.17 y lo que prometa al jugador), `MVP.md`, la agenda, los encargos, las lecciones
  de `docs/epics.md`, R22 y R23 de la táctica con su estado de hoy, la doctrina de versiones de E2 y
  DD-25 (si el dueño la contestó), los avisos y las condiciones de E4, y los procedimientos de la v87
  en `docs/ops.md`.
- **El ritmo real de las versiones.** Una tabla de las versiones del motor con su fecha cuando conste
  (`docs/balance.md`, la cabecera de `packages/engine/src/constants.ts`): cuántas por mes. Y, de la
  v66 a la v91, una fila por versión: qué habría notado un jugador, en una línea y en palabras
  llanas; su clase (un defecto arreglado, una recalibración, una mecánica nueva, solo observación o
  relato, recorridos); y si cambia cuánto vale un atributo o una orden. Es la tasa base de cuántas
  notas habría habido y de cuántos cambios habrían esperado al cambio de temporada.
- **Las contradicciones**: entre documentos, entre un documento y el código, y entre un documento y lo
  que el dueño decidió después. Cada una con sus dos lados citados.
- **Lo que el dueño NO ha dicho**: los temas de E5 sobre los que no hay ni una palabra suya, para que
  ninguna propuesta se la atribuya.

## Orden

Uno a la vez: el 01, después el 02 y al final el 03.

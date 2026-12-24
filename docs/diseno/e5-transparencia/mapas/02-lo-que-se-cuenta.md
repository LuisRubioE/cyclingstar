# Mapa 02 · Lo que se cuenta hoy, de dato a pantalla

Commit `8e2eb4e`. **Leídos enteros** (líneas): de `apps/web/src`, `LastRaceReport.tsx` 132,
`LastRaceReady.tsx` 42, `ChronicleSentence.tsx` 39, `RaceEffortLog.tsx` 143, `WelcomeBack.tsx` 65,
`Header.tsx` 102, `narration.ts` 38, `raceOrdersAdvice.ts` 123, `raceOrdersDraft.ts` 167,
`raceOrdersEdit.ts` 128, `raceOrdersText.ts` 83, `newsFeed.ts` 176, `nav.ts` 108, `RaceOrders.tsx`
744, `RiderProfile.tsx` 541, `News.tsx` 288, `HowToPlay.tsx` 58 y `Terms.tsx` 47; de `apps/api/src`,
`spoiler.ts` 461, `spoilerRegistry.test.ts` 503, `spoilerCanary.test.ts` 221, `spoilerDiff.test.ts`
126, `frontera.ts` 77, `screenShape.ts` 156, `routes/health.ts` 56 y `push/sweep.ts` 27; de
`packages`, `db/src/raceReport.ts` 278, `raceOrders.ts` 197 y `news.ts` 525, y `shared/src/news.ts`
373, `account/notices.ts` 319, `broadcast/wire.ts` 595, `reduce.ts` 155 y `timeline.ts` 419;
`00-encargo.md` 352, `00-fase-mapas.md` 147 y el mapa 01, 338. **Por tramos**, con su línea: los
demás y `docs/retransmision.md` (§10.6 y §18), `docs/visual.md` (§5 y §18.1), `docs/navegacion.md`
(§3 y §4) y `docs/cuenta.md` (§3.1 y §13.1).

**Cómo se ha medido.** Con el clon compilado de `<scratchpad>/repo` y dos scripts de `node` de solo
lectura en `<scratchpad>/mapa02/`, `historia.mjs` y `momentos.mjs`, sobre los sucesos, el acta y la
línea de las seis etapas congeladas de `apps/api/src/__fixtures__/broadcast/` (motor 91, según su
`manifest.json`). Son campos de banco, sin jugadores ni hojas de órdenes: sus cuentas no son las de
producción. A producción, un `GET /health` el 23 de diciembre de 2026: `engineVersion` 91, `gameDay`
329, `broadcastWatch` y `spoilerMode` en `on`. Lo contado con `grep` es código que no es test.

## Resumen

1. **`How the stage unfolded` contradice a la etapa en cuatro de las seis congeladas** (§1, medido):
   solo mira si hay un `fuga_formada` y un `fuga_cazada`, y da por llegadas dos fugas que no ganaron
   y por `sprint finish` del pelotón una crono y un final en alto.
2. **Al 58 % de los que llegan, `What happened to you` les diría
   `You rode in the bunch without a decisive move.`** (§1, medido: 539 de 923). Y el veredicto son
   ocho frases que no leen ni un suceso ni el parte y hablan de un plan cumplido.
3. **El informe enseña 4 de las 11 palancas, con otros nombres que la pantalla de órdenes, y no dice
   de quién eran** (§2): quien corrió con las automáticas las lee como `Your orders`.
4. **La pantalla de órdenes promete lo que el motor no lee y no enseña lo que va a correr** (§2):
   una palanca y una forma de cita sin efecto, con su texto de efecto; la etapa sin hoja pintada
   `Free` y `Conservative`; y un guardado que escribe la hoja de todas las etapas.
5. **Ninguna pantalla ni ruta de jugador dice con qué versión se corrió una etapa, y
   `Engine version` solo lo ve quien no ha entrado** (§8; `Home.tsx` l. 134).
6. **No hay acta redactada que ir a ver ni URL que abra un momento** (§4): desde W4 `Report` es la
   tabla del resultado, la radio no se sirve y ningún parámetro lleva a un km ni a otra temporada.
7. **Hay cinco canales y cada uno pide obra** (§7): noticias de 16 tipos cerrados y ninguna
   `personal`; avisos solo para quien suscribió un aparato; `How to play` con dos frases que el
   código desmiente; `Terms` sin el motor. La ruta y la pantalla nuevas tienen su puerta (§6, §9).
8. **Contra `00-encargo.md`.** L. 69: con sesión no se ve la versión (`Home.tsx` l. 517 a 522). L.
   71: «la radio desde la línea» no la sirve ninguna ruta (§4). L. 81: el veredicto también lee
   órdenes (`narration.ts` l. 20 a 24) y `LastRaceCard` acaba en la l. 307. L. 82: parte e informe
   comparten página (`RiderProfile.tsx` l. 185 y 538). L. 84 y, en §9.1, 345 a 347: `Report` ya no
   pinta el acta (`stageView.tsx` l. 107 a 111). L. 104 a 106: la versión de una etapa no la sirve
   ninguna ruta de jugador (§8).

## §1. `Your last race`, de punta a punta

| Pieza                                    | Dónde                                                                         | Lo que hace                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ---------------------------------------- | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `getRiderLastRaceReport(db, h, riderId)` | `packages/db/src/raceReport.ts` l. 99 a 238                                   | De las filas de `stage_results` del corredor que el velo no tapa (l. 104 a 122) toma la de día absoluto mayor (l. 126 a 128), sea de la temporada que sea. Quien no acaba no tiene fila (mapa 01 §1): una etapa abandonada nunca es «la última carrera». Lee los sucesos guardados; el respaldo que re-simula, en el mapa 01 §4                                                                                                                                                                |
| `GET /api/riders/me/last-race`           | `apps/api/src/routes/riders.ts` l. 337 a 357                                  | `spoiler: 'horizon'` y `veil: { by: ['P', 'G'] }` (l. 342 a 343). Añade `moments` (`withMoments`, l. 322 a 332) y, si la última corrida está velada, `ready` (l. 354 a 355). Sin corredor, `{ report: null }` (l. 350)                                                                                                                                                                                                                                                                         |
| `riderMomentsOf`                         | `apps/api/src/stageReplay.ts` l. 401 a 414                                    | Las líneas del acta (`stageChronicleOf`, l. 366 a 391: `buildChronicle` sin `live` sobre `stage_snapshots.events`) en que el corredor es protagonista o va en `mentions`                                                                                                                                                                                                                                                                                                                       |
| `lastRaceResponseSchema`                 | `packages/shared/src/contracts.ts` l. 2070 a 2073; el informe, l. 2034 a 2063 | Dieciséis campos. `bonusS` se calcula (`raceReport.ts` l. 233) y no cruza (l. 2048). `personalEvents` cruza (l. 2054) y nadie lo pinta: en `apps/web/src`, fuera de los tests, solo lo nombra un comentario (`LastRaceReport.tsx` l. 25). Sigue viajando porque la web valida toda respuesta con su esquema y una pestaña abierta, con el de ayer, que exige `personalEvents` y `story` (`apps/api/src/routes/yesterday.test.ts` l. 37 a 57 y 165 a 182): un campo se quita en dos despliegues |
| `LastRaceReport`                         | `apps/web/src/components/LastRaceReport.tsx`                                  | Solo en la ficha propia, y es su último bloque (`RiderProfile.tsx` l. 538). Sin informe no pinta nada (l. 43 a 47). Su comentario dice que «compara lo que el corredor ordenó con lo que ocurrió» (l. 22)                                                                                                                                                                                                                                                                                      |
| `LastRaceCard`                           | `apps/web/src/pages/Home.tsx` l. 265 a 307                                    | Último bloque de la portada del jugador (l. 499): panel `Last race` con `Open stage`, que va a `/world/races/{id}/stages/{day}` sin temporada (l. 281 a 286) y no al informe; la carrera y la etapa (l. 292); la línea `{position} / {fieldSize} · {gap} · in the action at km {km}`, con el km del último momento (l. 277 a 278 y 296 a 302); y el veredicto (l. 303). Con la última corrida velada, las dos pintan `LastRaceReady` con `Watch` (`LastRaceReady.tsx` l. 33 a 39)              |

| En pantalla (`LastRaceReport.tsx`)                                                                      | Campo                                 | De dónde sale (`raceReport.ts`)                                                                                               |
| ------------------------------------------------------------------------------------------------------- | ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `{raceName} · {stageName}` y el recorrido (l. 54 a 59)                                                  | `raceName`, `stageName`, `from`, `to` | `raceMeta`, del calendario (l. 70 a 86)                                                                                       |
| el veredicto (l. 60)                                                                                    | ninguno propio                        | `raceVerdict`, en la web (abajo)                                                                                              |
| `Placing`: `{position} / {fieldSize}` (l. 64 a 67)                                                      | `position`, `fieldSize`               | `stage_results.puesto`; `fieldSize` cuenta las filas de `stage_results`, los que acabaron (l. 133 a 137)                      |
| `Gap to winner`: `winner`, `+m:ss` o `s.t.` (l. 69; `narration.ts` l. 35 a 38)                          | `timeGapToWinnerS`                    | su tiempo menos el del puesto 1 (l. 230)                                                                                      |
| `Sprint pts` y `Mountain pts` (l. 70 a 71)                                                              | `sprintPoints`, `komPoints`           | `puntosVolante` y `puntosMontana` de su fila (l. 231 a 232)                                                                   |
| `How the stage unfolded` (l. 75 a 83): `km N` y una frase; debajo, `{winnerName} took the win.` (l. 90) | `story`, `winnerName`                 | el primer suceso de tipo `fuga_formada` y el primero de tipo `fuga_cazada` (l. 204 a 217); la fila de puesto 1 (l. 139 a 152) |
| `Your orders` (l. 99 a 108): `Role:`, `Approach:`, `Contest sprints: yes`, `Contest climbs: no`         | `orders`                              | cuatro campos de `input.riders[].orders` del snapshot (l. 174 a 179)                                                          |
| `What happened to you` (l. 112 a 125): una `ChronicleSentence` por línea                                | `moments`                             | `riderMomentsOf`; la frase la redacta la web (`chronicleParts`, `ChronicleSentence.tsx` l. 22)                                |

**`How the stage unfolded`.** El servidor escribe tres frases (l. 209, 210 y 214) y la web, dos (l.
83 y 90). La regla lee la falta de un suceso: sin `fuga_cazada`, `stayed away to the finish`; sin
`fuga_formada`, la del pelotón, sea crono o final en alto. El motor sí guarda cómo se ganó:
`stage_win` lleva `won`, `field`, `finish` y `fuga`, que vale 1 si el ganador llegó en un grupo
escapado (`packages/engine/src/stage/simulate.ts` l. 9975 a 9988), y el informe no lo lee. Medido
con `historia.mjs` y `momentos.mjs` (el tipo de etapa, de `docs/retransmision.md` l. 12332 a 12339):

| Etapa                       | Lo que diría el bloque                                                           | Lo que guarda la etapa                                                                                                                |
| --------------------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `race-france` e7, llana     | `km 2 A 4-rider break went clear` y `km 152 The bunch reeled the break back in`  | `won: sprint`, `field: 166`, `fuga: 0`. Coincide                                                                                      |
| `race-france` e16, crono    | `The bunch stayed together for a sprint finish.`                                 | `stage_win_itt`: una crono individual de 157 corredores                                                                               |
| `race-france` e18, reina    | `km 52 A 6-rider break went clear` y `km 149 The bunch reeled the break back in` | `won: solo`, a 56 s del grupo siguiente. Lo que decidió la etapa no se cuenta                                                         |
| `race-france` e20, reina    | `km 75 A 1-rider break went clear and stayed away to the finish`                 | `won: sprint`, `field: 15`, `fuga: 0`; el de la fuga llegó en el segundo grupo, a 69 s                                                |
| `race-flanders` e1, clásica | `km 3 A 7-rider break went clear and stayed away to the finish`                  | `won: sprint`, `field: 32`, `fuga: 0`; el ganador no iba en ella, y de los siete uno llegó con el primero, tres a 69 s y tres a 198 s |
| `race-colombia` e5, reina   | `The bunch stayed together for a sprint finish.`                                 | `won: group`, `field: 9`, `finish: alto`, a 339 s del grupo siguiente                                                                 |

**`What happened to you`.** Son las líneas del acta en que sale el corredor, y el acta ya ha tirado
la telemetría (`apps/api/src/chronicle.ts` l. 355). Medido: de 923 que llegan, 539 (58 %) no tienen
ninguna y leerían `You rode in the bunch without a decisive move.` (l. 125): 133 de 167 en la e7,
130 de 157 en la crono (que no tiene pelotón), 87 de 156 en la e18, 41 de 145 en la e20, 123 de 176
en flanders y 25 de 122 en colombia; en las cinco en línea son 409, y 167 de ellos llegaron a 5
minutos o más del primero. De los 539, 35 tienen algún suceso guardado propio que el acta no cuenta,
y 6 un `rider_bonks` (que va con `pajaraKm`, mapa 01 §3): su parte diría `ran empty at km N` y su
informe, que rodaron en el pelotón. Quien tiene líneas tiene una de mediana.

**El veredicto** (`apps/web/src/domain/narration.ts` l. 16 a 28), con `top = position / fieldSize`
(l. 17); su comentario: «comparando lo ordenado con lo sucedido» (l. 15):

| N.º, en orden | Se dispara si (l.)                           | Frase                                                  | Lo que afirma y el dato no dice                                                                                                                 |
| ------------- | -------------------------------------------- | ------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| 1             | `position === 1` (18)                        | `Perfect execution — you took the win.`                | que hubo un plan y se ejecutó: no lee ninguna orden                                                                                             |
| 2             | `position <= 3` (19)                         | `A podium — the plan came together.`                   | lo mismo; sale igual con las órdenes automáticas                                                                                                |
| 3             | `contestSprints` y `position <= 8` (20 a 21) | `You went for the sprint and were right in the mix.`   | el motor solo lee `contestSprints` en la meta volante (`simulate.ts` l. 9346), no en la llegada; el octavo de un final en alto también la lee   |
| 4             | `contestClimbs` y `komPoints > 0` (22 a 23)  | `You animated the climbs and grabbed mountain points.` | los puntos, sí; `animated`, no: un punto en una cima basta                                                                                      |
| 5             | `role === 'gregario'` (24)                   | `A domestique day — work done for the team.`           | lee el papel ordenado, no `kmAlFrente` ni ningún suceso; sin hoja, en un equipo es `gregario` quien no es jefe, lanzador ni hombre de fuga (§2) |
| 6             | `top <= 0.15` (25)                           | `A strong ride near the front.`                        | el puesto entre los que acabaron, no dónde rodó                                                                                                 |
| 7             | `top <= 0.4` (26)                            | `A solid day in the bunch.`                            | lo mismo, también en una crono                                                                                                                  |
| 8             | el resto (27)                                | `A quiet day — the race got away from you.`            | también para quien atacó todo el día y reventó: no mira ataques ni pájara                                                                       |

## §2. Las órdenes, de la pantalla al motor y al informe

`Race orders` (`apps/web/src/pages/RaceOrders.tsx`) tiene diez palancas por etapa, ninguna en una
crono (l. 355); la hoja, `stage_orders`, once columnas (`packages/db/src/schema.ts` l. 765 a 809).

| Palanca y rótulos (sin fichero, la línea es de `RaceOrders.tsx`)                                                                                                         | `RaceOrders.tsx` | Columna                   | En el informe                                                                     |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------- | ------------------------- | --------------------------------------------------------------------------------- |
| `Role`: `Free`, `Leader`, `Sprinter`, `Lead-out`, `Domestique`, `Stage hunter`, `Marker` (`labels.ts` l. 93 a 101)                                                       | l. 362           | `role`                    | `Role:` con otra tabla (`ROLE_LABEL`, l. 29 a 38): `Free role` y `Break hunter`   |
| `Rival to mark`, `Teammate to lead out` o `Teammate to work for` (l. 266 a 270), solo con esos tres papeles                                                              | l. 375 a 390     | `targetRiderId`           | no sale                                                                           |
| `Mentality`: `Conservative`, `Opportunist`, `Aggressive`, `Super-aggressive` (`labels.ts` l. 46 a 51)                                                                    | l. 395           | `mentality`               | `Approach:` con otra tabla (`MENTALITY_INLINE`, l. 54 a 59): `all-out aggressive` |
| `Effort`: `Save`, `Normal`, `All-in` (`labels.ts` l. 128 a 132)                                                                                                          | l. 408           | `effort`                  | no sale                                                                           |
| `When I go`: `Let my mentality decide`, `At a kilometre`, `On a climb`, `When the gap reaches`, `If the weather turns`, `On a cobbled sector` (`labels.ts` l. 412 a 419) | l. 111 a 234     | `triggerOn` y `triggerKm` | no sale                                                                           |
| `What I ride for`: `No preference` (l. 427) y siete metas (`labels.ts` l. 367 a 375)                                                                                     | l. 423           | `dayGoal`                 | no sale                                                                           |
| `What we do with a breakaway`: `No preference` (l. 448), `Never chase`, `Chase if it threatens us`, `Always chase` (`labels.ts` l. 391 a 395)                            | l. 440           | `chasePolicy`             | no sale                                                                           |
| `Teams I will not work with`                                                                                                                                             | l. 458 a 489     | `refuseRelayTeams`        | no sale                                                                           |
| `Points-jersey sprints`: `Chase them` o `Let them go` (l. 288 a 289)                                                                                                     | l. 493           | `contestSprints`          | `Contest sprints: yes`                                                            |
| `Mountain (KOM) points`, igual                                                                                                                                           | l. 498           | `contestClimbs`           | `Contest climbs: yes`                                                             |

**Lo que entra al motor** (`stageOrdersFrom`, `packages/db/src/stageRun.ts` l. 213 a 237): con hoja,
seis campos siempre y cinco solo si la hoja los trae, el objetivo y los cuatro del paso 17a (l. 222
a 235). El motor no lee `chasePolicy` ni, de `triggerOn`, `gap` y `attack` (mapa 01 §1). La web
ofrece `chasePolicy` y cinco de las seis formas (no `attack`, `labels.ts` l. 409): es lo que el mapa
01 dejó abierto en su punto 5. Lo que se ofrece y no se lee lleva su efecto en pantalla:
`Only pull when the break carries a real danger.` y `Pull regardless of who is up the road.` (l. 397
a 401) y, bajo cualquier cita, `A move launched here, if the legs are there when it comes.`
(`RaceOrders.tsx` l. 142). Su comentario, de otras dos en la v58: «Una columna que no se lee es peor
que no tenerla, porque miente en la pantalla» (l. 205 a 206).

**Sin hoja** corre con las automáticas (`autoStageOrders`, `stageRun.ts` l. 428 y 443;
`packages/engine/src/world/autoOrders.ts` l. 269 a 315): en un equipo, quien no es jefe, lanzador ni
hombre de fuga es `gregario` del jefe (l. 255 a 260); un agente libre es `sprinter` en una llana si
pasa el listón (l. 300 a 301), `cazaetapas` y `combativo` si su `breakScore` llega a 58 (l. 302 a 311)
o nada; en una crono, nadie (l. 274); sin ninguna, `libre` y `reservon` (`stageRun.ts` l. 219). La
pantalla no las enseña: pinta la etapa sin fila con `defaultOrder`, `Free`, `Conservative` y
`Normal` (`raceOrdersDraft.ts` l. 27 a 50), y solo dice
`Set your autopilot for each stage, then save once.` (l. 695). `Save orders` manda todas las etapas
que se ven, «también las no tocadas» (`raceOrdersEdit.ts` l. 80 a 83; `RaceOrders.tsx` l. 637), la
ruta las pasa todas (`routes/races.ts` l. 198 a 200) y `setStageOrders` las escribe tras borrar las
de la carrera (`raceOrders.ts` l. 172 a 195): desde el primer guardado, las no tocadas corren
`libre` y `reservon`, no las automáticas (deducido).

**En el informe**, `Coach's default plan.` solo sale si `orders` es null (`LastRaceReport.tsx` l.
100 a 108), sin snapshot o sin el corredor en él (`raceReport.ts` l. 170 a 180): el snapshot guarda
la orden que corrió y ningún campo dice de quién era. (Corregido después de las propuestas: su forma
sí separa hoja de no hoja. Con hoja, la orden guardada lleva siempre la clave `effort`; sin hoja,
nunca: `stageOrdersFrom`, `packages/db/src/stageRun.ts` l. 213 a 236; `effort` es `notNull`,
`packages/db/src/schema.ts` l. 777; `packages/engine/src/world/autoOrders.ts` no nombra `effort`. Lo
vio la propuesta `incremental` y lo repitieron los dos jueces. La forma no separa las automáticas
del respaldo fijo, que salen de las mismas cuatro claves, y «con hoja» no quiere decir que el
jugador eligiera esa etapa.) Al copiar una etapa no van `chasePolicy`, `dayGoal` ni
`refuseRelayTeams` (`raceOrdersEdit.ts` l. 50 a 67); elegir `Stage hunter` pone `Aggressive`, por
algo de la v91 que solo dice un comentario (`raceOrdersDraft.ts` l. 84 a 101); el pronóstico del
tiempo sale de la semilla de la etapa, con `ENGINE_VERSION` (`routes/races.ts` l. 140 a 146).

**El consejo** (`orderAdvice`, `apps/web/src/domain/raceOrdersAdvice.ts` l. 26 a 108) son once
reglas bajo las palancas (`RaceOrders.tsx` l. 330 y 510 a 525); en una crono, ninguna (l. 34). Lee
seis de los once campos (l. 27 a 30): nada de `triggerOn` (una cita que no sea de km no recibe
consejo), `dayGoal`, `chasePolicy`, `refuseRelayTeams` ni `contestClimbs`. El fichero tiene un solo
commit, `1378a10`, del 7 de septiembre de 2026 (`git log`), anterior a la v91
(`mapas/00-versiones-git.md` l. 23), y se fecha en la v58 (l. 4): si cada regla sigue siendo cierta
hoy no está medido.

| N.º | Nivel  | Condición (l.)                               | Texto                                                                                                                       |
| --- | ------ | -------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| 1   | `warn` | `sprinter` en `reina` o `media` (37)         | `A sprinter has nothing to wait for on a mountain day — the finish will be decided up the road.`                            |
| 2   | `warn` | `lanzador` en `reina` o `media` (43)         | `There is no lead-out on a mountain finish: your man will be alone long before the line.`                                   |
| 3   | `info` | `sprinter` sin `contestSprints` (49)         | `You are riding as a sprinter but skipping the intermediate sprints — the points jersey is decided there too.`              |
| 4   | `warn` | `lanzador` sin objetivo (57)                 | `A lead-out rider with nobody to lead out just rides.`                                                                      |
| 5   | `warn` | `gregario` sin objetivo (60)                 | `Pick the teammate you are working for, or this is just a hard day.`                                                        |
| 6   | `warn` | `marcador` sin objetivo (66)                 | `Marking nobody in particular is the same as riding your own race.`                                                         |
| 7   | `warn` | `triggerKm` más allá de la meta (75)         | `Your attack is set past the finish (km N of a M km stage).`                                                                |
| 8   | `info` | `triggerKm` en los tres últimos km (80)      | `That is inside the last three kilometres: it is a sprint, not a move.`                                                     |
| 9   | `info` | `triggerKm` con `sprinter` o `lanzador` (86) | `You have set an attack point but your role is to wait for the finish; the role will usually win.`                          |
| 10  | `info` | `a_tope` y `gregario` (95)                   | `All-in as a domestique means you will empty yourself for your leader and finish far back. That is the job — just know it.` |
| 11  | `warn` | `ahorrar` y `supercombativo` (101)           | `Saving energy and attacking everything are opposite orders: the tank decides, and yours will be shut.`                     |

## §3. El parte

El parte (`StageEffort`, diez campos: `contracts.ts` l. 427 a 438) se guarda para todo el que toma
la salida (mapa 01 §1) y lo sirve `GET /api/riders/me/form` (`routes/riders.ts` l. 623), `horizon`
con L, F y M y su motivo (l. 627 a 631): los 90 últimos días del diario (l. 640), cada uno por
`conditionDay` (`screenShape.ts` l. 79 a 90), que deja pasar el parte tal cual. En un día de carrera
velado, `veilDailyLog` pone `parte: null` (`packages/db/src/riders.ts` l. 402 a 410). Lo pinta
`RaceEffortLog`, solo en la ficha propia: dentro de `Condition` (`RiderProfile.tsx` l. 213) y
plegado bajo `Where the energy went` (l. 183 a 187). Es la página de `Your last race` (l. 538), en
otro panel y sin enlace entre los dos; la portada no lo tiene. Enseña los ocho últimos días de
carrera (`RaceEffortLog.tsx` l. 77 y 85 a 88), cada uno con su título, que no enlaza a la etapa (l.
115 a 120), `Load:` y una palabra (l. 122), una barra de cinco conceptos (`Riding in the bunch`,
`On the front`, `Attacks & jumps`, `Digging deep`, `Sprints & KOMs`, l. 28 a 32) y sus notas (l. 101
a 111): `N km on the front`, `N km up the road`, `2 attacks`, `N jumped onto moves`,
`N matches burned`, `Ns over threshold`, `N km off the back`, `lost the bunch at km N`,
`ran empty at km N`. Sin notas, `Sat in the wheels all day.` (l. 128). Dice dónde y cuánto, nunca
por qué, y hereda las trampas del mapa 01 §8 (`km up the road` es `kmEnFuga`). Es lo único que
cuenta una etapa que el corredor no acabó: el parte existe y el informe no (§1).

## §4. `Report`, `Watch` y la radio, vistos desde un corredor

| Superficie                                                 | Lo que dice del corredor propio                                                                                                                                                                                                                                                                                                                 | Dónde                                                                                                                      |
| ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `Report` (pestaña de la etapa y página pública `…/report`) | La tabla del resultado con su fila marcada, y los enlaces `Result` y `Classifications`. Ni una frase: la crónica y la radio se quitaron en W4                                                                                                                                                                                                   | `stageView.tsx` l. 107 a 179; `routes/broadcast.ts` l. 595 a 633 (comentario, l. 625 a 628); `stageReplay.ts` l. 360 a 364 |
| `Watch`, la pantalla                                       | Siempre se le puede nombrar (`names.ts` l. 466) y su carta va marcada `own` (`wire.ts` l. 393; `ownOf`, `routes/broadcast.ts` l. 283). Una línea fija: `Your rider · in the bunch · +3:46` o `Your rider · out of the race` (`screen.ts` l. 304 a 334). Un rótulo `YOUR RIDER` cuando cambia de grupo (`player.ts` l. 1054; `screen.ts` l. 642) | `apps/web/src/domain/broadcast/`                                                                                           |
| `Watch`, la voz y los rótulos                              | Los de toda la carrera: `rider_bonks` y `leader_dropped` dan el rótulo `dropped`, `rider_abandons` el `abandon` y `puncture` el `mishap`; `front_group` y `time_gap` son `report_only`, y ya no hay acta que los pinte                                                                                                                          | `packages/shared/src/broadcast/cues.ts` l. 310 a 375 (l. 328 a 329 y 346 a 350)                                            |
| La radio                                                   | Ninguna ruta la sirve y nada la pinta: a `radioFromTimeline` (`radio.ts` l. 137) solo la llaman tests y el script del dueño (`scripts/race-radio.mjs` l. 302), no queda ningún componente de radio en `apps/web/src` y `?tab=radio` da null (`raceTabs.ts` l. 216 a 218)                                                                        | `grep`                                                                                                                     |
| Los momentos                                               | `ChronicleEntry` con `km` y `tS` (`contracts.ts` l. 1735 a 1748), solo en `Your last race`; la frase enlaza los nombres de corredor (`ChronicleSentence.tsx` l. 30) y nada más                                                                                                                                                                  | §1                                                                                                                         |

**Ninguna URL abre un momento.** La página de etapa lee `tab` (`StageReplay.tsx` l. 264), `view` (l. 318)
y, de etapas, `from` y `to` (l. 322 a 323); `StageWatch` no recibe km ni segundo de arranque (l. 178
a 210). A un km se llega solo desde dentro del reproductor (`seekToKm`, l. 490 y 800;
`POST …/broadcast/seek`, `routes/broadcast.ts` l. 504), y el acta solo tiene el ancla
`#stage-result` (`stageView.tsx` l. 153). No he encontrado un modo que siga al corredor (`follow` y
`pin` no salen en `StageWatch.tsx` ni en `broadcast/`). **Ni otra temporada:** sin `?season=` la API
toma la de hoy (`stageReplay.ts` l. 88) y la web no lo manda nunca (`stageView.tsx` l. 292 y 354;
`StageReport.tsx` l. 57). `Your last race` sí cruza temporadas (§1): tras el cambio (mapa 01 §7),
`Open stage` abriría la de la temporada nueva (deducido).

## §5. La línea por la red

| Pieza                                             | Dónde                                                                                                    | Lo que conviene saber                                                                                                                                                                           |
| ------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| La cabecera, `GET …/broadcast`                    | `BroadcastHead`, `wire.ts` l. 104 a 151; su esquema, l. 429 a 458; la ruta, `routes/broadcast.ts` l. 295 | Etapa, perfil, tiempo, reparto con `own`, reloj, vista previa y `tplRev` (l. 457). No lleva versión del motor: `engineVersion` no aparece en `wire.ts`                                          |
| Los tramos, `GET …/broadcast/chunk`               | `BroadcastChunk`, l. 160 a 201; la ruta, l. 397                                                          | Por ventana de reloj y solo hasta lo alcanzado más la precarga: 409 `beyond_reached` (l. 420). La meta nunca va en un tramo (`timeline.ts` l. 338 a 346)                                        |
| La línea en la web                                | `servedLineOf` y `withChunk`, `apps/web/src/domain/broadcast/servedLine.ts` l. 112 y 117                 | Rehace una `TimelineCore` con lo servido y pone `engineVersion: 0`: «la web no lo sabe ni lo lee» (l. 349 a 350)                                                                                |
| La línea en el servidor                           | `timelineForStage`, `apps/api/src/broadcastSource.ts` l. 1453 a 1490                                     | Entera, con su `engineVersion` (`timeline.ts` l. 359), en una LRU de 16 (`constants.ts` l. 177). Cada suceso lleva `source`, su índice en `stage_snapshots.events` (`timeline.ts` l. 152 a 154) |
| `photoAt(tl, b)`                                  | `reduce.ts` l. 128; `Photo`, `timeline.ts` l. 135 a 145                                                  | Pura: el grupo de cada corredor (`groupOf`) y el reloj de cada grupo al final del bloque `b`                                                                                                    |
| `instantAt(tl, t, ctx)`                           | `instant.ts` l. 1881; `Instant`, l. 169; `InstantContext`, l. 217                                        | Pura: los grupos del segundo `t` con sus miembros, sus huecos y la marca `own`                                                                                                                  |
| `cutTimeline(tl, toS)`, `chunkOf` y `cuesBetween` | `cut.ts` l. 305 y 377; `cues.ts` l. 545                                                                  | Puras: la línea hasta un segundo, un tramo, y los rótulos entre dos instantes                                                                                                                   |

Costes, de un comentario o del documento, no vueltos a medir: `instantAt`, un p95 de 0,06 a 0,1 ms
(`instant.ts` l. 21 a 22); la cabecera, de 7,1 a 9,0 KB con gzip; de 14 a 32 tramos de 0,23 a 4,72
KB; la etapa entera, de 27,9 a 81,5 KB (`docs/retransmision.md` l. 12330 a 12341); servir un tramo
con la línea en la LRU, de 0,23 a 1,00 ms (l. 12557). Dónde iba UN corredor en un km sale de
`photoAt` o de `instantAt` sobre la línea entera, que solo tiene el servidor; ninguna ruta lo sirve.

## §6. El velo para una ruta nueva

Toda ruta declara `config.spoiler`: `safe` (nada nacido de una etapa), `horizon` (lo lee con
`request.horizon()`) o `watch` (lee o mueve lo visto) (`apps/api/src/spoiler.ts` l. 64 a 70). Y
`config.veil.by`, con una o más de ocho letras (l. 73; `docs/retransmision.md` l. 6629 a 6638):
**P** prefijo (la carrera «tras la etapa k»), **R** resta (el total menos lo velado), **F** filtro
(las filas veladas fuera, con un marcador neutro), **M** máscara (el estado previo guardado), **G**
puerta (`StageGate` en vez del resultado), **B** tramos (hasta lo alcanzado, nunca la meta), **N**
neutro (no puede llevar un resultado, por tipo) y **L** libre (se deja ver, con su motivo escrito).

| Lo que se exige                                                                                                                                                                                                     | Quién lo hace cumplir                                                                                                                                                |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Clase, mecanismo si no es `safe`, motivo si es L y esquema de respuesta: sin ellos el servidor no arranca                                                                                                           | `registerSpoilerGuard`, `spoiler.ts` l. 193 a 231 (los cuatro `throw`, l. 204, 208, 210 y 214). Una `safe` sin `veil` es N (l. 207)                                  |
| Su fila en la tabla literal de §11.3, con su clase, sus letras y su motivo                                                                                                                                          | B1d: `TABLE`, `spoilerRegistry.test.ts` l. 48 a 246. Hoy son 121 claves (contadas con `grep`; su comentario de la l. 33 dice 99)                                     |
| Que ninguna respuesta cuente el desenlace de una etapa velada, ni en `title`, `og:` o un aviso; y que el barrido sepa rellenar sus `:params` (`raceId`, `raceKey`, `day`, `season`, `code` e `id`; con otro, lanza) | B1a: barre todos los `GET` del registro con la sesión del jugador (`spoilerCanary.test.ts` l. 147 a 220); `PARAM`, `__fixtures__/spoilerWorld.ts` l. 309 a 317 y 358 |
| Que correr la etapa velada no cambie un byte de ninguna respuesta, salvo en las rutas L de la lista blanca                                                                                                          | B1b: `spoilerDiff.test.ts` l. 64 a 74; `B1B_WHITELIST` y `B1B_VEIL`, `spoilerWorld.ts` l. 60 a 80. Una ruta nueva entra antes en §11.18 del documento (l. 56 a 58)   |
| Que quien lee una fuente nacida de una etapa (sucesos, radio, línea, noticias) reciba `Horizon` de segundo parámetro                                                                                                | `packages/db/src/horizonReaders.test.ts`; la regla, `docs/retransmision.md` l. 6332                                                                                  |
| Que no cruce ningún número interno (`ctl`, `atl`, `tsb`, `tss`, `ceiling`, `talent`, `fragility`) y que cada hoja de la respuesta la lea la web                                                                     | `frontera.ts` l. 10 a 18, 47 y 56, con `frontera.test.ts`                                                                                                            |

Precedentes, en `TABLE`: `last-race`, `horizon` con P y G (l. 170); `form`, `horizon` con L, F y M
(l. 185); el acta, `watch` con G y F (l. 120); las noticias, `horizon` con F (l. 155); `/health`,
`safe` con N (l. 50). **Una ruta que explique una etapa** lee sucesos, línea o parte: no puede ser
`safe`, declara `horizon` o `watch` con sus letras y, si su respuesta cambia al correrse la etapa
velada, B1b la tumba salvo que sea L con motivo. **Una ruta que liste notas de versión**, si no
lleva nada nacido de una etapa, cabe en `safe` con N; deja de caber si la nota cita un resultado.

## §7. Los canales de una nota

| Canal                          | Lo que es hoy                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Lo que pide añadir una nota                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Noticias (`/news`)             | Tabla `news`: `world_id` obligatorio, `gameDay`, `scope`, `riderId`, `kind` y `data` (`schema.ts` l. 1060 a 1095). `NewsPayload` son 16 tipos, todos de corredores, carreras y equipos (`packages/shared/src/news.ts` l. 26 a 87), con sus variantes de frase (`NEWS_VARIANTS`, l. 280), redactadas al leer (`renderNews`, l. 364). `GET /api/news` es `horizon` con F y da 40 (`routes/rankings.ts` l. 132 a 143). El ámbito `personal` existe (`schema.ts` l. 1057) y nadie lo escribe: de las doce llamadas a `emitNews`, ninguna lo pasa (`grep`; `packages/db/src/news.ts` l. 66 y 75). Al leer solo lo mira el feed de quien tiene corredor (`getRiderNews`, l. 509 y 521): el global, el de quien no lo tiene, no filtra por ámbito (`getGlobalNews`, l. 393) y serviría una `personal` a todos ellos (deducido). La página agrupa por día de juego y filtra por `Team`, `Rider`, `Nation` y `Race` (`News.tsx` l. 202 a 226); lo propio se marca `· you` (l. 84) | Un tipo nuevo toca la unión y su esquema (l. 198), `NEWS_VARIANTS`, `NEWS_ORDER` (`db/src/news.ts` l. 207), `NEWS_KIND_LABEL` (`labels.ts` l. 184 a 211; sin él, `News`, l. 213 a 215) y `headlineTarget` (`newsFeed.ts` l. 173): un titular sin carrera ni corredor no enlaza a nada. Se fecha por día de juego y compite con 40 titulares                                                                                                                                                                                               |
| Avisos (push)                  | Nueve tipos, seis de juego y tres de seguridad (`packages/shared/src/account/notices.ts` l. 11 a 21 y 66 a 76; `docs/cuenta.md` l. 1532); `noticePayload` es su único constructor (l. 233). `noticeSweep` solo recorre usuarios con fila en `push_targets` (`packages/db/src/notices.ts` l. 362 a 371), con un disparador a mano por tipo y su `ref` (l. 385 a 489); `notice_log` impide repetir `(user, kind, ref)` (`schema.ts` l. 1472 a 1486). Topes: 3 al día, silencio de 22 a 8 (`account/notices.ts` l. 239 a 242). Solo corre con las claves VAPID (`push/sweep.ts` l. 18; `deliver.ts` l. 174)                                                                                                                                                                                                                                                                                                                                                                 | Tipo, fila de catálogo, variante de `NoticeInput` y su caso en `texto` (l. 128 y 147), un bloque en `noticeSweep`, su casilla en `Account › Notifications` (`NOTICE_ROWS`, `AccountNotifications.tsx` l. 37) y su gemelo en la web: «cada aviso tiene su gemelo» (`docs/cuenta.md` l. 252 y 1532), y la pantalla lo promete: `Everything a notification would tell you is also on your Home page.` (l. 47 a 48)                                                                                                                           |
| La portada del jugador         | En orden (`Home.tsx` l. 439 a 499): `Next up` (acciones de `buildDashboard`, `domain/dashboard.ts` l. 73, cada una una `ActionRow` con su enlace), `Welcome back`, la petición de avisos, los bloques del velo (`Continue watching`, `Ready to watch`, `While you were away`: `WatchBlocks.tsx` l. 89, 107 y 122), `Condition` y `Last race`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | `Welcome back` es un `Notice` `info` que se cierra, con frases fijas de cifras (días fuera, días entrenados, etapas, ofertas: `packages/shared/src/account/away.ts` l. 165 a 187). `While you were away` es de carreras terminadas con etapas veladas, no un sitio de texto. `System status` no está aquí (§8)                                                                                                                                                                                                                            |
| `How to play` (`/how-to-play`) | Tres paneles (`HowToPlay.tsx` l. 20, 32 y 41): estrellas, cerillos y forma. En el pie de todas las páginas (`App.tsx` l. 524 a 529); en el nivel 1, solo sin sesión (`nav.ts` l. 107)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Dice `scouting and racing reveal it over time` (l. 26) y la única otra mención de un ojeo en el código, un comentario, dice que no existe (`AttributeList.tsx` l. 21). Dice que gasta un cerillo `each dig on a climb` (l. 35) y, desde la v26, aguantar en una subida no lo quema: gasta la reserva (`simulate.ts` l. 6031 a 6038 y 6213), el `Digging deep` del parte. Del piloto automático solo dice `Your orders tell the auto-pilot how aggressively to race.` (l. 36 a 37). No nombra fugas, pájaras, grupos, versiones ni cambios |
| `Terms` (`/terms`)             | Cinco paneles y ninguno nombra el motor ni sus cambios (`Terms.tsx` l. 13 a 47). `TERMS_VERSION` es `'2026-11-draft'` (`packages/shared/src/account/constants.ts` l. 71) y se guarda al registrarse con su hora (`apps/api/src/auth.ts` l. 326 a 327; `schema.ts` l. 150 a 151)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Nada compara la versión guardada con la de hoy (`grep`): no hay mecanismo para volver a pedir la aceptación                                                                                                                                                                                                                                                                                                                                                                                                                               |

## §8. Lo que se ve hoy de una versión

| Dónde                                                                          | Qué versión                                                                                                                                                                                     | Quién la ve                                                                                                                                               |
| ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `GET /health` (`apps/api/src/routes/health.ts` l. 40)                          | La compilada en el proceso `web` de hoy. En producción, 91 (medido)                                                                                                                             | Cualquiera, sin sesión. La web la pide en toda página para el reloj de la cabecera (`Header.tsx` l. 67 y 90) y no pinta el número                         |
| `System status`, fila `Engine version` (`Home.tsx` l. 65 a 94; la fila, l. 76) | La misma                                                                                                                                                                                        | Solo quien no ha entrado: lo monta `GuestHome` (l. 134), y `Home` manda ahí a quien no tiene sesión (l. 517). `NewPlayerHome` y `PlayerHome` no lo montan |
| `GET /api/admin/stage-snapshot/:raceId/:day` (`routes/admin.ts` l. 512 a 555)  | La de la etapa (`snapshot.engineVersion`, l. 549), que se guarda en `stage_snapshots.engine_version` y en la línea (mapa 01 §1), y el veredicto de `checkReplay` (l. 551)                       | Solo administradores: es la única salida de ese dato por la API                                                                                           |
| `Watch`, la ruta de etapa, el acta, `last-race`, `form` y las noticias         | Ninguna (§5): fuera de tests y fixtures, en `packages/shared/src` `engineVersion` solo sale en `index.ts` l. 38 (el esquema de `/health`) y en `codec.ts`, `cut.ts` y `timeline.ts` de la línea | Nadie                                                                                                                                                     |
| `GET /api/my-orders`                                                           | No la enseña, pero entra en la semilla del pronóstico del tiempo de cada etapa, la misma con que se correrá (`routes/races.ts` l. 119 a 121 y 140 a 146)                                        | El jugador ve el pronóstico: al subir la versión cambiaría el de las etapas sin correr (deducido, no probado)                                             |

## §9. La puerta de E3

`docs/visual.md` §5.5 (l. 1327 a 1332) da dos puertas, y su l. 3630 manda por ellas las pantallas
nuevas de E5. **Un componente nuevo** solo entra con el PR de §5.4 (l. 1325): `ui/<Nombre>.tsx`,
`ui/<Nombre>.test.tsx` con un caso por estado, su sección en `/_ui` (`App.tsx` l. 221) en los dos
modos y su fila en §4; un estado nuevo se añade a `UiState` (`apps/web/src/components/ui/types.ts`
l. 12 a 15). **Un token nuevo** entra en el `@theme` con su pareja en `tokens.test.ts` (su contraste
contra cada fondo, en los dos modos) y su fila en §3.1. Una página no puede inventar aspecto: el
tema está cerrado (las 17 líneas `initial` de `apps/web/src/index.css` l. 14 a 30) y las diez reglas
de `apps/web/eslint-ui.mjs` prohíben `<button>`, `<table>`, los campos de formulario, `title`, los
textos de carga a mano, los colores de paleta, los valores arbitrarios, los hexadecimales, `style` y
los emoji (`visual.md` l. 1306 a 1317). **Sirven tal cual**, de `apps/web/src/components/ui/` (la
línea es la de sus props): `Panel` (título, acción y `answer`; l. 13), `Notice` (tono `good`,
`warn`, `bad` o `info`, título obligatorio, acción, y `onDismiss` solo con `info` o `good`; l. 16 a
35), `Stat` (l. 14), `PageHeader` (l. 15), `EmptyState` (l. 12), `Disclosure` (l. 22), `InfoButton`
(l. 13), `ActionRow` (l. 50), `Chip` (l. 12), `QueryView` (sus estados, l. 35), `Tabs`, `Sheet`,
`TextLink`, `ShowAllRows` y `RankTable`. Ya explican algo `InfoButton` (`About matches`,
`RiderProfile.tsx` l. 143 a 148) y `Disclosure` (`Where the energy went`, l. 183).

## §10. La navegación de hoy

El nivel 1 es `Dashboard`, `My Rider`, `My Team` (con equipo), `World` y `News`; sin sesión,
`World`, `How to play` y `News` (`apps/web/src/domain/nav.ts` l. 95 a 108; `Header.tsx` l. 80 a 84),
igual en la barra del teléfono. `My Rider` tiene `Profile`, `Training`, `Race orders`, `My races`,
`Contract` y `Finances` (`Header.tsx` l. 28 a 35). `docs/navegacion.md` pide un feed igual para
todos, «sin personalizar» (§3.5, l. 168), y una portada donde «Solo aparece lo accionable» (§4, l.
252); dibuja `LAST RACE` con un enlace `Full` (l. 247), que hoy es `Open stage` y va a la etapa.

| Qué                                                                 | URL                                       | De dónde cuelga                                                                                    | Línea                                 |
| ------------------------------------------------------------------- | ----------------------------------------- | -------------------------------------------------------------------------------------------------- | ------------------------------------- |
| `Last race`, la tarjeta                                             | `/`                                       | `Dashboard`, último bloque                                                                         | `Home.tsx` l. 499                     |
| `Your last race`, el informe, y el parte                            | `/me/profile`                             | `My Rider` › `Profile`, solo el dueño: el informe, último bloque; el parte, plegado en `Condition` | `RiderProfile.tsx` l. 538 y 183 a 187 |
| Las órdenes y su consejo                                            | `/me/orders`                              | `My Rider` › `Race orders`                                                                         | `App.tsx` l. 273 a 280                |
| La etapa: `Watch`, `Report`, `Result`, `Classifications`, `Profile` | `/world/races/:raceId/stages/:day`        | `World`; las pestañas, según `stagePageTabs` (`raceTabs.ts` l. 198 a 208)                          | `App.tsx` l. 335                      |
| El acta para compartir                                              | `/world/races/:raceId/stages/:day/report` | pública, sin sección                                                                               | `App.tsx` l. 337                      |
| Las noticias                                                        | `/news`                                   | nivel 1, pública                                                                                   | `App.tsx` l. 254                      |
| Las casillas de los avisos                                          | `/account/notifications`                  | la cuenta                                                                                          | `App.tsx` l. 429 a 430                |
| `How to play`, `Privacy`, `Terms`                                   | `/how-to-play`, `/privacy`, `/terms`      | el pie de toda página                                                                              | `App.tsx` l. 348 a 350 y 520 a 538    |

## Lo que este mapa no ha podido comprobar

1. **Producción.** Sin acceso a su base: no sé qué lee hoy un jugador real en `Your last race`,
   cuántos corren con hoja ni cuántos tienen un aparato suscrito. Las cuentas de §1 son de campos de
   banco sin hojas: el reparto de los ocho veredictos y el de `Your orders` no se han medido.
2. **La pantalla.** Sin navegador ni capturas: textos y orden de bloques salen del código.
3. **Lo deducido**: que el primer guardado apaga las automáticas de las etapas no tocadas (§2), que
   `Open stage` abre otra temporada tras el cambio (§4), que una noticia `personal` saldría en el
   feed global (§7) y que el pronóstico cambia al subir la versión (§8). No he corrido tests ni un
   mundo de prueba ni medido los costes de §5; las 121 claves de §6 salen de `grep`.
4. **Si las once reglas del consejo son ciertas con la v91, y si correr revela algo de un
   atributo**, como dice `How to play`: pediría correr el motor. De él solo he leído `autoOrders.ts`
   l. 239 a 315 y, de `simulate.ts`, l. 5994 a 6052, 6196 a 6230, 7236 a 7300, 9346 y 9953 a 9988.
5. **`Watch` entero.** De `StageWatch.tsx` he leído hasta la l. 749, y de `player.ts`, `screen.ts` e
   `instant.ts`, tramos: «no he encontrado un modo que siga al corredor» no es «no existe». Tampoco
   he leído `frontera.test.ts`: no sé cómo da por leído `personalEvents` (§1).

# Glosario canónico de `docs/transparencia.md` (E5 · La transparencia del motor)

Vocabulario ÚNICO del documento final. El redactor usa estos nombres tal cual. Reglas:

1. Todo lo que se nombre (tabla, columna, ruta, constante, tipo, clase de cambio, campo de una nota, frase del catálogo, aviso, pantalla, componente, test, PR, texto de pantalla) está aquí. Si falta, el redactor lo propone al final de su sección en «Propuesto para el glosario» y no renombra nada.
2. Identificadores de código en inglés, salvo los que el código ya tiene en castellano (`reservon`, `a_tope`, `cita`). Los textos que ve el jugador, en inglés y enteros.
3. Las decisiones que dan contenido a estos nombres están en `00-decisiones.md`, que manda. Los textos enteros que no caben en una línea están allí (D-12, D-13, D-23, D-25, D-44) o en la sección de la propuesta que el esqueleto cita.
4. Base: `propuestas/incremental.md`, fundida con `propuestas/jugador.md` (`juicios/veredicto.json`). Los alias de las dos propuestas, en §G.17, y solo se usan en §17 del documento.

---

## G.1 Palabras de la prosa (castellano)

| Palabra | Qué es |
| --- | --- |
| registro | la lista tipada `ENGINE_NOTES` con sus cadenas; vive en `packages/shared/src/engineNotes/` |
| entrada | un elemento del registro (`EngineNote`): una nota, una regla de base o una entrada `silent` |
| nota (de versión) | una entrada `kind: 'change'` de clase distinta de `silent`: lo que el jugador lee de un cambio |
| línea base, «así corre hoy» | las diecisiete entradas `kind: 'baseline'`; cada una es una «regla de base» |
| candado | los cinco cierres L1 a L5 que impiden que un cambio entre sin su entrada (D-09) |
| declaración (del PR) | la línea `Player note: <id>` o `Player note: none` del cuerpo de todo PR |
| huella del fuente | `ENGINE_SOURCE_HASH`: el SHA-256 del cierre de importaciones del motor |
| huella sellada | cada una de las cuatro del banco (`stage/attribution.test.ts`); nunca «huella» a secas |
| cierre de importaciones | los ficheros que alcanza `packages/engine/src/index.ts` siguiendo sus `import` (hoy 84) |
| clase (de un cambio) | `fix`, `season`, `telling`, `world` o `silent` (§G.11) |
| regla (de entrada) | cuándo entra un cambio según su clase; «regla de base» es otra cosa |
| entrar | desplegarse: el primer tick que corre el proceso nuevo |
| ventana (entre temporadas) | los días sin carrera entre dos temporadas: del 308 al 7, contados desde 0; 64 días de juego, 16 reales |
| antelación | los días de juego entre publicar una nota `announced` y que su cambio entre |
| mundo de pruebas, mundo abierto | los dos valores de `ENGINE_ENTRY_RULE`: `'test'` y `'open'` |
| excepción | una `season` que entra fuera de la ventana por decisión del dueño (`override`) |
| el `Debrief` | la explicación de una etapa propia; en pantalla, `Debrief` |
| bloque (del `Debrief`) | uno de los seis apartados de la pantalla (D-20) |
| bloque de la línea | un tramo de 0,1 km de `stage_timelines`; siempre con su apellido |
| punto de giro | el último bloque de la línea en que el hueco con el ganador no es positivo (`turning`) |
| clase del punto de giro | `with`, `dropped`, `winner_went`, `passed`, `parted`, `tt` o `none`; siempre con su apellido |
| hilo | la tabla de puntos fijos con el grupo y el hueco del corredor (`thread`) |
| hueco | la diferencia de tiempo con el grupo del ganador (`gapS`). No se usa para la ventana ni para un marcador |
| hueco del juicio | un `H-nn` del veredicto; solo en §17 |
| marcador | un `{…}` de una plantilla o de un texto de base |
| catálogo | la lista de frases del `Debrief`, por `code` (§G.12) |
| frase | una `line` del contrato: `code`, `data`, `src`, `km` y `watchKm` |
| plantilla | el texto inglés de un `code`, en `apps/web/src/domain/debrief/text.en.ts` |
| cruce | el bloque `Your orders on the road`: las once palancas contra lo guardado |
| palanca | una de las once columnas de `stage_orders` que no son clave; en pantalla, una orden |
| estado (del cruce) | `acted`, `nothing_recorded`, `not_read`, `not_in_play` o `unknown` (§G.13) |
| hoja (de órdenes) | la fila de `stage_orders` de un corredor para una etapa |
| origen (de la orden) | de dónde salió la orden que corrió: `sheet`, `automatic` o `default` |
| recibo | la línea pequeña bajo una frase, con el rótulo de su `src` y su `watchKm` |
| puerta | lo que responde la ruta del `Debrief` de una etapa sin ver (`gate`) |
| velo, horizonte | los de E2 (`docs/retransmision.md`): qué etapas conoce quien mira |
| gancho | lo que se le pide al motor en el PR 11: el campo `StageOutput.why` |
| cita | el punto de `When I go` (`triggerOn`, `triggerKm`) |
| movimiento | un `attack_go` o un `attack_swarm` de un grupo. «Ataque» solo si lo dice el acta |
| línea (de la etapa) | lo grabado por bloques en `stage_timelines` |
| suceso | un elemento de `events` del snapshot de la etapa |
| acta | las líneas que la web ya redacta de los sucesos (`riderMomentsOf`, `stageChronicleOf`) |
| parte | `rider_daily_log.parte`: el registro de esfuerzo del corredor en la etapa; en pantalla, `effort log` |
| diario | `rider_daily_log`: una fila por corredor y día |
| etapa propia | una etapa que su corredor empezó, la acabara o no |
| etapa vista | una etapa dentro del horizonte de quien mira |
| relleno | guardar `why` de las etapas ya corridas con la 91 (D-31) |
| arnés | el mundo de prueba con hojas de jugador y la etapa congelada de formato 2 que trae el PR 3 |
| día (de juego) | en pantalla, el día de la temporada contado desde 1: `Day {d} · Season {s}` (`seasonPosition`) |

## G.2 Tablas y columnas

Ninguna tabla nueva y ninguna columna nueva en el diseño base (D-02). Lo que se lee, y lo único que se añade.

| Tabla o columna | Qué es para E5 |
| --- | --- |
| `stage_snapshots.engine_version` | la versión con que corrió cada etapa; de ella salen `engine.raced` y `engine/seen` |
| `stage_snapshots.input` | la entrada congelada (de 102 a 121 KB): de ella se lee, con una consulta `jsonb`, la orden que corrió su corredor |
| `stage_snapshots` (sucesos y `seed`) | los sucesos de la etapa, de los que salen el acta y las frases S; la semilla no se enseña |
| `stage_results` | su fila y la del primero (R1); `puntosVolante`, `puntosMontana` y `bonificacionS` (P7; nombres por jugador §4.3, sin abrir) |
| `stage_timelines` | la línea: grupos y relojes por bloque, percances, `out`, `finish.arrivals`, `finish.sprint`, `tt` |
| `rider_daily_log.activity` | `carrera:<raceId>:e<stageDay>`: de ahí sale la lista de etapas que empezó |
| `rider_daily_log.parte` | el parte: `ataques`, `saltos`, `cerillos`, `kmAlFrente`, `kmEnFuga`, `descuelgueKm`, `kmDescolgado`, `pajaraKm`, `reservaGastadaS`, `gasto` |
| `rider_daily_log.why` | NUEVA, solo en el PR 11: `jsonb` anulable con `legs` y `cita` (§G.6) |
| `stage_orders` | la hoja; sus once columnas que no son clave son las once palancas (`LEVERS`) |
| `notice_log.kind` | `text`; admite `engine_change` sin migración (PR 10) |
| `note_days`, `users.notes_seen`, `stage_snapshots.orders_from` | de jugador: NO entran (D-02, D-14, D-15, D-26) |

## G.3 Migraciones

| Migración | PR | Qué hace |
| --- | --- | --- |
| ninguna | 1 a 10 | el diseño base no migra nada; la última de hoy es `0058_avisos.sql` |
| `00NN_daily_log_why.sql` | 11 | añade `rider_daily_log.why`, `jsonb` anulable y sin valor por defecto; `NN` es el primer número libre ese día (hoy sería 59) |

## G.4 Rutas

| Ruta | PR | Qué es |
| --- | --- | --- |
| `GET /api/riders/me/last-race` | 1 y 3 | ya existe; gana `report.debrief`, opcional. `horizon`, `{ by: ['P', 'G'] }`, sin cambio |
| `GET /api/riders/me/races/:raceKey/stages/:day/debrief` | 5 | nueva: `{ debrief, gate }`. `horizon`, `{ by: ['G'] }` |
| `GET /api/engine/seen` | 6 | nueva, con sesión: `{ current, versions, affected }`. `horizon`, `{ by: ['P'] }` |
| `GET /health` | 7 | ya existe y es `safe`; el job `nota` lee de ella `gameDay` y `engineVersion` |
| la ruta de los puntos del diario | 5 | ya existe (alimenta `RaceEffortLog` en la ficha); gana `raceKey` en las filas de carrera. Cuál es, lo confirma el PR 5 |
| `/engine` | 2 | ruta de la web, pública: la página `Race engine`. No tiene ruta de API |
| `/engine#{id}` | 2 | el ancla de una nota o de una regla de base |
| `/me/races/:raceKey/stages/:day/debrief` | 5 | ruta de la web: la página `Debrief` |
| `/world/races/:raceId/stages/:day?season=S&km=N` | 9 | la ruta de la etapa que ya existe, con los dos parámetros nuevos que abren `Watch` en un km |
| `GET /api/engine-notes`, `POST /api/engine-notes/seen`, `GET /api/riders/me/debrief/:raceId/:day`, `/engine-notes`, `/me/debrief/:raceId/:day` | | de jugador: NO entran |

## G.5 Constantes (valor)

| Constante | Valor | Dónde |
| --- | --- | --- |
| `ENGINE_VERSION` | 91, no cambia | `packages/engine/src/constants.ts` l. 853 |
| `ENGINE_ENTRY_RULE` | `'test'`; pasa a `'open'` en el PR del reinicio de apertura | `packages/shared/src/engineNotes/rule.ts` |
| `ENGINE_NOTICE_GAME_DAYS` | 28 días de juego (7 reales) | el mismo |
| `ENGINE_TOUCH_NOTICE_GAME_DAYS` | 4 días de juego (1 real) | el mismo |
| `ENGINE_SOURCE_HASH` | el SHA-256, en hexadecimal, del cierre de importaciones el día del PR 2 | `packages/shared/src/engineNotes/index.ts` |
| `ENGINE_NOTICE_FROM` | la fecha del PR 6: las notas anteriores no saltan en la portada como nuevas | el mismo |
| `NOTE_TITLE_MAX`, `NOTE_BODY_MAX` | 80 y 500 caracteres | el mismo |
| `DEBRIEF_WINDOW_KM` | `{ before: 3, after: 1 }`: la ventana de las frases A alrededor del punto de giro | `packages/db/src/debrief.ts` |
| `DEBRIEF_MISHAP_BACK_KM` | 5 km (A4) | el mismo |
| `DEBRIEF_LATER_KM` | 10 km (D7) | el mismo |
| `DEBRIEF_ACTA_MAX` | 3 líneas (A2) | el mismo |
| `DEBRIEF_PLACE_FRONT`, `DEBRIEF_PLACE_BACK` | 0,33 y 0,66 (las tres variantes de D1) | el mismo |
| `WATCH_LEAD_KM` | 2 km | el mismo |
| `DEBRIEF_BACK_MIN_KM` | 1 km (D9) | `packages/shared/src/debrief/turning.ts` |
| `DEBRIEF_THREAD_MAX_CLIMBS` | 4 | el mismo |
| `DEBRIEF_THREAD_TO_GO_KM` | 20 km (la fila `20 km to go`) | el mismo |
| `DEBRIEF_LOSS_SHARE` | 0,5 (D8) | el mismo |
| `LEVERS` | las once columnas, en el orden del contrato (D-46) | `packages/shared/src/contracts.ts` |
| `STAGE.triggerWindowKm` | 2 km; el constructor lo lee del motor, no se copia allí | `packages/engine/src/constants.ts` l. 3151 |
| `ENGINE_STAGE` (campos nuevos) | `dayFormSd` 0,035 · `triggerWindowKm` 2 · `triggerAppetiteBoost` 3 · `triggerAppetiteOutside` 0,15 · `tacticMinEnergyFraction` 0,25 · `breakawaySkipEnergyFraction` 0,4 · `giveUpKm` 25 · `giveUpEnergyFraction` 0,22 | `packages/shared/src/engineCopies.ts` (ya existe) |
| `ENGINE_STAGE_NESTED` | `ordenes.reserveThresholdShift` 0,25 · `placement.boxedEffect` 0,72 | el mismo |
| `DAYS_PER_SEASON` | 364, ya existe | `packages/shared/src/time.ts` l. 8 |
| `DEBRIEF_AHEAD_BLOCKS`, `DEBRIEF_PHOTO_GROUPS`, `TARGET_LAST_KM`, `RULE_CARDS_MAX` | NO entran (D-50) | |

## G.6 Tipos, esquemas y funciones

| Nombre | Dónde | Qué es |
| --- | --- | --- |
| `EngineNote` | `packages/shared/src/engineNotes/index.ts` | una entrada del registro; entera en D-07 |
| `EngineNoteText` | el mismo | las cadenas de una entrada: `title`, `what`, `notice`, `canDo` |
| `NoteClass` | el mismo | `'fix'`, `'season'`, `'telling'`, `'world'` o `'silent'` |
| `Lever` | el mismo | la unión cerrada de lo que una entrada toca (§G.11) |
| `ENGINE_NOTES` | el mismo | el registro: `readonly EngineNote[]` |
| `ENGINE_NOTES_EN` | `packages/shared/src/engineNotes/en.ts` | las cadenas en inglés, por `id` |
| `baselineText(id)` | `packages/shared/src/engineNotes/index.ts` | pura: el texto de una regla de base con sus marcadores rellenos de `ENGINE_STAGE` y `ENGINE_STAGE_NESTED` |
| `sheetMatches(touches, sheet)` | el mismo | pura: si una hoja guardada casa con los `touches` de una nota (D-16) |
| `noteProblems(notes, rule)` | `packages/shared/src/engineNotes/rule.ts` | pura: la lista de problemas del registro; L2 exige que esté vacía |
| `seasonWindow(calendar)` | el mismo | pura: la ventana entre temporadas, del último día con etapa al primero con carrera (D-38) |
| `ENGINE_STAGE`, `ENGINE_STAGE_NESTED` | `packages/shared/src/engineCopies.ts` | las copias de `STAGE` que la web puede leer; la primera ya existe |
| `stageDebriefSchema`, `StageDebrief` | `packages/shared/src/contracts.ts` | el contrato del `Debrief`; entero en D-46 |
| `stageDebriefResponseSchema` | el mismo | `{ debrief, gate }` |
| `engineSeenSchema` | el mismo | la respuesta de `engine/seen` |
| `line`, `lever`, `threadRow`, `stageRef` | el mismo | las piezas del contrato (D-46) |
| `stageGateSchema` | el mismo, l. 1599 a 1602 | ya existe: `not_seen` o `previous_unseen` |
| `chronicleEntrySchema` | el mismo | ya existe: una línea del acta |
| `turningPoint`, `threadOf` | `packages/shared/src/debrief/turning.ts` | puras, sobre `photoAt`: el punto de giro con su clase y las filas del hilo |
| `buildDebrief(db, horizon, …)` | `packages/db/src/debrief.ts` | el constructor: lee las cuatro tablas y devuelve los hechos; recibe `Horizon` |
| `ordersOrigin(order)` | el mismo | `sheet`, `automatic` o `default`, por la forma de la orden guardada (D-26) |
| `engineSeen(db, horizon, …)` | `packages/db/src/engineSeen.ts` | las versiones vistas y las hojas afectadas; recibe `Horizon` |
| `DEBRIEF_TEXT_EN`, `debriefText(line)` | `apps/web/src/domain/debrief/text.en.ts` | las plantillas por `code` y la función que redacta una frase |
| `StageOutput.why` | `packages/engine/src/stage/types.ts`, PR 11 | campo opcional: por corredor, `RiderWhy` |
| `RiderWhy` | el mismo, PR 11 | `{ legs: number; cita: { km: number \| null; code: CitaCode } \| null }` |
| `CitaCode` | el mismo, PR 11 | uno de los diez códigos de §G.13 |
| `photoAt`, `instantAt` | `packages/shared/src/broadcast/` | ya existen: la foto de un bloque (`groupOf`, `clock`) y el instante con `headKm` (`instant.ts` l. 176) |
| `riderMomentsOf`, `stageChronicleOf` | `apps/api/src/stageReplay.ts` l. 401 a 414 | ya existen: el acta |
| `stageOrdersFrom` | `packages/db/src/stageRun.ts` l. 213 a 237 | ya existe: de dónde sale la orden que corre |
| `seasonPosition` | `packages/shared/src/time.ts` l. 61 a 69 | ya existe: del día de juego global a temporada y día, desde 1 |
| `simulateStage`, `STAGE`, `StageProbe`, `stageSeed`, `calendarForSeason` | `packages/engine/src/index.ts` | lo que el motor ya exporta y usan los tests de `apps/api` |
| `kmDeLaCita`, `metasDelDia` | `packages/engine/src/stage/citas.ts` | existen y NO se exportan; el PR 11 los exporta |
| `raceVerdict` | `apps/web/src/domain/narration` | ya existe: el veredicto de hoy; deja de usarse en el PR 1 |

## G.7 Almacenamiento del navegador

| Clave | Qué guarda |
| --- | --- |
| `cs.engine.seen` | `localStorage`: la lista de `id` de notas que este aparato ya ha visto (D-15). No hay cookie ni columna |

## G.8 Los avisos (por id)

| Id | PR | Qué es |
| --- | --- | --- |
| `engine_change` | 10, opcional | el décimo tipo del catálogo de E4. Fila de la lista: `Race engine changes`. Título: `Race engine updated` (una `fix` con `touches`, solo a quien tiene una hoja que casa) o `Coming with Season {n}` (una `season` al anunciarse, a todos los suscritos). Cuerpo: el `title` de la nota. Destino: `/engine#{id}`. `ref`: el `id` de la nota |

Su gemelo en la web es el `Notice` de la portada (§G.10). Ninguna nota va por correo.

## G.9 Pantallas, componentes y ficheros

| Nombre | Fichero | Qué es |
| --- | --- | --- |
| página `Debrief` | `apps/web/src/pages/StageDebrief.tsx`, nuevo | la explicación de una etapa propia, en `/me/races/:raceKey/stages/:day/debrief` |
| `DebriefBlocks` | `apps/web/src/components/Debrief.tsx`, nuevo | los seis bloques; lo usan la página y el panel `Your last race` |
| página `Race engine` | `apps/web/src/pages/Engine.tsx`, nuevo | las notas y «así corre hoy», en `/engine`, pública |
| `text.en.ts` | `apps/web/src/domain/debrief/text.en.ts`, nuevo | las plantillas del catálogo |
| `engineSeen.ts` | `apps/web/src/domain/engineSeen.ts`, nuevo | leer y escribir `cs.engine.seen` |
| panel `Your last race` | `apps/web/src/components/LastRaceReport.tsx` | ya existe: pasa a enseñar `Result`, la primera frase de `Where the stage went` y `Full debrief` |
| pie de página | `apps/web/src/App.tsx` l. 520 a 537 | gana el enlace `Race engine` |
| `System status` | `apps/web/src/pages/Home.tsx` l. 76 | la fila `Engine version` pasa a enlazar a `/engine` |
| portada del jugador | `apps/web/src/pages/Home.tsx` | gana el `Notice` de una nota sin ver |
| `Races you have ridden` | `apps/web/src/pages/MyRaces.tsx` l. 452 | cada etapa gana el enlace `Debrief` |
| `Where the energy went` | `apps/web/src/pages/RiderProfile.tsx` l. 183 a 185 y `apps/web/src/components/RaceEffortLog.tsx` | el título de cada día de carrera pasa a enlazar a su `Debrief` |
| `How to play` | la página de `/how-to-play` (`apps/web/src/App.tsx` l. 348) | gana el párrafo `The race engine` y pierde las dos frases falsas (D-53) |
| `Race orders` | `apps/web/src/pages/RaceOrders.tsx` | no cambia: de ella salen las etiquetas de las palancas y a ella llevan `Race orders` y `Review orders` |
| página de etapa, `Watch` | `apps/web/src/App.tsx` l. 335 (`StageReplay`) | no cambia en el diseño base; el PR 9 le añade `season` y `km` |
| componentes de `apps/web/src/components/ui/` | `PageHeader`, `Panel`, `Notice`, `Chip`, `InfoButton`, `Disclosure`, `ShowAllRows`, `Tabs`, `TextLink`, `ActionRow`, `EmptyState`, `ErrorState`, `QueryView` | todos existen; E5 no crea ninguno |
| `debrief.ts`, `engineSeen.ts` | `packages/db/src/`, nuevos | el constructor y la lectura de versiones vistas |
| `turning.ts` | `packages/shared/src/debrief/turning.ts`, nuevo | el punto de giro y el hilo |
| `index.ts`, `en.ts`, `rule.ts` | `packages/shared/src/engineNotes/`, nuevos | el registro, sus cadenas y la regla |
| `scripts/medir-debrief.mjs` | nuevo, PR 3 | mide tipos y milisegundos del `Debrief`, fuera de la suite |
| `scripts/engine-window.mjs` | nuevo, PR 7 | dice la ventana de hoy y si un día de juego cae dentro; lo usa el job `nota` |
| job `nota` | `.github/workflows/ci.yml` | L5: la declaración del PR y, con la regla en `'open'`, la ventana y la antelación |
| plantilla del PR | `.github/pull_request_template.md` | gana la línea `Player note:` y las tres preguntas de la clase |

## G.10 Textos de pantalla (inglés; fijos)

Los que no están aquí enteros están en la decisión que se cita. Las etiquetas de las palancas y de sus valores son las de hoy (`apps/web/src/pages/RaceOrders.tsx` l. 132 a 498 y `apps/web/src/domain/labels.ts`) y no se reescriben.

| Texto | Dónde sale |
| --- | --- |
| `Debrief` | título de la página y enlace en cada etapa de `Races you have ridden` |
| `Full debrief` | enlace al pie del panel `Your last race` |
| `Result` · `Where the stage went` · `Where you were` · `What you did` · `Your orders on the road` · `Engine` | los seis bloques, en este orden |
| `Your time trial` · `Where you won it` | el título de `Where the stage went` en una crono y en una etapa ganada |
| `With the stage winner` · `{gap} behind the stage winner` · `{gap} ahead of the stage winner` · `Leading the race` | las celdas del hilo |
| `{climb} ({cat})` · `Sprint · km {k}` · `20 km to go` · `Finish` · `Turning point · km {km}` | la primera columna del hilo |
| `Acted` · `Nothing recorded` · `Not read` · `Not in play` · `Unknown` | los rótulos de los cinco estados del cruce |
| `Not set` · `No preference` | una palanca sin poner (D-25) |
| `Show all 11 orders` | despliega las filas del cruce que no van primero |
| `Show the breakdown` | despliega P6 |
| `Race orders` | enlace al pie del cruce, a `/me/orders` |
| `Stage timeline` · `Stage log` · `Effort log` · `Result` · `Finish sprint` · `Stage profile` · `Your orders` · `Race engine` | los rótulos de `src` en el recibo |
| `{source} · Watch from km {w}` | el recibo de una frase con momento |
| `Effort log · whole stage` | el recibo de una frase del parte |
| `Watch opens where the head of the race was, 2 km before each moment, so its kilometre can differ from yours.` | al pie de un bloque con recibos, una vez |
| `Open stage` | enlace a la etapa mientras no exista el PR 9 |
| `Changed since this stage: {title}` | en la fila del cruce que una nota posterior toca |
| `Watch this stage first` · `A debrief gives the result away. Watch the stage, or reveal it, and come back.` · `Watch stage` · `Watch stage {n} first` | la puerta |
| `No debrief here` · `Your rider did not start this stage.` · `This stage has not been raced yet.` · `My races` | etapa que no empezó o sin correr |
| `No debriefs yet` · `Your first debrief appears after your first race.` | quien no ha corrido todavía |
| `Race engine` | título de la página, enlace del pie y rótulo de `src` |
| `Version {n}` | cabecera de `/engine` |
| `What changed` · `How it races today` | las dos pestañas de `/engine` |
| `The race engine rides every stage: it takes each rider's attributes, form and orders and decides what happens on the road. This page lists every change to it and how it races today.` | la frase que abre `/engine` (D-16) |
| `How the engine changes` | el panel con el texto de la regla (D-44) |
| `Coming with Season {n}` | el panel de las notas anunciadas, y título del aviso |
| `What you will notice` · `What you can do` · `Orders it touches: {levers}` | los campos de una nota |
| `Fix` · `Season change` · `How it is told` · `World` | los rótulos de clase |
| `Live since {date}.` | toda nota publicada |
| `First stage you have seen with it: {race} · Stage {n} · {from} → {to} (Day {d} · Season {s}).` · `No stage you have seen has been raced with it yet.` | con sesión, en las notas con versión (D-14) |
| `Your saved orders` · `This change touches {k} of your saved orders:` · `Review orders` | el bloque de las hojas afectadas (D-16) |
| `Changed mid-season by decision of the game's owner: {reason}` | una nota con `override` |
| `What the engine does with each of your orders, in version {n}. Every rule here is checked against the engine's code each time the version changes.` | abre la pestaña `How it races today` |
| `Legs` · `Mishaps` · `Energy` · `Bunch sprint` · `Time trial` · `Effort log` · `Engine version` | los grupos de reglas de base que no son una palanca (D-48) |
| `Race engine updated: {title}` · `Coming with Season {n}: {title}` · `Read the note` · `Dismiss` | el `Notice` de la portada |
| `The race engine` | el título del párrafo nuevo de `How to play` (D-44) |
| `Player note: <id>` · `Player note: none` | la declaración del PR; no es pantalla, es texto fijo en inglés |
| `Nota del jugador: <id>` | la línea de `docs/balance.md`; en castellano, como la bitácora |

## G.11 Las clases de cambio y los campos de una nota

| Nombre | Qué es |
| --- | --- |
| `fix` | arreglo de un defecto: el motor contradecía un texto escrito antes del cambio, que `contradicts` cita. Entra cuando está listo, con su nota. Rótulo: `Fix` |
| `season` | todo lo demás que cambia el resultado de una etapa: lo que vale un atributo o una orden, una mecánica, una recalibración, los recorridos. Entra solo en la ventana, anunciado antes. Rótulo: `Season change` |
| `telling` | cambia lo que se emite o se enseña del corredor y ningún resultado. Entra cuando está listo, con nota si se ve. Rótulo: `How it is told` |
| `world` | cambia datos guardados del mundo o sus reglas de creación sin subir la versión. Lleva el ritmo de `season` si cambia algo que corre (D-43). Rótulo: `World` |
| `silent` | no cambia ningún resultado ni ningún texto, y lo mide en `identity`. Entra cuando está listo, sin nota. No se publica nunca |
| `id` | minúsculas con guiones, único y estable: el ancla de `/engine#{id}` y la clave de las cadenas |
| `engine` | la `ENGINE_VERSION` con que entra, o `null` si no la sube |
| `kind` | `'baseline'` (una regla de base) o `'change'` (un cambio) |
| `cls` | la clase |
| `state` | `'announced'` (publicada, el cambio aún no está en el código) o `'live'` (en vigor) |
| `announcedOn`, `mergedOn` | fechas reales `YYYY-MM-DD`, solo para pintarse; ningún test las compara |
| `entersSeason` | solo en `season`: la temporada, contada como en pantalla, en cuyo arranque entra |
| `touches` | lista de `Lever`: lo que toca. Es también el predicado de las hojas afectadas |
| `contradicts` | obligatorio en `fix`: lo escrito que el defecto contradecía. No vale una banda de `sim/targets.ts` |
| `identity` | obligatorio en `silent`: la medida de que nada cambia |
| `override` | solo en una `season` fuera de la ventana: la decisión del dueño, con fecha y motivo. Se pinta |
| `evidence` | para quien toca el motor: la cabecera de `docs/balance.md`. No se pinta |
| `until` | solo en `baseline`: la última versión para la que la regla valió; `null` si sigue valiendo |
| `test` | solo en `baseline`: el nombre del test que la ata al motor, o `null` |
| `checkedAt` | solo en `baseline` con `test` nulo: la versión con que alguien la releyó; tiene que valer `ENGINE_VERSION` |
| `title`, `what`, `notice`, `canDo` | las cadenas: el titular, qué cambió, qué notará el jugador y qué puede hacer (`null` si nada) |
| `Lever` de la hoja | `role`, `role:<valor>`, `target`, `mentality`, `mentality:<valor>`, `effort`, `effort:<valor>`, `trigger`, `trigger:<forma>`, `contestSprints`, `contestClimbs`, `chasePolicy`, `refuseRelayTeams`, `dayGoal`, `dayGoal:<valor>` |
| `Lever` que no es de la hoja | `legs`, `luck`, `energy`, `sprint`, `timeTrial`, `data`, `seed`, `attr:<atributo>` |
| L1 | al menos una entrada `live` con `engine` igual a `ENGINE_VERSION`, y ninguna `live` con uno mayor |
| L2 | `noteProblems` vacío: forma, tamaños, campos obligatorios por clase, ningún texto nombra una carrera ni una etapa, nada publicado desaparece |
| L3 | las dos direcciones con `docs/balance.md`: `Nota del jugador: <id>` en alguna sección `## v<engine>`, y cada número de la nota en esa sección |
| L4 | la huella del fuente: el SHA-256 del cierre de importaciones es `ENGINE_SOURCE_HASH` |
| L5 | el job `nota`: siempre, la declaración del PR, que su `id` es de una entrada que el PR añade y que un cambio de `ENGINE_SOURCE_HASH` trae una entrada nueva; con la regla en `'open'`, la ventana y la antelación |

## G.12 El catálogo de frases (por `code`)

Cada frase viaja como `{ code, data, src, km, watchKm }`. Un `code` puede tener variantes cerradas, que elige `data.kind`, y cada variante tiene su texto sellado. «inc. §4.3» quiere decir: el texto de esa fila de `propuestas/incremental.md` §4.3, sin tocar. Los códigos del catálogo no llevan guion (`D2`, `X1`); las decisiones y las contradicciones del veredicto sí (`D-02`, `X-01`). Las familias: R (resultado), D (dónde se fue), A (alrededor), X (casos aparte), S (sus sucesos), T1 (la marca del punto de giro), P (el parte), K (el cruce) e Y (el gancho, PR 11). No hay familia E, para que no se confunda con los encargos E2 a E10.

| `code` | Bloque | `src` | Apunta a | Qué dice, o dónde está entero |
| --- | --- | --- | --- | --- |
| R1 | `Result` | `result` | la meta | el puesto y el hueco con el ganador; inc. §4.3 |
| R2 | `Result` | `event` | la meta | cómo se ganó la etapa, con la línea del acta; inc. §4.3 |
| X6 | `Result` | `timeline` | km | qué fue de su hombre, para quien corre para otro; inc. §4.3 |
| D1 | `Where the stage went` | `sprint` | el último km | llegó en el grupo del ganador: su sprint, con sus variantes; inc. §4.3 |
| D1b | lo mismo | `timeline` | el último km | lo mismo, sin datos del sprint; inc. §4.3 |
| D2 | lo mismo | `timeline` | km | `dropped`; inc. §4.3 |
| D3a | lo mismo | `timeline` | km | `winner_went` a un grupo nacido de un ataque en ese bloque; D-23 |
| D3b | lo mismo | `timeline` | km | `winner_went`, el resto; D-23 |
| D4a | lo mismo | `timeline` | km | `passed`, le pasa el grupo del ganador; D-23 |
| D4b | lo mismo | `timeline` | km | `passed`, pierde antes su grupo; D-23 |
| D6 | lo mismo | `timeline` | km | `parted`; D-23 |
| D7 | lo mismo | `timeline` | km + 10 | el hueco diez km después; inc. §4.3 |
| D8 | lo mismo | `timeline` | km `a` | el tramo en que perdió la mayor parte; D-23 |
| D9 | lo mismo | `timeline` | km2 | `came_back`; D-23 |
| A2 | lo mismo | `event` | su km | las líneas del acta de grupo en la ventana; inc. §4.3 |
| A3 | lo mismo | `profile` | km | el puerto en que fue; inc. §4.3 |
| A4 | lo mismo | `timeline` | k | un percance suyo en los 5 km anteriores; inc. §4.3 |
| A5, A6 | lo mismo | `effort` | k | la pájara, antes o después del punto de giro; inc. §4.3 |
| A7 | lo mismo | `profile` | km | viento de costado en ese tramo; solo si el PR confirma `weather.spans`; inc. §4.3 |
| A0 | lo mismo | `engine` | ninguno | no hay nada más guardado alrededor; inc. §4.3 |
| X1 | lo mismo | `event` | k | abandono con causa; inc. §4.3 |
| X1b | lo mismo | `timeline` | km | dejó la carrera y no se guarda por qué; D-23 |
| X2 | lo mismo | `timeline` | la meta | fuera de control, por inferencia; D-23 y D-29 |
| X2b | lo mismo | `result` | ninguno | sin resultado y sin motivo guardado; D-23 |
| X3 | lo mismo | `timeline` | km `a` | la crono con sus controles; inc. §4.3 |
| X4 | lo mismo | `timeline` | km | la etapa ganada; inc. §4.3 |
| X5 | lo mismo | `engine` | ninguno | la etapa no tiene línea; inc. §4.3 |
| S1 | `What you did` | `event` | su km | una línea del acta que le nombra, tal cual |
| S2 | lo mismo | `event` | su km | un suceso suyo que el acta no redacta; cinco variantes; D-23 |
| S3 | lo mismo | `timeline` | su km | un percance suyo; tres variantes; D-23 |
| S4 | lo mismo | `effort` | ninguno | el parte cuenta más saltos que los sucesos que le nombran; D-23 |
| T1 | lo mismo | `timeline` | km | la fila que marca el punto de giro en la lista; D-23 |
| S0 | lo mismo | `event` | ninguno | ningún suceso le nombra; D-23 |
| P1, P2, P3, P5 | lo mismo | `effort` | k en P1, ninguno en las demás | el parte; inc. §4.3 |
| P4 | lo mismo | `effort` | ninguno | km al frente, sin porcentaje; D-23 |
| P6 | lo mismo | `effort` | ninguno | el reparto de lo que el parte apunta; D-23 |
| P7 | lo mismo | `result` | ninguno | puntos y bonificaciones; D-23 |
| P0 | lo mismo | `effort` | ninguno | no hay parte; D-23 |
| K1 | cruce, `role` | `orders` | ninguno | `Raced as {Stage hunter}.`, con P3 y P4 al lado |
| K2, K3 | cruce, `targetRiderId` | `timeline` | km en K2 | con su hombre; no salió; D-25 |
| K4 | cruce, `mentality` | `effort` | ninguno | `Mentality: {Aggressive}. Moves you started: {a}. Moves you joined: {s}.` |
| K5, K6, K7 | cruce, `effort` | `orders` | ninguno | `Normal`; otro nivel; la meta lo subió; D-25 |
| K8, K9 | cruce, `triggerKm` | `event` | k | `acted`: arrancó o se unió dentro de su ventana; D-25 |
| K10, K11 | cruce, `triggerKm` | `event`, `timeline` | k, c | `nothing_recorded`: con un movimiento de su grupo, o sin ninguno; D-25 |
| K12, K13 | cruce, `triggerKm` | `timeline`, `profile` | ninguno | `not_in_play`: ya no corría, o el km pasa de la meta; D-25 |
| K14 | cruce, `triggerKm` | `engine` | ninguno | `unknown`: sin línea; D-25 |
| K15, K16 | cruce, `triggerOn` | `engine` | ninguno | `unknown`: cita posicional y cita del tiempo; D-25 |
| K17, K18 | cruce, `triggerOn` | `engine` | ninguno | `not_read`: `gap` y `attack`; D-25 |
| K19, K20 | cruce, `triggerOn`, PR 11 | `engine`, `profile` | c | el km resuelto, o el punto que el perfil no tiene; D-25 |
| K21 a K25 | cruce, `contestSprints` | `timeline`, `result`, `profile` | k | las cinco de las metas volantes; D-25 |
| K26 a K29 | cruce, `contestClimbs` | `result`, `profile` | ninguno | las cuatro de las cimas; D-25 |
| K30 | cruce, `chasePolicy` | `engine` | ninguno | `not_read`; inc. §4.4 |
| K31, K32 | cruce, `refuseRelayTeams` | `timeline` | ninguno | nunca en su grupo, o compartió grupo; D-25 |
| K33, K34, K35 | cruce, `dayGoal` | `orders` | ninguno | `acted`: lo que la meta encendió; K33 tiene dos variantes; D-25 |
| K36 | cruce, `dayGoal` | `engine` | ninguno | `not_read`: las tres metas que el motor no lee; inc. §4.4 |
| X7 | `Engine` | `engine` | la nota | con qué versión corrió y cuántos cambios desde entonces; inc. §6, punto 1. La calcula la web |
| X8 | cruce | `engine` | la regla de base | la regla de hoy no vale para la versión de esa etapa; D-23 y D-27 |
| Y1 | `Where the stage went`, PR 11 | `engine` | ninguno | las piernas del día; tres variantes; D-31 |
| Y2 a Y9 | cruce, `triggerKm` o `triggerOn`, PR 11 | `engine` | k | qué pasó en la ventana de su cita, por `CitaCode`: `no_move`, `not_picked`, `no_matches`, `low_tank`, `spent`, `break_sprinter`, `break_low_tank`, `held`; D-31 |

Los números de las K siguen el orden de las frases de la tabla de D-25, fila a fila: `triggerKm` K8 (arrancó), K9 (se unió), K10 (otro arrancó), K11 (ningún movimiento), K12 (fuera de carrera), K13 (pasa de la meta), K14 (sin línea); `triggerOn` K15 (posicional), K16 (tiempo), K17 (`gap`), K18 (`attack`); `contestSprints` K21 (grupo detrás), K22 (puntos), K23 (en cabeza y sin puntos), K24 (sin metas volantes), K25 (puntos sin la orden); `contestClimbs` K26 (puntos), K27 (sin puntos), K28 (sin cimas), K29 (puntos sin la orden). Con `went` la cita usa K8 o K9 y con `not_there`, K12.

## G.13 Los valores cerrados del contrato

| Campo | Valores |
| --- | --- |
| `outcome` | `finished`, `won`, `abandoned`, `time_cut`, `no_result` |
| `turning.class` | `with` (llega en el grupo del ganador), `dropped` (se descuelga de él), `winner_went` (el ganador se va de él), `passed` (iba delante y el ganador le pasa), `parted` (el resto), `tt` (crono), `none` (sin línea) |
| `threadRow.at` | `climb`, `sprint`, `to_go`, `finish`, `turning` |
| `lever.state` | `acted` (hay un hecho guardado de lo que la orden pide), `nothing_recorded` (el motor la lee y no queda rastro), `not_read` (el motor de esa versión no la lee, con un test que lo ata), `not_in_play` (la etapa no le dio ocasión), `unknown` (falta el dato), o `null` (la palanca no lleva estado) |
| `orders.origin` | `sheet` (la orden lleva `effort`), `default` (los cuatro valores fijos de `stageRun.ts` l. 217 a 221), `automatic` (el resto) |
| `line.src` | `timeline`, `event`, `effort`, `result`, `sprint`, `profile`, `orders`, `engine` |
| `gate.k` | `not_seen`, o `previous_unseen` con `firstUnseen`; es el `stageGateSchema` de hoy (`packages/shared/src/contracts.ts` l. 1599 a 1602) |
| `CitaCode` (PR 11) | `went`, `no_move`, `not_picked`, `no_matches`, `low_tank`, `spent`, `break_sprinter`, `break_low_tank`, `held`, `not_there` |
| `ENGINE_ENTRY_RULE` | `'test'`, `'open'` |

## G.14 Tests

Van antes que el código de su PR. «F» marca los que defienden contra la frase falsa (jugador §11).

| Test | Fichero | PR | Qué comprueba |
| --- | --- | --- | --- |
| el candado, L1, L3 y L4 | `apps/api/src/engineNotes.test.ts` | 2 | la versión tiene entrada; las dos direcciones con `docs/balance.md`; la huella del fuente |
| el registro, L2 | `packages/shared/src/engineNotes/notes.test.ts` | 2 | `noteProblems` vacío; cada marcador de una regla de base con su número; la lista de `id` publicados, sellada |
| la regla | `packages/shared/src/engineNotes/rule.test.ts` | 7 | `noteProblems` con registros inventados, un caso por regla y por tiempo; las 26 versiones de la v66 a la v91 con su clase; `seasonWindow` |
| la ventana de hoy | `apps/api/src/engineNotes.test.ts` | 7 | `seasonWindow` con el calendario del motor da los dos números de hoy, en las dos cuentas |
| las copias del motor | `apps/api/src/engineCopies.test.ts`, ya existe | 2 | cada campo nuevo de `ENGINE_STAGE` y de `ENGINE_STAGE_NESTED` vale lo que el de `STAGE` |
| las reglas de base (F) | `apps/api/src/engineRules.test.ts` | 4 | identidad de `gap`, `chasePolicy`, las tres metas sin leer y la crono; la tabla de las cuatro metas que sí derivan; `onBanner` para volantes y cimas; `stageSeed` cambia con la versión; `checkedAt` vale `ENGINE_VERSION` en las diez sin test |
| el hilo (F) | `packages/shared/src/debrief/turning.test.ts` | 3 | cada corredor que llega tiene una clase y solo una; las cuentas selladas (223, 432, 45, 66 y 0, y 3 de `came_back`); la propiedad de los relojes; la crono no da punto de giro |
| el constructor (F) | `packages/db/src/debrief.test.ts` | 3, 4 y 5 | un caso por fila del catálogo en los dos sentidos; toda frase lleva `src`, y km si es de `timeline` o de `event`; `watchKm` nunca pasa de un km antes de meta; una negación solo sale de un contador; el km de D2 no sale de `descuelgueKm` |
| el cruce (F) | el mismo | 4 | una tabla de casos por palanca y estado; la enumeración de las once columnas de `stage_orders`; los tres valores de `origin` con tres corredores en una etapa |
| el invariante de la orden | `packages/db/src/stageRun.test.ts` | 4 | `stageOrdersFrom`: con hoja, siempre `effort`; sin hoja, nunca |
| las plantillas (F) | `apps/web/src/domain/debrief/text.en.test.ts` | 3 | todo `code` tiene plantilla y al revés; ninguna contiene `because`; un texto sellado por `code` y variante; cada una declara si niega y de qué campo |
| las pantallas | `apps/web/src/pages/StageDebrief.test.tsx` y `apps/web/src/pages/Engine.test.tsx` | 5 y 2 | un test por estado, con los textos enteros; `/engine` pinta toda entrada publicada; las reglas de `apps/web/src/components/ui/vocabulario.test.ts` |
| el velo | `apps/api/src/spoilerRegistry.test.ts` (`TABLE`) y los canarios B1a y B1b | 5 y 6 | las dos filas nuevas; una etapa sin ver da `debrief: null` y la puerta, la empezara su corredor o no; correr una etapa velada no cambia un byte de `last-race`, de `debrief` ni de `engine/seen`, salvo `gate` (`B1B_VEIL`) |
| el job `nota` | `.github/workflows/ci.yml` | 2 y 7 | la declaración del PR, su `id` y la entrada nueva si cambia la huella del fuente; con la regla en `'open'`, la ventana y la antelación |
| la medida | `scripts/medir-debrief.mjs` | 3 | fuera de la suite: tipos y milisegundos de punta a punta |
| la limpieza | el patrón de `yesterday.test.ts` | 8 | los campos retirados ya no los lee ninguna web desplegada |
| el enlace | los de E2 | 9 | aterriza en la décima de `firstDsAtKm` y respeta la puerta |
| el gancho | las cuatro huellas selladas y los bancos | 11 | idénticos antes y después; `ENGINE_VERSION` sigue en 91 |
| los que se re-sellan | `TABLE` y las dos tablas de §11.18; `raceReport.test.ts`, `lastRaceReport.test.tsx`, `Home.test.tsx`, `yesterday.test.ts`; el catálogo de avisos en el PR 10 | 1, 5, 6 y 10 | lo que el informe deja de contar y las rutas nuevas |

## G.15 Los PR (§12)

| PR | Nombre | Depende de | Coste estimado |
| --- | --- | --- | --- |
| 1 | `Your last race` deja de decir lo que no sabe | nada | 1 día |
| 2 | El registro, el candado y `/engine` | nada | 2 días |
| 3 | El punto de giro y el hilo, con el arnés y la medida | 1 | 2,5 días |
| 4 | El cruce de las once palancas y las reglas de base con sus tests | 2 y 3 | 2 días |
| 5 | Cualquier etapa: la ruta con la puerta, la página `Debrief` y sus entradas | 3 y 4 | 2 días |
| 6 | `engine/seen`: el «desde», las hojas afectadas y el `Notice` de la portada | 2 | 1 día |
| 7 | La regla entera: fechas, ventana, L5, `How to play` y la frase para E4 | 2 | 1 día |
| 8 | La limpieza del contrato y el respaldo que re-simula | 1, un despliegue después | medio día |
| 9, aparte (E2) | La URL de `Watch` con `season` y `km` | nada; el 5 la aprovecha | 1 día |
| 10, opcional | El aviso `engine_change` | 2 y 6 | 1 día |
| 11, aparte (motor) | El gancho: `StageOutput.why`, su columna y las exportaciones | 4 | 1,5 días, y 19 min de reloj de CI por push |

El diseño base son los PR 1 a 8: 12 días, estimados. El PR del reinicio de apertura no es de E5: pone `ENGINE_ENTRY_RULE` en `'open'` (D-39).

## G.16 Las notas y las reglas de base (por `id`)

| `id` | Clase | Qué es |
| --- | --- | --- |
| `v91-bridge-from-behind` | `fix`, `engine: 91` | el puente desde un grupo descolgado ya no hereda el reloj del pelotón; entera en incremental §3.6 |
| `v91-conservative-stage-hunter` | `fix`, `engine: 91` | el cazaetapas con mentalidad `Conservative` se guarda fuera de su momento; incremental §3.6, con el `canDo` de D-12 |
| `w4-radio-and-chronicle-removed` | `telling`, `engine: null` | `Watch` perdió la radio y la crónica escrita; entera en D-12 |
| `world-0043-archetype-caps` | | de incremental: NO se publica; queda como caso `world` de `rule.test.ts` |
| `base-legs` | regla de base, `legs` | las piernas del día; D-13 |
| `base-moves` | regla de base, `role` y `mentality` | quién arranca un movimiento y quién no entra en el sorteo; D-13 |
| `base-when-i-go` | regla de base, `trigger` | qué hace la cita y qué no; D-13 |
| `base-when-i-go-kinds` | regla de base, `trigger` | las cuatro formas que el motor lee y la que no; incremental §3.7. Con test |
| `base-chase` | regla de base, `chasePolicy` | el motor no la lee; incremental §3.7. Con test |
| `base-sprints` | regla de base, `contestSprints` | la meta volante es del grupo de cabeza; D-13. Con test |
| `base-summits` | regla de base, `contestClimbs` | la cima es de toda la carrera; D-13. Con test |
| `base-day-goal` | regla de base, `dayGoal` | las cuatro metas que encienden algo y las tres que no; incremental §3.7. Con test |
| `base-effort` | regla de base, `effort` | los cuatro sitios en que el motor lee el esfuerzo; D-13 |
| `base-empty` | regla de base, `energy` | qué es vaciarse y cuándo deja marca; incremental §3.7 |
| `base-sit-up` | regla de base, `role` y `mentality` | quién se rinde y cuándo; D-13 |
| `base-mishaps` | regla de base, `luck` | de qué depende una caída, a quién arrastra y de qué depende un pinchazo; D-13 |
| `base-sprint` | regla de base, `sprint` y `role` | de qué sale la puntuación de la meta, con el peso del papel y el encajonado; D-13 |
| `base-time-trial` | regla de base, `timeTrial` | en una crono el motor no lee las órdenes; incremental §3.7. Con test |
| `base-up-the-road` | regla de base, `data` | qué cuenta `km up the road`; incremental §3.7 |
| `base-refuse` | regla de base, `refuseRelayTeams` | cuándo actúa `Teams I will not work with`; D-13 |
| `base-version-seed` | regla de base, `seed` | la versión entra en la semilla de cada etapa; D-13. Con test |
| `base-banners` | | de incremental: partida en `base-sprints` y `base-summits` |

## G.17 Alias de las propuestas → nombre canónico

Solo se usan en §17 del documento.

| En la propuesta | Canónico |
| --- | --- |
| `Stage report`, `StageReport` (incremental) | `Debrief`, la página `Debrief` |
| `/me/races/:raceKey/stages/:day` (incremental); `/me/debrief/:raceId/:day?season=N` (jugador) | `/me/races/:raceKey/stages/:day/debrief` |
| `Engine notes`, `/engine-notes` (jugador) | `Race engine`, `/engine` |
| `GET /api/engine-notes`, `POST /api/engine-notes/seen` (jugador) | el registro va en el paquete de la web; `GET /api/engine/seen`; `cs.engine.seen` |
| `GET /api/riders/me/debrief/:raceId/:day?season=N` (jugador) | `GET /api/riders/me/races/:raceKey/stages/:day/debrief` |
| `latest` en `last-race` (jugador) | `report.debrief` |
| `decision`, `decision.type` (incremental) | `turning`, `turning.class` |
| `line`, como tipo de decisión (incremental) | `with` |
| `split`, `apart` (incremental) | no existen; el resto es `parted` |
| `decision.photo` (incremental) | no existe; `thread` |
| `effort`, como campo del contrato, y el bloque `Your effort` (incremental) | `did`, dentro de `What you did` |
| `facts`, `rules`, `missing`, `source` (jugador) | `did`; las reglas de base con `(i)`; la frase en su sitio; `src` por frase |
| `has` (incremental) | no existe |
| `id`, `params` de una frase; `ran`, `today` (jugador) | `code`, `data`; `raced`, `current` |
| `constants`, como `src` (jugador) | `engine` |
| `event`, `tried`, `mishap`, `points` (jugador) | S1, S2, S3 y P7 |
| A1, D3, D4, D5 (incremental) | S1; D3a y D3b; D4a y D4b; no existe |
| `Happened`, `Did not happen`, `No effect`, `Not possible` (jugador) | los cinco estados de §G.13; `Did not happen` no tiene equivalente porque no se afirma |
| `nothing recorded`, `not read`, `not in play`, con espacios (incremental) | `nothing_recorded`, `not_read`, `not_in_play` |
| las tarjetas de regla R1 a R9 (jugador) | las reglas de base `base-*`; R1 y R2 son frases de `Result` |
| `orders_from`, `ordersFrom` (jugador) | `orders.origin` |
| `WORLD_PHASE` (jugador) | `ENGINE_ENTRY_RULE` |
| `SEASON_NOTICE_GAME_DAYS` (jugador) | `ENGINE_NOTICE_GAME_DAYS` |
| `MISHAP_NEAR_KM`, `BACK_MIN_KM`, `LOSS_SHARE_TO_SAY`, `THREAD_MAX_CLIMBS` (jugador) | `DEBRIEF_MISHAP_BACK_KM`, `DEBRIEF_BACK_MIN_KM`, `DEBRIEF_LOSS_SHARE`, `DEBRIEF_THREAD_MAX_CLIMBS` |
| `display` (jugador) | `telling` |
| `affects` (jugador) | `touches` |
| `upcoming`, `exception`, `do` (jugador) | `announced`, `override`, `canDo` |
| `engine_note` (jugador) | `engine_change` |
| `note_days`, `users.notes_seen` (jugador) | no existen: `engine/seen` y `cs.engine.seen` |
| `packages/shared/src/transparency/` (jugador) | `packages/shared/src/engineNotes/` y `packages/shared/src/debrief/` |
| `packages/engine/src/engineNotes.test.ts` (incremental) | `apps/api/src/engineNotes.test.ts` |
| `piernas` y `cita` dentro del parte (incremental) | `legs` y `cita` en `StageOutput.why`, columna `rider_daily_log.why` |
| `base-banners` (incremental) | `base-sprints` y `base-summits` |
| L4, el job que lee `gameDay` (jugador) | L5 |
| L1 «exactamente una» (jugador) | L1 «al menos una» |
| `He …`, la tercera persona (jugador) | `You …` |
| `No stage reports yet`, `No report for this stage` (incremental) | `No debriefs yet`; la puerta y `No debrief here` |
| las D-n de incremental §15 y de jugador §15 | DD-01 a DD-14; la correspondencia, en `veredicto.json`, `decisiones_del_dueno` |

## G.18 Enmiendas del ensamblado (25 de diciembre de 2026)

Lo que el orquestador cambió o añadió al ensamblar el borrador v0, con lo que propuso el redactor en sus secciones. **Manda sobre lo de arriba** donde lo contradiga. Lo que dice «pendiente» va al corrector con su hallazgo (`refutaciones/hallazgos-orquestador.json`) y vale cuando él lo aplique.

| Dónde | Qué cambia | Por qué |
| --- | --- | --- |
| §G.2 | lo que no entra de jugador es `rider_daily_log.orders_from`, no `stage_snapshots.orders_from` | la columna que proponía jugador (§7 de su propuesta) |
| §G.4 | `GET /api/engine/seen` se declara `horizon` con `{ by: ['F'] }` | la leyenda de las letras (`docs/retransmision.md` l. 6627 a 6638): P es `throughStage`, de una carrera; F es `veilSql`, que es lo que la ruta usa |
| §G.5 | `NOTE_BODY_MAX` (500) vale para `what` y `notice` de una nota, no para el texto de una regla de base | `base-moves` mide 620 caracteres y `base-sprint`, 606 (10-a) |
| §G.6 | `ENGINE_STAGE_NESTED` no existe hoy: nace en el PR 2. El discriminante de `TriggerCond` es `at`, no `kind` | `packages/shared/src/engineCopies.ts` l. 19; `packages/shared/src/contracts.ts` l. 1516 |
| §G.9 | entran la tarjeta `Last race` de la portada (`LastRaceCard`, `apps/web/src/pages/Home.tsx` l. 265 a 307), que pinta el mismo veredicto que el panel, y la propiedad `debrief` de `RaceResultsTable` | 9-a y 9-b |
| §G.10 | el grupo de `base-sprint` se titula `At the finish`, no `Bunch sprint`. Entran `Group of {n}` y `Alone` (el tamaño del grupo en una fila del hilo), la etiqueta `this debrief` de `QueryView` (de la que salen `Loading this debrief` y `Couldn't load this debrief`) y el rótulo `Season change · Season {n}` | D-48; las propuestas de §9 y §6 |
| §G.12 | entra S0b, `The stage log of this stage was not saved.`, para la etapa con `stage_snapshots.events` nulo. Pendientes (Rorquestador-003, 006, 007 y 008): las tres frases `unknown` de la etapa sin línea, `Summit · km {k}`, A0 sin su segunda frase cuando hay `why`, K17 y K18 con `triggerKm`, las tres variantes de X7 y la frase del 404. Pendiente (Rorquestador-001 y 002): K21 a K27 y P7 cambian con los puntos por pancarta | 4-j; los hallazgos |
| §G.14 | una frase lleva `km` si su plantilla nombra uno, no por su `src`: S0, K3, K31 y K32 son de `timeline` o de `event` y no tienen momento. Entran los siete casos de `apps/api/src/engineRules.test.ts` (`gap-reads-as-blank`, `chase-policy-identity`, `day-goal-table`, `time-trial-identity`, `sprint-front-group`, `summit-whole-race` y `seed-has-version`) y un caso más: el conjunto de esos nombres es el de los `test` del registro. El test del origen de la orden va en el PR 4, con el cruce | 11-a; la propuesta de §3; 12-c |
| §G.15 | las exportaciones del PR 11 son `kmDeLaCita` y `metasDelDia`. En el PR 1, `report.debrief` nace con su esquema entero y solo `result` lleno; pendiente (Rorquestador-004): que cuelgue como hermano de `report` | §4.7; 12-a |

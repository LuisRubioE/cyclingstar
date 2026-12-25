## 8. La API

### 8.1 Las tres rutas, y dónde vive cada pieza

| Ruta | Qué devuelve | Clase y velo | Coste |
| --- | --- | --- | --- |
| `GET /api/riders/me/last-race`, la que hay (`apps/api/src/routes/riders.ts` l. 337 a 357) | lo de hoy más `report.debrief`, opcional, con `stageDebriefSchema`: el de la última etapa conocida que su corredor EMPEZÓ | sin cambio: `horizon`, `{ by: ['P', 'G'] }` (`TABLE`, `apps/api/src/spoilerRegistry.test.ts` l. 170) | el de hoy más el del constructor (§4.8) |
| `GET /api/riders/me/races/:raceKey/stages/:day/debrief`, nueva, con sesión | `{ debrief, gate }` de una etapa propia, decidido en el orden de §8.3 (I-09) | `horizon`, `{ by: ['G'] }` | el del constructor: menos de 100 a 150 ms, estimado; el PR 3 lo mide (§13) |
| `GET /api/engine/seen`, nueva, con sesión | `{ current, versions, affected }`: por versión, cuántas etapas conocidas por quien mira corrieron con ella y cuál fue la primera CONOCIDA, no la primera corrida (`first`); y por nota, las hojas guardadas que casan con sus `touches` (§3.5) | `horizon`, `{ by: ['F'] }`: las etapas veladas no se cuentan | una consulta agrupada sobre `stage_snapshots` con `veilSql` y otra sobre las hojas del corredor; no medido |

`/engine` no tiene ruta de API: el registro va en el paquete de la web. `first` lleva el día de juego de su etapa (`gameDay`), que no está en `stage_snapshots`: para una etapa propia lo da su fila del diario y para las demás el calendario, y el PR 6 confirma de dónde lo toma (O-16, X-08). «Sin correr», en `affected`, lo decide el día del calendario contra el día del mundo y no la existencia del resultado, que cambiaría la respuesta al correrse una etapa velada (I-30, O-38); de una nota `announced` solo cuentan las hojas de la temporada en que entra o de una posterior (§3.5). No hay línea de corte de versión por carrera, porque ninguna ruta la sirve: cada `Debrief` dice su versión en `engine.raced` y `engine/seen` da la cuenta por versión (H-05). Una cuarta ruta cambia sin ser nueva: `GET /api/riders/me/form` (`riders.ts` l. 623), de cuyo `log` sale `Where the energy went`, gana `raceKey` en las filas de carrera que hoy llevan su actividad, y solo en esas: las de un día velado siguen sin ella (PR 5; §9.3).

Dónde vive cada pieza (D-47). El constructor, `buildDebrief(db, horizon, …)`, en `packages/db/src/debrief.ts`: lee las cuatro tablas y devuelve hechos con el índice de su suceso, sin texto de acta. La parte pura, `turningPoint` y `threadOf`, en `packages/shared/src/debrief/turning.ts`, junto a `photoAt`. El acta se cruza en la ruta, en `apps/api`, que añade a cada línea S1, A2 y R2 su entrada con `riderMomentsOf` y `stageChronicleOf` (`apps/api/src/stageReplay.ts` l. 401 a 414), porque el acta vive en `apps/api` y `packages/db` no puede importarla (O-12). `engineSeen(db, horizon, …)`, en `packages/db/src/engineSeen.ts`. Las plantillas, en la web (`apps/web/src/domain/debrief/text.en.ts`), que además calcula X7 y `Changed since this stage` con `engine` y el registro.

### 8.2 El contrato

En `packages/shared/src/contracts.ts`, entero (D-46); `chronicleEntrySchema` (l. 1735) y `stageGateSchema` (l. 1599 a 1602) ya existen. Respecto a incremental §8: `line` gana `src` y `watchKm` (I-03, O-07); `stage` gana `from` y `to` (O-17); sale `has`, que no tenía lector (O-12); `decision` pasa a `turning`, con su clase por relojes (I-01) y sin `photo`; entra `thread` (I-27); `effort` pasa a `did`; `outcome` gana `no_result`; y `orders.origin` tiene tres valores (I-14, O-11, X-01).

```ts
const LEVERS = ['role', 'targetRiderId', 'mentality', 'effort', 'triggerKm', 'triggerOn', 'contestSprints', 'contestClimbs', 'chasePolicy', 'refuseRelayTeams', 'dayGoal'] as const // las once columnas de `stage_orders` que no son clave: el orden de las filas del cruce
const src = z.enum(['timeline', 'event', 'effort', 'result', 'sprint', 'profile', 'orders', 'engine']) // de qué registro sale (§4.6)
const line = z.object({
  code: z.string(), // la clave de su plantilla (§4.3, §4.4 y §4.7)
  data: z.record(z.string(), z.union([z.string(), z.number(), z.boolean(), z.null()])), // cifras y nombres; `kind` elige la variante
  src,
  km: z.number().nullable(), // el km del hecho; null si no tiene momento
  watchKm: z.number().int().nullable(), // desde qué km verlo en `Watch`; null sin línea o sin momento
  acta: chronicleEntrySchema.optional(), // solo en S1, A2 y R2: la línea del acta, que añade la ruta (§8.1)
})
const lever = z.object({
  lever: z.enum(LEVERS),
  value: z.string().nullable(), // el valor que corrió, en forma canónica; null si no estaba puesta
  state: z.enum(['acted', 'nothing_recorded', 'not_read', 'not_in_play', 'unknown']).nullable(), // null: la fila no lleva estado
  lines: z.array(line), // sus K, X8 y, con el PR 11, sus Y
})
const threadRow = z.object({
  at: z.enum(['climb', 'sprint', 'to_go', 'finish', 'turning']),
  label: z.string().nullable(), // solo en `climb`: el nombre del puerto con su categoría
  km: z.number(),
  group: z.number().int(), // el tamaño de su grupo en ese punto
  gapS: z.number(), // positivo detrás del grupo del ganador, negativo delante, 0 con él
  leading: z.boolean(), // su grupo es el primero en la carretera
  watchKm: z.number().int().nullable(),
})
const stageRef = z.object({
  raceKey: z.string(), // con `day`, la URL de la página `Debrief`
  raceId: z.string(), // el enlace `Open stage` y, con el PR 9, el de cada recibo
  season: z.number().int(), // contada desde 0, como en `raceKey`: el parámetro `season` del PR 9
  day: z.number().int(), // el día de etapa dentro de la carrera, desde 1
  raceName: z.string(),
  stageName: z.string(),
  from: z.string().nullable(), // origen y destino (D-49); null si la etapa no tiene ciudades
  to: z.string().nullable(),
})
export const stageDebriefSchema = z.object({
  stage: stageRef.extend({ lengthKm: z.number(), tt: z.boolean() }),
  outcome: z.enum(['finished', 'won', 'abandoned', 'time_cut', 'no_result']), // §4.5
  engine: z.object({ raced: z.number().int(), current: z.number().int() }), // la versión de la etapa y la de hoy
  result: z.array(line), // R1, R2 y X6
  turning: z.object({
    class: z.enum(['with', 'dropped', 'winner_went', 'passed', 'parted', 'tt', 'none']), // §4.2
    km: z.number().nullable(), // null en `tt` y en `none`
    lines: z.array(line), // las D y las X1 a X5
  }),
  around: z.array(line), // las A y, con el PR 11, Y1
  thread: z.array(threadRow), // vacío en una crono y sin línea
  did: z.array(line), // las S, T1 y las P, en el orden en que se pintan
  orders: z
    .object({ origin: z.enum(['sheet', 'automatic', 'default']), levers: z.array(lever).length(11) })
    .nullable(), // null en una crono
})
export const stageDebriefResponseSchema = z.object({
  debrief: stageDebriefSchema.nullable(),
  gate: stageGateSchema.nullable(),
})
export const engineSeenSchema = z.object({
  current: z.number().int(), // la `ENGINE_VERSION` del proceso que responde
  versions: z.array(
    z.object({
      engine: z.number().int(),
      stages: z.number().int(), // etapas conocidas por quien mira corridas con ella
      first: stageRef.extend({ gameDay: z.number().int() }).nullable(), // la primera de ellas; `gameDay`, el día global
    }),
  ),
  affected: z.array(z.object({ noteId: z.string(), sheets: z.array(stageRef) })), // solo notas con alguna hoja que casa
})
```

`lever.value` es el valor que corrió, sin redactar: en `role`, `mentality`, `effort`, `chasePolicy` y `dayGoal`, su identificador (`'cazaetapas'`, `'combativo'`, `'a_tope'`, `'siempre'`, `'ganar'`); en `triggerKm`, el km (`'80'`); en `triggerOn`, la forma y sus partes separadas por dos puntos, como están en `contracts.ts` l. 1505 a 1516 (`'km:80'`, `'climb:last:duro'`, `'sector:2'`, `'weather:lluvia'`, `'gap:120'` y `'attack'`, sin su corredor); en las dos casillas, `'true'` o `'false'`; en `targetRiderId`, el nombre de ese corredor en la etapa; y en `refuseRelayTeams`, los nombres de los equipos separados por coma y espacio. Con `null` la web pinta `No preference` o `Not set` (§4.4), y a los demás les pone su etiqueta de `apps/web/src/domain/labels.ts`.

`X7` no viaja: la web la calcula con `engine` y el registro. El `day` de `stageRef` es el día de etapa y `gameDay` el día global del mundo, que la web pinta con `seasonPosition` como `Day {d} · Season {s}`. Ninguna hoja del contrato queda sin lector ni lleva un número interno (`apps/api/src/frontera.ts` l. 10 a 18 y l. 47): `raceId`, que incremental mandaba sin decir para qué, lo lee `Open stage` (O-12).

### 8.3 El velo

El `Debrief` solo existe para quien ya ha visto la etapa, y la puerta se decide antes que nada (D-34, I-09, X-11): de una etapa sin ver la ruta no dice ni si su corredor la empezó, porque un 404 ahí contaría un abandono anterior. Sin sesión, 401, como su hermana (`riders.ts` l. 348). Después decide en este orden:

1. La clave no vale (`parseRaceKey`, `apps/api/src/routes/params.ts` l. 55, o un día que esa carrera no tiene): 404.
2. La etapa no se ha corrido: `{ debrief: null, gate: null }`.
3. Su horizonte no llega: `{ debrief: null, gate }`, con `not_seen`, o con `previous_unseen` y la primera que le falta, como la ruta de `Watch` (`stageGateOf`, `apps/api/src/routes/broadcast.ts` l. 314), sin mirar si su corredor la empezó.
4. La ha visto y su corredor no la empezó (no tiene fila `carrera:` de ese día en el diario): 404.
5. Si no: `{ debrief, gate: null }`.

Las declaraciones: la ruta del `Debrief`, `spoiler: 'horizon'` con `veil: { by: ['G'] }`; `engine/seen`, `horizon` con `{ by: ['F'] }`, el filtro, porque cuenta etapas de todas las carreras con `veilSql` y la letra P es de `throughStage`, que sirve una sola carrera (la leyenda, `docs/retransmision.md` l. 6627 a 6638); `last-race` no cambia. Antes que el código, las dos nuevas entran en §11.18 de `docs/retransmision.md` (l. 7690), la del `Debrief` en su segunda tabla y con `gate` como campo que cambia solo porque el velo gana la etapa, que es `B1B_VEIL` (`apps/api/src/__fixtures__/spoilerWorld.ts` l. 74 a 80, donde `last-race` ya tiene `ready`), y ganan su fila en `TABLE` (`spoilerRegistry.test.ts` l. 48 a 246). El canario ya sabe rellenar `raceKey` y `day` (`PARAM`, `spoilerWorld.ts` l. 309 a 317). `buildDebrief` y `engineSeen` reciben `Horizon` de segundo parámetro, como exige `packages/db/src/horizonReaders.test.ts` a toda lectora de una fuente nacida de una etapa. Lo que queda sin abrir: cómo trata B1b una respuesta que cambia con el día del calendario, que es el caso de las hojas de `affected`. El PR 6 lo resuelve en §11.18 antes de escribir la ruta (§13).

### 8.4 Añadir es un despliegue y quitar son dos

Los esquemas de respuesta descartan las claves que no conocen (`contracts.ts` l. 21 a 22), así que `report.debrief` entra de una vez y la web de ayer lo ignora. Quitar es al revés: `story` y `personalEvents` (`contracts.ts` l. 2054 a 2055) dejan de pintarse en el PR 1 y salen del contrato en el PR 8, un despliegue después, con el patrón de `apps/api/src/routes/yesterday.test.ts`; con ellos sale el respaldo que vuelve a simular una etapa sin sucesos con el motor de hoy (`packages/db/src/raceReport.ts` l. 192 a 194; I-11, O-26). El veredicto no está en el contrato: es `raceVerdict`, en la web (O-12).

---

**Injertos aplicados.** I-01 (§8.2), I-03 (§8.2), I-09 (§8.1 y §8.3), I-11 (§8.4), I-14 (§8.2), I-27 (§8.2), I-30 (§8.1).
**Objeciones resueltas.** O-07 (§8.2), O-11 (§8.2), O-12 (§8.1, §8.2 y §8.4), O-16 (§8.1), O-17 (§8.2), O-26 (§8.4), O-38 (§8.1).
**Huecos rellenados.** H-05 (§8.1).
**Decisiones de esta sección.** 8-a: las formas canónicas de `lever.value`, una por palanca; incremental §8 solo daba tres ejemplos. 8-b: `targetRiderId` y `refuseRelayTeams` viajan como nombres y no como identificadores, porque `value` se pinta. 8-c: la ruta que alimenta `Where the energy went` es `GET /api/riders/me/form`, y `raceKey` solo va en las filas que ya llevan su actividad. 8-d: sin sesión la ruta del `Debrief` responde 401, y con una clave que no vale, 404 y no 400. 8-e: entre el PR 1 y el PR 8, `story` y `personalEvents` siguen en el contrato sin lector, y eso pide una excepción en `FRONTERA_SIN_USO` (`apps/api/src/frontera.ts` l. 47 y l. 56) con `until` en el PR 8.

**Dudas para el ensamblador.** (1) D-46 cuelga `debrief` de `report`, y `report` sale hoy de `stage_results` (`packages/db/src/raceReport.ts` l. 99 a 123): quien solo ha empezado etapas que no acabó tiene `report` nulo y su `debrief` no tiene de dónde colgar. Aquí va como está decidido; a esa etapa se llega por `Where the energy went` (§9.3). Si se quiere en la portada, `debrief` tendría que ser hermano de `report`, como el `latest` de jugador §8. (2) D-34 da a `engine/seen` la letra P. La leyenda, que he abierto (`docs/retransmision.md` l. 6627 a 6638), define P con `throughStage`, una carrera servida tras su etapa k, y F con `veilSql`, las filas veladas fuera; `engine/seen` cuenta etapas de todas las carreras con `veilSql`. Va P, como manda D-34, y el PR 6 lo confirma contra §11.3. (3) El fichero tiene 115 líneas, dentro de su techo de 116. Pasado por prettier con la configuración del repositorio (medido sobre una copia: `pnpm exec prettier --config .prettierrc.json`), el bloque de 8.2 crece 24 líneas, porque `LEVERS` (12 más), `src` (9 más) y el objeto de `orders` (3 más) pasan de 100 columnas, y el fichero queda en 139. El bloque es el de D-46 tal cual, y el esqueleto lo contaba sin formatear. Lo mismo les pasa al tipo de §3.2 (15 más) y a `CitaCode` en §4.7 (8 más).

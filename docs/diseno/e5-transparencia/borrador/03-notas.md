## 3. Las notas de versión

### 3.1 Qué lleva nota

La pregunta la contesta una persona con el PR delante (D-05): **¿puede un jugador, con el mismo corredor y las mismas órdenes, obtener otro resultado o leer otra cosa de su corredor?** Si sí, hay nota. Y todo cambio del motor, se note o no, deja una entrada en el registro, que es lo que comprueban los tests.

| Caso | Entrada | Nota publicada | Clase (§5.1) | Quién la pide | Ejemplos de verdad |
| --- | --- | --- | --- | --- | --- |
| Sube `ENGINE_VERSION` y puede cambiar un resultado: conducta, una constante que el motor lee, el generador de recorridos | sí | sí | `fix` o `season` | L1 | v71, v81, v87, v90 |
| Sube y solo cambia lo que el motor emite | sí | solo si una pantalla de hoy lo enseña | `telling`; si no, `silent` | L1 | v73, v85 |
| Sube y no tiene efecto el día que entra (un cambio dormido) | sí | no: la nota se escribe el día que despierte, que será otra subida (X-19) | `silent` | L1 | v76 |
| No sube y toca un fuente del cierre de importaciones: observación, una capa apagada, una constante que el motor no lee | sí | no | `silent`, con su `identity` | L4 | v80, `1516607`, `533af5f`, `2a94087` |
| No sube y cambia datos guardados del mundo o sus reglas de creación: una migración, un guion, un reinicio | sí | sí | `world` | la declaración del PR | la migración 0043, el don de la creación, el reinicio del 2 de octubre (mapa 03 §3.3) |
| Solo pantalla | solo si lleva nota | sí, si QUITA algo que se leía o CAMBIA EL SIGNIFICADO de algo que ya enseña; no, si solo AÑADE o corrige un valor mal pintado | `telling` | la declaración del PR | con nota: W4 y la escala de estrellas; sin nota: las ciudades de salida y llegada, la velocidad de la v70.1 |

**Una nota no depende solo de que suba `ENGINE_VERSION`** (D-06). Hay tres puertas y cada una tiene su cierre (§3.4): la versión sube (L1); el fuente del motor cambia sin que suba (L4, la huella del fuente); y cambia algo que el jugador nota sin tocar el motor, una migración o una pantalla (la declaración `Player note: <id>` o `Player note: none` en el cuerpo de todo PR, que comprueba L5). La tercera es una declaración y no una prueba, y así se dice: ningún test sabe qué nota una persona. La evidencia: nueve cambios que un jugador habría notado no subieron la versión (mapa 03 §3.3), y ninguno de los cinco que habrían llevado nota toca el fuente del motor (jugador §3.1).

### 3.2 La forma de una entrada

`EngineNote`, en `packages/shared/src/engineNotes/index.ts` (D-07). Respecto a incremental §3.2: `identity` es obligatorio en `silent`, espejo de `contradicts` en `fix`; `until`, `test` y `checkedAt` son solo de una regla de base; las dos fechas se quedan solo para pintarse, y ningún test las compara (O-13); y `touches` es además el predicado de las hojas afectadas (§3.5). Una versión puede llevar varias entradas (I-15).

```ts
export type NoteClass = 'fix' | 'season' | 'telling' | 'world' | 'silent'
export type Lever =
  | 'role' | `role:${StageRole}` | 'target'
  | 'mentality' | `mentality:${Mentality}`
  | 'effort' | `effort:${Effort}`
  | 'trigger' | `trigger:${TriggerCond['kind']}`
  | 'contestSprints' | 'contestClimbs'
  | 'chasePolicy' | 'refuseRelayTeams'
  | 'dayGoal' | `dayGoal:${DayGoal}`
  | 'legs' | 'luck' | 'energy' | 'sprint' | 'timeTrial' | 'data' | 'seed' | `attr:${string}`
export interface EngineNote {
  /** minúsculas con guiones, único y estable: el ancla de /engine#<id> y la clave de las cadenas */
  readonly id: string
  /** la ENGINE_VERSION con que entra; null si no la sube. Varias entradas pueden llevar el mismo número */
  readonly engine: number | null
  readonly kind: 'baseline' | 'change'
  readonly cls: NoteClass
  readonly state: 'announced' | 'live'
  /** fechas reales YYYY-MM-DD, solo para pintarse */
  readonly announcedOn: string | null
  readonly mergedOn: string | null
  /** solo en season: la temporada, contada como en pantalla, en cuyo arranque entra */
  readonly entersSeason: number | null
  readonly touches: readonly Lever[]
  /** obligatorio en fix: lo escrito que el defecto contradecía, con fichero y línea o con el texto de pantalla */
  readonly contradicts: string | null
  /** obligatorio en silent: la medida de que nada cambia (qué huellas o bancos y con qué orden) */
  readonly identity: string | null
  /** solo en una season que entra fuera de la ventana: la decisión del dueño, con fecha y motivo */
  readonly override: string | null
  /** para quien toca el motor: la cabecera de docs/balance.md. No se pinta */
  readonly evidence: string
  /** solo en baseline: la última versión para la que valió (null si sigue valiendo) */
  readonly until: number | null
  /** solo en baseline: el nombre del test que la ata al motor, o null */
  readonly test: string | null
  /** solo en baseline con test null: la versión con que alguien la releyó contra el código */
  readonly checkedAt: number | null
}
// `StageRole`, `Mentality`, `Effort`, `TriggerCond` y `DayGoal` ya existen en `packages/shared/src/contracts.ts` (l. 173 a 177, 1525 y 1554)
export interface EngineNoteText {
  readonly title: string | null
  readonly what: string
  readonly notice: string | null
  readonly canDo: string | null
}
```

Las cadenas van aparte, en `packages/shared/src/engineNotes/en.ts` (`ENGINE_NOTES_EN`), por `id`. Una nota lleva `title` (`NOTE_TITLE_MAX`, 80 caracteres), `what` y `notice` (`NOTE_BODY_MAX`, 500 cada una), y `canDo` si hay algo que hacer. Una regla de base lleva solo `what`, y su título es el de su grupo (§9.2). Una `silent` no lleva cadenas y no se publica nunca. En pantalla, `what` va sin rótulo, `notice` bajo `What you will notice` y `canDo` bajo `What you can do`. «Desde cuándo» no es un campo: se calcula (§3.5).

### 3.3 Dónde se guarda, su relación con `docs/balance.md` y quién la escribe

En el repositorio, en `packages/shared/src/engineNotes/` (D-08): `index.ts` (los tipos, `ENGINE_NOTES`, `baselineText` y `sheetMatches`), `en.ts` (las cadenas) y `rule.ts` (`ENGINE_ENTRY_RULE`, `noteProblems` y `seasonWindow`). No es una tabla: la nota viaja en el PR del cambio, la lee un test y la web la toma del propio paquete, sin ruta ni caché. `docs/balance.md` sigue siendo el registro de quien toca el motor (la causa, la medida, los bancos) y la nota es su resumen para quien juega. No se copian, se enlazan en las dos direcciones: `evidence` nombra la cabecera de la bitácora y su sección gana la línea `Nota del jugador: <id>` (I-10). La nota no cita cifras de banco, solo las que un jugador puede notar, y cada número que cita tiene que estar en esa sección (L3).

La escribe quien hace el PR, en el propio PR y al final, con las medidas ya hechas. La aprueba quien fusiona (D-10). Con el mundo abierto, toda `season`, toda `world`, toda `fix` con `touches` y toda `override` esperan el sí del dueño (DD-12).

### 3.4 El candado

| Cierre | Dónde | Qué comprueba | Mensaje si falla |
| --- | --- | --- | --- |
| L1 | `apps/api/src/engineNotes.test.ts`, que importa el motor y `shared` sin encender los bancos de `packages/engine/` (X-14) | al menos una entrada `kind: 'change'` y `live` lleva `engine` igual a `ENGINE_VERSION` (X-09), y ninguna `live` lleva uno mayor. Quien suba el número (`packages/engine/src/constants.ts` l. 853 y `packages/engine/src/index.test.ts` l. 469) sin escribir la entrada tiene la suite en rojo | «`ENGINE_VERSION` es {n} y ningún cambio `live` del registro lleva `engine: {n}`: añade la entrada de esta versión» |
| L2 | `packages/shared/src/engineNotes/notes.test.ts` | `noteProblems(ENGINE_NOTES, ENGINE_ENTRY_RULE)` devuelve una lista vacía: `id` únicos; las cadenas que tocan a cada entrada, dentro de su tamaño; `fix` con `contradicts` (I-16); `silent` con `identity`; `season` con `entersSeason`; ningún texto nombra una carrera ni una etapa (los `id` del calendario y `Stage \d`); cada marcador de una regla de base con su número; nada publicado desaparece ni vuelve a `announced`, contra la lista de `id` sellada en el test; y, con la regla en `'open'`, lo de §5.5 | la lista, una línea por problema: «{id}: {lo que falta}» |
| L3 | el fichero de L1 | por cada entrada publicada con `engine` de 91 en adelante, alguna de las secciones `## v<engine>` de `docs/balance.md` lleva `Nota del jugador: <id>` (hay tres cabeceras `## v90`); toda línea `Nota del jugador:` nombra un `id` que existe; y cada número del texto de la nota aparece en esa sección (O-35) | «ninguna sección `## v{n}` de `docs/balance.md` lleva `Nota del jugador: {id}`», o «el número {x} de la nota {id} no está en su sección» |
| L4 | el fichero de L1 | la huella del fuente (I-17): el SHA-256 del cierre de importaciones de `packages/engine/src/index.ts`, que es lo que cualquier otro paquete puede ejecutar del motor, vale `ENGINE_SOURCE_HASH`. Hoy son 84 ficheros, con `sim/timeline.ts` y `sim/raceRadio.ts`, que graban en producción, y ningún test (O-06) | «el fuente del motor ha cambiado: actualiza `ENGINE_SOURCE_HASH` y añade una entrada: una nota si un jugador puede notarlo, o `silent` con tu medida de identidad» |
| L5 | el job `nota` de `.github/workflows/ci.yml`, solo en `pull_request` | siempre: el cuerpo del PR trae `Player note: <id>` o `Player note: none` (I-29); si trae un `id`, es el de una entrada que el PR añade; y si el PR cambia `ENGINE_SOURCE_HASH`, el registro gana al menos una entrada respecto a `main`. Con la regla en `'open'` (I-12): una `season` no pasa a `live` fuera de la ventana ni antes de su antelación, con el día de juego leído de `GET /health` de producción (X-15) y la antelación contada desde el commit de `main` que añadió la entrada como `announced` | el paso dice cuál de las comprobaciones falla y qué línea o qué entrada falta |

Lo que el candado no cubre, y se dice. La tercera puerta es una declaración. Que un CI en rojo impida fusionar no está en el repositorio: es un ajuste de GitHub que solo puede poner el dueño (DD-14). Los cierres miran al PR y el cambio entra al desplegar (§5.5). Y `ENGINE_SOURCE_HASH` es una sola constante: dos PR abiertos que tocan el motor chocan en ella y el segundo se rebasa, un precio que se acepta y que §13 mide. Con este alcance habrían pedido entrada 8 de los 10 commits posteriores a la v91, todas `silent` (X-20). La huella nace con el valor del día del PR 2.

### 3.5 Dónde se lee

Una nota se lee en cinco sitios (D-16), dibujados en §9:

1. la página pública `/engine`, `Race engine`, con las pestañas `What changed` y `How it races today`;
2. el enlace `Race engine` del pie de toda página (`apps/web/src/App.tsx` l. 520 a 537);
3. la fila `Engine version` de `System status`, que pasa a enlazar a la página (`apps/web/src/pages/Home.tsx` l. 76);
4. el `Notice` de la portada del jugador, mientras haya una nota que ese aparato no ha visto (§3.8);
5. el bloque `Engine` de cada `Debrief`, que dice con qué versión corrió la etapa y qué ha cambiado desde entonces (§6).

La página abre diciendo qué es el motor (pantalla): `The race engine rides every stage: it takes each rider's attributes, form and orders and decides what happens on the road. This page lists every change to it and how it races today.` El «desde» no lo apunta nadie y no hay escritura (D-14, X-08). Toda nota publicada enseña su fecha real, de `mergedOn`: `Live since 2 Oct 2026.` Con sesión, y solo en las notas con `engine`, añade la primera etapa que ESE jugador conoce corrida con esa versión, con su día dicho como en el resto del juego: `First stage you have seen with it: {race} · Stage {n} · {from} → {to} (Day {d} · Season {s}).`, o `No stage you have seen has been raced with it yet.` Lo da `GET /api/engine/seen`, a su horizonte (§8.1).

Con sesión, una nota `fix` o `season` con `touches` enseña además el bloque `Your saved orders` (I-30): las hojas guardadas del jugador para etapas sin correr que casan con `touches`, bajo `This change touches {k} of your saved orders:`, cada una como `{race} · Stage {n} · {from} → {to}`, con el enlace `Review orders` a `/me/orders`. Si no casa ninguna, el bloque no sale. La regla de casado es `sheetMatches`: una hoja casa si cumple todas las entradas de `touches` que nombran una palanca de la hoja; con valor (`role:cazaetapas`), ese valor; sin valor (`trigger`, `chasePolicy`), que la palanca esté puesta. Las entradas que no son palancas de la hoja (`legs`, `luck`, `energy`, `sprint`, `timeTrial`, `data`, `seed`, `attr:*`) no cuentan, y una nota que solo tiene de esas no enseña el bloque. «Sin correr» lo decide el día del calendario contra el día del mundo, no la existencia del resultado, para que la respuesta no cambie al correr una etapa velada. Para una nota `announced` cuentan solo las hojas de carreras de la temporada en que entra o de una posterior (la temporada de su `raceKey` más 1 es al menos `entersSeason`): las anteriores corren con el motor de hoy.

### 3.6 Las tres notas con que nace el registro

Las dos de la v91 (X-16) y la de W4, que es de este mundo (commit `a56ea10`, mapa 03 §3.3). Los campos que no se nombran valen `null`; `kind` es `'change'` y `state`, `'live'` en las tres (nota).

- **`v91-bridge-from-behind`** · `engine: 91`, `cls: 'fix'`, `mergedOn: '2026-10-02'`, `touches: []`, `contradicts`: el defecto abierto de la v90 (`docs/balance.md` l. 17911), `evidence`: la cabecera `## v91`.
  - `title`: `Riders who jump out of a dropped group no longer get the bunch's time`
  - `what`: `A rider who jumped from a dropped group towards the bunch was counted as caught the moment he went, and was given the bunch's clock. It was a defect: in our test races it handed up to 145 seconds to riders who had not closed the gap. That group now chases as what it is, and only rejoins the bunch if it really rides across.`
  - `notice`: `If your rider is dropped and later jumps away from his group, his finishing time is the time he actually rode. Riders who used to get that time finish further back than before.`
  - `canDo`: `Nothing to change in your orders.`
- **`v91-conservative-stage-hunter`** · `engine: 91`, `cls: 'fix'`, `mergedOn: '2026-10-02'`, `touches: ['role:cazaetapas', 'mentality:reservon']`, `contradicts`: el texto de la pantalla de órdenes, `Conservative — saves energy and only reacts.` (`apps/web/src/domain/labels.ts` l. 67), y `SPEC.md` §6.18 (`docs/balance.md` l. 17970), `evidence`: la cabecera `## v91`.
  - `title`: `A stage hunter told to ride conservatively now waits`
  - `what`: `The Conservative mentality barely slowed a stage hunter down: in our test stages he attacked or jumped 21 times, against 24 for a Super-aggressive one. That is not what Conservative means. He now saves himself outside his own moment: the point you set in "When I go", if you set one, or the fight for the overall classification if he is in it. In the same test he now attacks or jumps 7 times, against 26.`
  - `notice`: `With Role: Stage hunter and Mentality: Conservative your rider starts and follows far fewer moves, and burns fewer matches. No other role is affected.`
  - `canDo`: `If you want a stage hunter who goes with the moves, set Mentality to Aggressive. When you pick Stage hunter while Mentality is still Conservative, the orders screen switches it to Aggressive for you, and you can change it back.`
- **`w4-radio-and-chronicle-removed`** · `engine: null`, `cls: 'telling'`, `mergedOn: '2026-11-07'`, `touches: []`, `evidence`: `docs/diseno/e3-visual/implementacion.md` l. 2488 a 2528.
  - `title`: `Race Radio and the written chronicle were removed from Watch`
  - `what`: `The stage page no longer has a Race Radio tab, and the written chronicle no longer appears under the result. Report is now the result table. Nothing about how stages are raced changed.`
  - `notice`: `After a stage you read the result in Report and watch the road in Watch. The sentences that told the stage are gone.`
  - `canDo`: `null`

Las cifras son de la bitácora y están comprobadas en la síntesis: 145 s es la peor huella sellada (`docs/balance.md` l. 17924), 21 contra 24 la medida de antes del arreglo (l. 17911) y 7 contra 26 la de después (l. 17957); «su momento» es el de `reservonSeGuarda` (`packages/engine/src/stage/tactics.ts` l. 326 a 342). El `canDo` de la segunda dice lo que hace el código y no una sugerencia (O-43): `mentalidadDelRol` pone `combativo` solo si el papel pasa a `cazaetapas`, el cambio no trae mentalidad y la que había era `reservon`, la de defecto (`apps/web/src/domain/raceOrdersDraft.ts` l. 84 a 101). Bajo esa nota sale, con sesión, el bloque `Your saved orders`. El PR 2 añade a la sección `## v91` de la bitácora las dos líneas `Nota del jugador:` que L3 exige. La nota de la migración 0043 no se publica (O-19): es del 28 de septiembre, anterior a este mundo, y dice un valor de la escala interna de un atributo, que el juego no enseña nunca. Queda como caso `world` de `rule.test.ts`.

### 3.7 El pasado y la línea base

No se escribe ninguna nota anterior a este mundo (D-11; es DD-04). Siete números de versión no existieron nunca y las cabeceras de la bitácora no coinciden con la versión en un tramo (mapa 03 §3.2 y §4, C10), y que toda etapa de este mundo corrió con la v91 no está mirado en la base de producción (mapa 01, lo no comprobado, punto 1). Lo que sí se escribe es el punto de partida, «así corre hoy»: diecisiete entradas `kind: 'baseline'` con `engine: 91`, `cls: 'telling'`, `state: 'live'` y `until: null` (D-13). No es un manual: es lo que el cruce abre con `(i)` en la fila de cada palanca (§4.4, I-21). El registro nace sin ninguna entrada `silent`.

| `id` | `touches` | (nota) Texto entero, con sus marcadores | Atada por | De dónde sale |
| --- | --- | --- | --- | --- |
| `base-legs` | `legs` | `Every rider's legs vary from stage to stage. For each stage the engine draws a factor for each rider: about two stages in three it is within {sd} % of his level, and it is never more than {max} % above or below. It applies to all his attributes, for that stage only.` | `checkedAt: 91` | `packages/engine/src/stage/simulate.ts` l. 1605 a 1613 |
| `base-moves` | `role`, `mentality` | `Moves start from groups, not from single riders. When a group launches a move, the engine draws who starts it. Role and mentality set each rider's weight in that draw: a stage hunter weighs the most and a sprinter the least. A rider with no matches left, with less than {minTank} % of his energy, or who has just been caught after a long breakaway, is never drawn. For the day's breakaway and for a counter-attack, a strong sprinter or a rider with less than {breakTank} % of his energy is left out too. A Conservative stage hunter who is drawn outside his own moment usually lets the chance go, and nothing is recorded.` | `checkedAt: 91` | `packages/engine/src/stage/tactics.ts` l. 440 a 457 (O-05) |
| `base-when-i-go` | `trigger` | `"When I go" does not start a move. Within {window} km of the point you set, your rider's weight in the draw is multiplied by {boost}; further away it is cut to {outside} % of it. If his group launches no move there, nothing happens.` | `checkedAt: 91` | `tactics.ts` l. 473 a 476; `packages/engine/src/constants.ts` l. 3151 a 3153 (incremental §3.7) |
| `base-when-i-go-kinds` | `trigger` | `The engine reads four kinds of "When I go": at a kilometre, on a climb, on a cobbled sector and if the weather turns. "When the gap reaches" is not read: a sheet that uses it races as if "When I go" were blank.` | test `gap-reads-as-blank` | `packages/engine/src/stage/citas.ts` l. 71 a 90 (X-12) |
| `base-chase` | `chasePolicy` | `"What we do with a breakaway" is not read by the engine. Who chases is decided by each team's plan for the day.` | test `chase-policy-identity` | mapa 01 §1 y §3 |
| `base-sprints` | `contestSprints` | `An intermediate sprint is contested only by the group at the front of the race. In that group, only the riders with "Points-jersey sprints" ticked contest it, and contesting costs energy. If nobody in the group ticked it, everyone in the group contests it. This order never acts at the finish line.` | test `sprint-front-group`, con la sonda `onBanner` (`simulate.ts` l. 9343) | `simulate.ts` l. 9093 a 9108 (X-03, O-03) |
| `base-summits` | `contestClimbs` | `A categorised summit is contested by the whole race, in the order the riders reach the top, whichever group they are in. Only the riders with "Mountain (KOM) points" ticked contest it, and contesting costs energy. If nobody in the race ticked it, the first riders over the top score.` | test `summit-whole-race`, con `onBanner` (l. 9422) | `simulate.ts` l. 9093 a 9108 (X-03, O-31) |
| `base-day-goal` | `dayGoal` | `"What I ride for" switches other orders on and never off. Win the stage and Defend my GC place raise Effort to All-in. Points jersey turns on the intermediate sprints. Mountains jersey turns on the mountain points. "Ride in the grupetto", "Save myself for later" and "Work for someone else" switch nothing on: the engine does not read them during the stage.` | test `day-goal-table` | `citas.ts` l. 107 a 123 (O-09) |
| `base-effort` | `effort` | `Effort is read in four places. All-in makes your rider take more turns on the front of his group, gives him one extra match, and lets him hold a pace {shift} % further above his level before he lets go, while he still has reserve. Save does the opposite on the front and on the pace he holds, and gives no extra match. Effort also moves his team's budget for the day: All-in riders raise it and Save riders lower it. Normal changes nothing.` | `checkedAt: 91` | los cuatro sitios de §1.3, punto 2 (X-13, H-02, H-17) |
| `base-empty` | `energy` | `Running empty means his energy reached zero. The effort log records the first kilometre where it happened, but only while he was in the bunch, in a move or in the main group: a rider who empties after being dropped leaves no mark.` | `checkedAt: 91` | mapa 01 §3 y §8, sin abrir en la síntesis |
| `base-sit-up` | `role`, `mentality` | `In the last {km} km a rider outside the front group with less than {tank} % of his energy may stop chasing and ride in. Leaders, sprinters, stage hunters and Super-aggressive riders never do.` | `checkedAt: 91` | `tactics.ts` l. 1004 a 1018 |
| `base-mishaps` | `luck` | `Crashes, punctures and mechanicals are drawn by the engine. A crash depends on the terrain, the rain, the rider's skill for that terrain and how worn he is, and it can bring down riders of his group who were next to him, whatever their skill. A puncture or a mechanical depends on the terrain, the rain and the rider's place in his group.` | `checkedAt: 91` | `packages/engine/src/stage/crash.ts` l. 19 a 35 y l. 120 a 138; `simulate.ts` l. 8464 a 8471; `packages/engine/src/stage/mishap.ts` l. 25 a 37 |
| `base-sprint` | `sprint`, `role` | `At the finish every rider in a group gets a score: a mix of his attributes that depends on the kind of finish, worn by what he has spent, with a small draw. His role weighs on it: a Leader, a Sprinter and a Stage hunter count in full, a Free rider slightly less, a Marker less, and a Lead-out or a Domestique least. So does the work he did during the stage: more than the others costs him, less helps him. In a sprint finish his lead-out and the moment he opens his sprint weigh on it too. In a big group so does his place in it, and in a sprint finish a rider who is boxed in keeps {boxed} % of his score.` | `checkedAt: 91` | `simulate.ts` l. 9722 a 9858; `packages/engine/src/stage/finish.ts` l. 262 a 270 y l. 327 a 332; `constants.ts` l. 6084 a 6092 |
| `base-time-trial` | `timeTrial` | `In a time trial the engine does not read your orders.` | test `time-trial-identity` | `packages/engine/src/stage/timetrial.ts` no nombra `orders`; `simulate.ts` l. 1270 |
| `base-up-the-road` | `data` | `"km up the road" in the effort log counts the kilometres ridden ahead of the biggest group on the road. That is not always the breakaway.` | `checkedAt: 91` | mapa 01 §8, sin abrir en la síntesis |
| `base-refuse` | `refuseRelayTeams` | `"Teams I will not work with" acts whenever a rider of one of those teams is in your rider's group, whichever group it is. There it changes how willing your rider is to take turns on the front.` | `checkedAt: 91` | `simulate.ts` l. 862 a 866 (X-10) |
| `base-version-seed` | `seed` | `Every stage is drawn from a seed that includes the engine version. When the version changes, every stage raced afterwards gets different draws, even where the changed rule plays no part.` | test `seed-has-version`, con `stageSeed` | `apps/api/src/routes/races.ts` l. 141 a 146 (H-08) |

Los números no se teclean en el texto (I-04). `baselineText(id)` rellena cada marcador con la copia del motor que la web ya puede leer, `ENGINE_STAGE` y `ENGINE_STAGE_NESTED` de `packages/shared/src/engineCopies.ts`, que `apps/api/src/engineCopies.test.ts` compara con `STAGE` campo a campo (§10): `{sd}` es `dayFormSd` por 100 y `{max}` su triple (el 3 es un literal del código, `simulate.ts` l. 1606 a 1607, que solo ata `checkedAt`); `{window}`, `{boost}` y `{outside}` son `triggerWindowKm`, `triggerAppetiteBoost` y `triggerAppetiteOutside` por 100; `{km}` y `{tank}`, `giveUpKm` y `giveUpEnergyFraction` por 100; `{minTank}` y `{breakTank}`, `tacticMinEnergyFraction` y `breakawaySkipEnergyFraction` por 100; `{shift}`, `ordenes.reserveThresholdShift` por 100; y `{boxed}`, `placement.boxedEffect` por 100. Las siete entradas que dicen «el motor no lee esto» o que se pueden observar con la sonda llevan `test` (H-15): el nombre de su caso en `apps/api/src/engineRules.test.ts`, que solo usa lo que el motor exporta hoy (`simulateStage`, `STAGE`, `StageProbe` y `stageSeed`). Las otras diez llevan `test: null` y `checkedAt: 91`, y un test exige que `checkedAt` valga `ENGINE_VERSION`: subir la versión obliga a releer esas diez.

Lo que estos textos callan a propósito, y por qué. `base-sprint` no dice el 1 % que cede quien lleva el maillot (`STAGE.jersey.remate`), porque la síntesis no abrió `llevaMaillot`, ni los números del papel (`STAGE.finishRoleWeight`), que no se publican (O-37, DD-09). `base-refuse` dice que la orden cambia la disposición a relevar y no hacia dónde, y `base-effort`, que el presupuesto del equipo se mueve y no qué cambia en la carretera: ni el signo ni el efecto están abiertos (§13).

### 3.8 El aviso del navegador

No está en el diseño base (D-17; es DD-05). Lo que hay desde el PR 6 es su gemelo en la web, el `Notice` de la portada (pantalla): `Race engine updated: {title}` o `Coming with Season {n}: {title}`, con `Read the note` y `Dismiss`. Sale para la nota publicada más reciente cuyo `id` no está en `cs.engine.seen` y cuya fecha no es anterior a `ENGINE_NOTICE_FROM`. Su precio, dicho (O-24): «leído» es por aparato, así que reaparece en uno nuevo, y quien no abre la portada no se entera.

El PR 10, opcional, añade el décimo tipo del catálogo de E4, `engine_change`: apagable, dentro del tope de 3 al día y del silencio de 22 a 8. Solo avisa en dos casos: una `season` cuando se publica como `announced`, a todos los suscritos, y una `fix` con `touches`, solo a quien tiene una hoja guardada que casa (§3.5). `ref` es el `id` de la nota. No pide migración: `notice_log.kind` es `text` (`packages/db/src/schema.ts` l. 1478).

Sus textos (aviso): la fila de la lista de avisos de la cuenta, `Race engine changes`; el título, `Race engine updated` para la `fix` y `Coming with Season {n}` para la `season`; el cuerpo, el `title` de la nota, que por L2 no nombra carreras ni etapas, así que no destripa; el destino, `/engine#{id}`. Ninguna nota va nunca por correo (D-00f).

### 3.9 Cómo queda para E10

El registro es dato más cadenas por clave (D-18): una lengua nueva es un fichero hermano de `en.ts` con los mismos `id`, y L2 pasa a exigir que toda lengua presente tenga las cadenas de toda entrada publicada. `engine`, `cls`, `touches`, las fechas y los números de los marcadores no llevan idioma. Las frases del `Debrief` viajan como `code` y `data` y se redactan en la web (`apps/web/src/domain/debrief/text.en.ts`). Nada se guarda redactado.

---

**Injertos aplicados.** I-04 (§3.7), I-10 (§3.3 y §3.4), I-12 (§3.4), I-15 (§3.2, §3.4 y §3.6), I-16 (§3.2 y §3.4), I-17 (§3.4), I-21 (§3.7), I-29 (§3.1 y §3.4), I-30 (§3.5).
**Objeciones resueltas.** O-03 (§3.7), O-05 (§3.7), O-06 (§3.4), O-09 (§3.7), O-13 (§3.2 y §3.4), O-16 (§3.5), O-19 (§3.6), O-24 (§3.8), O-31 (§3.7), O-34 (§3.4 y §3.6), O-35 (§3.4 y §3.6), O-37 (§3.7), O-43 (§3.6).
**Huecos rellenados.** H-02 (§3.7), H-08 (§3.7), H-15 (§3.7), H-16 (§3.5), H-17 (§3.7).
**Decisiones de esta sección.** 3-a: L1 cuenta solo entradas `kind: 'change'`, porque las diecisiete reglas de base son `live` con `engine: 91` y, si contaran, el cierre pasaría sin ninguna nota. 3-b: una regla de base lleva `cls: 'telling'`, `state: 'live'` y las dos fechas a `null`, y ninguno de esos campos se pinta. 3-c: los mensajes de L1, L2, L3 y L5, que D-09 no traía. 3-d: los nombres de los siete casos de `engineRules.test.ts` que van en `test`. 3-e: el `contradicts` de `v91-conservative-stage-hunter` cita primero el texto de pantalla, que es lo que D-37 exige a un arreglo que cambia lo que hace una orden, y después `SPEC.md` §6.18, que era lo único que citaba incremental §3.6. 3-f: el bloque `Your saved orders` no sale si no casa ninguna hoja. 3-g: el `Notice` de la portada elige la nota publicada más reciente sin ver. 3-h: de una nota `announced` solo cuentan como afectadas las hojas de la temporada en que entra o de una posterior (§3.5).

**Propuesto para el glosario.** `gap-reads-as-blank`, `chase-policy-identity`, `day-goal-table`, `time-trial-identity`, `sprint-front-group`, `summit-whole-race` y `seed-has-version`: los nombres de los siete casos de `apps/api/src/engineRules.test.ts` que una regla de base lleva en `test`; un caso más comprueba que el conjunto de nombres de esos casos es el de los `test` del registro.

**Dudas para el ensamblador.** D-09 escribe L1 como «al menos una entrada `live`», sin `kind`; con las reglas de base en `engine: 91` eso deja el cierre sin fuerza, y aquí va con `kind: 'change'` (3-a). D-07 no dice qué `cls` lleva una regla de base (3-b). §G.10 llama `Bunch sprint` al grupo de `base-sprint` y D-48, `At the finish`: manda D-48 y así irá en §9.2.

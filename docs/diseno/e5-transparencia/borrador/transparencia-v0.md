## 1. Lo que ya existe y lo que el encargo daba por hecho

### 1.1 El inventario honesto

| Lo que el encargo daba por hecho | Lo que hay | De dónde sale |
| --- | --- | --- |
| `docs/balance.md` lleva «más de diez mil líneas» y el motor va por la v68 | 18.095 líneas, y `ENGINE_VERSION` 91 desde el 2 de octubre de 2026 a las 19:05 UTC: 82 commits y 81 días después sigue en 91 | `00-encargo.md` §2.1; `packages/engine/src/constants.ts` l. 853; mapa 00 |
| Las etapas se guardan con «snapshot sellado» | No hay sello: `stage_snapshots` guarda `seed`, `engine_version`, `input`, `events` y `radio`, sin huella ni firma. Sí guarda la versión con que corrió cada etapa, y esa versión entra en la semilla: una subida cambia el azar de toda etapa posterior | `packages/db/src/schema.ts` l. 897 a 930; `00-encargo.md` §2.3; mapa 01 §5 |
| «`checkReplay` ya existe» y el snapshot sirve de prueba | `checkReplay` solo compara dos números de versión, y solo lo usan la ruta de administración y el guion del dueño. El snapshot no se le puede dar a un jugador: `input` lleva los atributos, el depósito y las órdenes de todos, y `seed` la semilla exacta. «Verificable» es que cada frase apunta a un momento guardado (D-00d, §4.6) | `packages/engine/src/sim/raceRadio.ts` l. 25 a 55; `apps/api/src/routes/admin.ts` l. 495 a 555 |
| Volver a correr la etapa explica lo que pasó | Con otra versión, volver a correrla cuenta otra carrera. La casa congela al correr y lee lo congelado. `Your last race` dejó de simular el 9 de octubre de 2026, salvo un respaldo para las etapas sin sucesos guardados, que el PR 8 retira (§15) | `packages/db/src/raceReport.ts` l. 87 a 98 y l. 189 a 194; mapa 01 §4 |
| El jugador «no ha visto ni uno» de los cambios | Sigue siendo verdad, y con sesión no ve ni el número: `Engine version 91` solo sale en la portada del visitante, y ninguna ruta de jugador sirve la versión con que corrió una etapa | `apps/web/src/pages/Home.tsx` l. 65 a 95; mapa 02 §8 |
| Hay un acta y una retransmisión adonde ir a comprobar una frase | Desde W4, `Report` es la tabla del resultado y no trae ni una frase: la crónica y la radio ya no las sirve ninguna ruta. Ninguna URL abre `Watch` en un km, ni en otra temporada | mapa 02 §4 |
| `Your last race` ya cuenta la etapa | Dice lo que el dato no sostiene. `How the stage unfolded` contradice a la etapa guardada en 4 de las 6 congeladas; a 539 de 923 que llegan (58 %) les diría `You rode in the bunch without a decisive move.`; el veredicto son ocho frases que no leen un suceso ni el parte; `Your orders` enseña 4 de las 11 palancas; y solo existe para la última etapa acabada | mapa 02 §1, medido allí |
| El 17d de la táctica cruzará la orden con lo hecho | Del 17d solo se hizo «deja de re-simular». El cruce (R23.6) no lo ha hecho nadie, y es lo que el dueño pidió con sus palabras: «algo habrá hecho, digo yo». Ya cazó además un porqué falso sobre su propio corredor | `docs/tactica.md` l. 4870 a 4873 y l. 6979; mapa 03 §1, [DUEÑO 10] y [DUEÑO 11] |
| Un cambio que se nota es una subida de versión, y cae en una de dos clases | Nueve cambios que un jugador habría notado no la subieron (entre ellos W4, la migración 0043 y el reinicio del 2 de octubre), y diez commits posteriores a la v91 tocan el motor sin subirla. De las 26 versiones de la v66 a la v91, doce no caen en ninguna de las dos clases del dueño y tres (v72, v90 y v91) caen en las dos | mapa 03 §3.2 y §3.3; mapa 00 |
| No hay ninguna regla escrita | Hay una, que nadie citaba y que choca con la del dueño: «parches semanales que solo tocan constantes y UI (jamás el contrato del motor a mitad de temporada)». Hoy un cambio entra al desplegar, en dos servicios, `web` y `tick`, cada uno con su motor compilado | `MVP.md` l. 180; mapa 01 §6; mapa 03 §4, C1 |
| «Solo en el cambio de temporada» es un día | Es una ventana: del día 308 de una temporada al 7 de la siguiente, contados desde 0, no hay ninguna carrera. Son 64 días de juego, 16 reales, y ninguna de las 842 carreras cruza de temporada. Una temporada son 364 días de juego, 91 reales | mapa 01 §7 |
| Las notas van «en su idioma», a jugadores que ya están | La interfaz está solo en inglés y el dueño es, por hipótesis aceptada, el único jugador (D-00a). Producción, el 23 de diciembre de 2026: `engineVersion` 91, `gameDay` 329, un día de juego cada 6 horas. El mundo nació el 2 de octubre a las 07:18:31 UTC y llega a su primer cambio de temporada el 1 de enero de 2027 a la misma hora; la ventana de hoy va del 18 de diciembre al 3 de enero | `00-encargo.md` §2.4 y §2.5 |

### 1.2 Lo que se guarda de una etapa y lo que no

| Dato | Dónde | Lo que permite decir | Lo que no |
| --- | --- | --- | --- |
| el resultado | `stage_results` | el puesto, el tiempo y el hueco con el primero; los puntos y las bonificaciones de la etapa | nada de quien no acaba: no tienen fila el que abandona ni el eliminado por tiempo |
| los sucesos | `stage_snapshots.events` | lo que el acta redacta y la telemetría que no redacta, con su km y sus protagonistas: de 29 a 244 sucesos por etapa (mapa 01 §8) | un movimiento o un fuera de control nombran a tres corredores como mucho; de 54 plantillas solo nueve llevan una causa; caerse y quedar encerrado en el sprint no son sucesos (mapa 01 §2) |
| la entrada y la versión | `stage_snapshots.input`, `engine_version` y `seed` | la orden que corrió su corredor y, por su forma, de dónde salió; con qué versión se corrió | entera no se le da a nadie (de 102 a 121 KB con lo de todos); no dice quién eligió la orden; la semilla no se enseña |
| la línea | `stage_timelines` | en qué grupo iba cada corredor en cada bloque de 0,1 km, el reloj de cada grupo, los percances con su tiempo perdido, quién dejó la carrera y el orden de llegada; desde el formato 2, el sprint del primer grupo | ni la energía ni el motivo de ninguna decisión; pasar a un grupo de origen `attack` no es haber atacado (incremental §1, medido); no la tienen las etapas de antes del paso 5 de E2, las cronos sin línea ni las lápidas |
| el parte | `rider_daily_log.parte` | cuántos ataques, saltos y cerillos, cuántos km al frente, dónde perdió el grupo más numeroso y dónde se vació, la reserva gastada y cinco conceptos de gasto. Un contador prueba que algo no pasó | `kmEnFuga` son km por delante del grupo más numeroso, no en la fuga; `pajaraKm` no ve al que se vacía ya descolgado; `descuelgueKm` no es donde perdió al ganador (coinciden en 120 de 643, incremental §4.2); la reserva se recarga; los cinco conceptos no suman el depósito (mapa 01 §8) |
| el diario | `rider_daily_log.activity` | la lista de etapas que su corredor empezó, las acabara o no (`carrera:<raceId>:e<stageDay>`) | nada más: es la clave por la que se llega a lo demás |
| la hoja | `stage_orders` | lo que el jugador tiene guardado para una etapa sin correr, en once palancas | lo que corrió: eso es la orden del snapshot, que puede ser la automática |
| lo que el motor calcula y nadie guarda | dentro del bucle de `simulateStage` | nada, hoy | las piernas del día, el apetito de atacar, el km con que se resolvió una cita y quién entró en un sorteo (mapa 01 §3): es lo que pide el PR 11 (§4.7) |

### 1.3 Lo que la síntesis comprobó en el código y cambia el diseño

1. El origen de la orden sale de su forma, sin columna nueva: `stageOrdersFrom` pone la clave `effort` si y solo si había hoja, y sin hoja devuelve las automáticas o cuatro valores fijos (`packages/db/src/stageRun.ts` l. 213 a 237; los fijos, l. 217 a 221). De ahí los tres valores de `orders.origin` (§4.4).
2. El motor lee `effort` en cuatro sitios, no en uno: el deber de relevo (`packages/engine/src/stage/simulate.ts` l. 707, con `relayEffortWeight` 0,5, `packages/engine/src/constants.ts` l. 3140), un cerillo más con `a_tope` (`simulate.ts` l. 1633 a 1635), la tolerancia al ritmo (l. 6166 a 6176) y el presupuesto del equipo (`packages/engine/src/stage/teamPlan.ts` l. 710 a 722). De ahí `base-effort` (§3.7).
3. Una meta volante la disputa solo el grupo de cabeza y una cima, toda la carrera, por orden de paso (`simulate.ts` l. 9093 a 9108). Las dos propuestas lo escribían mal, cada una por un lado (§3.7 y §4.4).
4. `datos.grupo` de un movimiento es el tamaño del grupo de origen, no su índice (`simulate.ts` l. 7437 a 7447): que un movimiento salió del grupo del corredor se lee de la línea (§4.4).
5. El motor no exporta `kmDeLaCita` ni `metasDelDia` (0 apariciones en `packages/engine/src/index.ts`; viven en `packages/engine/src/stage/citas.ts`). Fuera del motor no se recalcula el km de una cita posicional, que queda en `unknown` hasta el PR 11.
6. La web no puede importar el motor: lo prohíbe `apps/web/src/noEngine.test.ts`. Los números de las reglas de base entran por `packages/shared/src/engineCopies.ts`, que un test de `apps/api` ata a `STAGE` (§3.7).
7. El paquete del motor tiene una sola entrada (`packages/engine/package.json` l. 8 a 13) y su cierre de importaciones son 84 ficheros y 2.688.641 bytes (medido en la síntesis, `arquitecto/cierre.mjs`), con el grabador de producción dentro. 8 de los 10 commits posteriores a la v91 lo tocan. Es el alcance de la huella del fuente (§3.4).

---

**Injertos aplicados.** ninguno.
**Objeciones resueltas.** ninguna.
**Huecos rellenados.** ninguno.
**Decisiones de esta sección.** 1-a: el inventario funde en una fila `checkReplay` y el snapshot como prueba, y en otra los nueve cambios sin subida y las clases que se pisan, para quedarse en doce filas. 1-b: 1.2 añade dos filas que el esqueleto no listaba, el diario (`activity`) y lo que el motor calcula y nadie guarda.

## 2. Principios

1. **Ninguna frase dice más que su dato.** Consecuencia: cada frase del catálogo lleva su dato y su condición exacta, con un test por fila; ninguna plantilla contiene `because` ni dice que una orden «se cumplió»; y una negación solo sale de un contador (§4.3, D-24). El dueño ya cazó un porqué falso sobre su corredor (mapa 03 §1, [DUEÑO 11]).
2. **Lo que falta se dice donde habría estado.** Consecuencia: no hay panel de cosas sin registrar. Cada hueco tiene su frase en su sitio (A0, P0, S0, X1b, X2b, X5 y el estado `unknown`), porque un dato que falta el dueño lo lee como un fallo (mapa 03 §1, [DUEÑO 15]).
3. **El `Debrief` explica y no aconseja.** Consecuencia: dice qué pasó, qué hizo el motor con cada orden y dónde cambiarla (el enlace `Race orders`). De una fila a «pon esto» no se llega con lo guardado. El consejo de antes de correr sigue siendo de la táctica (§14).
4. **Una nota no depende solo de que suba la versión.** Consecuencia: tres puertas (la versión, la huella del fuente y la declaración del PR) y cinco cierres, L1 a L5 (§3.4, D-06). La tercera puerta es una declaración y no una prueba, y así se dice.
5. **Nada nuevo se congela: todo se calcula al leer.** Consecuencia: el `Debrief` sale de cuatro tablas que ya están congeladas y no se guarda. Una plantilla que se corrige se corrige para todas las etapas a la vez, y nada se vuelve a simular con el motor de hoy (§4.8, D-33).
6. **La puerta se decide antes que nada.** Consecuencia: la ruta del `Debrief` mira el horizonte de quien pregunta antes de mirar si su corredor empezó la etapa, y de una etapa sin ver solo responde la puerta (§8.3, D-34).
7. **La regla se comprueba con tests, y lo que no se puede comprobar se dice.** Consecuencia: la clase sale de tres preguntas de sí o no, las 26 versiones de la v66 a la v91 son la tabla de casos, y que un despliegue cayó en la ventana se audita a toro pasado en la propia página (§5.5 y §6).
8. **La clase se escribe una vez y la leen todos.** Consecuencia: `cls`, `touches` y `contradicts` viven en la entrada del registro, y de ahí salen el test de la regla, el «desde» de la nota, el `Notice` de la portada y la marca `Changed since this stage` del `Debrief` (§6).
9. **Lo que se pide al motor y a `Watch` va aparte, y el diseño aguanta sin ello.** Consecuencia: los PR 1 a 8 no tocan `packages/engine/` y `ENGINE_VERSION` sigue en 91. Sin el PR 11, A0 y las filas de la cita dicen que el dato no se guarda; sin el PR 9, el recibo es texto y un enlace a la etapa (§4.6 y §4.7).
10. **El precio cuenta.** Consecuencia: ninguna tabla, ninguna columna, ninguna migración y ningún componente nuevo en el diseño base (§7 y §9.5). Las notas son un fichero que viaja en el PR del cambio y lo lee un test.

---

**Injertos aplicados.** ninguno.
**Objeciones resueltas.** ninguna.
**Huecos rellenados.** ninguno.
**Decisiones de esta sección.** 2-a: son diez principios; el octavo (la clase se escribe una vez) viene de incremental §2, punto 5, y no estaba en la lista del esqueleto.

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

## 4. «Por qué perdí»: el `Debrief`

### 4.1 Alcance, entradas y bloques

De cualquier etapa propia que el jugador ya ha visto (D-19; es DD-06): acabada o no, crono o en línea, perdida o ganada, de cualquier temporada que siga guardada. Se identifica por (`raceKey`, `stageDay`). La lista de etapas que su corredor empezó sale de las filas `carrera:` de `rider_daily_log` (`packages/db/src/stageRun.ts` l. 759 y l. 833), no de `stage_results`, donde no está quien no acabó. No entran la etapa de otro corredor, comparar dos etapas ni «qué habría pasado si». «Perder» se mide contra el ganador de la etapa en todos los papeles; a quien corre para otro se le dice antes qué fue de su hombre (X6; es DD-08). La misma estructura contesta «por qué gané» (X4).

Entradas, contadas en toques (I-32): 1 desde la portada, por `Full debrief` en la tarjeta de la última carrera; 2 desde la ficha, abriendo `Where the energy went` y tocando el título de un día de carrera; 3 desde `My races`, por `Races you have ridden`, la carrera y `Debrief` en la fila de la etapa (§9.3). Del `Debrief` a un momento en `Watch`: 1 por recibo con el PR 9, y de tres a cinco sin él (§4.6).

Seis bloques, siempre en este orden (D-20). Sustituyen a `How the stage unfolded`, `Your orders` y `What happened to you` (`apps/web/src/components/LastRaceReport.tsx` l. 75, 99 y 112) y al veredicto (`raceVerdict`, l. 60). Un bloque sin dato no sale, salvo que el catálogo tenga para él una frase que dice qué falta (X5, D1b, P0, S0): entonces va esa frase en su sitio. No hay panel de lo que no se guarda ni tarjetas de regla.

1. `Result`: el puesto y cómo se ganó la etapa (R1, R2 y X6).
2. `Where the stage went`: el punto de giro y lo que hay guardado alrededor (las D, las A y las X; §4.2).
3. `Where you were`: el hilo (§4.2).
4. `What you did`: todos sus sucesos de la etapa, con su km, y el parte (las S, T1 y las P).
5. `Your orders on the road`: el cruce de las once palancas (las K; §4.4).
6. `Engine`: la versión con que corrió la etapa y lo cambiado desde entonces (X7; §6).

### 4.2 El punto de giro y el hilo

La línea guarda, por bloque de 0,1 km, en qué grupo va cada corredor y el reloj con que cada grupo cruza ese bloque (`photoAt`: `groupOf` y `clock`). En cada bloque, el hueco con el ganador es el reloj de su grupo menos el del grupo del ganador, y 0 si van juntos. **El punto de giro es el último bloque en que ese hueco no es positivo**: el último km en que iba con el ganador o por delante de él (D-21, X-02). Lo que pasa en el bloque siguiente da la clase:

| Clase | Condición exacta | Medido, de 766 (jugador, `hilo6.mjs`) | Frase (§4.3) |
| --- | --- | --- | --- |
| `with` | llega en el primer grupo de `finish.arrivals` | 223 | D1 o D1b |
| `dropped` | iban en el mismo grupo; en el bloque siguiente él ha cambiado de grupo y va detrás | 432 | D2 |
| `winner_went` | iban en el mismo grupo; quien cambia es el ganador, que queda delante | 45: 1 a un grupo nacido de un ataque y 44 a uno que ya iba delante | D3a o D3b |
| `passed` | no iban juntos y él iba delante; desde el bloque siguiente va detrás | 66: a 49 les pasa el grupo del ganador y 17 pierden antes el suyo | D4a o D4b |
| `parted` | cualquier otro caso | 0 | D6 |

De ahí salen dos reglas del catálogo (I-01). La clase la decide la posición, nunca el identificador ni el origen del grupo. Y una frase solo dice que alguien se fue (`went clear`) si el grupo nuevo es de origen `attack` y nace en ese bloque (`origin` y `bornB`); nunca dice `attacked` de un cambio de grupo. `came_back` (I-02): si después del punto de giro rodó al menos `DEBRIEF_BACK_MIN_KM` (1 km) en un grupo con alguien que acabó en el grupo del ganador, se dice (D9); medido por jugador, 3 de 543. En una etapa ganada el punto de giro se calcula contra el segundo. En una crono no lo hay (clase `tt`), y sin línea tampoco (clase `none`). Las cinco cuentas y la de `came_back` quedan selladas en el test, con su propiedad: tras un `dropped` o un `passed`, el reloj de su grupo es peor que el del ganador en todos los bloques siguientes (§11).

Por qué la regla es esta: el primer intento, clasificar por quién cambia de grupo, era falso. Decía «se fue el ganador» de 76 corredores, y en 75 el ganador había pasado a un grupo de origen `shed`; en 31 de ellos quien quedaba delante era el corredor (jugador §4.2, `hilo2.mjs`). Y los tipos `apart` y `split` de incremental salían del origen del grupo: su regla deja a 72 de 761 (9,5 %) sin su hecho, y la de los relojes, a 0 de 766 (repetido en la síntesis con `cruce.mjs`; O-01).

**El hilo** (`Where you were`) sustituye a la foto en cifras del km siguiente, que no se lee a 360 px (D-22, I-27, O-23). Es una tabla de puntos fijos y no de grupos, porque los identificadores de grupo cambian casi cada km: partido por grupos tendría una mediana de 22 tramos (jugador §4.2, medido). Las filas van por km:

| `at` | (pantalla) Primera columna | Cuándo hay fila |
| --- | --- | --- |
| `climb` | `{climb} ({cat})`, con la categoría escrita como en `Watch` | la cima de cada puerto puntuable; si hay más de `DEBRIEF_THREAD_MAX_CLIMBS` (4), los cuatro últimos |
| `sprint` | `Sprint · km {k}` | cada meta volante |
| `to_go` | `20 km to go` | a `DEBRIEF_THREAD_TO_GO_KM` (20) de la meta |
| `turning` | `Turning point · km {km}` | el punto de giro, si lo hay y no es la meta |
| `finish` | `Finish` | la meta, si llegó; el hilo de quien no llega acaba donde dejó la carrera |

En cada fila, el tamaño de su grupo y su hueco (pantalla): `With the stage winner`, `{gap} behind the stage winner` o `{gap} ahead of the stage winner`, más `Leading the race` si su grupo es el primero en la carretera.

### 4.3 El catálogo

El servidor manda de cada frase `{ code, data, src, km, watchKm }` y la web tiene la plantilla, en `apps/web/src/domain/debrief/text.en.ts` (D-23). Un `code` puede tener variantes cerradas, que elige `data.kind`. Las líneas del acta se reutilizan con su texto de hoy. Los códigos no llevan guion (`D2`, no `D-02`) y la familia de los sucesos propios es S. La última columna da el `src` (§4.6) y el km al que lleva el recibo. `{place}` y `{k}` se pintan como ordinales, y las duraciones (`{gap}`, `{g}`, `{loss}`, `{t}`) como `m:ss`, o en segundos por debajo del minuto.

| Código | Dato y de dónde sale | Condición exacta | (frase) Plantilla | Apunta a |
| --- | --- | --- | --- | --- |
| R1 | `stage_results`: su fila y la del primero | tiene fila y no es el primero | `{place} of {finishers}, {gap} behind {winner}.` Con hueco 0: `{place} of {finishers}, same time as {winner}.` | `result` · la meta |
| R2 | el suceso `stage_win` | existe | la línea del acta de hoy, por ejemplo `{winner} wins the bunch sprint.` | `event` · la meta |
| X6 | la orden (`targetRiderId`) y la línea | la orden lleva `targetRiderId` y su hombre está en `cast`; va delante de las D | `{target} finished {place}. You were in his group until km {km}.` o `{target} finished {place}. You were in his group to the line.` | `timeline` · km |
| D1 | `finish.sprint.riders`: su fila y su orden | clase `with` y hay fila | `You reached the line in {winner}'s group of {n} and crossed it {k} of the group.` Si `launchM` no es nulo: `You opened your sprint {launchM} m out and it held for {holdM} m.` Según `place` (menos de `DEBRIEF_PLACE_FRONT`, menos de `DEBRIEF_PLACE_BACK` o el resto): `When the sprint opened you were near the front of the group.`, `When the sprint opened you were in the middle of the group.` o `When the sprint opened you were near the back of the group.` Si `boxed`: `You were boxed in, with no gap to sprint.` Si `train` no está vacío: `Lead-out men with you at the finish: {t}.` | `sprint` · el último km |
| D1b | la línea, sin fila del sprint | clase `with` y `finish.sprint` nulo o sin su fila | `You reached the line in {winner}'s group of {n}. How the finish was ridden was not saved for this stage.` | `timeline` · el último km |
| D2 | la línea: grupos y relojes | clase `dropped` | `You were in {winner}'s group until km {km}. There you dropped out of it, into a group of {m}; his group was {n} riders.` | `timeline` · km |
| D3a | la línea: `origin` y `bornB` del grupo nuevo del ganador | clase `winner_went`, y ese grupo es de origen `attack` y nace en ese bloque | `At km {km} {winner} went clear of the group you shared, with {a} others. You stayed in the group of {m}.` Con `a` 0: `At km {km} {winner} went clear of the group you shared, alone. You stayed in the group of {m}.` | `timeline` · km |
| D3b | la línea | clase `winner_went`, el resto | `At km {km} {winner} moved up from the group you shared to riders ahead. You stayed in the group of {m}.` | `timeline` · km |
| D4a | la línea: los relojes de los dos grupos | clase `passed`, y él sigue en su grupo en el bloque siguiente | `You were ahead of {winner} on the road until km {km}. There his group came past yours.` | `timeline` · km |
| D4b | lo mismo | clase `passed`, y él ha cambiado de grupo en el bloque siguiente | `You were ahead of {winner} on the road until km {km}. There you lost your group and his group came past you.` | `timeline` · km |
| D6 | la línea | clase `parted` | `From km {km} {winner} was ahead of you on the road. The stage record does not say how you separated.` | `timeline` · km |
| D7 | la línea: el hueco `DEBRIEF_LATER_KM` (10) km después | D2 a D6, y quedan más de 10 km | `Ten kilometres later you were {g} behind him.` | `timeline` · km más 10 |
| D8 | el hilo: dos filas seguidas | llegó detrás, y un tramo entre dos filas seguidas del hilo se lleva al menos `DEBRIEF_LOSS_SHARE` (0,5) del hueco final (I-34) | `You lost most of that time between km {a} and km {b}: {loss}.` | `timeline` · km `a` |
| D9 | la línea | `came_back` (§4.2) | `{k} riders who were with you then finished in {winner}'s group. You were last with any of them at km {km2}.` | `timeline` · km2 |
| A2 | las líneas del acta de grupo que no le nombran: `peloton_split`, `peloton_selection`, `echelon_split`, `attack_go`, `attack_swarm`, `attack_sticks`, `attack_reeled`, `breakaway_formed`, `breakaway_caught`, `front_group`, `group_overtake` y `move_caught` | su km cae en `DEBRIEF_WINDOW_KM`, de 3 km antes a 1 km después del punto de giro; las `DEBRIEF_ACTA_MAX` (3) más cercanas | `On the road around km {km}:` y el texto del acta de hoy | `event` · su km |
| A3 | `profile.climbs` | el punto de giro cae entre medio km antes del pie y medio km después de la cima | `It was on {climb}, {a} km after its foot and {b} km from the top.` | `profile` · km |
| A4 | un `mishap` suyo en la línea, con `lostDs` | en los `DEBRIEF_MISHAP_BACK_KM` (5) km anteriores al punto de giro; el mismo percance sale además en S3 (O-27) | `{d} km earlier, at km {k}, you had a crash and lost {s}.`, `{d} km earlier, at km {k}, you had a puncture and lost {s}.` o `{d} km earlier, at km {k}, you had a mechanical and lost {s}.` | `timeline` · k |
| A5 | el parte: `pajaraKm` | no es nulo y no pasa del km del punto de giro | `You had run empty at km {k}, {d} km before.` | `effort` · k |
| A6 | el parte: `pajaraKm` | es mayor que el km del punto de giro | `You ran empty at km {k}, {d} km after it.` | `effort` · k |
| A7 | `weather.spans` | un tramo con `crosswind` cubre el punto de giro; y solo si el PR 3 comprueba antes que `weather.spans` es el tiempo que hizo y no la previsión | `There was a crosswind on that stretch.` | `profile` · km |
| A0 | la falta de las anteriores | ninguna de A2 a A7 | `Nothing else is recorded around that kilometre: no mishap, no move, no climb. How good your legs were that day is not saved.` | `engine` · ninguno |
| X1 | el suceso `rider_abandons` que le nombra: `causa` y `toGo` | no tiene fila de resultado y tiene ese suceso | `You abandoned at km {k}, {toGo} km from the finish, after a crash.` (`caida`) o `You abandoned at km {k}, {toGo} km from the finish, with nothing left.` (`colapso`) | `event` · k |
| X1b | la línea: `out` | sin fila, con `out` en la línea y sin suceso que diga por qué | `You left the race at km {km}. The stored stage does not say why.` | `timeline` · km |
| X2 | la inferencia de §4.5 | fuera de control | `You reached the finish outside the time limit and are out of the race.` Después, las D si la línea le sigue | `timeline` · la meta |
| X2b | la falta de fila | sin fila y nada de lo anterior | `You have no result in this stage. The stored stage does not say why.` | `result` · ninguno |
| X3 | `tt.checksKm`, `tt.checkClockDs` y `tt.kmClockDs` | la etapa es una crono y hay línea (I-20) | `Time trial. At km {c1} you were {t1} behind {winner}'s time; at km {c2}, {t2}; at the finish, {t}. You lost the most between km {a} and km {b}: {t3}.` | `timeline` · km `a` |
| X4 | su fila es la primera | ganó; el punto de giro, contra el segundo | en solitario: `You won alone. From km {km} nobody was level with you.` Al sprint: `You won the sprint of {n}.`, y las frases de D1 | `timeline` · km |
| X5 | `readStageTimeline` devuelve nulo | la etapa no tiene línea | `The road of this stage was not saved, so the kilometre where you lost touch with the winner is unknown. What follows comes from the stage log and your effort log.` | `engine` · ninguno |
| S1 | los sucesos y el acta (`riderMomentsOf`, `apps/api/src/stageReplay.ts` l. 401 a 414) | todo suceso guardado que le tiene de protagonista y que el acta redacta (I-28) | la línea del acta, tal cual | `event` · su km |
| S2 | sus sucesos de telemetría, que el acta no redacta | uno por suceso | primer protagonista de `attack_go` o de `attack_swarm`: `You started a move at km {km}.` Otro protagonista: `You jumped across to a move at km {km}.` `attack_reeled`: `Your move was brought back at km {km}.` `bridge_failed`: `You tried to bridge across at km {km} and did not make it.` `move_merge`: `Your group joined the riders ahead at km {km}.` | `event` · su km |
| S3 | todo `mishap` suyo en la línea | uno por percance | `You crashed at km {km} and lost {loss}.`, `You punctured at km {km} and lost {loss}.` o `You had a mechanical at km {km} and lost {loss}.` | `timeline` · su km |
| S4 | el parte (`saltos`) y los sucesos listados | `parte.saltos` es mayor que los sucesos listados en que se unió a un movimiento | `The stage log names at most three riders per move, so not every move you joined is listed here.` | `effort` · ninguno |
| T1 | el punto de giro | siempre que lo haya: una fila de la lista de sucesos, en su km | `Km {km} · the turning point` | `timeline` · km |
| S0 | los sucesos | ningún suceso le nombra. Si la etapa no tiene sucesos guardados (`stage_snapshots.events` nulo: el constructor no vuelve a simular nunca), S0b | `The stage log does not name you in any event.` S0b: `The stage log of this stage was not saved.` | `event` · ninguno |
| P1 | el parte: `descuelgueKm` y `kmDescolgado` | `descuelgueKm` no es nulo | `You last lost the biggest group on the road at km {k} and rode {n} km behind it. The biggest group is not always the winner's.` | `effort` · k |
| P2 | el parte: `kmEnFuga` | mayor que 0 | `You rode {n} km ahead of the biggest group on the road.` | `effort` · ninguno |
| P3 | el parte: `ataques`, `saltos` y `cerillos` | hay parte | `You started {a} moves, jumped across to {s} and burned {c} matches.` | `effort` · ninguno |
| P4 | el parte: `kmAlFrente` | mayor que 0 | `You spent {n} km on the front of your group.` | `effort` · ninguno |
| P5 | el parte: `reservaGastadaS` | mayor que 0 | `You rode {s} s above your threshold.` | `effort` · ninguno |
| P6 | el parte: `gasto`, sus cinco conceptos | hay parte; va plegada tras `Show the breakdown` | `Of the effort your log itemises: riding in the bunch {a} %, on the front {b} %, attacks and jumps {c} %, digging deep {d} %, sprints and KOMs {e} %. The log does not itemise everything your rider spent.` | `effort` · ninguno |
| P7 | `stage_results`: `puntosVolante`, `puntosMontana` y `bonificacionS` | alguno es mayor que 0 | `You took {p} sprint points, {k} mountain points and {b} bonus seconds.`, solo con los que no son 0 | `result` · ninguno |
| P0 | el parte | `parte` es nulo | `Your effort log was not saved for this stage.` | `effort` · ninguno |
| X7 | `stage_snapshots.engine_version` y el registro | siempre; la calcula la web | los dos textos de §6 | `engine` · la nota |
| X8 | el registro: `engine` y `until` de la regla de base | la etapa corrió con una versión para la que esa regla no vale (§4.4) | `This is how the engine races today (v{m}). This stage was raced on v{n}.` | `engine` · la regla de base |

Las reglas de redacción, que son tests (§11): toda plantilla va en pasado, en segunda persona y sin adjetivos de valor (D-04, I-23); ninguna plantilla nueva contiene `because`; cada plantilla declara si niega y de qué campo, y una negación solo sale de un contador (I-13); y cada `code`, con cada variante, tiene su texto sellado. `What you did` lista TODOS los sucesos propios, no solo los de la ventana del punto de giro (O-15). `descuelgueKm` no es el km de D2: coinciden en 120 de 643 (incremental §4.3). Salen del catálogo de incremental D5 (`split`), A1 (lo cubre S1) y los porcentajes de P4. Lo que S2 dice de `attack_reeled`, `bridge_failed` y `move_merge` viene de mapa 01 §2 por jugador §4.3, sin abrir dónde se emiten (§13). Las frases dudosas, cerradas una a una (D-24):

1. `Who was drawn to start it is not saved.`: falsa, fuera. El primer protagonista de `attack_go` y de `attack_swarm` es quien arrancó (X-05).
2. `attacked` de un cambio de grupo: fuera (I-19). Y de quien saltó detrás tampoco: el primero arrancó y los otros se unieron (`packages/engine/src/stage/simulate.ts` l. 7152 a 7153 y l. 7256 a 7257), y S2 los separa.
3. La negación con los sucesos, del tipo «no atacó en su cita»: fuera. Un suceso nombra a tres como mucho (O-32).
4. `{p} % of the energy you used`: fuera. P6 reparte lo que el parte apunta y lo dice, con los rótulos de `Where the energy went` (`apps/web/src/components/RaceEffortLog.tsx` l. 28 a 32; O-22).
5. La pájara como causa: nunca. Va con su orden respecto al punto de giro (A5 y A6), porque cae después en 48 de 56 (incremental §4.2). Y nunca se niega: el campo no ve a quien se vacía ya descolgado (mapa 01 §8).
6. `in the break` por `kmEnFuga`, nunca: son km por delante del grupo más numeroso. Y `of 65` en la reserva, nunca: la reserva se recarga (mapa 01 §8).
7. `Not read by the engine (v{n})` dicho de una versión que nadie releyó: fuera (§4.4).
8. `You never shared a move with {teams}.`: falsa si compartieron el pelotón (X-10). El texto nuevo es K31.
9. `Your team's automatic orders were used:`: falsa para quien no tiene equipo. Los textos nuevos, en §4.4.
10. Para quién tiró (H-11): no se dice. P4 sigue sin beneficiario: el dato existe a medias (`Puller.forRider`, `packages/shared/src/broadcast/timeline.ts` l. 107 a 131, solo en los km de foto y con tope de 12 relevistas) y nadie lo ha medido (§13).
11. Que una orden «se cumplió», o que algo pasó `because`: nunca.

### 4.4 El cruce de las once palancas

Once filas, una por columna de `stage_orders` que no es clave (`packages/db/src/schema.ts` l. 773 a 806), con la etiqueta de la pantalla de órdenes (`apps/web/src/pages/RaceOrders.tsx` l. 132 a 498) y en el orden de `LEVERS` (D-25). Cada fila enseña su valor, un estado si lo lleva y sus frases. Ninguna dice que una orden se cumplió (O-33). Los cinco estados, con su rótulo (pantalla):

- `acted`, `Acted`: hay un hecho guardado de lo que la orden pide, dentro de su alcance.
- `nothing_recorded`, `Nothing recorded`: el motor la lee y no queda rastro de lo que cambió.
- `not_read`, `Not read`: el motor de esa versión no la lee, y un test lo ata (§3.7).
- `not_in_play`, `Not in play`: la etapa no le dio ocasión.
- `unknown`, `Unknown`: falta el dato para decidir.

Una palanca sin poner enseña el vacío de la pantalla de órdenes (`No preference` en `What I ride for` y en `What we do with a breakaway`, `RaceOrders.tsx` l. 427 y l. 448) o, donde esa pantalla no tiene texto para el vacío, `Not set`; y no lleva estado. La `(i)` de cada fila abre su regla de base (I-21).

| Palanca, como en pantalla (columna) | Códigos | (frase) Estados y texto | `(i)` |
| --- | --- | --- | --- |
| `Role` (`role`) | K1 | sin estado: `Raced as {Stage hunter}.`, con P3 y P4 al lado | `base-moves`, `base-sit-up`, `base-sprint` |
| `Teammate to work for`, `Teammate to lead out`, `Rival to mark` (`targetRiderId`) | K2, K3 | sin estado (K2): `You rode {x} of {len} km in {target}'s group, the last of them at km {last}.` `not_in_play` (K3): `{target} did not start this stage.` | ninguna |
| `Mentality` (`mentality`) | K4 | sin estado: `Mentality: {Aggressive}. Moves you started: {a}. Moves you joined: {s}.` | `base-moves`, `base-sit-up` |
| `Effort` (`effort`) | K5 a K7 | con `Normal`, sin estado (K5): `Effort: Normal. Normal is the level the other two are measured against.` Con `All-in` o `Save`, `nothing_recorded` (K6): `Effort: {All-in}. The engine read it; what it changed in this stage is not saved.`, y P5. Si la meta lo subió (K7): `Your sheet said {Normal}. "{Win the stage}" raised it to All-in.` | `base-effort` |
| `When I go` · `At a kilometre` (`triggerKm`) | K8 a K14 | `acted`: `You started a move at km {k}, inside your window (km {a} to {b}).` (K8) o `You jumped across to a move at km {k}, inside your window (km {a} to {b}).` (K9). `nothing_recorded`, con un movimiento de su grupo en la ventana que no le nombra (K10): `A move started from your group at km {k}, inside your window (km {a} to {b}). {name} started it. Why it was not you is not saved.` `nothing_recorded`, sin ninguno (K11): `The stage log has no move from your group between km {a} and km {b}. "When I go" does not start a move by itself. At km {c} you were in a group of {n}, {g} behind the head of the race.` `not_in_play`: `You were out of the race before km {c}.` (K12) o `This stage is {len} km long: km {c} is past the finish.` (K13). `unknown`, sin línea (K14): `The road of this stage was not saved, so where you were at km {c} cannot be checked.` | `base-when-i-go` |
| `When I go` · `On a climb`, `On a cobbled sector` (`triggerOn`) | K15, y K19 y K20 con el PR 11 | `unknown` (K15): `Your point was set {on the last climb, at its foot}. The kilometre the engine resolved it to is not saved for this stage.` Con el PR 11 el km sale de `why.cita.km` y la fila se cruza como la anterior, precedida de K19: `Your point resolved to km {c} ({climb}, {part}).` Si el perfil no tiene ese punto, `not_in_play` (K20): `This stage has no {second-to-last climb}, so no point was set.` | `base-when-i-go`, `base-when-i-go-kinds` |
| `When I go` · `If the weather turns` (`triggerOn`) | K16 | `unknown`: `"If the weather turns" is read by the engine, but whether and where it came true in this stage is not saved.` (O-14, H-01) | `base-when-i-go-kinds` |
| `When I go` · `When the gap reaches` (`triggerOn`) | K17 | `not_read`: `"When the gap reaches" is not read by the engine (v{n}). Your rider raced as if "When I go" were blank.` | `base-when-i-go-kinds` |
| `When I go`, la forma `attack` del contrato, que la pantalla no ofrece (`triggerOn`) | K18 | `not_read`: `This kind of "When I go" is not read by the engine (v{n}). Your rider raced as if "When I go" were blank.` (X-12, H-18) | `base-when-i-go-kinds` |
| `Points-jersey sprints` (`contestSprints`) | K21 a K25 | por cada meta volante, con la línea, `not_in_play` (K21): `At the sprint at km {k} your group was {g} behind the front of the race. Only the front group contests an intermediate sprint.` `acted` (K22): las líneas del acta que le nombran y `You took {p} sprint points in this stage.` `nothing_recorded`, en el grupo de cabeza y con 0 puntos en la etapa (K23): `You were in the front group at the sprint at km {k}. You took no sprint points in this stage.` Sin metas volantes, `not_in_play` (K24): `This stage had no intermediate sprint. This order never acts at the finish line.` Casilla apagada y con puntos, sin estado (K25): `You took {p} sprint points without this order: when nobody in the front group is told to contest, everyone in it does.` | `base-sprints` |
| `Mountain (KOM) points` (`contestClimbs`) | K26 a K29 | `acted` (K26): las líneas del acta que le nombran y `You took {p} mountain points in this stage.` `nothing_recorded` (K27): `This stage had {n} categorised summits. You took no mountain points. The first riders over each summit score, whichever group they are in.` Sin cimas, `not_in_play` (K28): `This stage had no categorised climb.` Casilla apagada y con puntos, sin estado (K29): `You took {p} mountain points without this order: when nobody in the race is told to contest a summit, the first riders over it score.` | `base-summits` |
| `What we do with a breakaway` (`chasePolicy`) | K30 | `not_read`: `Not read by the engine (v{n}). Who chases is decided by each team's plan for the day.` | `base-chase` |
| `Teams I will not work with` (`refuseRelayTeams`) | K31, K32 | `not_in_play` (K31): `No rider of {teams} was ever in your group.` `nothing_recorded` (K32): `You shared a group with {team} for {x} km. The engine does not save who took which turn.` (O-10) | `base-refuse` |
| `What I ride for` (`dayGoal`) | K33 a K36 | `acted`: `"Win the stage" set Effort to All-in.` o `"Defend my GC place" set Effort to All-in.` (K33), `"Points jersey" turned on the intermediate sprints.` (K34) o `"Mountains jersey" turned on the mountain points.` (K35). `not_read` (K36): `"{Ride in the grupetto}" switches nothing on: the engine (v{n}) does not read it during the stage.` | `base-day-goal` |

Cómo se sabe cada cosa. `When I go` ocupa dos columnas: la fila `triggerKm` cruza el km de la cita como lo lee el motor, de `triggerOn` si es de forma `km` y, si no, de `triggerKm` (`simulate.ts` l. 1574 a 1578), y la fila `triggerOn` lleva las demás formas; con una cita de forma `km`, la fila `triggerOn` enseña solo su valor. La ventana va de `c` menos `STAGE.triggerWindowKm` (2 km) a `c` más lo mismo, leída del motor y no copiada. Que un movimiento salió de su grupo se lee de la línea, comparando el grupo del primer protagonista y el suyo en el bloque anterior al km del suceso; `datos.grupo` no sirve, porque es un tamaño (§1.3). Las derivaciones de `What I ride for` no llaman a `metasDelDia`, que el motor no exporta: el constructor lleva su tabla (`ganar` y `general` suben el esfuerzo, `puntos` enciende las volantes, `montana` las cimas, las otras tres nada) y el test `day-goal-table` la ata al motor (I-05). El km de una cita posicional no se recalcula fuera del motor: `kmDeLaCita` tampoco se exporta y sus tramos no son los puertos de la línea (`packages/engine/src/stage/citas.ts` l. 57 a 90). Otro test enumera las columnas de `stage_orders` y falla si a una le falta su fila (§11). El bloque acaba con el enlace `Race orders`, a `/me/orders` (H-10): no hay consejo, porque de una fila a «pon esto» no se llega con lo guardado.

De quién era la orden (D-26, X-01). Sale de la forma de la orden guardada en el snapshot, sin columna nueva (I-14, O-30), con tres valores (O-11): `sheet` si lleva la clave `effort`; `default` si no la lleva y sus valores son los cuatro fijos de `stageRun.ts` l. 217 a 221; y `automatic` en el resto. El bloque abre con una de tres frases, que dicen de dónde salió la orden y no quién la eligió: `These are the orders saved on your Race orders page.`, `You had no orders saved for this stage. The game gave your rider automatic orders:` o `You had no orders saved for this stage. Your rider raced as Free and Conservative, contesting nothing.`

La versión de la etapa manda sobre las ayudas (D-27, O-21). Una regla de base vale para una etapa si la versión con que corrió está entre su `engine` y su `until`, o no tiene `until`. Si vale, la fila enseña su `(i)` y el estado `not_read` puede salir. Si no vale, la fila va en `unknown` con X8. Lo decide el constructor, que lee el registro. Cada fila que una nota posterior toca lleva `Changed since this stage: {title}`, con enlace a `/engine#{id}` (§6). Van primero las filas `Acted`, `Not read` y las que tienen una nota posterior, y las demás tras `Show all 11 orders`.

En una crono el cruce no sale, y en su sitio va `In a time trial the engine does not read your orders.` (`packages/engine/src/stage/timetrial.ts` no nombra `orders`; `simulate.ts` l. 1270).

### 4.5 Cuando el dato no existe

| Caso | Cómo se detecta | Qué se enseña |
| --- | --- | --- |
| Etapa sin ver | queda fuera de su horizonte | nada de la etapa: la puerta (§8.3 y §9.4) |
| Sin línea | `readStageTimeline` devuelve nulo | X5 en `Where the stage went`, clase `none` y sin hilo; `Result`, los sucesos y el parte siguen; en el cruce, K14 donde hacía falta la línea |
| Línea de formato 1 | `finish.sprint` es nulo | D1b en vez de D1; lo demás, igual |
| Crono | la etapa es una crono | el bloque se titula `Your time trial`; X3 en vez de las D, clase `tt` y sin hilo; en el sitio del cruce, su frase (§4.4) |
| Etapa ganada | su fila es la primera | el bloque se titula `Where you won it`; X4, con el punto de giro contra el segundo |
| Abandono | sin fila de resultado y con `rider_abandons` que le nombra | X1; las A, el hilo y sus sucesos hasta ese km; el cruce entero |
| Deja la carrera sin suceso | sin fila, con `out` en la línea y sin suceso que diga por qué | X1b (I-33) |
| Fuera de control | por inferencia (abajo) | X2, y las D si la línea le sigue hasta la meta |
| Sin resultado y sin motivo | sin fila y nada de lo anterior | X2b |
| Sin parte | `parte` es nulo | P0 en el sitio del parte; las P no salen, y K1 y K4 enseñan solo su valor |
| Ningún suceso le nombra | no hay S1, S2 ni S3 | S0 |
| Otra versión del motor | `engine.raced` distinto de `engine.current` | los hechos, iguales, porque todo se lee de lo congelado; solo cambian las ayudas: X7 con las notas posteriores, y `unknown` con X8 en la fila cuya regla de base no vale (§4.4) |

Abandono y fuera de control (D-29). X1 sale del suceso `rider_abandons`: el km es el del abandono, y la caída pudo ser antes (jugador §4.7). El fuera de control se infiere (X-07, I-08), porque el suceso `time_cut` nombra a tres y lleva la cuenta entera (`simulate.ts` l. 9292 a 9306; O-04): el corredor no tiene fila de resultado, no tiene `out` en la línea y la etapa tiene `time_cut`; y solo se dice si el número de corredores en ese caso es igual a la suma de `count` de los `time_cut` de la etapa. Si no cuadra, va X2b. Que la línea siga a un eliminado hasta la meta lo midió incremental (tienen parte y no tienen `out`) y la síntesis no lo repitió (§13). `outcome` vale `abandoned` con X1 y X1b, `time_cut` con X2 y `no_result` con X2b.

### 4.6 El recibo, y lo que se le pide a `Watch`

«Verificable» es que cada frase apunta a un momento guardado que el jugador puede ir a ver, sin sellos y sin darle la entrada de la etapa (D-00d). Toda frase lleva `src`, su `km` si lo tiene y, si la etapa tiene línea, `watchKm` (D-30, I-03, X-04): el km de la cabeza de carrera en el instante del hecho (`instantAt(…).headKm`, `packages/shared/src/broadcast/instant.ts` l. 176) menos `WATCH_LEAD_KM` (2), bajado al km entero, nunca menor que 0 y recortado a un km antes de meta, como hace el salto (`apps/api/src/routes/broadcast.ts` l. 531 a 534). Hace falta traducir porque `Watch` salta al km de la cabeza y no al del corredor (O-07). En pantalla el recibo es la línea pequeña bajo la frase, con un solo km (O-39): la frase lleva el del hecho y el recibo dice de dónde sale y desde dónde verlo (pantalla), `{source} · Watch from km {w}`. Una vez por página, al pie de un bloque con recibos (cuál, en §9.1): `Watch opens where the head of the race was, 2 km before each moment, so its kilometre can differ from yours.`

| `src` | (pantalla) Rótulo | De qué registro sale |
| --- | --- | --- |
| `timeline` | `Stage timeline` | la línea: grupos, relojes, percances y `out` |
| `event` | `Stage log` | los sucesos de la etapa, redactados por el acta o no |
| `effort` | `Effort log` | el parte |
| `result` | `Result` | `stage_results` |
| `sprint` | `Finish sprint` | `finish.sprint` de la línea |
| `profile` | `Stage profile` | el perfil y el tiempo de la etapa |
| `orders` | `Your orders` | la orden que corrió, del snapshot |
| `engine` | `Race engine` | el registro: una nota o una regla de base, con enlace a `/engine#{id}` |

Los hechos del parte no tienen momento: su recibo es `Effort log · whole stage` y lleva a `Where the energy went`, en la ficha. Son comprobables contra un registro guardado, no contra una imagen, y así se dice. Una frase sin km de otro `src` lleva solo su rótulo. El `src` de una frase del cruce es el del registro que la sostiene: `orders` si solo dice la hoja (K1, K5 a K7, K15 y K33 a K35); `engine` si cita una regla o dice que falta el dato (K14, K16 a K18, K30, K36 y X8); `effort` en K4; `result` en las de puntos (K22, K25 a K27 y K29); `profile` en K13, K20, K24 y K28; `event` en K8 a K10; y `timeline` en K2, K3, K11, K12, K21, K23, K31 y K32. Las líneas del acta de K22 y de K26 viajan en su fila como S1. Con el PR 11, K19 y las Y llevan `engine`. Toda frase con `src` `engine` lleva en `data.id` el `id` de la regla de base o de la nota a la que enlaza su recibo; sin `id` (A0, X5 y K14), el recibo es solo el rótulo. **Lo que se le pide a `Watch`** (D-00e, D-32) es una URL que abra la etapa en un km, `/world/races/:raceId/stages/:day?season=S&km=N`, sobre el salto que la página ya tiene y después de su puerta de siempre: es el PR 9, de E2. `season` hace falta porque la web no la manda nunca y el primer cambio de temporada es el 1 de enero de 2027 (mapa 01 §7). No se le pide nada más: ni otro modo ni un `Debrief` dentro de `Watch` (O-40). **Con el PR 9**, cada recibo con `watchKm` es un enlace. **Sin él**, el recibo es texto y la cabecera de la página lleva el enlace `Open stage` a la etapa por la ruta de hoy (`apps/web/src/App.tsx` l. 335), solo si la etapa es de la temporada en curso, porque esa ruta sin `season` abre siempre la de hoy (mapa 02 §4); al km se llega tocando la barra de km de `Watch` y afinando con `−5 km` y `+5 km`, de tres a cinco toques (estimado por jugador §4.6).

### 4.7 Lo que se le pide al motor, y el diseño sin ello

Un solo PR aparte, el 11, solo de observación (D-00c, D-31), con la forma que tuvo `finalSprint` en W5a (X-06, I-06): un campo opcional `StageOutput.why` (`readonly why?: Readonly<Record<string, RiderWhy>>`, por `riderId`), que `stageRun.ts` guarda en una columna `jsonb` anulable, `rider_daily_log.why`, con la migración de ese mismo PR (§7). Por corredor, dos cosas que el motor ya calcula y tira: `legs`, el factor del día (`simulate.ts` l. 1605 a 1608), y `cita`, el km con que resolvió su cita y qué pasó en su ventana. Los códigos son los vetos de `attackAppetite` enteros (`packages/engine/src/stage/tactics.ts` l. 440 a 457; O-05), y no hay `sorteo`. El mismo PR exporta `kmDeLaCita` y `metasDelDia` por `packages/engine/src/index.ts`.

```ts
export type CitaCode =
  | 'went' | 'no_move' | 'not_picked' | 'no_matches' | 'low_tank'
  | 'spent' | 'break_sprinter' | 'break_low_tank' | 'held' | 'not_there'
export interface RiderWhy {
  /** el factor del día: 1 es su nivel de siempre */
  readonly legs: number
  /** null si no puso cita; km null si la cita no se resolvió a un km en esta etapa */
  readonly cita: { readonly km: number | null; readonly code: CitaCode } | null
}
```

| `code` | Dato | (frase) Plantilla |
| --- | --- | --- |
| Y1 | `legs` | por debajo de 1 menos `dayFormSd`: `Your legs that day were {p} % below your usual.` Por encima de 1 más `dayFormSd`: `Your legs that day were {p} % above your usual.` Entre los dos: `Your legs that day were normal.` |
| Y2 | `no_move` | `Your group launched no move between km {a} and km {b}.` |
| Y3 | `not_picked` | `Your group launched a move at km {k} and another rider was drawn to start it.` |
| Y4 | `no_matches` | `Your group launched a move at km {k}, and you were not in the draw: you had no matches left.` |
| Y5 | `low_tank` | `Your group launched a move at km {k}, and you were not in the draw: you had less than {minTank} % of your energy.` |
| Y6 | `spent` | `Your group launched a move at km {k}, and you were not in the draw: you had just been caught after a long breakaway.` |
| Y7 | `break_sprinter` | `Your group launched a move at km {k}, and you were not in the draw: the engine keeps strong sprinters out of breakaways and counter-attacks.` |
| Y8 | `break_low_tank` | `Your group launched a move at km {k}, and you were not in the draw: you had less than {breakTank} % of your energy, too little for a breakaway or a counter-attack.` |
| Y9 | `held` | `You were drawn to start a move at km {k} and held back.` |

Con `went` la fila de la cita usa K8 o K9, y con `not_there`, K12. Y1 va en `Where the stage went`, detrás de las A; las demás, en la fila de la cita, en lugar de K10, K11, K15 y K16. Un aviso sobre `held`: dentro de la ventana de su cita `reservonSeGuarda` devuelve falso (`tactics.ts` l. 332 a 334), así que hoy no debería darse; el PR lo comprueba sobre los bancos y lo quita si nunca sale.

La prueba de que no cambia ninguna carrera: las cuatro huellas selladas iguales (`packages/engine/src/stage/attribution.test.ts` l. 550 a 574), las etapas de banco idénticas antes y después, ningún sorteo nuevo y `ENGINE_VERSION` en 91, con su entrada `silent` y su `identity`. El relleno (I-07): las etapas ya corridas con la 91 se rellenan una vez, antes de la siguiente subida, y solo si la repetición de la etapa da los puestos, los tiempos y el parte guardados; si no, esa etapa se queda sin `why`, porque la identidad de una repetición con un pelotón de producción no está medida (H-07). `why` se congela al correr y nunca se calcula al leer. El precio: unos 86 minutos de runner y 19 de reloj por cada push que toque `packages/engine/` (mapa 01 §3) y una migración.

La prueba de que lo guardado no basta, que es la condición del dueño: las piernas no las guarda nadie ni se obtienen repitiendo la etapa (mapa 01 §3), y son la única explicación propia posible para los 467 de 643 que solo tienen contexto alrededor de su punto de giro y para los 69 que no tienen nada (incremental §4.2, medido). De la cita, lo guardado dice si arrancó un movimiento en su ventana y quién lo arrancó, pero no si él entraba en el sorteo ni con qué km se resolvió una cita posicional o del tiempo (H-01).

**Sin el PR 11 el diseño queda entero.** A0 dice que las piernas no se guardan, K10 que el porqué no se guarda, y K15 y K16 dejan la fila en `unknown`. Las etapas corridas antes del PR y sin rellenar se quedan con esas frases. Si las piernas se enseñan, y cómo, es DD-10.

### 4.8 El velo y el coste

El `Debrief` solo existe para quien ya ha visto la etapa (D-34): la ruta decide por el horizonte de quien pregunta antes de mirar nada más, y de una etapa sin ver solo responde la puerta. El orden en que decide, sus dos declaraciones y lo que entra antes en §11.18 de `docs/retransmision.md` están en §8.3.

El coste (D-35, H-06). Todo se calcula al leer, de cuatro tablas ya congeladas (`stage_results`, `stage_snapshots`, `stage_timelines` y `rider_daily_log.parte`), y no se guarda (D-33). La orden de su corredor se saca de `stage_snapshots.input` con una consulta `jsonb` que devuelve solo su elemento, no los 102 a 121 KB enteros (mapa 01 §8). Lo medido son partes sueltas: decodificar la línea, de 7,2 a 39,0 ms, y el paseo por los bloques para todo el campo, de 5,5 a 50 ms (incremental §4.2 y jugador §4.8). El total, menos de 100 o de 150 ms según la propuesta, es estimado: el PR 3 lo mide de punta a punta con `scripts/medir-debrief.mjs` antes de pintar nada (§13).

---

**Injertos aplicados.** I-01 (§4.2 y §4.3), I-02 (§4.2), I-03 (§4.6), I-05 (§4.4), I-06 (§4.7), I-07 (§4.7), I-08 (§4.3 y §4.5), I-13 (§4.3), I-14 (§4.4), I-18 (§4.4), I-19 (§4.3), I-20 (§4.3 y §4.5), I-21 (§4.4), I-23 (§4.3 y §4.4), I-27 (§4.2), I-28 (§4.3), I-32 (§4.1), I-33 (§4.5), I-34 (§4.3).
**Objeciones resueltas.** O-01 (§4.2), O-02 (§4.3 y §4.4), O-03 (§4.4), O-04 (§4.5), O-05 (§4.7), O-07 (§4.6), O-10 (§4.4), O-11 (§4.4), O-14 (§4.4), O-15 (§4.3), O-21 (§4.4 y §4.5), O-22 (§4.3), O-23 (§4.2), O-27 (§4.3), O-30 (§4.4), O-31 (§4.4), O-32 (§4.3 y §4.4), O-33 (§4.4), O-39 (§4.6), O-40 (§4.6).
**Huecos rellenados.** H-01 (§4.4 y §4.7), H-06 (§4.8), H-07 (§4.7), H-10 (§4.4), H-11 (§4.3), H-18 (§4.4).
**Decisiones de esta sección.** 4-a: `{place}` y `{k}` se pintan como ordinales y las duraciones como `m:ss`, o en segundos por debajo del minuto. 4-b: con una cita de forma `km`, la fila `triggerOn` enseña solo su valor y las frases van en la fila `triggerKm`. 4-c: K25 y K29 no llevan estado, porque la casilla está apagada. 4-d: sin línea, las filas que la necesitan y no tienen frase propia para ese caso (K2, K21, K23, K31 y K32) enseñan solo su valor, y X5 ya ha dicho arriba que la carretera no se guardó. 4-e: sin el PR 9, `Open stage` solo se pinta para una etapa de la temporada en curso. 4-f: en el hilo, la fila `turning` no sale si el punto de giro es la meta, y el hilo de quien no llega no lleva fila `finish`. 4-g: con el PR 11, la fila de la cita lleva `acted` con `went`; `not_in_play` con `no_move`, `not_there` y los cinco vetos; y ningún estado con `not_picked` y `held`, donde la frase lo dice todo. 4-h: Y1 se decide con `dayFormSd` a cada lado de 1 y `{p}` es la distancia a 1 en tanto por ciento, sin decimales. 4-i: el `src` de cada frase del cruce y de las Y, y `data.id` en las de `src` `engine` (§4.6). 4-j: S0b, la frase de la etapa sin sucesos guardados (§4.3 y §15). 4-k: `watchKm` se baja al km entero y no es menor que 0 (§4.6).

## 5. La regla de cuándo entra un cambio

### 5.1 Las clases y su criterio

El encargo pedía pesar tres familias de regla. **En cualquier momento**: es lo que hubo, 26 números en veinte días (mapa 03 §3.2), y cuesta que lo que vale un atributo o una orden cambie con una vuelta a medias. **Solo en el cambio de temporada**: son cuatro ventanas al año y hasta 75 días reales de espera entre una y la siguiente, y cuesta que un defecto a la vista siga corriendo todo ese tiempo; siete de los nueve arreglos de esa serie nacieron de algo que el dueño vio en una carrera de producción (mapa 03 §3.2). **Por clases**, que es la que eligió el dueño (D-00b): el arreglo entra cuando está y lo demás espera a la ventana, y cuesta un criterio que diga qué es cada cosa y que se pueda comprobar. La clase se escribe en `cls` (D-36) y sale de tres preguntas de sí o no, en este orden, que la plantilla del PR hace y `rule.test.ts` repite sobre casos de verdad (bajo la tabla). Antes de las tres va una que no es del motor: lo que cambia datos guardados del mundo o sus reglas de creación sin subir la versión es `world`.

| Clase | Criterio | Cuándo entra, con el mundo abierto | Nota | Ejemplos de verdad (mapa 03 §3.2 y §3.3) |
| --- | --- | --- | --- | --- |
| `fix` | cambia algún resultado, y `contradicts` cita el texto escrito antes del cambio que el motor incumplía | cuando está lista | sí, con el cambio; si toca hojas guardadas, antes (§5.4) | v71 (un pinchazo yendo solo en cabeza costaba 139 s), v72, v75, v77, v79, v83, v84, v86 y v91 |
| `season` | todo lo demás que cambia un resultado: lo que vale un atributo o una orden, una mecánica nueva, una recalibración, los recorridos | solo en la ventana entre temporadas (§5.3) | sí, anunciada antes (§5.4) | v66 a v70, v74, v78, v81 (cinco capas de una vez), v82 y v87 a v89 |
| `telling` | no cambia ningún resultado y cambia lo que se emite o se enseña del corredor | cuando está lista | solo si una pantalla lo enseña | v73 y v85 |
| `world` | cambia datos guardados del mundo o sus reglas de creación sin subir la versión: una migración, un guion, un reinicio | como una `season` si cambia algo que corre; si no, cuando está lista (D-43) | sí; la del reinicio, 7 días reales antes (DD-13) | la migración 0043, que solo tocó bots; el reinicio; el cambio ya anunciado de los bots de cinco estrellas |
| `silent` | no cambia ningún resultado y ninguna pantalla enseña nada distinto; `identity` dice con qué se midió | cuando está lista | no | v76, v80 y `533af5f` |

1. ¿Cambia el resultado de alguna etapa? Se mide con las cuatro huellas selladas del banco (`packages/engine/src/stage/attribution.test.ts` l. 550 a 574) y con los bancos que el PR ya corre por tocar el motor, y `identity` dice cuáles y con qué orden. Si no cambia: `silent`, cuando ninguna pantalla enseña nada distinto, o `telling`, cuando cambia lo que se emite o se enseña del corredor.
2. Cambia alguno. ¿Cita el PR en `contradicts` el texto, escrito antes del cambio, que el motor incumplía, y trae el test que fallaba? Si sí, `fix`. Vale como texto una pantalla, una regla de `SPEC.md` o de `docs/`, un invariante con test, una cuenta física (un reloj no se regala) o una decisión fechada del dueño que lo declara defecto. No vale una banda de `packages/engine/src/sim/targets.ts`: ajustar a una banda es calibrar (O-20).
3. Todo lo demás que cambia un resultado: `season`.

### 5.2 El cambio que no cae en ninguna clase y el que cae en dos

Es el caso normal y no el raro: con las dos clases de la frase del dueño, doce de las veintiséis versiones no caían en ninguna y tres caían en las dos (mapa 03 §3.2; D-37). **Ninguna** ya no puede pasar, porque la pregunta 3 es «todo lo demás». Las doce caen así: las cinco que cambian cómo corre el pelotón (v67, v68, v78, v81 y v82) y las tres de recorridos (v87, v88 y v89) son `season`; las dos de relato (v73 y v85), `telling`; y las dos dormidas (v76 y v80), `silent`, y es `season` el cambio que las despierte, que será otra subida (X-19).

**Dos** (v72, v90 y v91), con tres reglas. Primera: un número, una clase. Si el cambio se puede partir, se parte en dos PR y dos números: la v90 habría sido una `season` (el maillot, del 4 % en diez atributos al 1,5 % en uno) y una `fix` (el grupo descolgado que volvía con 22 s de regalo). Segunda: si no se puede partir, manda la clase más lenta. Tercera, para el arreglo que cambia lo que hace una orden (v72 y v91): es `fix` solo si `contradicts` cita el texto de pantalla que ya prometía lo que el motor pasa a hacer, o la decisión fechada del dueño; lleva `touches` no vacío y `canDo`; si no, es `season`. La v91 lo cumple: la pantalla dice `Conservative — saves energy and only reacts.` (`apps/web/src/domain/labels.ts` l. 67). Que esos arreglos esperen es DD-03. En la duda entre `fix` y `season`, `season`. `rule.test.ts` lleva las 26 versiones como tabla de casos (I-26); la clase de cada una es juicio de incremental §3.1 sobre la tabla de mapa 03 §3.2, no una medida:

| Clase | Versiones | Cuántas |
| --- | --- | --- |
| `fix` | v71, v72, v75, v77, v79, v83, v84, v86 y v91 | 9 |
| `season` | v66, v67, v68, v69, v70, v74, v78, v81, v82, v87, v88 y v89 | 12 |
| partida en una `season` y una `fix` | v90 | 1 |
| `telling` | v73 y v85 | 2 |
| `silent` | v76 y v80 | 2 |

### 5.3 Qué es «entrar», la ventana y los dos tiempos

**Entrar es desplegar** (D-38). Un cambio entra con el primer tick que corre el proceso nuevo, y desde ahí cada etapa guarda su versión en `stage_snapshots.engine_version`: «desde cuándo» es un dato de cada etapa, no una fecha que alguien apunta (§6). **Entrar en el cambio de temporada es desplegar dentro de la ventana.** No hace falta que el motor sepa correr con dos versiones: basta con no fusionar fuera de ella. El precio, dicho: una rama `season` espera sin fusionar hasta 75 días reales y repite sus bancos contra el `main` de ese día.

**La ventana** va del día 308 de una temporada al día 7 de la siguiente, contando los días desde 0 como mapa 01 §7: la última etapa del calendario es del día 307 y la primera carrera sale el día 8. Son 64 días de juego, 16 reales, sin ninguna carrera. La pantalla cuenta desde 1 (`seasonPosition`, `packages/shared/src/time.ts` l. 61 a 70), y en su cuenta va del día 309 al día 8. No se teclea (I-35): la calcula `seasonWindow`, pura y en `rule.ts`, del calendario que le pasa quien puede importar el motor (`calendarForSeason`, `packages/engine/src/index.ts` l. 100 a 113), que son el test de `apps/api` y el guion `scripts/engine-window.mjs`; y un test fija los dos números de hoy en las dos cuentas (§11). En producción, la de hoy va del 18 de diciembre de 2026 a las 07:18:31 UTC al 3 de enero de 2027 a la misma hora (mapa 01 §7), y la siguiente, del 19 de marzo al 4 de abril de 2027 (calculada por incremental §5.2, suponiendo que el tick no se para).

**Los dos tiempos** (D-39). `ENGINE_ENTRY_RULE`, en `packages/shared/src/engineNotes/rule.ts`, vale `'test'` u `'open'`. En `'test'`, que es hoy (D-00a), todo entra cuando está listo, y el candado pide igual la entrada, su clase y su nota: lo que no se exige son las fechas ni la ventana. El hecho que los separa es un commit: el PR del reinicio de apertura pone la constante en `'open'`, por orden del dueño, y publica una nota `world` que lo dice. Si los probadores llegan antes o no hay más reinicio, la constante se quedaría en `'test'` y la regla no regiría nunca (O-42): qué otro hecho abre entonces el mundo es DD-01.

### 5.4 La antelación, una vuelta a medias, la urgencia y la excepción

| Caso, con el mundo abierto | Regla | Constante |
| --- | --- | --- |
| una `season` | la nota se fusiona como `announced`, sin el código, antes de que el cambio entre | `ENGINE_NOTICE_GAME_DAYS`: 28 días de juego, 7 reales (DD-02) |
| una `fix` con `touches` que casa con hojas guardadas | igual, para que quien tiene hojas escritas las cambie | `ENGINE_TOUCH_NOTICE_GAME_DAYS`: 4 días de juego, 1 real (DD-03) |
| una `fix` sin `touches` | ninguna: la nota sale con el cambio | ninguna |

**Una vuelta a medias** (D-41). Una `season` nunca la pilla, por construcción. Una `fix` entra aunque haya una vuelta a medias, y no espera nunca a un día sin vueltas (X-17, O-08): esa espera sería de 6 días de juego en la mediana, de 33 en el percentil 90 y de 47 como máximo (11,75 días reales; medido por el juez de cobertura), con el defecto corriendo en esa misma vuelta. Lo que protege al jugador: cada `Debrief` dice con qué versión corrió su etapa, y una versión nueva cambia también los sorteos de las etapas siguientes, porque la semilla de una etapa incluye la versión; lo dicen la regla de base `base-version-seed` (§3.7) y el texto de `/engine` (§5.6; H-08).

**La urgencia y la excepción** (D-42). La urgencia no tiene vía propia: si el tick no corre o un resultado es imposible (un tiempo negativo, un corredor en dos grupos), es `fix` y entra ya; la entrada del registro son minutos y el candado no se salta. Una `season` que no puede esperar solo entra con `override`: la decisión del dueño, con fecha y motivo, que se pinta en la nota (nota) como `Changed mid-season by decision of the game's owner: {reason}`, con la antelación corta. Una excepción escrita y a la vista cuesta más que una regla con agujeros, y de eso se trata.

A quien un cambio perjudica no se le compensa, y no se recalcula ninguna etapa corrida: es DD-11.

### 5.5 Quién decide la clase, y lo que un test comprueba y lo que no

Propone la clase quien hace el PR, en el propio PR, y decide quien fusiona. Con el mundo abierto, toda `season`, toda `world`, toda `fix` con `touches` y toda `override` esperan el sí del dueño (DD-12).

Con la regla en `'open'`, `noteProblems` comprueba (D-45): que una `season` en vigor tiene `entersSeason` y, o respetó su antelación, o lleva `override`; que una `fix` tiene `contradicts` y, con `touches`, `canDo`; y que ninguna `season` queda anunciada para una temporada ya empezada. Las fechas `announcedOn` y `mergedOn` siguen en la entrada solo para pintarse (O-13): la ventana y la antelación de una `season` las comprueba L5 (§3.4) con hechos, el día de juego leído de `GET /health` de producción (`apps/api/src/routes/health.ts` l. 24 a 41; X-15, O-29, I-12) y la fecha del commit de `main` que añadió la entrada como `announced`.

Lo que ningún test comprueba, dicho. El juicio de las tres preguntas: el test repite los 26 casos, no juzga el PR siguiente. La antelación de una `fix` con `touches`: si casa con hojas guardadas solo se sabe en producción, y la da el dueño con su sí. Y que el despliegue cayó en la ventana, porque el job mira el PR y el cambio entra al desplegar (H-04): eso se audita a toro pasado y solo, en la propia página (§6), y que un CI en rojo impida fusionar es DD-14.

### 5.6 Dónde vive la regla, y sus textos

En siete sitios, cada uno con lo suyo (D-44): `docs/transparencia.md` (el porqué); `engineNotes/rule.ts` (lo comprobable); `.github/pull_request_template.md` (la línea `Player note:` y las tres preguntas, junto a la casilla de l. 25; I-29); una línea de `Claude.md`, junto a la de l. 13; la página `/engine`, que se la dice al jugador; un párrafo de `How to play` (I-31, H-16); y una frase de `Terms`, que E5 propone y E4 coloca. Sustituye a la única regla escrita antes, `MVP.md` l. 180 («parches semanales que solo tocan constantes y UI»), que choca con la del dueño (mapa 03 §4; O-25; §15). Los textos, enteros (pantalla):

- `/engine`, mundo de pruebas: `This is a test world. The race engine can change at any time. Every change that can affect a result is listed below the day it goes live.`
- `/engine`, mundo abierto: `Fixes go live when they are ready and are listed below. A fix makes the engine do what the game already says it does. A fix can go live in the middle of a stage race: from that stage on, the race is ridden by the new version. Everything else that changes how a stage is raced waits for the break between seasons and is announced here at least 7 days before. If a change of that kind ever has to go live mid-season, it says so here, with the reason.`
- `Terms` (propuesta a E4): `The race engine changes over time. Every change that can affect a result is listed on the Race engine page. While the game is in testing, the world can be reset; a reset is announced on that page first.`
- `How to play`, párrafo `The race engine`: `Every stage is ridden by the race engine: the part of the game that takes each rider's attributes, form and orders and decides what happens on the road. The engine has a version number. When it changes, the change is listed on the Race engine page, with what you will notice and what you can do. After a stage, your debrief tells you where the stage went for your rider and which engine version raced it.`

Mientras E4 no coloque la frase, `Terms` sigue sin avisar de que el motor cambia, y la regla la dice solo `/engine`.

---

**Injertos aplicados.** I-12 (§5.5), I-26 (§5.2, §5.4 y §5.5), I-29 (§5.6), I-31 (§5.6), I-35 (§5.3).
**Objeciones resueltas.** O-08 (§5.4), O-13 (§5.5), O-20 (§5.1), O-25 (§5.6), O-29 (§5.5), O-42 (§5.3).
**Huecos rellenados.** H-04 (§5.5), H-08 (§5.4), H-14 (§5.1), H-16 (§5.6).
**Decisiones de esta sección.** 5-a: la ventana se escribe en las dos cuentas, del día 308 al 7 contando desde 0 y del 309 al 8 en la de la pantalla, y el test fija las dos. 5-b: la antelación de una `fix` con `touches` no la comprueba ningún test, porque las hojas guardadas solo están en producción: la da el dueño con su sí (DD-12). 5-c: la tabla de las 26 versiones lleva la v90 en fila propia, como partida, y no cuenta ni entre las `fix` ni entre las `season`.

## 6. Cómo encajan las tres

El registro es el eje: una entrada lleva la clase (la regla), `touches` (las palancas) y los textos (la nota), y las otras dos piezas lo leen. Lo que las ata a las etapas es `stage_snapshots.engine_version`, que cada etapa guarda al correr: nadie apunta nada a mano y el diseño base no escribe nada en el servidor.

1. **De la explicación a las notas.** El bloque `Engine` del `Debrief` dice X7 (frase): `Raced on engine v{n}, the current version.` o `Raced on engine v{n}. The engine is now v{m}: {k} changes since then, {j} of them touching the orders you used.` Lo calcula la web con `engine.raced`, `engine.current` y el registro, que va en su paquete: `k` son las notas publicadas con `engine` mayor que `n`, y `j`, las de esas cuyo `touches` casa con la orden que corrió, con la regla de casar de §3.5. Las notas sin `engine` no cuentan. Cada una de las `j` se pinta además en su fila del cruce: `Changed since this stage: {title}`, con enlace a `/engine#{id}` (I-22). Y la versión de la etapa manda sobre las ayudas (D-27): una regla de base solo se enseña como suya a la etapa cuya versión cae entre su `engine` y su `until`; si no, la fila va en `unknown` con X8: `This is how the engine races today (v{m}). This stage was raced on v{n}.`
2. **De las notas a las etapas.** «Desde cuándo» no lo apunta nadie (D-14, X-08, O-16). Toda nota publicada enseña su fecha real, `Live since {date}.`, y con sesión añade la primera etapa que ese jugador conoce corrida con esa versión, con su día de juego, que da `GET /api/engine/seen` a su horizonte (§3.5 y §8.1). La misma ruta da las hojas guardadas para etapas sin correr que casan con `touches`, y la nota las enseña en `Your saved orders` (D-16, I-30). No hay línea de corte de versión por carrera (H-05): ninguna ruta la sirve, y pintarla en una ruta `safe` cambiaría al correr una etapa velada; cada `Debrief` dice su versión, y `engine/seen` da, por versión, cuántas etapas conocidas corrieron con ella y cuál fue la primera.
3. **De la regla a las dos.** Una nota `announced` sale en `/engine` bajo `Coming with Season {n}` y no toca ninguna explicación hasta que entra. Cuando entra, el mismo PR sustituye las reglas de base que contradice: la vieja gana `until` y la nueva nace con su `engine`, así que a una etapa corrida antes nunca se le enseña una regla posterior como si fuera la suya (§4.4).
4. **La regla se audita sola** (D-45, I-26). Lo que ningún test puede comprobar, que el despliegue cayó en la ventana (§5.5), queda a la vista en la propia página: una nota `season` dice su temporada y, con sesión, la primera etapa conocida con su versión dice la suya. Si la nota dice `Season 2` y esa etapa es de la temporada 1, `/engine` enseña las dos cosas juntas y nadie tiene que acordarse de comprobarlo. Es una auditoría a toro pasado: enseña que la regla se rompió, no lo impide. El día de juego con que L5 vigila antes sale de `GET /health` (X-15).

---

**Injertos aplicados.** I-22 (punto 1), I-26 (punto 4), I-30 (punto 2).
**Objeciones resueltas.** O-16 (punto 2).
**Huecos rellenados.** H-05 (punto 2).
**Decisiones de esta sección.** 6-a: `k` cuenta solo notas publicadas con `engine`; las `silent` y las notas sin versión no cuentan. 6-b: una nota `season` en vigor enseña su temporada junto al rótulo de clase, que es lo que hace visible la auditoría del punto 4.

## 7. Datos y migraciones

**El diseño base no migra nada** (D-02): ninguna tabla, ninguna columna y ninguna migración en los PR 1 a 10. La última de hoy es `packages/db/drizzle/0058_avisos.sql`. Se lee lo que ya está, más el registro, que es código. Lo que se lee, y por qué no hace falta otra cosa (las líneas son de `packages/db/src/schema.ts`):

| Tabla o columna | Qué es para E5 | Por qué no hace falta otra cosa |
| --- | --- | --- |
| `stage_snapshots.engine_version` (l. 903) | la versión con que corrió cada etapa; de ella salen `engine.raced` y `engine/seen` | el «desde» de una nota ya está guardado etapa a etapa: una tabla `note_days` sería una migración y una escritura en la transacción del día para el mismo dato (X-08) |
| `stage_snapshots.input` (l. 904) | la entrada congelada (de 102 a 121 KB): de ella se lee, con una consulta `jsonb`, la orden que corrió su corredor | la orden está entera y su origen sale de su forma (§4.4): la columna `orders_from` sobra (I-14, O-30) |
| `stage_snapshots`, sucesos y `seed` (l. 908 y l. 902) | los sucesos de la etapa, de los que salen el acta y las frases S; la semilla no se enseña | lo que el motor emitió ya está congelado; volver a simular con el motor de hoy lo que falta es lo que se retira (§8.4) |
| `stage_results` | su fila y la del primero (R1); `puntosVolante`, `puntosMontana` y `bonificacionS` (P7; l. 822 a 824) | el puesto, el hueco y los puntos ya son filas; quien no acaba no tiene fila, y eso también es un dato (§4.5) |
| `stage_timelines` | la línea: grupos y relojes por bloque, percances, `out`, `finish.arrivals`, `finish.sprint` y `tt` | el punto de giro, el hilo y `watchKm` se calculan de ella al leer, en decenas de ms (§4.8) |
| `rider_daily_log.activity` (l. 1302) | `carrera:<raceId>:e<stageDay>`: de ahí sale la lista de etapas que su corredor empezó | es la única lista que incluye a quien no acabó (§4.1) |
| `rider_daily_log.parte` (l. 1311) | el parte: `ataques`, `saltos`, `cerillos`, `kmAlFrente`, `kmEnFuga`, `descuelgueKm`, `kmDescolgado`, `pajaraKm`, `reservaGastadaS` y `gasto` | las P solo dicen lo que el parte apunta; lo que no apunta se dice que no se guarda |
| `stage_orders` | la hoja; sus once columnas que no son clave son las once palancas (`LEVERS`) | las hojas afectadas por una nota se leen de ella al preguntar (§3.5) |
| `rider_daily_log.why` | NUEVA, y solo en el PR 11: `jsonb` anulable con `legs` y `cita` (§4.7) | es lo único que lo guardado no da, y por eso va en su PR, con su prueba de identidad |
| `notice_log.kind` (l. 1478) | es `text`: admite `engine_change` sin migración, en el PR 10 | el aviso del navegador usa el catálogo y el registro de envíos de E4 |
| `note_days`, `users.notes_seen` y `rider_daily_log.orders_from` | de jugador (su migración 0059; jugador §7): NO entran | D-14, D-15 y D-26: cada una guardaba algo que ya se deduce de lo anterior, o que vive en el aparato |

**Lo único que se escribe**, y dónde (D-15, X-18): «nota vista» es por aparato y va en `localStorage`, clave `cs.engine.seen`, con la lista de `id` vistos. Su precio, dicho (O-24): el `Notice` de la portada reaparece en un aparato nuevo, y quien no abre la portada no se entera hasta que el PR 10 traiga el aviso del navegador (D-17). La alternativa por cuenta, con su columna y su migración, es DD-05.

**Qué se congela al correr y qué se calcula al leer** (D-33). Al correr no se congela nada nuevo en el diseño base. Todo el `Debrief` se calcula al leer, de cuatro tablas ya congeladas, y no se guarda: si se corrige una plantilla o una regla, se corrige para todas las etapas a la vez. Con el PR 11 se congela `why` al correr y nunca se calcula al leer (I-06); su migración, `00NN_daily_log_why.sql`, añade la columna anulable y sin valor por defecto, generada con drizzle-kit, y `NN` es el primer número libre ese día (hoy sería el 59). Mientras ese PR falta no hay columna, y el `Debrief` dice que el dato no se guarda (§4.7). **Qué sobrevive a un reinicio del mundo**: las notas sí, porque son código y no datos del mundo. Las explicaciones no: desaparecen con sus etapas, y hasta entonces siguen saliendo las de cualquier etapa cuyas cuatro tablas sigan guardadas.

---

**Injertos aplicados.** I-06 (la columna del PR 11 y qué se congela), I-14 (la fila de `stage_snapshots.input`).
**Objeciones resueltas.** O-24 (lo único que se escribe), O-30 (la fila de `stage_snapshots.input` y la última de la tabla).
**Huecos rellenados.** Ninguno asignado.
**Decisiones de esta sección.** 7-a: la migración del PR 11 se genera con drizzle-kit, como manda `Claude.md` l. 14, y es aditiva.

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

## 9. Las pantallas

Dos pantallas nuevas y seis retoques (D-48). Qué preguntas contestan es de E5; dónde cuelgan en los menús, de E6 (§14). En los dibujos, los nombres y las cifras son de ejemplo, cada renglón es una fila de la pantalla (los largos parten a 360 px) y `↳` marca el recibo, que en pantalla es el renglón pequeño bajo su frase (§4.6).

### 9.1 `Debrief`

```text
(pantalla) /me/races/race-france:s0/stages/4/debrief, a 360 px, sin el PR 9
Debrief                                      Open stage
Race France · Stage 4 · Albi → Montauban
─ Result ───────────────────────────────────────────
47th of 174, 2:31 behind L. Okoro.  ↳ Result · Watch from km 180
L. Okoro wins the bunch sprint.  ↳ Stage log · Watch from km 180
─ Where the stage went ─────────────────────────────
You were in L. Okoro's group until km 143. There you dropped out of it, into a group of 22; his group was 61 riders.  ↳ Stage timeline · Watch from km 141
Ten kilometres later you were 1:04 behind him.  ↳ Stage timeline · Watch from km 151
It was on Col du Faron, 6.2 km after its foot and 3.1 km from the top.  ↳ Stage profile · Watch from km 141
You had run empty at km 139, 4 km before.  ↳ Effort log · Watch from km 137
Watch opens where the head of the race was, 2 km before each moment, so its kilometre can differ from yours.
─ Where you were ──────────────────── Stage timeline
Turning point · km 143                Watch from km 141
  With the stage winner · Leading the race · Group of 83
Col du Faron (Cat. 3)                 Watch from km 144
  0:42 behind the stage winner · Group of 22
20 km to go                           Watch from km 161
  1:20 behind the stage winner · Group of 31
Finish                                Watch from km 180
  2:31 behind the stage winner · Group of 31
─ What you did ─────────────────────────────────────
You jumped across to a move at km 38.  ↳ Stage log · Watch from km 36
Your move was brought back at km 44.  ↳ Stage log · Watch from km 42
Km 143 · the turning point  ↳ Stage timeline · Watch from km 141
You last lost the biggest group on the road at km 143 and rode 39 km behind it. The biggest group is not always the winner's.  ↳ Effort log · Watch from km 141
You started 0 moves, jumped across to 1 and burned 2 matches.  ↳ Effort log · whole stage
You rode 148 s above your threshold.  ↳ Effort log · whole stage
Show the breakdown
─ Your orders on the road ──────────────────────────
These are the orders saved on your Race orders page.
What we do with a breakaway · Always chase    [Not read]  (i)
  Not read by the engine (v91). Who chases is decided by each team's plan for the day.  ↳ Race engine
What I ride for · Win the stage               [Acted]  (i)
  "Win the stage" set Effort to All-in.  ↳ Your orders
Show all 11 orders                          Race orders
─ Engine ───────────────────────────────────────────
Raced on engine v91, the current version.
```

La cabecera es un `PageHeader` (`apps/web/src/components/ui/PageHeader.tsx` l. 16 a 21): la vuelta a `My races`, el título `Debrief` (D-03, O-18; el nombre es DD-07) y, en su línea de estado, la etapa citada entera, `{race} · Stage {n} · {from} → {to}`, o sin la flecha si la etapa no tiene ciudades (D-49, O-17, O-41). Con el PR 9 cada recibo con `Watch from km` es un enlace y `Open stage` no sale; sin él es texto, y `Open stage` solo sale en una etapa de la temporada en curso (§4.6). Un recibo enseña un solo km (D-30, O-39). La frase de `Watch` va una vez: al pie de `Where the stage went` si alguna de sus frases lleva `watchKm` y, si no, al pie del primer bloque que tenga alguna. Los seis bloques van en su orden (D-20). `What you did` lista todos sus sucesos, con su km, y después el parte (I-28, O-15), y toda plantilla va en segunda persona (I-23). El hilo sustituye a la foto en cifras (D-22, I-27, O-23): cada fila son dos renglones, el punto con su `Watch from km {w}` a la derecha y, debajo, el hueco, `Leading the race` si toca y el tamaño de su grupo; el rótulo de su `src` va una vez, en la cabecera del bloque. En el cruce (D-25) van primero las filas `Acted`, `Not read` y las que tienen una nota posterior, y las otras nueve tras `Show all 11 orders` (un `ShowAllRows`). El estado es un `Chip` con uno de cinco rótulos: `Acted`, `Nothing recorded`, `Not read`, `Not in play` y `Unknown`. `(i)` es un `InfoButton` que abre en el sitio la regla de base de esa palanca (I-21). Una fila que una nota posterior toca añade `Changed since this stage: {title}`, con enlace a `/engine#{id}` (I-22); aquí no sale, porque la etapa corrió con la versión de hoy. El bloque acaba en `Race orders`, a `/me/orders` (H-10): la página no aconseja.

### 9.2 `Race engine`

```text
(pantalla) /engine, a 360 px, con sesión: la pestaña What changed
Race engine
Version 91
The race engine rides every stage: it takes each rider's attributes, form and orders and decides what happens on the road. This page lists every change to it and how it races today.
[ What changed ]    How it races today
─ How the engine changes ───────────────────────────
This is a test world. The race engine can change at any time. Every change that can affect a result is listed below the day it goes live.
─ Coming with Season 2 ─────────────────────────────
{title}                                [Season change]
{what}   What you will notice  {notice}   What you can do  {canDo}   Orders it touches: {levers}
─ 2 Oct 2026 · v91 ──────────────────────────── [Fix]
A stage hunter told to ride conservatively now waits
The Conservative mentality barely slowed a stage hunter down: in our test stages he attacked or jumped 21 times, against 24 for a Super-aggressive one. That is not what Conservative means. He now saves himself outside his own moment: the point you set in "When I go", if you set one, or the fight for the overall classification if he is in it. In the same test he now attacks or jumps 7 times, against 26.
What you will notice  With Role: Stage hunter and Mentality: Conservative your rider starts and follows far fewer moves, and burns fewer matches. No other role is affected.
What you can do  If you want a stage hunter who goes with the moves, set Mentality to Aggressive. When you pick Stage hunter while Mentality is still Conservative, the orders screen switches it to Aggressive for you, and you can change it back.
Orders it touches: Role, Mentality
Live since 2 Oct 2026. First stage you have seen with it: Race France · Stage 1 · Lille → Amiens (Day 3 · Season 1).
Your saved orders
This change touches 1 of your saved orders:
Race France · Stage 9 · Nîmes → Gap             Review orders
(pantalla) la pestaña How it races today
What the engine does with each of your orders, in version 91. Every rule here is checked against the engine's code each time the version changes.
─ What we do with a breakaway ──────────────────────
"What we do with a breakaway" is not read by the engine. Who chases is decided by each team's plan for the day.
─ Teams I will not work with ───────────────────────
"Teams I will not work with" acts whenever a rider of one of those teams is in your rider's group, whichever group it is. There it changes how willing your rider is to take turns on the front.
```

La página es pública y no tiene ruta de API: el registro va en el paquete de la web, y `Version {n}` es `engineVersion` de `GET /health`, el número que ya enseña `System status`. Abre diciendo qué es el motor (H-16). `How the engine changes` lleva el texto de la regla que toca según `ENGINE_ENTRY_RULE` (D-44; los dos, en §5.6). `Coming with Season {n}` solo sale si hay notas `announced`, con un panel por temporada de entrada; el registro nace sin ninguna, y por eso se dibuja con los campos entre llaves. Debajo van las notas en vigor, de la más reciente a la más antigua por `mergedOn` y enteras: la cabecera con la fecha, `v{n}` si la nota tiene versión y el `Chip` de su clase (`Fix`, `Season change`, `How it is told` o `World`; una `silent` no se publica), el título, `what` y sus campos, cada uno con su rótulo encima: `What you will notice`, `What you can do` si hay `canDo` y `Orders it touches: {levers}`, con las etiquetas de la pantalla de órdenes, si `touches` nombra alguna palanca. Bajo la dibujada siguen igual las otras dos de §3.6. Una nota con `override` añade `Changed mid-season by decision of the game's owner: {reason}`. Cada nota y cada regla es un ancla, `/engine#{id}`. Con sesión y desde el PR 6, `GET /api/engine/seen` añade dos cosas (§8.1). Tras `Live since {date}.`, en las notas con versión, la primera etapa que ese jugador conoce corrida con ella, citada entera y con su día (D-14, O-41), o `No stage you have seen has been raced with it yet.` Y en una `fix` o una `season` con `touches`, el bloque `Your saved orders` (D-16, I-30): las hojas que casan, cada una citada entera, con `Review orders`, a `/me/orders`; «sin correr» lo decide el calendario (O-38) y, si no casa ninguna, el bloque no sale. Sin sesión, antes del PR 6 o si la ruta falla, la nota acaba en `Live since {date}.` La segunda pestaña lista las reglas de base en vigor (las que no tienen `until`), cada una con su texto entero de §3.7 bajo el título de su grupo, que sale de `touches`: las etiquetas de la pantalla de órdenes en su orden (`Role`, `Mentality`, `Effort`, `When I go`, `Points-jersey sprints`, `Mountain (KOM) points`, `What we do with a breakaway`, `Teams I will not work with` y `What I ride for`) y después `Legs` (`legs`), `Mishaps` (`luck`), `Energy` (`energy`), `At the finish` (`sprint`), `Time trial` (`timeTrial`), `Effort log` (`data`) y `Engine version` (`seed`). Una regla que toca dos sale bajo las dos: son dieciséis grupos y veinte apariciones de las diecisiete reglas, y el dibujo enseña el séptimo y el octavo.

### 9.3 Los seis retoques

1. **La portada del jugador** (PR 6): un `Notice` `info` entre `WelcomeBack` y `NoticeAsk` (`apps/web/src/pages/Home.tsx` l. 442 a 445), con el título `Race engine updated: {title}` para una nota en vigor o `Coming with Season {n}: {title}` para una anunciada, la acción `Read the note`, a `/engine#{id}`, y `Dismiss`. Cuándo sale, en §3.8. Las dos acciones apuntan ese `id` en `cs.engine.seen`, y abrir `/engine`, los de todas las notas que enseña.
2. **El pie de toda página** (PR 2): `Race engine`, a `/engine`, detrás de `How to play` y con sus 44 px (`apps/web/src/App.tsx` l. 520 a 537).
3. **`System status`**, en la portada de quien no ha entrado (PR 2): el valor de la fila `Engine version` (`Home.tsx` l. 76) pasa a ser un `TextLink` a `/engine`.
4. **`Your last race`**, el panel de la ficha (`apps/web/src/components/LastRaceReport.tsx`), y **`Last race`**, la tarjeta de la portada (`Home.tsx` l. 265 a 307), que leen la misma respuesta. En el PR 1 los dos pierden el veredicto (`raceVerdict`, `apps/web/src/domain/narration.ts` l. 16 a 28; lo pintan l. 60 del panel y l. 303 de la portada), y el panel, además, `How the stage unfolded` y la frase `You rode in the bunch without a decisive move.` (l. 125): sin momentos, `What happened to you` no sale. Y gana `Result`. Del PR 3 al 5 el panel pinta los bloques que ya existen, con `DebriefBlocks` (la lista de momentos de hoy dura hasta el 3 y `Your orders` hasta el 4), y la tarjeta lleva la primera frase de `Where the stage went` donde iba el veredicto. Desde el PR 5 el panel se queda en `Result`, esa frase, sin recibos, y `Full debrief`, que también gana la tarjeta: es la entrada de 1 toque desde la portada (I-32). Con la etapa velada no cambia nada: `Ready to watch`, como hoy.
5. **`Races you have ridden`**, en `My races` (PR 5; 3 toques): cada etapa gana el enlace `Debrief` junto a `Stage {n} of {count}`. La tabla es `RaceResultsTable` (`apps/web/src/components/RaceResultsTable.tsx` l. 39 a 52), que también pinta la ficha de cualquier corredor (`apps/web/src/pages/RiderProfile.tsx` l. 528): el enlace sale solo con la propiedad nueva `debrief`, que pone `My races` (`apps/web/src/pages/MyRaces.tsx` l. 453). La URL sale de `raceId`, `season` y `stageDay`, que la fila ya lleva.
6. **`Where the energy went`**, en la ficha (PR 5; 2 toques): el título de cada día de carrera (`apps/web/src/components/RaceEffortLog.tsx` l. 116) pasa a ser un enlace a su `Debrief`, con el `raceKey` que gana esa fila (§8.1). Es la única entrada a una etapa que no se acabó.
7. Y, fuera de los seis, **`How to play`** (PR 7): gana el párrafo `The race engine`, entero en §5.6 (I-31, H-16), y pierde las dos frases de §15.

### 9.4 Los estados

| Estado | Dónde | (pantalla) Qué se ve |
| --- | --- | --- |
| Cargando, o error | `Debrief` | `QueryView` con la etiqueta `this debrief`: su esqueleto y, con un fallo, `ErrorState` con `Couldn't load this debrief` y `Try again` (`apps/web/src/components/ui/ErrorState.tsx` l. 44). `/engine` no espera a nada: se pinta con el registro, y lo de `engine/seen` llega después o no llega |
| Quien no ha corrido todavía | la ficha propia, donde iría `Your last race` | `Notice` `info`: `No debriefs yet` y `Your first debrief appears after your first race.` La tarjeta de la portada no sale, como hoy |
| La puerta, `not_seen` | `Debrief` | la cabecera sin línea de estado y un `Notice` `info`: `Watch this stage first`, `A debrief gives the result away. Watch the stage, or reveal it, and come back.` y la acción `Watch stage`, a la pestaña `Watch` de esa etapa. Nada de la etapa (I-09) |
| La puerta, `previous_unseen` | `Debrief` | lo mismo con el título `Watch stage {n} first`, y la acción lleva a la etapa `n`, la primera sin ver |
| Etapa sin correr | `Debrief` | `Notice` `info`: `No debrief here`, `This stage has not been raced yet.` y el enlace `My races` |
| Etapa que su corredor no empezó, o que no existe (404) | `Debrief` | lo mismo, con `Your rider did not start this stage.` |
| Sin línea | `Debrief` | X5 abre `Where the stage went`; no hay `Where you were`; ningún recibo lleva `Watch from km`; lo demás, en §4.5 |
| Otra versión del motor | `Debrief` | en `Engine`, `Raced on engine v{n}. The engine is now v{m}: {k} changes since then, {j} of them touching the orders you used.`; `Changed since this stage: {title}` en las filas tocadas, y `Unknown` con X8 en las filas cuya regla no vale para esa versión |
| Crono | `Debrief` | `Where the stage went` se titula `Your time trial` y lleva X3; sin hilo; donde iría el cruce, `In a time trial the engine does not read your orders.` |
| Abandono | `Debrief` | `Result` lleva solo R2; X1 o X1b abren `Where the stage went`; el hilo acaba donde dejó la carrera |
| Fuera de control, o sin resultado | `Debrief` | X2, con las D si la línea le sigue hasta la meta, o X2b |
| Etapa ganada | `Debrief` | `Where the stage went` se titula `Where you won it` y lleva X4 |

### 9.5 Lo que se pide a E3

Nada (D-48): ni componente ni token nuevos, así que E5 no pasa por la puerta de `docs/visual.md` §5.5 (mapa 02 §9). Todo se compone con lo que ya hay en `apps/web/src/components/ui/`: `PageHeader`, `Panel`, `Notice`, `Chip`, `InfoButton`, `Disclosure`, `ShowAllRows`, `Tabs`, `TextLink`, `ActionRow`, `EmptyState`, `ErrorState` y `QueryView`. Un hilo dibujado sobre el perfil sería un componente nuevo, y por eso el hilo es una tabla.

---

**Injertos aplicados.** I-09 (§9.4), I-21 (§9.1), I-22 (§9.1), I-23 (§9.1), I-27 (§9.1), I-28 (§9.1), I-30 (§9.2), I-31 (§9.3), I-32 (§9.3).
**Objeciones resueltas.** O-15 (§9.1), O-17 (§9.1), O-18 (§9.1), O-23 (§9.1), O-38 (§9.2), O-39 (§9.1), O-41 (§9.1 y §9.2).
**Huecos rellenados.** H-10 (§9.1), H-16 (§9.2 y §9.3).
**Decisiones de esta sección.** 9-a: la tarjeta `Last race` de la portada entra en el cuarto retoque, porque pinta el mismo veredicto que el panel y es la única entrada de 1 toque. 9-b: el enlace `Debrief` de la tabla de resultados sale solo con la propiedad `debrief`, que pone `My races`. 9-c: `Open stage` va en la cabecera, y la frase de `Watch`, una vez, al pie de `Where the stage went` o del primer bloque con `watchKm`. 9-d: una fila del hilo son dos renglones, y el rótulo de su `src` va en la cabecera del bloque. 9-e: las notas en vigor van enteras y por `mergedOn`, de la más reciente a la más antigua, y `Version {n}` sale de `GET /health`. 9-f: `Read the note`, `Dismiss` y abrir `/engine` apuntan en `cs.engine.seen`. 9-g: los estados con título y cuerpo son un `Notice` `info`, porque `EmptyState` solo tiene un texto (`apps/web/src/components/ui/EmptyState.tsx` l. 14 a 18). 9-h: `No debriefs yet` sale en la ficha propia, donde iría el panel.

## 10. Constantes

Ninguna constante nueva vive en el motor (D-50): las de la regla van en `engineNotes/rule.ts`, las del registro en `engineNotes/index.ts`, las cuatro del hilo en `packages/shared/src/debrief/turning.ts` y las demás del `Debrief` en `packages/db/src/debrief.ts`. «Medido» dice quién lo midió; «estimado» es un valor razonado que nadie ha medido; «decidido» es del dueño o de la definición.

| Constante | Valor | Dónde | Por qué ese valor |
| --- | --- | --- | --- |
| `ENGINE_VERSION` | 91, no cambia | `packages/engine/src/constants.ts` l. 853 | no es de E5: se lee. Ningún PR de E5 la sube (D-00c) y el candado la compara con el registro (§3.4) |
| `ENGINE_ENTRY_RULE` | `'test'` | `packages/shared/src/engineNotes/rule.ts` | decidido: hoy el mundo es de pruebas (D-00a). Pasa a `'open'` en el PR del reinicio de apertura (§5.3; DD-01) |
| `ENGINE_NOTICE_GAME_DAYS` | 28 días de juego, 7 reales | el mismo | estimado: cubre a quien entra una vez por semana y cabe dos veces en los 16 días reales de la ventana (§5.4; DD-02) |
| `ENGINE_TOUCH_NOTICE_GAME_DAYS` | 4 días de juego, 1 real | el mismo | estimado: una vuelta de reloj para cambiar las hojas ya escritas (§5.4; DD-03) |
| `ENGINE_SOURCE_HASH` | el SHA-256, en hexadecimal, del cierre de importaciones de `packages/engine/src/index.ts` el día del PR 2 | `packages/shared/src/engineNotes/index.ts` | no se elige: lo calcula L4, y cambia en cada PR que toca el fuente del motor (§3.4) |
| `ENGINE_NOTICE_FROM` | la fecha del PR 6 | el mismo | para que las tres notas con que nace el registro no salten en la portada como nuevas (§3.8) |
| `NOTE_TITLE_MAX`, `NOTE_BODY_MAX` | 80 y 500 caracteres | el mismo | estimados: un título en dos renglones a 360 px y un cuerpo que se lee sin plegar. Valen para `title`, `what` y `notice` de una nota; medido sobre §3.6, el título más largo tiene 69 y el cuerpo más largo, 405. El texto de una regla de base no tiene tope: `base-moves` mide 620 y `base-sprint`, 606 |
| `DEBRIEF_WINDOW_KM` | `{ before: 3, after: 1 }` | `packages/db/src/debrief.ts` | la ventana de A2 alrededor del punto de giro. Es la de incremental §4.2, medida con su regla del momento; con el punto de giro de D-21 no se ha repetido, y hasta que el PR 3 la mida es un valor estimado |
| `DEBRIEF_MISHAP_BACK_KM` | 5 km | el mismo | A4. Estimado: un percance tarda en costar el grupo |
| `DEBRIEF_LATER_KM` | 10 km | el mismo | D7. Estimado: en 10 km el hueco ya está asentado |
| `DEBRIEF_ACTA_MAX` | 3 líneas | el mismo | A2. Estimado: lo que cabe a 360 px sin plegar |
| `DEBRIEF_PLACE_FRONT`, `DEBRIEF_PLACE_BACK` | 0,33 y 0,66 | el mismo | las tres variantes de D1: los tercios de `place`. Estimado |
| `WATCH_LEAD_KM` | 2 km | el mismo | lo que `watchKm` resta al km de la cabeza (I-03; §4.6). Estimado: ver venir el momento sin esperar |
| `DEBRIEF_BACK_MIN_KM` | 1 km | `packages/shared/src/debrief/turning.ts` | D9, `came_back` (§4.2): menos de 1 km con los que volvieron es el mismo corte y no otro momento. Con ese valor sale para 3 de 543 (medido por jugador §4.2) |
| `DEBRIEF_THREAD_MAX_CLIMBS` | 4 | el mismo | estimado: con las volantes, la fila de los 20 km, la meta y el punto de giro, el hilo no pasa de unas ocho filas a 360 px (I-27) |
| `DEBRIEF_THREAD_TO_GO_KM` | 20 km | el mismo | estimado. Existe para que la fila no sea un literal: su rótulo, `20 km to go`, se escribe con este valor |
| `DEBRIEF_LOSS_SHARE` | 0,5 | el mismo | decidido por la frase: `most of that time` (D8) tiene que ser verdad, al menos la mitad del hueco final (I-34) |
| `LEVERS` | las once columnas, en el orden del contrato | `packages/shared/src/contracts.ts` | el orden de las filas del cruce (§8.2). Un test las compara con las columnas de `stage_orders` (§11) |
| `STAGE.triggerWindowKm` | 2 km | `packages/engine/src/constants.ts` l. 3151 | la ventana de la cita en K8 a K11. Se lee del motor y no se copia: si el motor la cambia, la frase cambia con él |
| `ENGINE_STAGE`, campos nuevos | `dayFormSd` 0,035 · `triggerWindowKm` 2 · `triggerAppetiteBoost` 3 · `triggerAppetiteOutside` 0,15 · `tacticMinEnergyFraction` 0,25 · `breakawaySkipEnergyFraction` 0,4 · `giveUpKm` 25 · `giveUpEnergyFraction` 0,22 | `packages/shared/src/engineCopies.ts`, que ya existe (l. 19) | copias del motor (`constants.ts` l. 6215, 3151 a 3153, 4097, 4064, 4345 y 4352) para los marcadores de `base-legs`, `base-when-i-go`, `base-moves` y `base-sit-up` (§3.7) |
| `ENGINE_STAGE_NESTED`, nuevo | `ordenes.reserveThresholdShift` 0,25 · `placement.boxedEffect` 0,72 | el mismo | copias (`constants.ts` l. 6059 y 5512) para `{shift}` de `base-effort` y `{boxed}` de `base-sprint` |
| `DAYS_PER_SEASON` | 364, ya existe | `packages/shared/src/time.ts` l. 8 | la usa `seasonWindow` (§5.3) |
| `DEBRIEF_AHEAD_BLOCKS`, `DEBRIEF_PHOTO_GROUPS`, `TARGET_LAST_KM`, `RULE_CARDS_MAX` | no entran | | las dos primeras eran de la regla del momento y de la foto de incremental, que no entran (D-21, D-22); `TARGET_LAST_KM` era un umbral puesto a mano que decidía que una orden «se cumplió» (O-33); y no hay tarjetas de regla (D-20) |

Lo que la web pinta del motor entra por copia, y lo que el servidor calcula se lee (D-13, I-04). La web no puede importar `packages/engine`, así que los números de las reglas de base son copias, y `apps/api/src/engineCopies.test.ts` (l. 19 a 20) las compara con `STAGE` campo a campo: el PR 2 añade los ocho campos, el objeto `ENGINE_STAGE_NESTED` y su bucle de dos niveles. El constructor vive en `packages/db`, que ya importa el motor (`packages/db/src/raceReport.ts` l. 194), y lee sin copiar `STAGE.triggerWindowKm` y, con el PR 11, `STAGE.dayFormSd` para decidir Y1. La ventana entre temporadas tampoco es una constante: la calcula `seasonWindow` del calendario y un test fija los dos números de hoy (I-35; §5.3 y §11).

---

**Injertos aplicados.** I-03 (`WATCH_LEAD_KM`), I-04 (las copias y sus marcadores), I-27 (las constantes del hilo), I-34 (`DEBRIEF_LOSS_SHARE`), I-35 (la ventana, calculada).
**Objeciones resueltas.** O-33 (`TARGET_LAST_KM` no entra).
**Huecos rellenados.** Ninguno.
**Decisiones de esta sección.** 10-a: `NOTE_BODY_MAX` vale para las notas y no para el texto de una regla de base, porque dos de los textos de D-13 pasan de 500. 10-b: el rótulo de la fila de los 20 km se escribe con `DEBRIEF_THREAD_TO_GO_KM`. 10-c: `ENGINE_STAGE_NESTED` es un objeto nuevo con su bucle en el test de copias.

## 11. Tests

Van antes que el código de su PR (D-51; §12). «F» marca los que defienden contra la frase falsa: sin ellos, una plantilla o una regla puede decir más que su dato y pasar la suite.

| Test | Fichero | PR | Qué comprueba |
| --- | --- | --- | --- |
| El candado: L1, L3 y L4 | `apps/api/src/engineNotes.test.ts` | 2 | la versión de hoy tiene una entrada `change` (L1); `docs/balance.md` y el registro se nombran en las dos direcciones con `Nota del jugador: <id>` (L3, I-10); la huella del fuente vale `ENGINE_SOURCE_HASH` (L4; D-09). `expect(ENGINE_VERSION).toBe(91)` se queda donde está (`packages/engine/src/index.test.ts` l. 469) |
| El registro: L2 | `packages/shared/src/engineNotes/notes.test.ts` | 2 | `noteProblems(ENGINE_NOTES, ENGINE_ENTRY_RULE)` devuelve una lista vacía; cada marcador de una regla de base tiene su número (I-04); la lista de `id` publicados está sellada, para que nada publicado desaparezca |
| La regla | `packages/shared/src/engineNotes/rule.test.ts` | 7 | `noteProblems` con registros inventados, un caso por regla de §5.5 y por tiempo; las 26 versiones de la v66 a la v91 con su clase, como tabla de casos (I-26); `seasonWindow` con calendarios inventados |
| La ventana de hoy | `apps/api/src/engineNotes.test.ts` | 7 | `seasonWindow` con el calendario del motor da 308 y 7 contando desde 0, y 309 y 8 en la cuenta de la pantalla (I-35; §5.3) |
| Las copias del motor | `apps/api/src/engineCopies.test.ts`, que ya existe | 2 | cada campo nuevo de `ENGINE_STAGE` y de `ENGINE_STAGE_NESTED` vale lo que el de `STAGE` (§10) |
| Las reglas de base (F) | `apps/api/src/engineRules.test.ts` | 4 | siete casos (§3.7): `gap-reads-as-blank`, `chase-policy-identity`, `day-goal-table` (identidad con las tres metas que el motor no lee y la tabla de las cuatro que derivan; I-05), `time-trial-identity`, `sprint-front-group` y `summit-whole-race` con la sonda `onBanner`, y `seed-has-version`. Y `checkedAt` vale `ENGINE_VERSION` en las diez reglas sin test (I-04) |
| El hilo (F) | `packages/shared/src/debrief/turning.test.ts` | 3 | sobre las cinco etapas en línea congeladas: cada corredor que llega tiene una clase y solo una; las cuentas selladas, 223, 432, 45, 66 y 0, y 3 de `came_back` (D-21, I-01, I-02); tras un `dropped` o un `passed`, el reloj de su grupo es peor que el del ganador en todos los bloques siguientes; la crono no da punto de giro |
| El constructor (F) | `packages/db/src/debrief.test.ts` | 3, 4 y 5 | un caso por fila del catálogo en los dos sentidos: se da la condición y está la frase, no se da y no está; toda frase lleva `src`, y `km` si su plantilla nombra uno; `watchKm` nunca pasa de un km antes de meta; una negación solo sale de un contador (I-13); el km de D2 no sale de `descuelgueKm` |
| El cruce (F) | el mismo | 4 | una tabla de casos por palanca y estado; las columnas de `stage_orders` que no son clave, enumeradas contra `LEVERS`: falla si a una le falta su fila (I-05); los tres valores de `origin` con tres corredores en una etapa, uno con hoja, uno con órdenes automáticas y uno sin nada (D-26) |
| El invariante de la orden | `packages/db/src/stageRun.test.ts`, que ya existe | 4 | `stageOrdersFrom` (`packages/db/src/stageRun.ts` l. 213): con hoja, la orden lleva siempre `effort`; sin hoja, nunca. De eso depende `origin` (D-26) |
| Las plantillas (F) | `apps/web/src/domain/debrief/text.en.test.ts` | 3 | todo `code` tiene plantilla y al revés; ninguna contiene `because`; un texto sellado por `code` y variante, para que un cambio de redacción se vea en el diff (I-36); cada una declara si niega y de qué campo (I-13) |
| Las pantallas | `apps/web/src/pages/StageDebrief.test.tsx` y `apps/web/src/pages/Engine.test.tsx` | 5 y 2 | un test por estado de §9.4, con los textos enteros; `/engine` pinta toda entrada publicada; las reglas de `apps/web/src/components/ui/vocabulario.test.ts`, de E3 |
| El velo | `apps/api/src/spoilerRegistry.test.ts` (`TABLE`) y los canarios B1a y B1b | 5 y 6 | las dos filas nuevas; una etapa sin ver da `debrief: null` y la puerta, la empezara su corredor o no (I-09); correr una etapa velada no cambia un byte de `last-race`, de `debrief` ni de `engine/seen`, salvo `gate` (`B1B_VEIL`; §8.3) |
| El job `nota` | `.github/workflows/ci.yml` | 2 y 7 | L5: la declaración `Player note:` del PR, su `id` y la entrada nueva si cambia la huella del fuente; con la regla en `'open'`, la ventana y la antelación (§3.4) |
| La medida | `scripts/medir-debrief.mjs` | 3 | fuera de la suite: las clases y los milisegundos de punta a punta (§13) |
| La limpieza | el patrón de `apps/api/src/routes/yesterday.test.ts` | 8 | los campos retirados ya no los lee ninguna web desplegada (§8.4) |
| El enlace | los de E2 | 9 | aterriza en la décima de `firstDsAtKm` y respeta la puerta |
| El gancho | las cuatro huellas selladas (`packages/engine/src/stage/attribution.test.ts` l. 550 a 574) y los bancos | 11 | idénticos antes y después; `ENGINE_VERSION` sigue en 91 |
| Los que se re-sellan | `TABLE` y las dos tablas de §11.18; `packages/db/src/raceReport.test.ts`, `apps/web/src/components/lastRaceReport.test.tsx`, `apps/web/src/pages/Home.test.tsx` y `yesterday.test.ts`; el catálogo de avisos en el PR 10 | 1, 5, 6 y 10 | lo que el informe deja de contar y las rutas nuevas (I-36) |

**El arnés** (H-03). Las seis etapas congeladas de `apps/api/src/__fixtures__/broadcast/`, cinco en línea y una crono, guardan `acta`, `events`, `i1`, `radio`, `timeline` y `voz` (comprobado con `ls`), y ni parte, ni resultados, ni entrada con órdenes. Bastan para el hilo, que solo lee la línea y que un test de `packages/shared` ya sabe abrir (`packages/shared/src/broadcast/instant.test.ts` l. 606), y no para las frases del parte ni para el cruce. Por eso el PR 3 congela además, con `scripts/broadcast-fixtures.mjs`, un mundo de prueba con hojas de jugador que guarda parte, resultados y entrada, y una etapa de formato 2 para D1; va congelado y no corrido en el test, para que las cuentas selladas no cambien con la versión del motor. El cruce se mide sobre ese mundo antes de cerrar el PR 4: hoy no está medido con hojas de verdad.

**La identidad, sin tocar el motor** (D-13, H-15). `metasDelDia`, `kmDeLaCita`, `attackAppetite` y `reservonSeGuarda` no salen por `packages/engine/src/index.ts`, así que `engineRules.test.ts` solo usa lo que el motor exporta hoy (`simulateStage`, `STAGE`, `StageProbe` y `stageSeed`): la misma etapa pequeña, con la misma semilla, da la misma salida con la palanca y sin ella. El día que el motor empiece a leer una de esas palancas su caso se pone rojo, y la frase `Not read` no puede seguir en pie sin que alguien lo vea.

---

**Injertos aplicados.** I-01 (el hilo), I-02 (el hilo), I-04 (el registro y las reglas de base), I-05 (el cruce y `day-goal-table`), I-09 (el velo), I-10 (el candado), I-13 (el constructor y las plantillas), I-26 (la regla), I-35 (la ventana de hoy), I-36 (las plantillas y los que se re-sellan).
**Objeciones resueltas.** Ninguna.
**Huecos rellenados.** H-03 (el arnés), H-15 (la identidad).
**Decisiones de esta sección.** 11-a: una frase lleva `km` si su plantilla nombra uno; §G.14 lo pedía a toda frase de `timeline` o de `event`, y S0, K3, K31 y K32 son de esos `src` y no tienen momento. 11-b: el mundo de prueba del PR 3 va congelado, no corrido en cada test.

## 12. El plan por PR, tests primero

1. **Tests primero.** Cada PR empieza por los tests de su fila de §11 y se cierra con `pnpm typecheck && pnpm test:rapido` en verde (`package.json` l. 12 y 21).
2. **Cada PR deja el juego entero y verdadero** (D-52) y se despliega solo: ninguno depende de otro sin fusionar salvo lo que dice su columna, y lo que falta se dice en pantalla. Sin el 9, los recibos son texto; sin el 11, A0 y K15 dicen que el dato no se guarda.
3. **Del 1 al 10, nada toca `packages/engine/`**: `ENGINE_VERSION` sigue en 91 y ninguna carrera cambia (D-00c). El 11 solo observa, y lo prueba (§4.7). La única migración es la suya (§7). Los costes son días de trabajo, estimados por la síntesis y no medidos.

| PR | Qué entra | Depende de | Coste estimado | Vuelta atrás |
| --- | --- | --- | --- | --- |
| 1 | `Your last race` deja de decir lo que no sabe (I-24): el panel deja de pintar `How the stage unfolded`, el veredicto y `You rode in the bunch without a decisive move.`, y la tarjeta `Last race`, el veredicto; `report.debrief` nace en el contrato, entero, con `Result` (R1 y R2, de `stage_win`) | nada | 1 día | revertir: solo se añaden campos |
| 2 | El registro, con sus tres notas y sus diecisiete reglas de base; el candado, de L1 a L4; el job `nota` con la declaración `Player note:` (I-29); `/engine`, el enlace del pie y el de `System status`; las líneas `Nota del jugador:` de `docs/balance.md`, la plantilla del PR y la línea de `Claude.md`; las copias nuevas del motor | nada | 2 días | revertir: no hay datos |
| 3 | El punto de giro y el hilo (`turning.ts`); el constructor (`debrief.ts`) con `Where the stage went`, `Where you were` y `What you did`; las plantillas; el arnés congelado (H-03) y `scripts/medir-debrief.mjs` | 1 | 2,5 días | revertir |
| 4 | El cruce de las once palancas, con sus estados y `origin`; las reglas de base atadas al motor; el bloque `Engine` | 2 y 3 | 2 días | revertir |
| 5 | Cualquier etapa: §11.18 y la ruta `GET /api/riders/me/races/:raceKey/stages/:day/debrief` con su puerta; la página `Debrief`; sus entradas (`Full debrief`, `Debrief` y el diario con `raceKey`); el abandono, el fuera de control y la crono | 3 y 4 | 2 días | quitar la ruta y los enlaces |
| 6 | `GET /api/engine/seen`: el «desde», las hojas afectadas y el `Notice` de la portada | 2 | 1 día | revertir; `cs.engine.seen` queda en el navegador, sin lector |
| 7 | La regla entera: las fechas en `noteProblems`, `seasonWindow`, `scripts/engine-window.mjs` y la parte de L5 que mira la ventana y la antelación, leyendo `gameDay` de `GET /health` (I-12); `docs/transparencia.md`; `How to play`, con su párrafo (I-31) y sin sus dos frases falsas; la línea de `MVP.md`; la frase de `Terms`, entregada a E4 | 2 | 1 día | revertir: la constante sigue en `'test'` |
| 8 | La limpieza: `story` y `personalEvents` salen del contrato (O-12) y con ellos el respaldo que vuelve a simular (I-11, O-26); `SPEC.md` l. 307 (H-13) | 1, un despliegue después | medio día | volver a añadir los campos |
| 9, aparte (E2) | La URL de `Watch` con `season` y `km` (§4.6; D-32) | nada; el 5 la aprovecha | 1 día | revertir: los recibos vuelven a ser texto |
| 10, opcional | El aviso `engine_change`, por el catálogo de E4 (§3.8) | 2 y 6 | 1 día | apagar el tipo |
| 11, aparte (motor) | El gancho (I-06): `StageOutput.why`, la columna `rider_daily_log.why` con su migración, las exportaciones de `kmDeLaCita` y `metasDelDia`, las frases Y y K19, y el relleno de las etapas ya corridas, solo donde la repetición da lo guardado (I-07; D-31) | 4 | 1,5 días, y 19 min de reloj de CI por push | revertir el código: la columna queda sin lector y las frases vuelven a decir que el dato no se guarda |

- **PR 1.** Antes: las contradicciones del mapa 02 §1 como casos que hoy fallan (4 de las 6 etapas congeladas cuentan una historia que su `stage_win` desmiente); se re-sellan `raceReport.test.ts`, `lastRaceReport.test.tsx` y `Home.test.tsx` (I-36). El dueño ve su panel y su tarjeta sin frases falsas.
- **PR 2.** Antes: `engineNotes.test.ts`, en rojo hasta que existen las dos entradas de la v91; `notes.test.ts`, `Engine.test.tsx` y las copias. Ve `/engine` con tres notas, diecisiete reglas de base y la regla del mundo de pruebas, y un PR sin `Player note:` en rojo.
- **PR 3.** Antes: `turning.test.ts` con sus cuentas selladas, `debrief.test.ts` y `text.en.test.ts`. Ve en su panel dónde se le fue su última etapa, con su km y su hilo, y la salida de la medida.
- **PR 4.** Antes: un caso por fila de §4.4, la enumeración de columnas, `stageRun.test.ts` y `engineRules.test.ts`; el cruce se mide sobre el mundo de prueba antes de cerrar. Ve `Not read` en `What we do with a breakaway`.
- **PR 5.** Antes: las dos tablas de §11.18, `TABLE`, B1a y B1b, y `StageDebrief.test.tsx` con cada estado de §9.4. Ve el `Debrief` de una etapa de hace semanas y el de una que no acabó.
- **PR 6.** Antes: la fila de `TABLE` y B1b para `engine/seen`. Ve la primera etapa suya corrida con la v91 bajo cada nota.
- **PR 7.** Antes: `rule.test.ts` con las 26 versiones y la ventana de hoy. Ve la salida del guion con la ventana de hoy y el párrafo nuevo de `How to play`.
- **PR 8.** Antes: el patrón de `yesterday.test.ts`. No ve nada.
- **PR 9.** Antes: los de E2 y su velo. Ve que tocar `Watch from km 141` abre ese km.
- **PR 10.** Antes: los seis sitios del catálogo de E4 (mapa 02 §7). Ve un aviso en su móvil.
- **PR 11.** Antes: las cuatro huellas selladas y los bancos, idénticos. Ve `Your legs that day were 4 % below your usual.` en las etapas nuevas y en las rellenadas.

Dos cadenas que no se esperan: 1, 3, 4, 5 y 8 (la explicación) y 2, 6 y 7 (las notas y la regla); el 4 necesita el 2 por las reglas de base. El diseño base son los PR 1 a 8, unos 12 días (1 + 2 + 2,5 + 2 + 2 + 1 + 1 + 0,5), y los tres aparte suman 3,5. Si tras el PR 5 el dueño lee A0 como un fallo, el 11 pasa delante del 6. El PR del reinicio de apertura no es de E5: pone `ENGINE_ENTRY_RULE` en `'open'` (D-39). Lo que el dueño tiene que haber dicho antes de cada uno, o vale su valor por defecto (§16): antes del 2, DD-04, DD-07, DD-09 y DD-14; del 3, DD-07 y DD-08; del 5, DD-06; del 6, DD-05; del 7, DD-01, DD-02, DD-03, DD-11 y DD-12; del 10, DD-05; del 11, DD-10; y del reinicio, DD-13.

---

**Injertos aplicados.** I-06 (PR 11), I-07 (PR 11), I-11 (PR 8), I-12 (PR 7), I-24 (PR 1), I-29 (PR 2), I-31 (PR 7), I-36 (PR 1).
**Objeciones resueltas.** O-12 (PR 8), O-26 (PR 8).
**Huecos rellenados.** H-03 (PR 3 y PR 4), H-13 (PR 7 y PR 8).
**Decisiones de esta sección.** 12-a: en el PR 1 `report.debrief` entra con su esquema entero y solo `result` lleno: hasta el PR 3 `turning.class` vale `none` y `around`, `thread` y `did` van vacíos, y hasta el PR 4 `orders` viaja en `null`. La web de cada PR pinta solo los bloques que ese PR llena, y el contrato no se vuelve a tocar. 12-b: entre el PR 3 y el PR 5 el panel `Your last race` pinta los bloques que ya existen, y en el 5 se queda en lo que dice §9.3. 12-c: `origin` y las once palancas con su valor entran con el cruce, en el PR 4, que es donde §G.14 pone sus tests; incremental §12 los ponía en el PR 1.

## 13. Riesgos y lo que se mide

| Riesgo | Señal | Respuesta |
| --- | --- | --- |
| Una frase falsa pasa los tests, que es la que el dueño caza | alguien encuentra una frase que su recibo desmiente, o `parted` deja de ser 0 en la medida | los tests F de §11; el recibo, que deja a cualquiera comprobarla; y arreglarla es un cambio `telling` con su caso nuevo en el test. La clase por relojes ya quitó lo que la regla de incremental dejaba sin su hecho: 72 de 761 (9,5 %) frente a 0 de 766, repetido en la síntesis con `cruce.mjs` (O-01) |
| El coste de un `Debrief` de punta a punta (D-35, H-06) | `scripts/medir-debrief.mjs`, en el PR 3, da más de 150 ms en la etapa congelada más grande; 150 es el techo estimado de las propuestas, no una medida | antes de pintar nada, el paseo por los bloques se limita a su grupo y al del ganador, y las órdenes se leen con la consulta `jsonb`. Si aun así pasa, se sube al dueño antes del PR 5: lo que queda es guardar el resultado, contra D-33 |
| Dos PR abiertos que tocan el motor chocan en `ENGINE_SOURCE_HASH` (D-09) | el segundo no entra sin rebasar; se cuenta en las entradas `silent` por mes | es un precio aceptado: con el cierre de 84 ficheros habrían pedido entrada 8 de los 10 commits posteriores a la v91, todas `silent` (X-20). Si pasan de 4 al mes, la huella se calcula sin comentarios (incremental §13) |
| El candado avisa y no impide (DD-14, H-04) | un PR fusionado con `engineNotes.test.ts` o con el job `nota` en rojo: `main` queda en rojo | no se cierra desde el repositorio: hacer obligatorios los dos checks es un ajuste de GitHub que solo puede hacer el dueño (DD-14). Hasta entonces, si lo que quedó en rojo es un test (L1 a L4), el siguiente PR nace en rojo y lo dice; una declaración `Player note:` que faltó no deja rastro en `main` |
| Un despliegue fuera de la ventana (D-45, H-04) | `/engine` enseña una nota `season` de una temporada junto a una primera etapa conocida, corrida con su versión, de la temporada anterior (§6) | es una auditoría a toro pasado y no lo impide: la nota gana su `override` con el motivo, y ninguna etapa se recalcula (DD-11). Que `web` y `tick` corran el mismo commit sigue sin comprobarse |
| El dueño lee A0 como un fallo (D-52) | tras el PR 5, cuántos `Debrief` acaban en A0. Con la regla de incremental eran 69 de 643 sin nada alrededor (incremental §13); con la clase por relojes no está contado, y lo cuenta la medida | el PR 11 pasa delante del 6 (§12) |
| La identidad de una repetición, de la que depende el relleno (D-31, H-07) | en el PR 11, repetir una etapa de producción no da los puestos, los tiempos y el parte guardados | esa etapa no se rellena y sigue diciendo que el dato no se guarda (I-07). El coste del gancho por bloque se mide en ese mismo PR |
| La base de producción no está mirada | el PR 3 empieza contando, con una consulta de solo lectura, cuántas etapas tienen línea, en qué formato y con qué versión | X5 cubre la etapa sin línea y D1b la de formato 1; si alguna etapa de este mundo corrió con otra versión, X7 y X8 lo dicen en su `Debrief` y DD-04 se revisa |

**Lo que se mide**, sin infraestructura nueva: con `scripts/medir-debrief.mjs`, las clases del punto de giro, las etapas que acaban en A0 y los milisegundos de punta a punta; en el test, las cuentas del hilo (223, 432, 45, 66 y 0, y 3 de `came_back`), que saltan si una línea nueva las mueve; con el `git log` del registro, las entradas `silent` por mes; y, con el mundo abierto, los días entre `announcedOn` y `mergedOn` de cada `season` y el número de `override`, que debería ser 0. La primera ampliación apuntada es para quién tiró (H-11): el dato existe a medias (`Puller.forRider`, `packages/shared/src/broadcast/timeline.ts` l. 107 a 131, solo en los km de foto y con tope de 12 relevistas) y nadie lo ha medido. **Lo que la síntesis no pudo comprobar**, entero (`00-decisiones.md`), con lo que se ha abierto después al redactar:

1. La base de producción: cuántas etapas tienen línea, en qué formato y con qué versión corrieron (mapa 01, lo no comprobado, punto 1).
2. Qué dispara el despliegue, si un CI en rojo impide fusionar y si `web` y `tick` corren el mismo commit (H-04; DD-14).
3. Cómo trata el canario B1b una respuesta que cambia con el día del calendario, como las hojas de `engine/seen`: el PR 6 abre §11.18 antes de escribir la ruta. La leyenda de las letras del velo ya está abierta (`docs/retransmision.md` l. 6627 a 6638; §8.3).
4. Qué es `weather.spans`: el tiempo que hizo o la previsión (A7).
5. Abierto al redactar: `attack_reeled`, `bridge_failed` y `move_merge` nombran a los tres primeros del movimiento (`packages/engine/src/stage/simulate.ts` l. 8746 a 8757, l. 8682 y l. 8762 a 8767); las columnas de P7 existen (`packages/db/src/schema.ts` l. 822 a 824); y las huellas selladas son cuatro (`packages/engine/src/stage/attribution.test.ts` l. 564 a 570).
6. Las medidas de los jueces y de las propuestas que la síntesis no repitió: `espera.mjs`, `ventana.mjs` y `nombres.mjs` (cobertura), `hilo6.mjs` e `hilo7.mjs` (jugador) y `medir.mjs` (incremental). Solo repitió `cruce.mjs`.
7. El coste de un `Debrief` de punta a punta, y lo que tardan los tests de identidad de `apps/api` (doce corridas de una etapa pequeña, estimado).
8. La identidad de una repetición con un pelotón de producción (H-07), y que la línea siga hasta la meta a un eliminado por tiempo (D-29).
9. Lo que `base-empty` y `base-up-the-road` toman de mapa 01 §3 y §8 sin abrir, y `llevaMaillot`, por lo que `base-sprint` calla el 1 % del maillot (D-13).
10. El signo con que se aplica `STAGE.ordenes.refuseRelayPenalty`, y qué hace el equipo con su `budget` una vez escalado por `effort`: por eso `base-refuse` y `base-effort` dicen que algo cambia y no hacia dónde.
11. De dónde toma la API el día de juego de una etapa ya corrida que no es del propio corredor (D-14): `packages/db/src/calendarRun.ts` sigue sin abrir.
12. Los pasos de los siete jobs de `.github/workflows/ci.yml`, de los que solo se abrieron los nombres y los disparadores. La puerta de E3 ya está abierta (`docs/visual.md` l. 1327 a 1332).

---

**Injertos aplicados.** Ninguno.
**Objeciones resueltas.** O-01 (la primera fila).
**Huecos rellenados.** H-04 (las filas del candado y del despliegue), H-06 (la fila del coste), H-07 (la fila de la repetición), H-11 (la primera ampliación).
**Decisiones de esta sección.** 13-a: la señal del coste es 150 ms en la etapa congelada más grande, el techo que estimaban las propuestas, y la primera respuesta, limitar el paseo a su grupo y al del ganador, es del redactor y no está medida. 13-b: A0 se cuenta en `scripts/medir-debrief.mjs`, porque la cifra de incremental es de otra regla. 13-c: los puntos 3, 5 y 12 de la lista se dan por abiertos en lo que el redactor comprobó.

## 14. Fronteras

| Vecino | Lo que E5 hace | Lo que deja |
| --- | --- | --- |
| El motor | lee lo que emite, clasifica sus cambios y los cuenta. `ENGINE_VERSION` sigue en 91 y ninguna carrera cambia. Del PR 1 al 10 no entra en `packages/engine/`, y L1, L3 y L4 viven en `apps/api` para no encender sus bancos (§3.4, X-14) | que apunte `legs` y `cita` (PR 11, una entrada `silent`; mientras falta, A0 y K15 dicen que el dato no se guarda). Correr con dos versiones no se pide |
| La táctica | hace el cruce de orden con hecho (R23.6) y reescribe `getRiderLastRaceReport` conservando el horizonte (`packages/db/src/raceReport.ts` l. 99 a 103). Dice `Not read` de lo que el motor no lee y le entrega dos cosas: la lista (`What we do with a breakaway`, `When the gap reaches`, `Ride in the grupetto`, `Save myself for later` y `Work for someone else`, más `STAGE.ordenes.grupetoGiveUpKmToGo`, que no lee nadie; H-19) y los tests que se ponen rojos el día que el motor empiece a leer una (`chase-policy-identity`, `gap-reads-as-blank` y `day-goal-table`, §11) | quitar o cablear esas cinco opciones: el día que lo haga será una `fix` con `touches`. El consejo de antes de correr (`orderAdvice`, `apps/web/src/domain/raceOrdersAdvice.ts` l. 26; R22.G) sigue siendo suyo y E5 no lo cierra: ninguna frase del `Debrief` dice que la pantalla de órdenes ya avisó (H-09) |
| E2, la retransmisión | lee el acta, la línea y `photoAt` a horizonte, y reutiliza las plantillas del acta sin cambiarlas. Le pide una sola cosa, la URL que abre `Watch` en un km (PR 9; D-00e, D-32): mientras falta, el recibo es texto (§4.6) | el formato de la línea, lo que se graba, `Watch` y el velo. Que `Watch` enseñe el `Debrief` al acabar no se le pide ni se ofrece como opción (O-40) |
| E3, el sistema visual | dos páginas con los componentes que ya hay (§9.5) | nada: ni componente ni token nuevo por `docs/visual.md` §5.5 |
| E4, la cuenta | propone la frase de `Terms` (§5.6); el aviso opcional `engine_change` entra por su catálogo, con su tope de 3 al día, su silencio de 22 a 8 y su gemelo en la web (PR 10) | colocar la frase, con su versión de `Terms`; el envío y el permiso. Mientras no la coloque, la regla la dice solo `/engine` |
| E6, la experiencia | dice qué pantallas hay, qué contesta cada una y por dónde se entra hoy (§9.3) | dónde cuelgan en los menús y el tutorial: por eso el `Debrief` no pide sitio en la barra inferior |
| E7, el gobierno | pone la regla y lo que se le cuenta al jugador. Publicar o corregir una nota es fusionar un PR, y su registro de auditoría es el `git log` del fichero | quién tiene permiso y con qué papel. Si E7 quiere notas que se corrijan sin desplegar, el registro pasa a tabla con los mismos campos |
| E9, entre personas | explica solo al corredor propio: las tres rutas son de sesión, y las dos del `Debrief` cuelgan de `/api/riders/me/` | lo que un mánager ve de los suyos y de las órdenes de otro. La función ya recibe `riderId`; la ruta, no |
| E10, el multiidioma | notas y frases viajan como clave y datos (§3.9 y §4.3): nada se guarda redactado | las lenguas |

Lo que E5 hace en la linde de cada vecino y lo que le deja (D-54): ninguna fila pide nada que el vecino no tenga ya, salvo las dos que el dueño aprobó (D-00c y D-00e), cada una en su PR aparte. **Lo que acota a E5 desde fuera** (D-00f): ninguna nota va por correo; un aviso solo sale por el catálogo cerrado de E4; nada destripa, así que toda ruta nueva entra en §11.18 y en sus canarios antes de existir (§8.3); una pantalla nueva pasa por la puerta de E3 (`docs/visual.md` l. 1327 a 1332), y las dos de E5 pasan sin pedir nada; y `ENGINE_VERSION` sigue en 91.

---

**Injertos aplicados.** Ninguno.
**Objeciones resueltas.** O-40 (la fila de E2).
**Huecos rellenados.** H-09 (la fila de la táctica), H-19 (la fila de la táctica).
**Decisiones de esta sección.** 14-a: lo que se entrega a la táctica son la lista de las cinco opciones y los tres tests de identidad de §11, no un documento aparte. 14-b: la fila de E6 incluye las entradas de hoy (§9.3), que E6 puede mover.

## 15. Lo que hoy dice algo falso y hay que corregir

Nueve cosas que el juego o sus documentos dicen hoy y que lo guardado o el código desmienten (D-53), con quién las arregla. E5 arregla seis en sus PR (los puntos 1 a 5 y el 8); del 6 solo dice la verdad, el 7 es de E4 y el 9 no se toca. Mientras su PR falta, cada una sigue como está.

| n | Qué dice | Dónde | Por qué es falso | Quién lo arregla |
| --- | --- | --- | --- | --- |
| 1 | `Your last race` y la tarjeta `Last race`: la historia (`The bunch stayed together for a sprint finish.`, o una fuga que llega cuando no hay suceso de caza), el veredicto (`You went for the sprint and were right in the mix.`, o el de un podio, que da el plan por cumplido) y `You rode in the bunch without a decisive move.` | `apps/web/src/components/LastRaceReport.tsx` l. 75 a 90, l. 60 y l. 125; `apps/web/src/domain/narration.ts` l. 16 a 28; `apps/web/src/pages/Home.tsx` l. 303 | la historia lee la ausencia de un suceso y no el `stage_win` guardado: en 4 de las 6 etapas congeladas contradice lo guardado. El veredicto afirma un plan cumplido sin leer más orden que dos casillas y el papel, y el motor solo lee `contestSprints` en las metas volantes. Y de 923 que acabaron, 539 (58 %) no tienen línea de acta y leerían la tercera frase, 6 de ellos con un `rider_bonks` guardado (mapa 02 §1, medido allí) | PR 1 deja de pintarlas; los PR 3 a 5 ponen en su sitio lo que el dato sostiene (§9.3) |
| 2 | el informe de una etapa sin sucesos guardados se vuelve a simular «con el motor de hoy, que puede no ser el que la corrió» | `packages/db/src/raceReport.ts` l. 189 a 194 | cuenta una carrera que no ocurrió: la de otra versión del motor (R23.5; mapa 03 §2, [DOC 11]) | PR 8 (I-11, O-26): el respaldo se va con `personalEvents`. El `Debrief` no vuelve a simular nunca: desde el PR 3, de una etapa sin sucesos guardados dice S0b (§4.3) |
| 3 | «El replay no se guarda: se guarda el snapshot de entrada (`stage_snapshots`) y se regenera bajo demanda.» | `SPEC.md` l. 307 | los sucesos y la línea se congelan al correr y se leen de ahí (§7); regenerar es justo lo que una subida de versión rompe (mapa 03 §4, C8) | PR 8 (H-13): la frase pasa a decir que se guardan los sucesos, la línea y la entrada, y que nada se regenera |
| 4 | `scouting and racing reveal it over time` y `each dig on a climb spends one` | `apps/web/src/pages/HowToPlay.tsx` l. 25 a 26 y l. 34 a 35 | no existe ningún ojeo (`apps/web/src/components/AttributeList.tsx` l. 21). Y desde la v26 aguantar en una subida gasta la reserva y no un cerillo (`packages/engine/src/stage/simulate.ts` l. 6031 a 6038; mapa 02 §7) | PR 7 (H-13): las frases quedan en `You never see the exact value.` y `each attack and each surge to hold a wheel spends one.`, y la página gana el párrafo `The race engine` (§5.6) |
| 5 | en la beta, «parches semanales que solo tocan constantes y UI (jamás el contrato del motor a mitad de temporada), notas de parche públicas» | `MVP.md` l. 180 | es la única regla escrita antes y choca con la del dueño (D-00b): las constantes son justo lo que calibra un atributo, y lo que allí entra cada semana es lo que la regla nueva hace esperar (mapa 03 §4, C1). Y notas para el jugador no hay ninguna: ni tabla, ni página, ni ruta (`00-encargo.md` §2.3) | PR 7 (O-25): una línea debajo la da por sustituida por `docs/transparencia.md` |
| 6 | la pantalla de órdenes ofrece cinco cosas que el motor no lee: `What we do with a breakaway`, `When the gap reaches` y tres metas del día, una descrita como `Sit up and finish inside the time limit with the others.` | `apps/web/src/pages/RaceOrders.tsx` l. 440; `apps/web/src/domain/labels.ts` l. 392 a 394, l. 416, l. 372 a 374 y l. 382 | el motor no lee `chasePolicy`, ni la forma `gap`, ni esas tres metas (§3.7, con sus tres tests de §11); y `STAGE.ordenes.grupetoGiveUpKmToGo` (`packages/engine/src/constants.ts` l. 6070) no lo lee nadie (H-19) | E5 lo dice (`Not read`, PR 4; `/engine`, PR 2) y no quita nada. Quitar o cablear las opciones, y el consejo de antes de correr (H-09), son de la táctica (§14) |
| 7 | `Terms` no avisa de que el motor cambia ni de que el mundo de pruebas se reinicia: falta, no miente | `apps/web/src/pages/Terms.tsx`, 47 líneas sin `engine` ni `test` (mapa 03 §4, C11) | las condiciones de la beta pedían «el aviso explícito de que el motor va a cambiar» (`docs/encargos.md` l. 801 a 802, por el mapa) | E4, con la frase de §5.6. Hasta entonces la regla la dice solo `/engine` |
| 8 | dos casillas del PR sobre el motor («anotadas en `docs/balance.md`» y «`engine_version` incrementada») | `.github/pull_request_template.md` l. 23 a 25 | nadie las comprueba: de los siete jobs del CI, ninguno lee el cuerpo del PR (D-09) | PR 2: la línea `Player note:` con el job `nota`, y L1 a L4 (§3.4) |
| 9 | las cabeceras de `docs/balance.md` numeran por su cuenta: dos «v58», una «v57» que es el paso de 50 a 51 | `docs/balance.md` l. 9444, l. 10069 y l. 9529 a 9531 (mapa 03 §4, C10) | la etiqueta no es la versión que enseña `/health`, y siete números no existieron | nadie: no se tocan. L3 rige de la v91 en adelante, y DD-04 dice por qué no hay notas hacia atrás |

---

**Injertos aplicados.** I-11 (el punto 2).
**Objeciones resueltas.** O-25 (el punto 5), O-26 (el punto 2).
**Huecos rellenados.** H-09 (el punto 6), H-13 (los puntos 3 y 4), H-19 (el punto 6).
**Decisiones de esta sección.** 15-a: en `How to play` se quita solo la mitad falsa de cada frase y no se escribe prosa nueva sobre los cerillos. 15-b: el punto 7 se lista como una falta y no como una frase falsa. 15-c: la frase nueva de `SPEC.md` l. 307 dice qué se guarda y que nada se regenera, sin más. 15-d: la etapa sin sucesos guardados tiene su frase, S0b, porque S0 diría de un acta que no existe que no le nombra.

## 16. Decisiones del dueño

**Lo ya decidido** (23 de diciembre de 2026, `00-encargo.md` §9). A cuatro preguntas, cada una con su recomendación delante, el dueño contestó, textual: «Usar recomendaciones» (§9.1). Quedó así. El mundo de hoy es de pruebas (D-00a): aceptó la hipótesis, «sigues siendo el único, y habrá reinicio», sin afirmarla con sus palabras, y por eso vuelve abajo como DD-01. La regla es por clases (D-00b), textual de la pregunta: «Los arreglos de defectos entran cuando estén listos, con su nota. Lo que cambia cuánto vale un atributo o una orden entra solo en el cambio de temporada, avisado antes. Mientras el mundo sea de pruebas, todo entra cuando esté, con su nota.» E5 puede pedir al motor que guarde algo más, solo observando, solo si lo guardado no basta y en un PR aparte (D-00c). Y «verificable» quiere decir que cada frase apunta a un momento guardado que el jugador puede ir a ver, sin sellos criptográficos y sin darle la entrada de la etapa (D-00d). A la quinta, si E5 puede pedirle a `Watch` un enlace que abra la etapa en un km, contestó «Ok», y después: «Era un si al enlace.» (§9.2; D-00e). Lo que ya estaba decidido antes acota a E5 (§2.4; D-00f): ninguna nota va por correo, un aviso solo sale por el catálogo de E4, nada destripa, una pantalla nueva pasa por la puerta de E3 y `ENGINE_VERSION` sigue en 91.

**Lo que no ha decidido** son catorce. Cada fila lleva sus opciones, el valor por defecto con que está escrito este documento y su porqué, lo que cambia si elige otra, y el PR antes del cual hace falta su palabra.

| DD | Qué se decide | Opciones | Por defecto, y por qué | Si elige otra | Antes del PR |
| --- | --- | --- | --- | --- | --- |
| DD-01 | Si el mundo de hoy es de pruebas, y qué hecho lo abre | (a) de pruebas hoy, y lo abre el PR del reinicio de apertura. (b) lo abre la primera cuenta aprobada que no sea la suya. (c) lo abre una fecha, o un PR suelto si no hay reinicio | **(a)**: el reinicio es el único hecho que ha nombrado («una vez que el juego lo consideremos acabado, testeado, y hagamos el reset», [DUEÑO 1]). `ENGINE_ENTRY_RULE` vale `'test'` hasta ese PR, que publica una nota `world` | con (b), si ya hay más jugadores, la regla de clases rige desde hoy y el reinicio pasa a ser un cambio `world` anunciado. Con (c), un PR que solo cambia la constante, anunciado 7 días reales antes con una nota `world`: es la salida si no llega a haber reinicio, porque sin ella la constante se queda en `'test'` y la frase de `Terms` no rige nunca (I-25, O-42) | 7 |
| DD-02 | Con cuánta antelación se avisa un cambio `season` | (a) 28 días de juego, 7 reales. (b) 56 días de juego, 14 reales | **(a)**: siete días reales cubren a quien entra una vez por semana, y 28 de juego dejan dos ciclos del cierre de escuadras (14 días de juego, mapa 01 §7); cabe dos veces en el hueco de 16 días reales | con (b) quedan 2 días reales de ventana para desplegar. Solo cambia `ENGINE_NOTICE_GAME_DAYS` | 7 |
| DD-03 | El arreglo que cambia lo que hace una orden (como la v72 o la v91), con el mundo abierto | (a) entra cuando está listo. (b) espera a un día sin vueltas a medias. (c) espera al cambio de temporada | **(a)**: lo que la orden hacía contradecía su nombre en pantalla, y el dueño ya trató así la v91. Es `fix` solo si `contradicts` cita el texto de pantalla que ya lo prometía o la decisión fechada del dueño que lo declara defecto; lleva `touches` y `canDo`, y si toca hojas guardadas se publica 4 días de juego (1 real) antes: el defecto dura un día real más | con (b), la espera medida por el juez de cobertura: mediana de 6 días de juego, percentil 90 de 33 y máximo de 47 (11,75 días reales), con el defecto corriendo en la misma vuelta a la que daña (O-08, O-28). Con (c) dura hasta 91 días reales y se publica como `Known defect. Fixed with Season {n}.` (I-25, O-36) | 7 |
| DD-04 | Si se escriben notas hacia atrás | (a) ninguna anterior a este mundo. (b) las 26 de la v66 a la v91. (c) además, la de la migración 0043 | **(a)**: el registro nace con las dos notas de la v91, la de W4 y la línea base. Por las fechas, toda etapa de este mundo corrió ya con la v91, y no está mirado en producción (§13) | (b) es un día de trabajo, estimado, para cambios que nadie que juegue hoy vivió, con siete números que no existieron (mapa 03 §3.2). (c) publica un valor de la escala interna, que el juego no enseña | 2 |
| DD-05 | Cómo se entera el jugador de una nota, y si el navegador avisa | (a) la página y el `Notice` de la portada, visto por aparato; el aviso del navegador, en su PR. (b) además, una noticia en el feed. (c) «leído» por cuenta. (d) sin aviso del navegador nunca | **(a)**: hoy hay un jugador, y el aviso pide seis sitios del catálogo de E4 (mapa 02 §7). Su precio, dicho (O-24): el `Notice` reaparece en un aparato nuevo, y quien no abre la portada no se entera hasta el PR 10 | (b) añade un tipo a `news` y una línea al tick, y ningún juez lo evaluó. (c) es la columna `users.notes_seen` y una ruta `POST`: una migración, la única del diseño base. Con (d) el PR 10 no se hace, y quien no abre la portada no se entera de un cambio de temporada anunciado | 6 (la portada) y 10 (el aviso) |
| DD-06 | De qué etapas se da la explicación | (a) cualquier etapa propia ya vista: acabada o no, crono o en línea, perdida o ganada, de cualquier temporada que siga guardada. (b) solo la última | **(a)**: todo se lee de cuatro tablas congeladas que no se borran salvo en un reinicio (mapa 01 §8), y explicar la de hace semanas cuesta lo mismo que la última | con (b) sobran el PR 5 y los enlaces de `My races`, y todo va en el panel `Your last race` (O-36) | 5 |
| DD-07 | Cómo se llaman las dos pantallas, en qué voz hablan y si se ve el número de versión | (a) `Debrief` y `Race engine`, en segunda persona, con el número. (b) `Engine notes` para las notas. (c) tercera persona (`He`). (d) sin número de versión | **(a)**: `Stage report` choca con `Report` y con `StageReport.tsx` (O-18). `Race engine` nombra la página que además cuenta cómo corre hoy: aquí la síntesis se aparta del voto del juez de cobertura, que era `Engine notes`, y lo dice | (b) cambia la ruta a `/engine-notes`, el pie, el aviso y la frase de `Terms`. (c) reescribe el catálogo entero. Con (d), la línea de versión dice `Raced before the latest changes.` y la etapa deja de atarse a sus notas por un número que el jugador puede citar | 2 (las notas) y 3 (la explicación) |
| DD-08 | Qué es perder para quien corre para otro | (a) contra el ganador de la etapa, con una frase antes sobre su hombre (X6). (b) contra su hombre. (c) las dos, con dos pestañas | **(a)**: una sola regla y un solo test para todos los papeles | (b) calcula el punto de giro contra `targetRiderId`: medio día más, estimado. (c), medio día más y las pestañas `Stage` y `My job` | 3 |
| DD-09 | Cuánto del motor se publica | (a) las reglas en palabras, con cifras relativas. (b) sin ninguna cifra. (c) todos los multiplicadores | **(a)**: el juego no enseña nunca un atributo en bruto ([DUEÑO 27]), y un porcentaje de energía o una distancia no lo son. Se publican porcentajes, km y multiplicadores del sorteo, leídos de las constantes; nunca un valor de la escala de un atributo ni un techo | con (b), `base-when-i-go` no puede decir cuánto pesa la cita. (c) publica la escala interna (`Stage hunter 1, Free 0.45`, `Sprint 70 or more`), contra lo que el juego promete (`apps/api/src/frontera.ts` l. 1 a 7; O-37) | 2 |
| DD-10 | Si se pide el gancho al motor y si las piernas del día se enseñan | (a) se pide, en su PR aparte, y se enseñan con palabra y cifra relativa: `Your legs that day were 6 % below your usual.` (b) solo palabra: `A bad day.` (c) no se enseñan, o no se pide | **(a)**: el dato no lo guarda nadie y ni repitiendo la etapa se obtiene (mapa 01 §3): es el caso que D-00c admite. Y un hueco, el dueño lo lee como un fallo ([DUEÑO 15]) | con (b) no hay cifra. Con (c), A0 se queda como está: con la regla de incremental eran 467 de 643 con solo contexto y 69 sin nada (incremental §4.2; I-25) | 11 |
| DD-11 | Compensar a quien un cambio perjudica | (a) no, y ninguna etapa corrida se recalcula. (b) compensar | **(a)**: recalcular cambia clasificaciones que ya se han visto. La nota lo dice si aplica | (b) pide una tabla y un criterio, y es de E7 | 7 |
| DD-12 | Quién decide la clase de un cambio | (a) propone quien hace el PR y decide quien fusiona; con el mundo abierto, cuatro casos esperan el sí del dueño: toda `season`, toda `world`, toda `fix` con `touches` y toda `override`. (b) todo cambio del motor espera al dueño | **(a)**: son las «decisiones de producto grandes» ante las que el modo autónomo ya se detiene (`Claude.md` l. 26) | con (b) esperan también las `fix` sin `touches` y las `silent`: un defecto urgente espera a una persona | 7 |
| DD-13 | Qué se le dice a un probador del reinicio, y qué conserva | (a) la regla de mundo de prueba en `/engine`, la frase de `Terms` y una nota `world` 7 días reales antes. (b) además, el aviso del navegador | **(a)**: no hay correo con que avisar de una nota (D-00f). Qué conserva un probador no lo cierra este documento: la lista de lo que solo se puede cambiar en el reinicio sigue sin abrir ([DOC 18], H-12), y es suya | (b) solo vale si existe el PR 10, y llega a quien suscribió un aparato | el del reinicio |
| DD-14 | Que un CI en rojo impida fusionar | (a) hacer obligatorios en `main` la suite rápida y el job `nota`. (b) dejarlo como está | **(a)**: es un ajuste de protección de rama en GitHub, que no está en el repositorio y solo él puede cambiar; ningún mapa ha podido comprobar qué impide hoy una fusión (mapa 01, lo no comprobado, punto 2; H-04). Hasta que lo haga rige (b) | con (b) el candado pone el CI en rojo y nada más: un PR en rojo se puede fusionar, y los cierres L1 a L5 avisan y no impiden (§13) | 2 |

Con los valores por defecto el diseño funciona entero, y ninguna DD se da por contestada: de las notas de versión, del «por qué perdí» con ese nombre, de lo justo cuando el motor cambia, de qué es un defecto y de cuándo es el último reinicio no hay palabra suya en ningún sitio (mapa 03 §5). Lo que el dueño ya anunció y esta regla recoge sin preguntárselo es el cambio de los bots de cinco estrellas ([DUEÑO 8]): es un cambio `world` que toca algo que corre, y lleva el ritmo de una `season` (§5.1; H-14).

---

**Injertos aplicados.** I-25 (DD-01, DD-03 y DD-10).
**Objeciones resueltas.** O-08 (DD-03), O-18 (DD-07), O-24 (DD-05), O-28 (DD-03), O-36 (DD-03 y DD-06), O-37 (DD-09), O-42 (DD-01).
**Huecos rellenados.** H-04 (DD-14), H-12 (DD-13), H-14 (el párrafo final).
**Decisiones de esta sección.** 16-a: DD-14 se redacta diciendo que rige (b) hasta que el dueño cambie el ajuste, porque el valor por defecto es una acción suya y no del código. 16-b: lo ya decidido va con las palabras del dueño donde las hay y sin comillas donde solo aceptó la recomendación.

## 17. Apéndices

### 17.1 Dónde cayó cada cosa

| Subsección | Injertos (con su origen y qué son, la primera vez que salen) | Objeciones | Huecos | Contradicciones de hecho |
| --- | --- | --- | --- | --- |
| §3.1 | I-29 (jugador §3.4: `Player note:` en todo PR) | ninguno | ninguno | X-19 |
| §3.2 | I-15 (incremental §3.2, §3.4 y §3.6: varias entradas y `silent`); I-16 (incremental §3.4: `contradicts` en toda `fix`) | O-13 | ninguno | ninguno |
| §3.3 | I-10 (jugador §3.3 y §3.4: L3 y `Nota del jugador:`) | ninguno | ninguno | ninguno |
| §3.4 | I-10; I-12 (jugador §5.4: el CI lee `gameDay`); I-15; I-16; I-17 (incremental §3.4: la huella del fuente); I-29 | O-06, O-13, O-34, O-35 | ninguno | X-09, X-14, X-15, X-20 |
| §3.5 | I-30 (jugador §3.2, §9.2 y §9.3: el bloque `Your saved orders`) | O-16 | H-16 | X-08 |
| §3.6 | I-15 | O-19, O-34, O-35, O-43 | ninguno | X-16 |
| §3.7 | I-04 (jugador §4.4 y §11: cifras leídas de las constantes); I-21 (incremental §4.4: las reglas en prosa, con `(i)`) | O-03, O-05, O-09, O-31, O-37 | H-02, H-08, H-15, H-17 | X-03, X-10, X-12, X-13 |
| §3.8 | ninguno | O-24 | ninguno | ninguno |
| §4.1 | I-32 (jugador §4.1: las entradas, contadas en toques) | ninguno | ninguno | ninguno |
| §4.2 | I-01 (jugador §4.2: la clase del momento por posición); I-02 (jugador §4.2 y §11: `came_back` y su propiedad); I-27 (jugador §4.2: el hilo, tabla de puntos) | O-01, O-23 | ninguno | X-02 |
| §4.3 | I-01; I-08 (jugador §4.7: fuera de control por inferencia); I-13 (jugador §4.3 y §11: la negación, de un contador); I-19 (incremental §4.3: `went clear` y la pájara); I-20 (incremental §4.7: la crono con sus controles); I-23 (incremental §15 y sus plantillas: la segunda persona); I-28 (jugador §4.3: todos sus sucesos, con km); I-34 (jugador §4.2 y §10: el tramo del hueco) | O-02, O-15, O-22, O-27, O-32 | H-11 | X-05, X-07, X-10 |
| §4.4 | I-05 (jugador §11: el test que enumera columnas); I-14 (incremental §4.4 y §7: el origen de la orden); I-18 (incremental §4.4: los estados prudentes del cruce); I-21; I-23 | O-02, O-03, O-10, O-11, O-14, O-21, O-30, O-31, O-32, O-33 | H-01, H-10, H-18 | X-01, X-03, X-05, X-10, X-12 |
| §4.5 | I-08; I-20; I-33 (jugador §4.7: las frases de reserva) | O-04, O-21 | ninguno | X-07 |
| §4.6 | I-03 (jugador §4.6 y §10: `watchKm` y `WATCH_LEAD_KM`) | O-07, O-39, O-40 | ninguno | X-04 |
| §4.7 | I-06 (jugador §4.5: el gancho, campo y columna); I-07 (jugador §4.5: el relleno de etapas corridas) | O-05 | H-01, H-07 | X-06 |
| §4.8 | ninguno | ninguno | H-06 | ninguno |
| §5.1 | ninguno | O-20 | H-14 | X-19 |
| §5.2 | I-26 (incremental §5.4 y §11: `rule.test.ts` con 26 versiones) | ninguno | ninguno | X-19 |
| §5.3 | I-35 (jugador §10: la ventana, calculada del calendario) | O-42 | ninguno | ninguno |
| §5.4 | I-26 | O-08 | H-08 | X-17 |
| §5.5 | I-12; I-26 | O-13, O-29 | H-04 | X-15 |
| §5.6 | I-29; I-31 (jugador §5.5 y §12: el párrafo de `How to play`) | O-25 | H-16 | ninguno |
| §6 | I-22 (incremental §6 y §9.1: `Changed since this stage`); I-26; I-30 | O-16 | H-05 | X-08, X-15 |
| §7 | I-06; I-14 | O-24, O-30 | ninguno | X-08, X-18 |
| §8.1 | I-09 (jugador §8: la puerta en la ruta); I-30 | O-12, O-16, O-38 | H-05 | X-08 |
| §8.2 | I-01; I-03; I-14; I-27 | O-07, O-11, O-12, O-17 | ninguno | X-01 |
| §8.3 | I-09 | ninguno | ninguno | X-11 |
| §8.4 | I-11 (jugador §8 y §12: retirar el respaldo que re-simula) | O-12, O-26 | ninguno | ninguno |
| §9.1 | I-21; I-22; I-23; I-27; I-28 | O-15, O-17, O-18, O-23, O-39, O-41 | H-10 | ninguno |
| §9.2 | I-30 | O-38, O-41 | H-16 | ninguno |
| §9.3 | I-31; I-32 | ninguno | H-16 | ninguno |
| §9.4 | I-09 | ninguno | ninguno | ninguno |
| §10 | I-03; I-04; I-27; I-34; I-35 | O-33 | ninguno | ninguno |
| §11 | I-01; I-02; I-04; I-05; I-09; I-10; I-13; I-26; I-35; I-36 (jugador §11: textos sellados y tests re-sellados) | ninguno | H-03, H-15 | ninguno |
| §12 | I-06; I-07; I-11; I-12; I-24 (incremental §12: el PR 1 quita lo falso); I-29; I-31; I-36 | O-12, O-26 | H-03, H-13 | ninguno |
| §13 | ninguno | O-01 | H-04, H-06, H-07, H-11 | X-20 |
| §14 | ninguno | O-40 | H-09, H-19 | X-14 |
| §15 | I-11 | O-25, O-26 | H-09, H-13, H-19 | ninguno |
| §16 | I-25 (incremental §5.2 y §15: tres preguntas más al dueño) | O-08, O-18, O-24, O-28, O-36, O-37, O-42 | H-04, H-12, H-14 | ninguno |

### 17.2 Lo desestimado

- **De `jugador` no entran** (D-01): la migración 0059, con `note_days`, `users.notes_seen` y `rider_daily_log.orders_from` (jugador §7), porque cada una guardaba algo que ya se deduce de lo guardado o que vive en el aparato (D-02; X-01, X-08 y X-18); sus rutas (`GET /api/engine-notes`, `POST /api/engine-notes/seen` y `GET /api/riders/me/debrief/:raceId/:day`); las tarjetas R1 a R9, que publicaban multiplicadores y umbrales y obligaban a releer nueve tarjetas en cada subida (O-37); los veredictos `Happened` y `Did not happen` y `TARGET_LAST_KM`, un umbral puesto a mano que decidía que una orden «se cumplió» (O-33); la tercera persona (I-23); la línea del corte de versión de una vuelta, que ninguna ruta sirve (H-05); «exactamente una» nota por versión (X-09); y que `Watch` enseñe el `Debrief` al acabar (O-40). `Engine notes` queda como opción en DD-07.
- **De `incremental` no entran**: los tipos `apart` y `split` del punto de giro, que salían del origen del grupo y dejaban sin su hecho a 72 de 761 (X-02, O-01); la espera de una `fix` con hojas a un día sin vueltas a medias, de hasta 47 días de juego (X-17, O-08); el nombre `Stage report` (O-18); el 404 de una etapa sin ver, en lugar de la puerta (X-11); el candado dentro de `packages/engine/`, a unos 86 minutos de runner y 19 de reloj por push (X-14); el día de juego pegado a mano (X-15); el gancho dentro del parte (X-06); el recibo sin `watchKm` (X-04); la frase `Who was drawn to start it is not saved.`, que era falsa (O-02); y la nota hacia atrás de la migración 0043, que publicaba un valor de la escala interna (O-19) y queda como opción en DD-04.
- **Lo que la síntesis cerró sin que un juez lo midiera** (`juicios/veredicto.json`, `decisiones_sin_evidencia_de_los_jueces`): el nombre `Race engine` frente al voto de cobertura (D-03, y por eso es además DD-07), el número y el orden de los bloques del `Debrief` (D-20), el ritmo de un cambio `world` que solo toca bots (D-43) y el sitio donde se cruzan el acta y el constructor (D-47). En `00-decisiones.md` llevan la marca **[sin evidencia]**.

### 17.3 La cobertura del encargo

| Lo que el encargo pide | Sección |
| --- | --- |
| Notas: qué cambios merecen nota y cuáles no | §3.1 |
| Notas: quién la escribe, cuándo y quién la aprueba; una fuente o dos con `docs/balance.md`, y cómo no divergen | §3.3 y §3.4 (L3) |
| Notas: dónde se guarda y dónde se lee; su forma (título, qué cambia, qué notarás, desde cuándo, qué puedes hacer) | §3.2, §3.3 y §3.5; el «desde», también §6 |
| Notas: qué prueba obliga a que una subida de versión no llegue sin su nota | §3.4 |
| Notas: hacia atrás, o un «así corre hoy» | §3.7 |
| Notas: el aviso del navegador y cómo queda para E10 | §3.8 y §3.9 |
| Explicación: de qué etapas y de quién; si vale para «por qué gané» | §4.1 y §4.2 |
| Explicación: con qué datos, pieza a pieza, y qué frase sale de cada dato | §4.3 |
| Explicación: la estructura (la orden, lo que pasó, dónde se decidió, por qué, qué cambiar) | §4.1, §4.2 y §4.4; el consejo de antes de correr es de la táctica (§14) |
| Explicación: qué es «verificable» sin entregar la entrada de la etapa | §4.6 |
| Explicación: qué se dice cuando el dato no existe; las etapas sin línea, las cronos, los abandonos y las corridas con otra versión | §4.5 y §9.4 |
| Explicación: cuánto cuesta servirla | §4.8 y §13 |
| Explicación: el horizonte, nada de una etapa velada | §8.3 |
| Regla: las tres familias y lo que cuesta cada una; qué clases hay, quién decide y con qué criterio | §5.1, §5.2 y §5.5 |
| Regla: qué es «entrar», y qué vale mientras el mundo sea de pruebas | §5.3 |
| Regla: una vuelta a medias y la antelación del aviso | §5.4 |
| Regla: dónde vive y la frase de `Terms` | §5.6 |
| Cómo encajan las tres | §6 |
| Cada pantalla con sus textos enteros, cada dato con su tipo y cada constante con su valor | §9, §8.2, §3.2 y §10 |
| El plan por PR con sus tests antes que su código; las decisiones del dueño, los riesgos y las fronteras | §11 y §12; §16, §13 y §14 |
| Lo que decidió el dueño el 23 de diciembre (`00-encargo.md` §9) | §16, y en su sitio: §5.3, §5.1, §4.7 y §4.6 |

### 17.4 Los nombres de las propuestas

Cómo llamaba cada propuesta a lo que aquí tiene un solo nombre (`Stage report` y `Engine notes`, con sus rutas, sus tipos y sus constantes) está en §G.17 de `00-glosario.md`, que solo se usa para leer este apéndice junto a las dos propuestas.

---

**Injertos aplicados.** Ninguno propio: los 36 están en la tabla de §17.1, cada uno en las subsecciones que lo citan en su bloque de cierre.
**Objeciones resueltas.** Ninguna propia: las 43 están en §17.1.
**Huecos rellenados.** Ninguno propio: los 19 están en §17.1.
**Decisiones de esta sección.** 17-a: §17.1 lleva una fila por cada subsección que recibió algo, 39, y por eso pasa de su tamaño. 17-b: una contradicción de hecho va en la subsección cuyo texto la resuelve, la cite o no por su número (X-03, X-05 y X-10 en §4.4; X-07 en §4.3; X-19 en §5.1). 17-c: §17.2 nombra también lo que no entra de `incremental`, que D-01 no lista: sale de las contradicciones que ganó `jugador` y de las objeciones.

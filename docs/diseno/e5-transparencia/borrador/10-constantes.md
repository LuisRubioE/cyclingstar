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

**Dudas para el ensamblador.** §3.2 dice el tope de `what` «de una nota» y L2 comprueba «las cadenas que tocan a cada entrada, dentro de su tamaño»: con 10-a, L2 no mide el `what` de una regla de base.

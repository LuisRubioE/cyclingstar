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

**Dudas para el ensamblador.** §G.14 dice «toda frase lleva `src`, y km si es de `timeline` o de `event`»; con el catálogo de §4.3 eso es falso para las frases que niegan o suman (11-a).

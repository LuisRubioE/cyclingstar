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

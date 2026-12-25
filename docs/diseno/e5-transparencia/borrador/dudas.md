# Dudas e incoherencias del ensamblado (borrador v0)

Lo que el redactor dejó escrito al pie de sus secciones («Propuesto para el glosario» y «Dudas para el ensamblador»), lo que su informe final apuntó contra el esqueleto, y qué hizo el orquestador con cada cosa al ensamblar `transparencia-v0.md` el 25 de diciembre de 2026. Los bloques originales siguen al pie de cada fichero de sección; el ensamblado los quita.

Tres destinos:

- **Aplicado**: el orquestador lo cambió en la sección al ensamblar. El corrector no lo deshace.
- **Enmendado**: no toca el texto de ninguna sección; va en las enmiendas del glosario (§G.18) o de las decisiones (el último apartado de `00-decisiones.md`), que mandan sobre lo que el arquitecto dejó escrito.
- **Al corrector**: es un hallazgo de `refutaciones/hallazgos-orquestador.json`, con su número. Vale cuando el corrector lo aplique.

## 1. Aplicado al ensamblar

| Sección | Qué | Por qué |
| --- | --- | --- |
| §15 | el título vuelve a ser el de la tabla §B: «Lo que hoy dice algo falso y hay que corregir» | el redactor lo había acortado |
| §8.1 y §8.3 | `GET /api/engine/seen` se declara con `{ by: ['F'] }`, no con P | duda (2) de §8: la leyenda (`docs/retransmision.md` l. 6627 a 6638) ata P a `throughStage`, que sirve una carrera, y F a `veilSql`, que es lo que la ruta usa. D-34 decía P citando la ficha de una carrera (l. 7130). El PR 6 lo confirma al escribir su fila de §11.18 |

## 2. Las dudas del redactor, una a una

| Sección | Duda o propuesta | Destino |
| --- | --- | --- |
| §3 | L1 sin `kind` deja el cierre sin fuerza (3-a) | enmendado (D-09): el redactor ya lo escribió con `kind: 'change'` |
| §3 | qué `cls` lleva una regla de base (3-b) | enmendado (D-07): `telling`, y no se pinta |
| §3 | `Bunch sprint` o `At the finish` | enmendado (§G.10): `At the finish`, como D-48 |
| §3 | los nombres de los siete casos de `engineRules.test.ts` | enmendado (§G.14) |
| §4 | S0b, la etapa sin sucesos guardados | enmendado (§G.12); ya está en §4.3 y §15 |
| §4 | `Summit · km {k}`; A0 sin su segunda frase cuando hay `why`; K17 y K18 con `triggerKm` | al corrector, Rorquestador-006: aceptados |
| §4 | la frase `unknown` de la fila del hombre sin línea | al corrector, Rorquestador-003, con las otras dos filas que también leen la línea |
| §4 | la tabla del cruce tiene 14 filas de texto para 11 palancas | no es una incoherencia: `triggerOn` se parte en sus formas, y en pantalla son once filas. Se queda |
| §4 | qué estado lleva la fila de la cita con cada `CitaCode` (4-g) | abierto para el corrector: D-31 no lo dice, y el redactor lo decidió en 4-g. Se queda su decisión si los refutadores no la tumban |
| §5 | las líneas de `seasonPosition` y de `calendarForSeason` | enmendado (D-38); el redactor ya escribió las buenas |
| §5 | el día de aviso de una `fix` con `touches` no está entre lo que se comprueba (5-b) | enmendado (D-45) |
| §6 | el rótulo `Season change · Season {n}` y las tres variantes de X7 | al corrector, Rorquestador-007: aceptados |
| §7 | `rider_daily_log.orders_from`, no `stage_snapshots.orders_from` | enmendado (§G.2); el redactor ya lo escribió bien en §7 y §17 |
| §8 | `debrief` cuelga de `report`, que es la última etapa acabada | al corrector, Rorquestador-004: pasa a hermano de `report` |
| §8 | la letra del velo de `engine/seen` | aplicado (arriba) |
| §8 | el tamaño tras prettier | abierto para el orquestador, en el ensamblado final (abajo, §4) |
| §9 | la tarjeta `Last race` de la portada, que D-48 no nombraba | enmendado (D-48 y §G.9): entra en el cuarto retoque (9-a) |
| §9 | `Group of {n}`, `Alone` y la etiqueta `this debrief` | enmendado (§G.10) |
| §9 | el dibujo usa A5, la pájara antes del punto de giro | se queda: es coherente con `base-empty` |
| §10 | L2 no mide el `what` de una regla de base | enmendado (D-50 y §G.5) |
| §11 | una frase lleva `km` si su plantilla nombra uno (11-a) | enmendado (§G.14) |
| §15 | si `each attack and each surge to hold a wheel spends one` es exacto | comprobado por el orquestador (Rorquestador-000, punto 7): se queda |
| §15 | las citas de `docs/encargos.md` y `docs/balance.md` tomadas del mapa sin abrir | comprobadas por el orquestador: son ciertas (l. 801 a 802; l. 9444, l. 10069 y l. 9529 a 9531) |
| §17 | §17.1 sale de los bloques de cierre: si un bloque cambia, su fila cambia | abierto para el corrector: si toca un bloque de cierre, rehace la fila de §17.1 |

## 3. Lo que el orquestador encontró al revisar

Está en `refutaciones/hallazgos-orquestador.json`, once entradas. La grave es la 001: los puntos del sprint del resultado suman las metas volantes y la línea de meta, y cuatro frases del cruce se los atribuyen a la casilla. Las medias: las cimas (002), las filas sin frase en una etapa sin línea (003), de dónde cuelga `debrief` (004) y lo ya comprobado del CI y del despliegue (005). La 000 no es un defecto: es la lista de lo que el orquestador abrió contra el código y aguanta.

## 4. Abierto para el ensamblado final (fase 7)

- **El tamaño.** Las diecisiete secciones suman 1.136 líneas sin sus bloques de dudas, contra 1.160 de techo. Prettier añade 47 a los tres bloques de TypeScript (§3, 15; §4, 8; §8, 24; medido por el redactor sobre copias). Si el techo de 1.200 con el §0 es estricto, va un `<!-- prettier-ignore -->` delante de esos tres bloques. Lo que el corrector añada cuenta.
- **§0.** La cabecera y el resumen ejecutivo los escribe el orquestador al final, con los doce puntos provisionales del esqueleto (§A) y lo que cambien la refutación y la auditoría.
- **Las secciones no se pasan por prettier** hasta el ensamblado final: el corrector edita los ficheros tal como están.

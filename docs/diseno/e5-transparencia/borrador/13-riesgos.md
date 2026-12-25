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

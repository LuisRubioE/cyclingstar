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

**Dudas para el ensamblador.** §G.2 del glosario escribe `stage_snapshots.orders_from`; la columna que proponía jugador era `rider_daily_log.orders_from` (jugador §7, l. 313), y así va en la tabla.

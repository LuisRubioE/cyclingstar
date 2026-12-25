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

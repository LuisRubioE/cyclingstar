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

**Propuesto para el glosario.** El código S0b (§4.3) en §G.12, y cuatro textos que faltan, con su dato y su condición; ninguno de los cuatro se usa arriba como aprobado. (1) La primera columna del hilo para un puerto sin nombre (`label` nulo): `Summit · km {k}`. (2) Una variante de A0 para las etapas con `why`, sin su segunda frase: `Nothing else is recorded around that kilometre: no mishap, no move, no climb.`; sin ella, A0 e Y1 se contradicen. (3) Una variante de K17 y de K18 para la hoja guardada por la API con una forma que el motor no lee y además un `triggerKm`, que corre con ese km (`simulate.ts` l. 1574 a 1578): la primera frase sola, sin `Your rider raced as if "When I go" were blank.` La pantalla no puede guardar esa hoja (`apps/web/src/domain/raceOrdersEdit.ts` l. 18 a 24). (4) Una frase `unknown` para la fila del hombre en una etapa sin línea: `The road of this stage was not saved, so how long you rode with {target} cannot be checked.`

**Dudas para el ensamblador.** La tabla del cruce tiene 14 filas de texto para 11 palancas, porque `triggerOn` se parte en sus cuatro formas: en pantalla son once filas. D-31 no dice qué estado lleva la fila de la cita con cada `CitaCode` (4-g) ni qué le pasa a A0 cuando hay `why` (propuesta 2).

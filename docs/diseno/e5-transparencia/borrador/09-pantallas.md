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

**Propuesto para el glosario.** (1) El tamaño del grupo en una fila del hilo: `Group of {n}`, y `Alone` si es 1. (2) La etiqueta de `QueryView` en la página, `this debrief`, de la que salen `Loading this debrief` y `Couldn't load this debrief`. (3) En §G.9, la tarjeta `Last race` de la portada (`apps/web/src/pages/Home.tsx` l. 265 a 307) y la propiedad `debrief` de `RaceResultsTable`.

**Dudas para el ensamblador.** (1) D-48 cuenta seis retoques y una entrada de 1 toque desde la portada, pero el panel `Your last race` está en la ficha (`RiderProfile.tsx` l. 538) y lo que hay en la portada es otra pieza, `LastRaceCard`, que D-48 no nombra y que pinta el mismo veredicto (9-a). (2) §G.10 llama `Bunch sprint` al grupo de `base-sprint` y D-48, `At the finish`: aquí va el de D-48. (3) El ejemplo de incremental §9.1 ponía la pájara 18 km después del punto de giro; con el corredor ya descolgado del grupo más numeroso el parte no la apunta (`base-empty`, §3.7), así que el dibujo la pone antes (A5).

# E5 · La transparencia del motor: encargo compartido para todos los agentes

Este fichero es el brief que lee TODO agente que participe en el diseño de E5, sea cartógrafo,
proponente, juez, arquitecto, redactor, refutador, corrector o auditor. Léelo entero antes de hacer
nada.

## 1. Qué se encarga

El encargo E5 está en `docs/encargos.md` (sección «E5 · La transparencia del motor», l. 353 a 372).
Léelo entero y literal, y también el principio del mismo fichero hasta E1 (l. 1 a 72): la regla de
arranque, el orden de los encargos y sus tres avisos, sobre todo el segundo, el del método. Su porqué
razonado está en `docs/agenda.md`: §4.4 (l. 321 a 376, el contrato del mundo con el jugador, con las
cinco opciones y la objeción del dueño), §4.5 (l. 378 a 386, la auditabilidad del resultado), la fila
7 de §0.1 (l. 40), la fila D16 (l. 1428) y el punto 3 de §8 (l. 1563 a 1565, la regla que sigue
abierta). Y lo que E2 le dejó a E5 está en `docs/retransmision.md` §19.2 (l. 12670, l. 12690 y la zona
gris de l. 12700), §19.4 (l. 12724 y 12731) y §19.5 (l. 12735 a 12757, la doctrina de versiones).

Resumen operativo, que NO sustituye a leer el original, y que ya descuenta lo que el §2 dice que
cambió:

1. **Las notas de versión para jugadores.** Cada cambio del motor que un jugador pueda notar se le
   cuenta en inglés (el idioma de la interfaz de hoy) y en términos de juego: qué cambia, qué va a
   notar en su corredor, desde qué día de juego y qué puede hacer. Hoy no existe ninguna, y lo único
   que ve de una versión es un número (§2.3).
2. **«Por qué perdí».** La explicación de su carrera que el jugador puede comprobar: qué ordenó, qué
   hizo su corredor, dónde se decidió la etapa para él y por qué. Tiene dos usos y los dos mandan: la
   defensa contra «el juego hace lo que quiere», y que el informe de una carrera sirva para corregir
   el plan de la siguiente. Buena parte de la materia prima ya existe repartida en cuatro sitios
   (§2.2); lo que no existe es el cruce de la orden con lo que pasó y su porqué, que es la regla R23.6
   de `docs/tactica.md` (l. 4870 a 4873) y que E2 dejó escrito que es de E5.
3. **La regla de cuándo entran los cambios del motor**: en cualquier momento, solo en el cambio de
   temporada, o según la clase del cambio. Hoy no hay regla: un cambio entra cuando su PR se fusiona
   y Railway despliega (§2.3).
4. **Cómo encajan las tres.** Cada etapa guarda la versión del motor que la corrió
   (`stage_snapshots.engine_version`), así que la explicación de una etapa puede decir con qué reglas
   se corrió, y una nota puede decir desde qué etapa vale. El diseño tiene que decir si las une y
   cómo.

**Fichero final:** `docs/transparencia.md`. **Tamaño esperado:** pequeño, de 700 a 1.200 líneas, en
un solo lote. Es el diseño ÚNICO que se implementará después, por pasos: cada decisión tomada, cada
pantalla con sus textos enteros en inglés, cada dato con su tabla o su tipo, cada constante con su
valor y su porqué, y un final con el **plan de implementación por PR, con sus tests antes que su
código**, como el §18 de `docs/cuenta.md`, una **sección de decisiones del dueño** con su valor por
defecto razonado y lo que cambia si elige otra cosa, los riesgos y las fronteras. El dueño suele
aceptar los valores por defecto, así que tienen que ser buenos. **Quien lo implemente será un agente
que no tiene a quién preguntar**, y el texto se escribe contando con eso.

**Aquí no se toca código de la app.** Nadie modifica ficheros fuera de `docs/diseno/e5-transparencia/`
y `docs/transparencia.md`. Se puede ejecutar código en el scratchpad para medir (correr el motor, los
tests, levantar la API local), nunca editarlo en el repositorio.

## 2. Lo que ha cambiado desde que se escribió el encargo

El texto de E5 se escribió antes de E2, E3 y E4, y varias de sus frases ya no son verdad o lo son a
medias. Comprobado por el orquestador el 23 de diciembre de 2026 sobre `8e2eb4e` (`main`, «E4 PR 19»).
**Diseña sobre estas tablas y no sobre la letra del encargo**, y si encuentras otra afirmación que el
código desmiente, dilo con la línea. La lección de B2 en `docs/epics.md` vale aquí entera: un
documento que declara un estado falso es peor que no tener documento.

### 2.1 Lo que el encargo da por hecho y hoy no es así

| Lo que dice el encargo (o `agenda.md` §4.4 y §4.5)                    | Lo que hay hoy                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| --------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `docs/balance.md` lleva «más de diez mil líneas»                      | **18.095 líneas** y 167 secciones `##`. El motor está en **`ENGINE_VERSION` 91** (`packages/engine/src/constants.ts` l. 853). La agenda hablaba de la versión 68 (l. 357)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Las etapas se guardan con «snapshot sellado»                          | **No hay sello.** `stage_snapshots` (`packages/db/src/schema.ts` l. 897 a 930) guarda `seed`, `engine_version`, `input`, `events` y `radio`, sin huella ni firma. En el código, «sellar» nombra dos cosas que no son un sello: escribir la versión en el snapshot (`packages/db/src/stageRun.ts` l. 88; `packages/engine/src/stage/types.ts` l. 649) y las huellas congeladas de los tests del motor (`stage/attribution.test.ts` l. 550 a 574)                                                                                                                                                                                                                                                                                           |
| «`checkReplay` ya existe» y por eso la explicación «sale casi gratis» | `checkReplay` (`packages/engine/src/sim/raceRadio.ts` l. 25 a 55) **solo compara dos números de versión**: una etapa corrida con otro motor es «no fiel» y no se puede volver a correr. La usan la ruta de administración (`apps/api/src/routes/admin.ts` l. 551) y el script del dueño (`scripts/race-radio.mjs` l. 211, 259 y 288); `packages/db/src/raceRoutes.ts` l. 23 solo la nombra en un comentario. No hay nada para el jugador                                                                                                                                                                                                                                                                                                  |
| «`apps/api/src/routes/admin.ts` en la parte del snapshot»             | `GET /api/admin/stage-snapshot/:raceId/:day` (l. 495 a 555), tras el token de administrador «y no puede dejar de estarlo» (l. 503 a 506): `input` lleva los atributos efectivos, el depósito y las órdenes de TODOS los corredores, y `seed` es la semilla exacta. **El snapshot no se le puede dar a un jugador**: «verificable» no puede querer decir entregar la entrada de la etapa                                                                                                                                                                                                                                                                                                                                                   |
| Volver a correr la etapa explica lo que pasó                          | Con una subida de versión, volver a correrla cuenta otra carrera (`docs/retransmision.md` §19.5, punto 4; `docs/balance.md` l. 18004 a 18025). Por eso la casa congela al correr y lee lo congelado: los sucesos (`stage_snapshots.events`), la radio y, desde E2, la línea temporal (`stage_timelines`, `schema.ts` l. 942 a 974). `Your last race` dejó de simular el 9 de octubre de 2026 (`packages/db/src/raceReport.ts` l. 87 a 98), salvo un respaldo para los snapshots sin sucesos, los de antes de la migración 0024 (l. 189 a 194), que en el mundo de hoy no debería dispararse. Mientras la versión no suba, el motor de hoy sí repite la etapa guardada: medido, 8 de 8, en 1,4 a 4,9 s de JavaScript síncrono (mapa 01 §4) |
| El jugador «no ha visto ni uno» de los cambios                        | Sigue siendo verdad. `Engine version 91` solo lo ve quien NO ha entrado: `System status` (`apps/web/src/pages/Home.tsx` l. 65 a 95, de `GET /health`, `apps/api/src/routes/health.ts` l. 21 a 55) se monta en la portada del visitante (l. 134 y 517). El jugador con sesión no ve ni el número (mapa 02 §8)                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Las notas van «en su idioma»                                          | La interfaz está solo en inglés (`Claude.md` l. 8). Los idiomas son de E10. E5 escribe en inglés y deja las notas de forma que se puedan traducir                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| «Depende de D13», la retransmisión (`agenda.md` l. 1428)              | **E2 está en producción y encendido**: `Watch`, `Report` y el velo (`GET /health` del 23 de diciembre: `broadcastWatch` y `spoilerMode` en `on`). Desde W4, `Report` es solo la tabla del resultado: el dueño retiró de ahí la crónica y la radio, que ya no sirve ninguna ruta (`apps/web/src/pages/stageView.tsx` l. 107 a 111; `apps/api/src/routes/broadcast.ts` l. 625 a 628; mapa 02 §4)                                                                                                                                                                                                                                                                                                                                            |
| El 17d de la táctica hará «el informe que cruza orden con hecho»      | Del 17d (`docs/tactica.md` l. 6979) solo se hizo «deja de re-simular». El cruce (R23.6) no lo ha hecho nadie, y E2 lo dejó en la frontera con E5 (`docs/retransmision.md` l. 12670, 12700 y 12724; `raceReport.ts` l. 95 a 97: «lo que queda del 17d (cruzar orden con hecho) reescribe esta función y conserva el horizonte»)                                                                                                                                                                                                                                                                                                                                                                                                            |

### 2.2 Lo que ya existe para «por qué perdí»

Cuatro piezas en producción y dos más que nadie enseña junto. El diseño **se apoya en ellas y no las
duplica**.

| Pieza                                  | Dónde                                                                                                                                                                                                                                                                                                                                               | Qué da                                                                                                                                                                                                                                                                                                                                                                                                                | Qué le falta                                                                                                                                                                                                                                                                                                                 |
| -------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| El panel `Your last race`              | `apps/web/src/components/LastRaceReport.tsx` (en `RiderProfile`) y su gemelo de `Home.tsx` (`LastRaceCard`, l. 265 a 307); `GET /api/riders/me/last-race` (`apps/api/src/routes/riders.ts` l. 315 a 357); `raceReport.ts`                                                                                                                           | Puesto, hueco, puntos; `How the stage unfolded` (tres plantillas del servidor, l. 204 a 217, que solo miran si hay una fuga formada y una cazada: medido, contradicen a la etapa guardada en 4 de las 6 congeladas, mapa 02 §1); `Your orders` con **4 de los 11 campos** de la hoja (l. 174 a 179 frente a `stage_orders`, `schema.ts` l. 765 a 809); `What happened to you` (los momentos del acta); y un veredicto | El veredicto (`apps/web/src/domain/narration.ts` l. 16 a 28) son ocho frases: cinco por el puesto, dos que leen una orden y una que lee una orden y los puntos de montaña. Ninguna lee un suceso ni el parte. Solo la ÚLTIMA etapa conocida. No cruza orden con hecho                                                        |
| El parte del corredor (`StageEffort`)  | `packages/engine/src/stage/types.ts` l. 587 a 631 (v47); guardado para todos en `rider_daily_log.parte` (`schema.ts` l. 1311; `packages/db/src/stageRun.ts` l. 763 y 836)                                                                                                                                                                           | Km al frente, en fuga y descolgado; ataques y saltos; cerillos; reserva gastada; en qué se fue el depósito (cinco conceptos); **`pajaraKm`** y **`descuelgueKm`**. Lo pinta `apps/web/src/components/RaceEffortLog.tsx` (l. 100 a 111): `lost the bunch at km 143`, `ran empty at km 151`                                                                                                                             | Dice dónde, no por qué, y no siempre dónde: `kmEnFuga` cuenta los km por delante del grupo más numeroso, no en la fuga, y `pajaraKm` no ve al que se vacía ya descolgado (mapa 01 §8). Vive en la misma página que el informe (`apps/web/src/pages/RiderProfile.tsx` l. 185 y 538), en otro panel y sin enlace entre los dos |
| La línea temporal de la etapa          | `stage_timelines`; tipos en `packages/shared/src/broadcast/timeline.ts`                                                                                                                                                                                                                                                                             | En qué grupo va cada corredor en cada bloque de 100 m (`move`), el reloj de cada grupo (`clock`), los percances con su tiempo perdido (`mishap`), quién tira y por qué en los km de radio, los sucesos con su hora de enseñarse, las pancartas, el tiempo y el perfil. Es lo que pinta `Watch`                                                                                                                        | No lleva energía ni el motivo de ninguna decisión. Las etapas de antes del paso 5 de E2, las cronos sin línea y las lápidas no la tienen                                                                                                                                                                                     |
| Los sucesos congelados y el acta       | `stage_snapshots.events`; `apps/api/src/chronicle.ts`. Desde W4 `Report` (`apps/web/src/pages/StageReport.tsx`, pública) ya no pinta el acta redactada: sus líneas solo llegan a una pantalla como `moments` de `Your last race` y como voz de `Watch` (mapa 02 §4)                                                                                 | Los sucesos del motor con sus protagonistas y sus `datos`, también los que no se narran (telemetría con `narra: 0`, `docs/balance.md` l. 17926); el acta redactada al leer                                                                                                                                                                                                                                            | Mapa 01 §2: 54 plantillas, y solo nueve llevan una causa, casi todas de equipo. Caerse y quedar encerrado en el sprint no son sucesos                                                                                                                                                                                        |
| El consejo antes de correr             | `apps/web/src/domain/raceOrdersAdvice.ts` (v58), en `RaceOrders`                                                                                                                                                                                                                                                                                    | Avisa de la orden que no encaja con la etapa. Es la mitad «antes» de R22.G (`docs/tactica.md` l. 6300 a 6305)                                                                                                                                                                                                                                                                                                         | La mitad «después»: el informe que lo cierra                                                                                                                                                                                                                                                                                 |
| Lo que el motor calcula y nadie guarda | `StageOutput` (`types.ts` l. 634 a 661): `customsRevisions` no lo lee nadie; de `tank` solo se usa el vaciado, en el aprendizaje de carrera; `workUnits` pasa a `rider_daily_log.tss`; `finalSprint` solo queda en la línea. Y lo que solo vive dentro del bucle: las piernas del día, el apetito de atacar, el dado de la aduana (mapa 01 §1 y §3) | Nada todavía                                                                                                                                                                                                                                                                                                                                                                                                          | Saber qué haría falta guardar para decir un porqué, y a qué precio (§5, el motor)                                                                                                                                                                                                                                            |

### 2.3 Lo que no existe

1. **Ninguna nota para el jugador**: ni tabla, ni página, ni ruta. Los dieciséis `kind` de las
   noticias (`packages/shared/src/news.ts` l. 28 a 83) son de carreras, lesiones, contratos, retiradas
   y maillots; los nueve avisos (`packages/shared/src/account/notices.ts` l. 11 a 21) tampoco tienen
   uno.
2. **El cruce de la orden con lo hecho y su porqué** (R23.6): «tu cita era el km 80; a esa altura tu
   grupo estaba cerrando un intento y tu apetito era 0,04. Es donde el jugador aprende, y hoy no
   existe» (`docs/tactica.md` l. 4870 a 4873). Ese apetito no sale del bucle, y ni siquiera se
   calcula en el km de la cita si el grupo del corredor no tira intento (mapa 01 §3).
3. **Una explicación para cualquier etapa propia**, no solo la última, y un sitio único donde leerla.
4. **Una regla de entrada de los cambios.** Hoy un cambio del motor entra al desplegar. Son dos
   servicios de Railway, `web` y `tick`, cada uno con su motor compilado, y el día siguiente lo corre
   el que gane el candado (mapa 01 §6; `docs/ops.md` l. 276 a 301 pide comprobar a mano que los dos
   están en el mismo commit, y no dice qué dispara el despliegue ni de qué rama). La versión entra en la
   semilla de cada etapa (`stageSeed`, `stageRun.ts` l. 88 y 490), así que una subida cambia el azar
   de todo lo que se corra después. Hay dos precedentes de entrada cuidada de un cambio en un mundo
   vivo, los dos de la v87: congelar antes de desplegar (`ops.md` l. 303 a 341) y la transición de
   diez días de juego (`ops.md` l. 343 a 363).
5. **La versión con que se corrió una etapa, a la vista del jugador.** Se guarda en
   `stage_snapshots.engine_version` y en `stage_timelines.engine_version`, y ninguna ruta de jugador
   la sirve: solo la de administración (mapa 02 §8).
6. **El aviso de que el motor cambia** en las condiciones de uso: `apps/web/src/pages/Terms.tsx`
   (l. 13 a 47) no lo dice, y `docs/encargos.md` (l. 801 a 802) lo pedía para la beta.

### 2.4 Lo que el dueño decidió después del encargo y acota a E5

1. **El juego manda dos correos y ninguno más** (recuperar la contraseña y confirmar el registro;
   `docs/diseno/e4-cuenta/00-encargo.md` §9.3). Una nota de versión no va nunca por correo.
2. **Los avisos son solo del navegador y de la app** (`docs/cuenta.md` §13, l. 1526 a 1832): un
   catálogo cerrado de nueve, `NOTICE_DAILY_CAP` de 3 al día, silencio de 22 a 8, y cada aviso con su
   gemelo en la web para quien no tiene avisos. Un aviso nuevo entra por ese catálogo y con esas
   reglas.
3. **Nada destripa** (`docs/retransmision.md` §11.9, l. 7230 a 7284, y D-42): ningún aviso ni pantalla
   enseña un resultado que el jugador aún no ha visto. Toda ruta declara su política de destripe o el
   servicio no arranca (§14.5), y lo que cuente una etapa se lee a horizonte: la «Last race» es la de
   la última etapa CONOCIDA (D-47).
4. **Las pantallas nuevas entran por la puerta de E3** (`docs/visual.md` l. 3630 y su §5.5).
5. **Sobre la pregunta 7**, textual: «El motor no debe cambiar tanto una vez que el juego lo
   consideremos acabado, testeado, y hagamos el reset.» (`docs/agenda.md` l. 353 a 354). La agenda
   discrepa con tres datos y propone la regla como «un seguro barato» (l. 355 a 376).
6. **El dueño era el único jugador** el 10 de octubre («El dueño es hoy el único jugador»,
   `docs/diseno/e2-retransmision/implementacion.md` l. 17) y el 19 de noviembre
   (`docs/diseno/e4-cuenta/00-encargo.md` l. 309 a 310). Esas dos frases son de documentos. Con sus
   palabras lo dijo el 22 de octubre: «y si lo hay ahora mismo puedes borrar, no hay jugadores aun
   salvo yo» (`docs/diseno/e3-visual/00-encargo.md` l. 369 a 370; mapa 03, [DUEÑO 24]). Desde E4 las
   cuentas nuevas las aprueba un administrador por tandas. Si hoy hay más jugadores se le preguntó al dueño, que aceptó seguir con
   la hipótesis de que sigue siendo el único (§9.1, punto 1).
7. **El mundo de hoy ya nació de un reinicio, y los documentos anuncian más.** La frase «El mundo de
   producción se reinicia antes del lanzamiento» (`docs/ops.md` l. 328 a 329) se escribió el 26 de
   septiembre de 2026, seis días antes del reinicio que ya se hizo: el 2 de octubre el mundo de
   producción se borró entero y empezó uno nuevo (`docs/ops.md` l. 409). Lo que apunta a otro
   reinicio es `docs/agenda.md` l. 35 (un reset «al pasar de pruebas a juego de verdad», atribuido al
   dueño sin comillas) y `docs/retransmision.md` l. 3 («el dueño anuncia más reinicios»). No hay
   frase textual suya ni fecha (mapa 03, [DOC 3] y [DOC 16]). El dueño aceptó seguir con la hipótesis
   de que sigue previsto (§9.1, punto 1).
8. **Hay una regla escrita antes, que nadie citaba**: el paso 47 del plan fundacional, «parches
   semanales que solo tocan constantes y UI (jamás el contrato del motor a mitad de temporada), notas
   de parche públicas» (`MVP.md` l. 180). Choca con la regla aceptada el 23 de diciembre, porque las
   constantes son justo lo que calibra un atributo (mapa 03, [DOC 6] y C1).

### 2.5 Producción hoy

`GET https://www.cyclingstar.app/health`, el 23 de diciembre de 2026 a las 16:15 UTC:
`engineVersion` 91, `gameDay` 329, `tickIntervalMinutes` 360, `broadcastWatch` y `spoilerMode` en
`on`. De ahí, calculado: el mundo nació el 2 de octubre de 2026 a las 07:18:31 UTC (coincide con
`docs/ops.md` l. 292 a 293); un día de juego son 6 horas y una temporada, 364 días de juego, o sea
**91 días reales**; y el mundo llega al día 364, el primer cambio de temporada con E2 encendido,
el **1 de enero de 2027 a las 07:18:31 UTC**, si nadie lo avanza a mano (`packages/db/src/rollover.ts`
l. 220 a 221; mapa 01 §7). La pantalla cuenta desde 1: enseña `Day 364 · S1` durante ese día y
`Day 1 · S2` desde las 13:18:31 UTC. Ninguna de las 842 carreras cruza de temporada: hay un hueco de
64 días de juego sin carreras, 16 reales, que en producción va del 18 de diciembre de 2026 al 3 de
enero de 2027.

### 2.6 Nombres que chocan

- **E5** aquí es el encargo de `docs/encargos.md`. En `docs/epics.md` (l. 255) E5 es la épica del
  clima, ya hecha.
- **El 17d** aquí es el paso de la táctica (`docs/tactica.md` l. 6979). En
  `docs/diseno/e3-visual/implementacion.md` hay otro 17d, el del maillot del NPC, que no tiene nada
  que ver.
- **Replay**: `StageReplay.tsx` es la página de la etapa. «Volver a correr la etapa» es simularla
  otra vez desde su snapshot, que es lo que `checkReplay` guarda.
- **Report**, la pestaña y la página del acta de una etapa (desde W4, la tabla del resultado); **`Your last race`**, el panel del
  corredor; **el parte**, `StageEffort`. Son tres cosas.
- **Cambio de temporada** es lo que el código llama `rollover`.

### 2.7 Lo que los mapas corrigieron de este §2

Los mapas 01 y 02 desmintieron o matizaron trece afirmaciones de este §2 (cada uno las lista en el
punto 8 de su resumen, con las líneas que este fichero tenía en el commit `5dc4a3f`). El orquestador
las comprobó y están ya corregidas arriba, cada una con su mapa. **Donde este fichero y un mapa se
contradigan, vale el mapa.**

El mapa 03 (el corpus) corrigió cuatro cosas más, ya escritas en su sitio: el reinicio pendiente se
apoyaba en una frase anterior al reinicio que ya se hizo (§2.4, punto 7); que el dueño era el único
jugador tiene también una frase suya (§2.4, punto 6); faltaba la regla del plan fundacional (§2.4,
punto 8); y la regla por clases tiene que decir qué pasa con el cambio que encaja en dos clases a la
vez, no solo con el que no encaja en ninguna (§9.1, punto 2). El mapa 03 cita las líneas de este
fichero tal como estaban en el commit `b6df331`.

Las propuestas y los juicios corrigieron cuatro cosas más de los mapas, ya escritas en ellos y
comprobadas por el orquestador en el código y en la bitácora: el dueño sí contestó a la pregunta que
dejó la v91, en el código (mapa 03 §3.2 y §5); la forma de la orden guardada sí dice si había hoja
(mapa 02 §2); de las siete metas del día el motor solo deriva algo de cuatro (mapa 01, punto 4 del
resumen); y las cifras de la v91 que daba el mapa 03 eran las de después del arreglo (mapa 03 §3.2).
Las propuestas y los juicios citan las líneas de los mapas y de `01-fase-propuestas.md` tal como
estaban en el commit `919a3f2`, antes de estas correcciones.

## 3. Las preguntas que el diseño tiene que contestar

No son las secciones del documento: son lo que ninguna propuesta puede dejar sin decidir.

**Las notas.** Qué cambios merecen nota y cuáles no (un cambio de conducta, una constante, una
observación que no mueve ninguna carrera, un cambio solo de pantalla). Quién la escribe, cuándo y
quién la aprueba. Qué relación tiene con `docs/balance.md`, que seguirá siendo el registro de quien
toca el motor: una fuente o dos, y cómo se evita que diverjan. Dónde se guarda (un fichero del
repositorio, una tabla) y dónde se lee. Su forma: título, qué cambia, qué notarás, desde cuándo, qué
puedes hacer. Qué prueba obliga a que una subida de `ENGINE_VERSION` no llegue a producción sin su
nota. Si se escriben hacia atrás las 91 versiones o se empieza de cero con un «así corre hoy». Si
avisa por el navegador y con qué texto. Cómo quedan para E10.

**«Por qué perdí».** De qué etapas (la última, cualquiera propia), de quién (el corredor propio; los
de su equipo cuando haya mánagers es de E9). Con qué datos, pieza a pieza, y qué frase sale de cada
dato. Qué estructura tiene: la orden, lo que pasó, dónde se decidió, por qué, qué cambiar. Qué
significa «verificable» sin entregar el snapshot: a qué puede ir el jugador a comprobar cada frase.
Qué se dice cuando el dato no existe, porque inventar un porqué es peor que callarlo. Qué pasa con
las etapas sin línea, las cronos, los abandonos y las etapas corridas con otra versión. Si vale
también para «por qué gané». Cuánto cuesta servirlo. Y el horizonte: nada de una etapa velada.

**La regla.** Las tres familias (cualquier momento; solo en el cambio de temporada; por clases) con
lo que cuesta cada una en este juego: una temporada son 91 días reales, así que «solo en el cambio de
temporada» son cuatro ventanas al año, y un defecto no espera tres meses. Qué clases hay, quién
decide a cuál pertenece un cambio y con qué criterio medible. Qué es «entrar»: desplegar, o empezar a
valer un día de juego. Qué pasa con una vuelta a medias. Con cuánta antelación se avisa. Y qué vale
mientras el mundo sea de pruebas.

## 4. Qué leer del repositorio (mínimo del encargo, ampliado)

- **El motor**: `packages/engine/src/constants.ts` (la historia de versiones, en el comentario que
  termina en `ENGINE_VERSION`, l. 853), `sim/raceRadio.ts` (`checkReplay`), `stage/types.ts`
  (`StageInput`, `StageOutput`, `StageEffort`, `RaceEvent`, `StageProbe`, `Incident`),
  `stage/simulate.ts` en lo que emite y en lo que decide sin emitir, `stage/events.ts`, `stage/rng.ts`
  (`stageSeed`), `index.test.ts` (la prueba de la versión, l. 387 y l. 469), `Claude.md`.
- **Datos**: `packages/db/src/schema.ts` (`stage_orders`, `stage_results`, `stage_snapshots`,
  `stage_timelines`, `race_watch`, `rider_daily_log`, `news`, `notice_log`, `worlds`), `stageRun.ts`,
  `raceReport.ts`, `timelines.ts`, `horizon.ts`, `rollover.ts`, `tick.ts`, `notices.ts`, `news.ts`,
  `transicionE1.ts`, `raceRoutes.ts`.
- **API**: `apps/api/src/routes/riders.ts` (`last-race`), `routes/races.ts`, `routes/broadcast.ts`,
  `routes/admin.ts` (el snapshot), `routes/health.ts`, `routes/notices.ts`, `stageReplay.ts`,
  `stageHistory.ts`, `chronicle.ts`, `spoiler.ts`, `push/`, y los tests del velo
  (`spoilerRegistry.test.ts`, `spoilerCanary.test.ts`).
- **Web**: `apps/web/src/components/LastRaceReport.tsx`, `LastRaceReady.tsx`, `RaceEffortLog.tsx`,
  `apps/web/src/pages/Home.tsx`, `RiderProfile.tsx`, `StageReport.tsx`, `StageWatch.tsx`,
  `RaceOrders.tsx`, `News.tsx`, `HowToPlay.tsx`, `Terms.tsx`, `apps/web/src/domain/narration.ts`,
  `raceOrdersAdvice.ts`, `apps/web/src/notifications/push.ts`, `App.tsx` (las rutas).
- **Compartido**: `packages/shared/src/broadcast/timeline.ts`, `wire.ts`, `cues.ts`,
  `packages/shared/src/news.ts`, `account/notices.ts`, `contracts.ts` (`lastRaceResponseSchema`,
  `stageEffortSchema`, `healthSchema`).
- **Documentos**: `docs/encargos.md` y `docs/agenda.md` (lo del §1), `docs/balance.md` (la cabecera;
  de la v79 al final, l. 14695 a 18095; la v91, l. 17909 a 17981; la corrección del paso 12,
  l. 18004 a 18031; y todo lo que el dueño ha dicho de versiones, cambios, quejas y de no entender
  una carrera), `docs/tactica.md` (R22, R23 y el paso 17), `docs/retransmision.md` (§11.9, §12, §14.5,
  §19.2 a §19.5 y §20, DD-25), `docs/cuenta.md` (§13 y §20), `docs/visual.md` (§5.5 y l. 3630),
  `docs/ops.md` (despliegue y las dos transiciones de la v87), `docs/epics.md`, `docs/motor.md`,
  `SPEC.md` (§6.1, §6.15, §6.17 y §6.18), `docs/navegacion.md`.
- **Los mapas de `mapas/`** (y `mapas/00-versiones-git.md`). Son la base de hechos: no repitas su lectura del
  código salvo para comprobar algo dudoso, y si el mapa se equivoca, dilo con la línea.

## 5. Las fronteras: lo que E5 roza y no es suyo

Si E5 los toca, se escribe la frontera y se sigue.

| Encargo                      | Lo que es de E5                                                                                                                                                                                                                                                                                                                                                                                                                            | Lo que no                                                                                                                                                                                                                                  |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| El motor                     | decir qué cambios se cuentan y cuándo entran; leer lo que el motor ya emite. **`ENGINE_VERSION` sigue en 91 y ninguna carrera cambia.** Si una propuesta necesita que el motor guarde algo más, lo dice, lo justifica y le pone precio: observar no sube la versión (`docs/retransmision.md` §19.5, regla 1), pero tocar `packages/engine/` cuesta los ocho tramos de bancos del CI. El dueño lo permite con una condición (§9.1, punto 3) | cambiar una regla, una constante o una tirada; la táctica y el entrenamiento                                                                                                                                                               |
| La táctica (su 17d)          | el cruce de la orden con lo hecho (R23.6), que reescribe `getRiderLastRaceReport` y conserva el horizonte                                                                                                                                                                                                                                                                                                                                  | el consejo de antes de correr (R22.G, `raceOrdersAdvice`), las órdenes y sus palancas                                                                                                                                                      |
| E2 · la retransmisión        | leer el acta, la voz y la línea, a horizonte                                                                                                                                                                                                                                                                                                                                                                                               | cambiar lo que se graba, el formato de la línea, `Watch`, `Report` o el velo, con una excepción que el dueño permite: pedir un enlace que abra `Watch` en un km, en un PR aparte (§9.2). E2 no añade al acta nada que explique una derrota |
| E3 · el sistema visual       | decir qué pantallas y qué componentes nuevos hacen falta                                                                                                                                                                                                                                                                                                                                                                                   | el sistema: lo nuevo entra por su §5.5                                                                                                                                                                                                     |
| E4 · la cuenta               | pedir un aviso nuevo por su catálogo, con sus topes; proponer la frase de las condiciones                                                                                                                                                                                                                                                                                                                                                  | el envío, el permiso, la baja, `Terms` y su versión                                                                                                                                                                                        |
| E6 · la experiencia          | decir qué pantallas hay y qué preguntas contestan                                                                                                                                                                                                                                                                                                                                                                                          | dónde viven en los menús, el tutorial, el primer mes                                                                                                                                                                                       |
| E7 · el gobierno del mundo   | la regla de cuándo entra un cambio y lo que se le cuenta al jugador                                                                                                                                                                                                                                                                                                                                                                        | quién tiene permiso para publicar o corregir una nota, los papeles, el registro de auditoría                                                                                                                                               |
| E9 · el juego entre personas | la explicación del corredor propio                                                                                                                                                                                                                                                                                                                                                                                                         | lo que un mánager ve de sus corredores humanos, y lo que se ve de las órdenes de otro                                                                                                                                                      |
| E10 · el multiidioma         | notas y explicaciones como plantilla y datos, nunca texto guardado ya redactado si se puede evitar (`docs/retransmision.md` §12.11)                                                                                                                                                                                                                                                                                                        | las lenguas                                                                                                                                                                                                                                |
| E13 · la enciclopedia        | nada                                                                                                                                                                                                                                                                                                                                                                                                                                       | la historia del mundo y sus récords                                                                                                                                                                                                        |

## 6. El método (el de `docs/diseno/README.md`, en modo ahorro)

E5 es pequeño y el dueño pide gastar pocos tokens. Se hacen todas las fases, con menos agentes, **uno
a la vez** y del mismo modelo que el orquestador. El modelo más reciente es `docs/diseno/e4-cuenta/`.

| Fase                      | Quién                                                                       | Salida                                                                                    |
| ------------------------- | --------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| 0. Reconocimiento         | el orquestador                                                              | `00-encargo.md`, `ESTADO.md` y las preguntas al dueño                                     |
| 1. Mapas                  | 3 cartógrafos                                                               | `mapas/01..03-*.md` (150 a 300 l. cada uno)                                               |
| 2. Propuestas             | 2 proponentes independientes                                                | `propuestas/<lente>.md` (300 a 500 l.)                                                    |
| 3. Juicios                | 2 jueces: el motor y el coste; la cobertura y la fidelidad al dueño         | `juicios/<foco>.md` y `.json`                                                             |
| 4. Síntesis               | 1 arquitecto y 1 redactor                                                   | `juicios/veredicto.json`, `borrador/00-esqueleto.md`, glosario, decisiones `D-nn` y el v0 |
| 5. Refutación             | 2 refutadores: contra el motor y el código; por cobertura y contra el dueño | `refutaciones/hallazgos-*.json`                                                           |
| 6. Corrección y auditoría | 1 corrector y 1 auditor                                                     | `refutaciones/correcciones.json` y `resultado-final.json`                                 |
| 7. Ensamblado             | el orquestador                                                              | `docs/transparencia.md` y el PR en borrador                                               |

**Los tres mapas**, para que cada agente sepa dónde está cada hecho:

1. `mapas/01-motor-y-replay.md` · **El motor, el replay y las versiones**: qué entra y qué sale de
   una etapa, qué se congela y dónde, qué hace de verdad `checkReplay`, el RNG sembrado y la semilla,
   qué sabe el motor de cada corredor y de cada decisión y qué de eso llega a algún sitio guardado,
   qué le pasa a cada pieza con una subida de versión, cómo llega hoy un cambio a producción, el
   cambio de temporada y las ventanas del calendario.
2. `mapas/02-lo-que-se-cuenta.md` · **Lo que E2 ya cuenta, lo que la API manda y lo que la web
   enseña**: las cuatro piezas del §2.2 de punta a punta (dato, ruta, política de destripe y
   pantalla), las órdenes que el jugador da frente a las que el informe enseña, lo que se ve hoy de
   una versión, las noticias y los avisos como canales posibles de una nota, y las reglas del velo y
   de E3 que una pantalla nueva tiene que cumplir.
3. `mapas/03-corpus.md` · **El corpus del dueño**: lo que ha dicho de versiones, de cambios del
   motor, de quejas y de no entender una carrera, con cita textual, fichero, línea y fecha o versión
   (`[DUEÑO n]`); lo que dicen los documentos (`[DOC n]`); el ritmo real de las subidas de versión; y
   las contradicciones.

Las instrucciones de cada fase van en su fichero (`00-fase-mapas.md`, `01-fase-propuestas.md`…), que
el orquestador escribe antes de lanzarla.

## 7. Reglas de escritura, para todos

1. **Castellano**, en el registro de `docs/cuenta.md` y `docs/retransmision.md`: preciso, sin
   relleno, sin marketing. **Todo lo que ve el jugador va en INGLÉS** (regla de `Claude.md`): las
   notas, la explicación, los avisos y las pantallas se escriben enteros y se etiquetan
   («(pantalla)», «(aviso)», «(nota)»).
2. **Toda afirmación sobre el código cita fichero y líneas.** Toda cifra dice si es **medida** (y
   cómo) o **estimada**. Si no lo sabes, escribe «no lo sé» o «no está en el código»; inventar es el
   peor fallo posible.
3. **Nada de rayas ni guiones en medio de una frase** (ni la raya larga, ni la corta, ni un guion
   entre espacios). Se usan comas, paréntesis, dos puntos o punto y seguido. Los rangos se escriben
   con «a» («l. 353 a 372»). Solo se admite un guion en un título del tipo `Título - Subtítulo`. Si un
   texto literal del código lleva una raya, se cita en un bloque de código o se resume sin ella.
4. **Valores concretos, no adjetivos.** Una regla es una condición que un test puede comprobar; un
   plazo, una cifra en días de juego y en días reales; una pantalla, sus textos enteros; una nota de
   ejemplo, escrita entera sobre una versión de verdad (la v91 sirve: `docs/balance.md` l. 17909 a
   17981).
5. Las reglas de `Claude.md` siguen valiendo: TypeScript estricto (prohibido `any`), Zod en los
   bordes, migraciones solo con drizzle-kit, `pnpm exec` y nunca `npx`. E5 no cambia ninguna carrera.
6. Cuando cites al dueño, cita **textual** y di de dónde (fichero, línea y fecha o versión).
7. `prettier --check .` corre en el CI sobre todo `docs/`. No alinees tablas a mano: el orquestador
   pasa `prettier` antes de cada commit.
8. **Producción (https://www.cyclingstar.app), solo GET de lectura.** Todo lo demás, en local.
9. **Nunca `playwright install`**: Chromium está en `/opt/pw-browsers`. Los temporales, en el
   scratchpad y nunca en `/tmp` a secas; un `rm` con una ruta en variable, siempre con
   `"${S:?}/..."`.
10. **Informe final al orquestador: 12 líneas como máximo.** Qué fichero has escrito, cuántas líneas,
    las 3 a 5 cosas más importantes y lo que no has podido comprobar. El valor va en el fichero.
11. No edites ficheros de otros agentes salvo que tu rol lo diga. No hagas commits ni push: lo hace
    el orquestador. GitHub, si hiciera falta, solo con `gh api`.

## 8. El entorno de trabajo

El repositorio está en `/home/user/cyclingstar`, en la rama `claude/charming-mendel-7mr051`. **El
directorio en que arranca la sesión es otro proyecto (`/home/user/HIS`) y no se toca ni se lee**: usa
siempre rutas absolutas.

El scratchpad es `/tmp/claude-0/s/230765195354/scratchpad`. Dentro, `repo/` es un clon de `8e2eb4e`
con las dependencias instaladas (`pnpm install --frozen-lockfile`) y compilado (`pnpm exec tsc -b`):
úsalo para correr el motor, los tests o la API sin tocar el repositorio (comprobado:
`pnpm exec vitest run packages/engine/src/sim/raceRadio.test.ts -t checkReplay` pasa). Cada agente
trabaja en su propio subdirectorio (`<scratchpad>/<tu-rol>/`).

**El clon es completo desde el 23 de diciembre por la tarde** (712 commits en `main`, del 30 de julio
al 23 de diciembre de 2026): hay historia de git. El orquestador midió con ella cuándo llegó cada
versión del motor a `main` y lo dejó en `mapas/00-versiones-git.md`, que hay que leer con los mapas:
las 91 versiones entraron entre el 30 de julio y el 2 de octubre de 2026, y desde entonces
`ENGINE_VERSION` no ha cambiado. Las instrucciones con que se lanzaron los mapas decían que no había
historia, porque se escribieron antes: vale lo que dice este párrafo. El clon de `<scratchpad>/repo`
sigue sin historia: `git log` se pide en `/home/user/cyclingstar`.

## 9. Lo que el dueño ha añadido durante el diseño

### 9.1 Las preguntas de la fase 0 (23 de diciembre de 2026)

El orquestador le hizo cuatro preguntas, cada una con su recomendación delante. **El dueño contestó
el mismo día, textual: «Usar recomendaciones».** Las cuatro quedan así, y mandan sobre todo lo demás
de este fichero:

1. **El mundo de hoy es de pruebas.** La pregunta era si hay ya más jugadores que él y si sigue
   previsto reiniciar el mundo antes de abrir, con la hipótesis «sigues siendo el único, y habrá
   reinicio». El dueño aceptó seguir con la hipótesis; **no afirmó el hecho con sus palabras**. Se
   diseña con ella, la regla tiene dos tiempos (el mundo de pruebas de hoy y el mundo abierto de
   después del reinicio) y el documento final la deja como decisión del dueño con su valor por
   defecto, diciendo qué cambia si ya hay más jugadores o si no hay reinicio.
2. **La regla de cuándo entran los cambios del motor es por clases.** Lo aceptado, textual de la
   pregunta: «Los arreglos de defectos entran cuando estén listos, con su nota. Lo que cambia cuánto
   vale un atributo o una orden entra solo en el cambio de temporada, avisado antes. Mientras el
   mundo sea de pruebas, todo entra cuando esté, con su nota.» El diseño tiene que convertirlo en
   clases con un criterio que un test o una persona puedan comprobar, decir quién decide la clase de
   un cambio y qué pasa con el que no encaja en ninguna y con el que encaja en las dos. No es un caso
   raro: de las 26 versiones que van de la v66 a la v91, doce no caen en ninguna de las dos clases y
   tres (la v72, la v90 y la v91) caen en las dos (mapa 03 §3.2).
3. **E5 puede pedir al motor que guarde algo más, solo observando**, sin cambiar ninguna carrera ni
   subir la versión, como hizo E2 con sus tres ganchos, con dos condiciones: **solo si los mapas
   demuestran que lo guardado no basta** para decir el porqué, y **en un PR aparte**.
4. **«Verificable» quiere decir que cada frase de la explicación apunta a un momento guardado** que
   el jugador puede ir a ver en `Watch` o en el acta. Sin sellos criptográficos y sin darle la
   entrada de la etapa. **El mapa 02 (§4) corrige el supuesto de la pregunta**: hoy no hay acta
   redactada que ir a ver (desde W4 `Report` es la tabla del resultado) y ninguna URL abre `Watch` en
   un km ni en un segundo. El dueño lo resolvió el mismo día (§9.2).

Lo que el dueño NO ha decidido, y sigue siendo del diseño proponerlo con su valor por defecto: con
cuánta antelación se avisa un cambio que espera al cambio de temporada, si se escriben hacia atrás
las notas de las versiones pasadas, si una nota se anuncia con un aviso del navegador, y de qué
etapas se da la explicación.

### 9.2 El enlace a un momento de `Watch` (23 de diciembre de 2026)

Al enseñarle los mapas 01 y 02, el orquestador le preguntó, textual: «¿Puede E5 pedirle a `Watch` un
enlace que abra la etapa en un km concreto, en un PR aparte? Recomiendo que sí. Sin él, la
explicación solo podría decir «abre la etapa y busca el km 143».» **El dueño contestó, textual:
«Ok», y lo confirmó después: «Era un si al enlace.»** Queda así, con el mismo rango que las
cuatro de §9.1:

5. **E5 puede pedirle a `Watch` un enlace que abra una etapa en un km concreto.** Es lo único que E5
   le pide a `Watch`: ni otro modo, ni otra pantalla, ni un cambio en lo que se graba. Va **en un PR
   aparte**, como el gancho del motor, así que el diseño tiene que decir qué enseña la explicación
   mientras ese PR no esté. El enlace obedece al velo como todo lo demás: no abre nada de una etapa
   que el jugador no ha visto.

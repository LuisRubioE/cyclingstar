## 5. La regla de cuándo entra un cambio

### 5.1 Las clases y su criterio

El encargo pedía pesar tres familias de regla. **En cualquier momento**: es lo que hubo, 26 números en veinte días (mapa 03 §3.2), y cuesta que lo que vale un atributo o una orden cambie con una vuelta a medias. **Solo en el cambio de temporada**: son cuatro ventanas al año y hasta 75 días reales de espera entre una y la siguiente, y cuesta que un defecto a la vista siga corriendo todo ese tiempo; siete de los nueve arreglos de esa serie nacieron de algo que el dueño vio en una carrera de producción (mapa 03 §3.2). **Por clases**, que es la que eligió el dueño (D-00b): el arreglo entra cuando está y lo demás espera a la ventana, y cuesta un criterio que diga qué es cada cosa y que se pueda comprobar. La clase se escribe en `cls` (D-36) y sale de tres preguntas de sí o no, en este orden, que la plantilla del PR hace y `rule.test.ts` repite sobre casos de verdad (bajo la tabla). Antes de las tres va una que no es del motor: lo que cambia datos guardados del mundo o sus reglas de creación sin subir la versión es `world`.

| Clase | Criterio | Cuándo entra, con el mundo abierto | Nota | Ejemplos de verdad (mapa 03 §3.2 y §3.3) |
| --- | --- | --- | --- | --- |
| `fix` | cambia algún resultado, y `contradicts` cita el texto escrito antes del cambio que el motor incumplía | cuando está lista | sí, con el cambio; si toca hojas guardadas, antes (§5.4) | v71 (un pinchazo yendo solo en cabeza costaba 139 s), v72, v75, v77, v79, v83, v84, v86 y v91 |
| `season` | todo lo demás que cambia un resultado: lo que vale un atributo o una orden, una mecánica nueva, una recalibración, los recorridos | solo en la ventana entre temporadas (§5.3) | sí, anunciada antes (§5.4) | v66 a v70, v74, v78, v81 (cinco capas de una vez), v82 y v87 a v89 |
| `telling` | no cambia ningún resultado y cambia lo que se emite o se enseña del corredor | cuando está lista | solo si una pantalla lo enseña | v73 y v85 |
| `world` | cambia datos guardados del mundo o sus reglas de creación sin subir la versión: una migración, un guion, un reinicio | como una `season` si cambia algo que corre; si no, cuando está lista (D-43) | sí; la del reinicio, 7 días reales antes (DD-13) | la migración 0043, que solo tocó bots; el reinicio; el cambio ya anunciado de los bots de cinco estrellas |
| `silent` | no cambia ningún resultado y ninguna pantalla enseña nada distinto; `identity` dice con qué se midió | cuando está lista | no | v76, v80 y `533af5f` |

1. ¿Cambia el resultado de alguna etapa? Se mide con las cuatro huellas selladas del banco (`packages/engine/src/stage/attribution.test.ts` l. 550 a 574) y con los bancos que el PR ya corre por tocar el motor, y `identity` dice cuáles y con qué orden. Si no cambia: `silent`, cuando ninguna pantalla enseña nada distinto, o `telling`, cuando cambia lo que se emite o se enseña del corredor.
2. Cambia alguno. ¿Cita el PR en `contradicts` el texto, escrito antes del cambio, que el motor incumplía, y trae el test que fallaba? Si sí, `fix`. Vale como texto una pantalla, una regla de `SPEC.md` o de `docs/`, un invariante con test, una cuenta física (un reloj no se regala) o una decisión fechada del dueño que lo declara defecto. No vale una banda de `packages/engine/src/sim/targets.ts`: ajustar a una banda es calibrar (O-20).
3. Todo lo demás que cambia un resultado: `season`.

### 5.2 El cambio que no cae en ninguna clase y el que cae en dos

Es el caso normal y no el raro: con las dos clases de la frase del dueño, doce de las veintiséis versiones no caían en ninguna y tres caían en las dos (mapa 03 §3.2; D-37). **Ninguna** ya no puede pasar, porque la pregunta 3 es «todo lo demás». Las doce caen así: las cinco que cambian cómo corre el pelotón (v67, v68, v78, v81 y v82) y las tres de recorridos (v87, v88 y v89) son `season`; las dos de relato (v73 y v85), `telling`; y las dos dormidas (v76 y v80), `silent`, y es `season` el cambio que las despierte, que será otra subida (X-19).

**Dos** (v72, v90 y v91), con tres reglas. Primera: un número, una clase. Si el cambio se puede partir, se parte en dos PR y dos números: la v90 habría sido una `season` (el maillot, del 4 % en diez atributos al 1,5 % en uno) y una `fix` (el grupo descolgado que volvía con 22 s de regalo). Segunda: si no se puede partir, manda la clase más lenta. Tercera, para el arreglo que cambia lo que hace una orden (v72 y v91): es `fix` solo si `contradicts` cita el texto de pantalla que ya prometía lo que el motor pasa a hacer, o la decisión fechada del dueño; lleva `touches` no vacío y `canDo`; si no, es `season`. La v91 lo cumple: la pantalla dice `Conservative — saves energy and only reacts.` (`apps/web/src/domain/labels.ts` l. 67). Que esos arreglos esperen es DD-03. En la duda entre `fix` y `season`, `season`. `rule.test.ts` lleva las 26 versiones como tabla de casos (I-26); la clase de cada una es juicio de incremental §3.1 sobre la tabla de mapa 03 §3.2, no una medida:

| Clase | Versiones | Cuántas |
| --- | --- | --- |
| `fix` | v71, v72, v75, v77, v79, v83, v84, v86 y v91 | 9 |
| `season` | v66, v67, v68, v69, v70, v74, v78, v81, v82, v87, v88 y v89 | 12 |
| partida en una `season` y una `fix` | v90 | 1 |
| `telling` | v73 y v85 | 2 |
| `silent` | v76 y v80 | 2 |

### 5.3 Qué es «entrar», la ventana y los dos tiempos

**Entrar es desplegar** (D-38). Un cambio entra con el primer tick que corre el proceso nuevo, y desde ahí cada etapa guarda su versión en `stage_snapshots.engine_version`: «desde cuándo» es un dato de cada etapa, no una fecha que alguien apunta (§6). **Entrar en el cambio de temporada es desplegar dentro de la ventana.** No hace falta que el motor sepa correr con dos versiones: basta con no fusionar fuera de ella. El precio, dicho: una rama `season` espera sin fusionar hasta 75 días reales y repite sus bancos contra el `main` de ese día.

**La ventana** va del día 308 de una temporada al día 7 de la siguiente, contando los días desde 0 como mapa 01 §7: la última etapa del calendario es del día 307 y la primera carrera sale el día 8. Son 64 días de juego, 16 reales, sin ninguna carrera. La pantalla cuenta desde 1 (`seasonPosition`, `packages/shared/src/time.ts` l. 61 a 70), y en su cuenta va del día 309 al día 8. No se teclea (I-35): la calcula `seasonWindow`, pura y en `rule.ts`, del calendario que le pasa quien puede importar el motor (`calendarForSeason`, `packages/engine/src/index.ts` l. 100 a 113), que son el test de `apps/api` y el guion `scripts/engine-window.mjs`; y un test fija los dos números de hoy en las dos cuentas (§11). En producción, la de hoy va del 18 de diciembre de 2026 a las 07:18:31 UTC al 3 de enero de 2027 a la misma hora (mapa 01 §7), y la siguiente, del 19 de marzo al 4 de abril de 2027 (calculada por incremental §5.2, suponiendo que el tick no se para).

**Los dos tiempos** (D-39). `ENGINE_ENTRY_RULE`, en `packages/shared/src/engineNotes/rule.ts`, vale `'test'` u `'open'`. En `'test'`, que es hoy (D-00a), todo entra cuando está listo, y el candado pide igual la entrada, su clase y su nota: lo que no se exige son las fechas ni la ventana. El hecho que los separa es un commit: el PR del reinicio de apertura pone la constante en `'open'`, por orden del dueño, y publica una nota `world` que lo dice. Si los probadores llegan antes o no hay más reinicio, la constante se quedaría en `'test'` y la regla no regiría nunca (O-42): qué otro hecho abre entonces el mundo es DD-01.

### 5.4 La antelación, una vuelta a medias, la urgencia y la excepción

| Caso, con el mundo abierto | Regla | Constante |
| --- | --- | --- |
| una `season` | la nota se fusiona como `announced`, sin el código, antes de que el cambio entre | `ENGINE_NOTICE_GAME_DAYS`: 28 días de juego, 7 reales (DD-02) |
| una `fix` con `touches` que casa con hojas guardadas | igual, para que quien tiene hojas escritas las cambie | `ENGINE_TOUCH_NOTICE_GAME_DAYS`: 4 días de juego, 1 real (DD-03) |
| una `fix` sin `touches` | ninguna: la nota sale con el cambio | ninguna |

**Una vuelta a medias** (D-41). Una `season` nunca la pilla, por construcción. Una `fix` entra aunque haya una vuelta a medias, y no espera nunca a un día sin vueltas (X-17, O-08): esa espera sería de 6 días de juego en la mediana, de 33 en el percentil 90 y de 47 como máximo (11,75 días reales; medido por el juez de cobertura), con el defecto corriendo en esa misma vuelta. Lo que protege al jugador: cada `Debrief` dice con qué versión corrió su etapa, y una versión nueva cambia también los sorteos de las etapas siguientes, porque la semilla de una etapa incluye la versión; lo dicen la regla de base `base-version-seed` (§3.7) y el texto de `/engine` (§5.6; H-08).

**La urgencia y la excepción** (D-42). La urgencia no tiene vía propia: si el tick no corre o un resultado es imposible (un tiempo negativo, un corredor en dos grupos), es `fix` y entra ya; la entrada del registro son minutos y el candado no se salta. Una `season` que no puede esperar solo entra con `override`: la decisión del dueño, con fecha y motivo, que se pinta en la nota (nota) como `Changed mid-season by decision of the game's owner: {reason}`, con la antelación corta. Una excepción escrita y a la vista cuesta más que una regla con agujeros, y de eso se trata.

A quien un cambio perjudica no se le compensa, y no se recalcula ninguna etapa corrida: es DD-11.

### 5.5 Quién decide la clase, y lo que un test comprueba y lo que no

Propone la clase quien hace el PR, en el propio PR, y decide quien fusiona. Con el mundo abierto, toda `season`, toda `world`, toda `fix` con `touches` y toda `override` esperan el sí del dueño (DD-12).

Con la regla en `'open'`, `noteProblems` comprueba (D-45): que una `season` en vigor tiene `entersSeason` y, o respetó su antelación, o lleva `override`; que una `fix` tiene `contradicts` y, con `touches`, `canDo`; y que ninguna `season` queda anunciada para una temporada ya empezada. Las fechas `announcedOn` y `mergedOn` siguen en la entrada solo para pintarse (O-13): la ventana y la antelación de una `season` las comprueba L5 (§3.4) con hechos, el día de juego leído de `GET /health` de producción (`apps/api/src/routes/health.ts` l. 24 a 41; X-15, O-29, I-12) y la fecha del commit de `main` que añadió la entrada como `announced`.

Lo que ningún test comprueba, dicho. El juicio de las tres preguntas: el test repite los 26 casos, no juzga el PR siguiente. La antelación de una `fix` con `touches`: si casa con hojas guardadas solo se sabe en producción, y la da el dueño con su sí. Y que el despliegue cayó en la ventana, porque el job mira el PR y el cambio entra al desplegar (H-04): eso se audita a toro pasado y solo, en la propia página (§6), y que un CI en rojo impida fusionar es DD-14.

### 5.6 Dónde vive la regla, y sus textos

En siete sitios, cada uno con lo suyo (D-44): `docs/transparencia.md` (el porqué); `engineNotes/rule.ts` (lo comprobable); `.github/pull_request_template.md` (la línea `Player note:` y las tres preguntas, junto a la casilla de l. 25; I-29); una línea de `Claude.md`, junto a la de l. 13; la página `/engine`, que se la dice al jugador; un párrafo de `How to play` (I-31, H-16); y una frase de `Terms`, que E5 propone y E4 coloca. Sustituye a la única regla escrita antes, `MVP.md` l. 180 («parches semanales que solo tocan constantes y UI»), que choca con la del dueño (mapa 03 §4; O-25; §15). Los textos, enteros (pantalla):

- `/engine`, mundo de pruebas: `This is a test world. The race engine can change at any time. Every change that can affect a result is listed below the day it goes live.`
- `/engine`, mundo abierto: `Fixes go live when they are ready and are listed below. A fix makes the engine do what the game already says it does. A fix can go live in the middle of a stage race: from that stage on, the race is ridden by the new version. Everything else that changes how a stage is raced waits for the break between seasons and is announced here at least 7 days before. If a change of that kind ever has to go live mid-season, it says so here, with the reason.`
- `Terms` (propuesta a E4): `The race engine changes over time. Every change that can affect a result is listed on the Race engine page. While the game is in testing, the world can be reset; a reset is announced on that page first.`
- `How to play`, párrafo `The race engine`: `Every stage is ridden by the race engine: the part of the game that takes each rider's attributes, form and orders and decides what happens on the road. The engine has a version number. When it changes, the change is listed on the Race engine page, with what you will notice and what you can do. After a stage, your debrief tells you where the stage went for your rider and which engine version raced it.`

Mientras E4 no coloque la frase, `Terms` sigue sin avisar de que el motor cambia, y la regla la dice solo `/engine`.

---

**Injertos aplicados.** I-12 (§5.5), I-26 (§5.2, §5.4 y §5.5), I-29 (§5.6), I-31 (§5.6), I-35 (§5.3).
**Objeciones resueltas.** O-08 (§5.4), O-13 (§5.5), O-20 (§5.1), O-25 (§5.6), O-29 (§5.5), O-42 (§5.3).
**Huecos rellenados.** H-04 (§5.5), H-08 (§5.4), H-14 (§5.1), H-16 (§5.6).
**Decisiones de esta sección.** 5-a: la ventana se escribe en las dos cuentas, del día 308 al 7 contando desde 0 y del 309 al 8 en la de la pantalla, y el test fija las dos. 5-b: la antelación de una `fix` con `touches` no la comprueba ningún test, porque las hojas guardadas solo están en producción: la da el dueño con su sí (DD-12). 5-c: la tabla de las 26 versiones lleva la v90 en fila propia, como partida, y no cuenta ni entre las `fix` ni entre las `season`.

**Dudas para el ensamblador.** D-38 cita `seasonPosition` en `time.ts` l. 61 a 69 y `calendarForSeason` en `index.ts` l. 101 a 113; abiertos los dos, son l. 61 a 70 y l. 100 a 113, y así van arriba. D-40 pide un día real de aviso a la `fix` con `touches` «que casa con hojas guardadas» y D-45 no la pone entre lo que se comprueba: 5-b lo dice en claro.

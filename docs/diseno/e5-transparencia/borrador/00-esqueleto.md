# Esqueleto de `docs/transparencia.md` (E5 · La transparencia del motor)

La ley del redactor de la fase 4b. UN redactor escribe todas las secciones, en el orden de §B y en un solo lote, y no reabre nada: lee el vocabulario ÚNICO (`borrador/00-glosario.md`, apartados `§G.n`), las decisiones cerradas (`borrador/00-decisiones.md`: D-00a a D-00f del dueño, D-01 a D-54 y DD-01 a DD-14), la consolidación de los juicios (`juicios/veredicto.json`: 36 injertos `I-nn`, 43 objeciones `O-nn`, 19 huecos `H-nn` y 20 contradicciones de hecho `X-nn`) y este esqueleto. Además, `00-encargo.md`, la propuesta base entera y las secciones de la otra propuesta y de los mapas que cada sección cita. Si dos de esos ficheros se contradicen, manda `00-decisiones.md`; después, el glosario; después, este esqueleto; y las propuestas al final.

**Base**: `propuestas/incremental.md`. Los jueces no coincidieron (motor-coste eligió `incremental`, 36 a 33; cobertura eligió `jugador`, 32 a 31) y se sumó: 67 frente a 65 (D-01; el cálculo, en `veredicto.json`, `ganadora`). **El margen es de dos puntos y lo da el eje del coste**: sin él ganaría `jugador`, 55 a 51. Por eso la base pone la arquitectura y el precio (ninguna migración, el registro en el repositorio, las rutas, las clases, el plan), y de `jugador` entran casi enteras las secciones que este esqueleto cita por su número: §4.2 (el hilo y el punto de giro), §4.3 (las filas `event`, `tried`, `mishap` y `points`, y sus reglas de redacción), §4.5 (la forma del gancho), §4.6 (el recibo y `watchKm`), §8 (la puerta), §3.4 (L3, el job y la declaración del PR) y §11 (los tests marcados con F). Donde la base diga otra cosa que un injerto, manda el injerto. De `jugador` no entran: la migración 0059, las tarjetas de regla, los veredictos `Happened` y `Did not happen`, `TARGET_LAST_KM`, la tercera persona, la línea del corte de versión de una vuelta ni «exactamente una» nota por versión.

**Tres cosas que no pueden faltar**, y dónde van: qué pasa con el cambio que no cae en ninguna clase y con el que cae en dos (§5.2, D-37); que una nota no depende solo de que suba `ENGINE_VERSION` (§3.1 y §3.4, D-06 y D-09); y que ninguna frase de la explicación dice más que su dato (§2, §4.3 y §4.4, D-24).

### Reglas de redacción comunes

1. Castellano en el registro de `docs/cuenta.md`: preciso, sin relleno. Todo lo que ve el jugador va en INGLÉS, entero y entre comillas invertidas, marcado «(pantalla)», «(nota)», «(frase)» o «(aviso)» la primera vez en cada subsección. Los textos de §G.10 y las frases de §G.12 se usan tal cual.
2. Nada de rayas ni guiones en medio de una frase (`00-encargo.md` §7): comas, paréntesis, dos puntos o punto, y los rangos con «a». Un literal con raya, como `Conservative — saves energy and only reacts.`, va siempre entre comillas invertidas o en bloque de código.
3. Toda afirmación sobre el código cita fichero y líneas contra `b4737c3`. Lo que la síntesis ya comprobó está en `00-decisiones.md` con su línea y se cita tal cual. Lo que el redactor afirme de nuevo, lo abre antes. Si no se sabe: «no lo sé».
4. Toda cifra dice si es **medida** (quién y con qué: «mapa 01 §7», «jugador, `hilo6.mjs`», «síntesis, `cierre.mjs`») o **estimada**. No se rehacen medidas; entre dos cifras manda la de `veredicto.json`, `contradicciones`. Los mapas se citan por sección, «mapa 0n §m». Producción, solo GET. Nada se edita fuera de `borrador/`.
5. Nombres: solo los del glosario. Los alias de las propuestas (§G.17) solo en §17. Lo que falte, en «Propuesto para el glosario».
6. Las decisiones de `00-decisiones.md` se escriben como hechos, con su evidencia. Lo que este esqueleto deja abierto se decide en «Decisiones de esta sección» (`N-a`, `N-b`). Si el redactor ve que una decisión es falsa contra el código, la escribe como está y lo dice en «Dudas para el ensamblador», con la evidencia.
7. Cada tipo y cada tabla grande se escriben enteros en UNA sección, y las demás los citan por número: `EngineNote` y `Lever` en §3.2; las notas de ejemplo en §3.6; las reglas de base en §3.7; las clases del punto de giro en §4.2; el catálogo en §4.3; el cruce en §4.4; `RiderWhy` y `CitaCode` en §4.7; las clases de cambio en §5.1; el contrato en §8.2; las pantallas dibujadas en §9; las constantes en §10; los tests en §11; los PR en §12.
8. Tipos en TypeScript estricto, sin `any`, con Zod en los bordes. Constantes por nombre, con su valor la primera vez que salen en la sección.
9. `ENGINE_VERSION` sigue en 91 y ninguna carrera cambia. El diseño base (PR 1 a 8) no toca `packages/engine/`. Lo que se pide al motor (PR 11) y a `Watch` (PR 9) va aparte, y cada sección que los nombra dice qué se enseña sin ellos.
10. Lo que decidió el dueño se cita textual, con `00-encargo.md` §9. Lo que NO ha decidido se escribe como valor por defecto y remite a su DD de §16; nunca como cosa decidida por él.
11. Ninguna frase que ve el jugador dice más que su dato: ni `because`, ni que una orden «se cumplió», ni una negación que no salga de un contador. Si hace falta una frase que no está en D-23, D-25, D-31 ni en el glosario, se propone en «Propuesto para el glosario» con su dato y su condición, y no se usa en el texto como si estuviera aprobada.
12. Nada destripa y ninguna nota va por correo (D-00f). Una etapa se cita siempre con origen y destino (D-49), y el texto de una nota o de un aviso no nombra carreras ni etapas.
13. Quien implemente es un agente sin nadie a quien preguntar: cada flujo con todos sus estados, cada constante con su valor y su porqué, cada PR con sus tests antes que su código.
14. Las tablas no se alinean a mano ni se pasa `prettier`: lo hace el orquestador.

### Formato de cada fichero

- Primera línea `## N. Título`, con el título de §B. Subsecciones `### N.m Título` solo las que «Contiene» numera, y en ese orden. Las secciones que §B marca «sin subsecciones» no llevan ninguna: si hace falta separar, una entradilla en negrita.
- El tamaño de §B es un TECHO y cuenta el fichero entero: los títulos, las líneas en blanco y el bloque de cierre. El total de §B es de 1.160 líneas y al §0 le quedan 40 para que el documento no pase de 1.200 (`03-fase-sintesis.md`). Por eso el estilo es apretado: una fila de tabla o un punto de lista es una línea; ningún párrafo repite lo que ya dice una tabla; un bloque de código no lleva líneas en blanco; y lo que haya que decir de un campo va en un comentario de su línea.
- Lo que «Escribe entero» manda va SIEMPRE entero. Si no cabe, se recorta prosa. Si aun así no cabe, la sección se pasa de su tamaño y lo dice en «Dudas para el ensamblador» con la cuenta: es preferible una sección larga a una tabla, un tipo o un texto a medias.
- Al final, tras una línea `---` y una en blanco, el bloque de cierre: cuatro líneas seguidas, sin líneas en blanco entre ellas, cada una empezando por su rótulo en negrita. `**Injertos aplicados.**` con cada id y su subsección, como `I-01 (§4.2)`; `**Objeciones resueltas.**` y `**Huecos rellenados.**`, igual; y `**Decisiones de esta sección.**` con `N-a`, `N-b` y lo que decide cada una en una frase. Donde no haya, «ninguno» o «ninguna». Todo id que §B asigna a la sección aparece en su línea, y si no se pudo aplicar se dice ahí por qué: el ensamblado comprueba que cada injerto, cada objeción y cada hueco del veredicto está en el cierre de alguna sección. Detrás, si hace falta y tras una línea en blanco, `**Propuesto para el glosario.**` y `**Dudas para el ensamblador.**`, que el ensamblado retira y que no cuentan en el tamaño.
- Se escribe en el orden de §B, guardando cada fichero al terminarlo. Si ya hay secciones en `borrador/`, se comprueban contra este esqueleto y se sigue desde la primera que falte.

---

## A. Resumen ejecutivo provisional (para el §0, que escribe el orquestador)

1. E5 son tres piezas atadas por un dato que ya existe, `stage_snapshots.engine_version`: las notas de versión, la explicación de una etapa (`Debrief`) y la regla de cuándo entra un cambio del motor.
2. No se crea ninguna tabla, ninguna columna ni ninguna migración en el diseño base, y `ENGINE_VERSION` sigue en 91. Las notas son un registro tipado en el repositorio (`packages/shared/src/engineNotes/`) y el `Debrief` se calcula al leer, de cuatro tablas que ya están congeladas.
3. Una nota no depende solo de que suba la versión: la piden tres puertas (la versión, la huella del fuente del motor y la declaración `Player note:` de todo PR) y la cierran cinco pruebas, L1 a L5.
4. El registro nace con tres notas (las dos de la v91 y la de W4) y con diecisiete reglas de base, «así corre hoy», siete de ellas atadas al motor por un test.
5. El `Debrief` dice dónde se le fue la etapa al corredor (el punto de giro, decidido por los relojes de los grupos), dónde estaba en cada punto fijo (el hilo), qué hizo, y qué hizo el motor con cada una de sus once órdenes, en cinco estados que nunca dicen que una orden «se cumplió».
6. Ninguna frase dice más que su dato: lo que el motor no guarda se dice que no se guarda, y de lo que el motor no lee (una orden entera, una forma de `When I go` y tres de las siete metas del día) se dice que no lo lee, con un test que se pone rojo el día que lo lea.
7. Cada frase lleva su recibo: de qué registro sale y desde qué km verla en `Watch`. El enlace directo es el PR 9, aparte; sin él, el recibo es texto y un enlace a la etapa.
8. La regla es por clases, con un criterio de tres preguntas: `fix` entra cuando está listo, `season` solo en la ventana entre temporadas y avisado 28 días de juego antes, `telling` cuando está listo, `world` como `season` si cambia algo que corre, y `silent` sin nota. Lo que no cae en ninguna es `season`; lo que cae en dos se parte, y si no se puede, manda la más lenta.
9. Mientras el mundo sea de pruebas todo entra cuando está, con su entrada y su nota. El hecho que abre el mundo es un commit.
10. Lo que se le pide al motor (las piernas del día y qué pasó en la ventana de la cita) va en el PR 11, solo observando, y el diseño está entero sin él.
11. Once PR, tests primero; los ocho del diseño base, unos 12 días estimados. El primero quita lo que `Your last race` dice hoy sin saberlo.
12. Catorce decisiones son del dueño (§16), todas con un valor por defecto con el que el diseño ya funciona.

---

## B. El índice del documento

| § | Título | Fichero | Líneas |
| --- | --- | --- | --- |
| §1 | Lo que ya existe y lo que el encargo daba por hecho | `borrador/01-inventario.md` | 48 |
| §2 | Principios | `borrador/02-principios.md` | 19 |
| §3 | Las notas de versión | `borrador/03-notas.md` | 178 |
| §4 | «Por qué perdí»: el `Debrief` | `borrador/04-debrief.md` | 232 |
| §5 | La regla de cuándo entra un cambio | `borrador/05-regla.md` | 84 |
| §6 | Cómo encajan las tres | `borrador/06-encaje.md` | 17 |
| §7 | Datos y migraciones | `borrador/07-datos.md` | 28 |
| §8 | La API | `borrador/08-api.md` | 116 |
| §9 | Las pantallas | `borrador/09-pantallas.md` | 120 |
| §10 | Constantes | `borrador/10-constantes.md` | 40 |
| §11 | Tests | `borrador/11-tests.md` | 40 |
| §12 | El plan por PR, tests primero | `borrador/12-plan.md` | 42 |
| §13 | Riesgos y lo que se mide | `borrador/13-riesgos.md` | 35 |
| §14 | Fronteras | `borrador/14-fronteras.md` | 21 |
| §15 | Lo que hoy dice algo falso y hay que corregir | `borrador/15-falso.md` | 22 |
| §16 | Decisiones del dueño | `borrador/16-dueno.md` | 32 |
| §17 | Apéndices | `borrador/17-apendices.md` | 86 |

Diecisiete secciones y 1.160 líneas, contando títulos, líneas en blanco y bloques de cierre. El §0 (la cabecera y el resumen) no está en la tabla porque no tiene fichero de sección: lo escribe el orquestador al final, con §A, y le quedan 40 líneas.

### §0 · Cabecera y resumen

Sin fichero de sección: reservado al orquestador, que en E4 lo escribió en `borrador/00-cabecera.md`. Unas 40 líneas. El título del documento es `La transparencia del motor: contar cada cambio, explicar cada etapa y decir cuándo entra (diseño final)`. El resumen sale de §A, revisado contra lo que las secciones acaben diciendo.

### §1 · Lo que ya existe y lo que el encargo daba por hecho

`01-inventario.md` · 48. **Contiene**: 1.1 el inventario honesto de `00-encargo.md` §2, punto por punto, en una tabla de tres columnas (lo que el encargo daba por hecho, lo que hay, de dónde sale): la versión por etapa y la semilla que la incluye; que `Report` ya no trae ni una frase, porque la crónica y la radio se quitaron en W4, y que ninguna URL abre `Watch` en un km ni en otra temporada (mapa 02 §4); que `Your last race` dice cosas que el dato no sostiene (mapa 02 §1); que nueve cambios que un jugador habría notado no subieron la versión (mapa 03 §3.3) y que doce de veintiséis no caían en ninguna clase y tres caían en dos (mapa 03 §3.2); que el dueño ya cazó un porqué falso (mapa 03 §1, [DUEÑO 11]); la única regla escrita antes (`MVP.md` l. 180); la ventana entre temporadas (mapa 01 §7); y producción hoy (`00-encargo.md` §2.5). 1.2 lo que se guarda de una etapa y lo que no: una tabla por dato (`stage_results`, sucesos, línea, parte, órdenes) con lo que permite decir y lo que no (mapa 01 §8). 1.3 lo que la síntesis comprobó en el código y cambia el diseño: el origen de la orden sale de su forma; el motor lee `effort` en cuatro sitios; la meta volante es del grupo de cabeza y la cima de toda la carrera; `datos.grupo` es un tamaño; el motor no exporta `kmDeLaCita` ni `metasDelDia`; la web no puede importar el motor; el cierre de importaciones tiene 84 ficheros y 8 de los 10 commits posteriores a la v91 lo tocan. **Escribe entero**: las dos tablas y la lista. **Forma**: 1.1 y 1.2 son tablas (de diez a doce filas y unas ocho) y 1.3 una lista de siete puntos, cada uno con su fichero y su línea, tomados de `00-decisiones.md`. **Sale de**: incremental §1; jugador §1; `00-encargo.md` §2; mapa 00; mapa 01 §3 y §5 a §8; mapa 02 §1 y §4; mapa 03 §1, §3 y §4. **Decisiones**: D-01. **Injertos**: ninguno. **Objeciones**: ninguno. **Huecos**: ninguno. **X**: ninguno.

### §2 · Principios

`02-principios.md` · 19. **Contiene**: de ocho a diez principios, cada uno con su consecuencia en una frase: ninguna frase dice más que su dato; lo que falta se dice donde habría estado; el `Debrief` explica y no aconseja; una nota no depende solo de la versión; nada nuevo se congela y todo se calcula al leer; la puerta se decide antes que nada; la regla se comprueba con tests y lo que no se puede comprobar se dice; lo que se pide al motor y a `Watch` va aparte y el diseño aguanta sin ello; el precio cuenta (ninguna migración, ningún componente nuevo). **Forma**: sin subsecciones; una lista numerada, un principio por línea. **Sale de**: incremental §2; jugador §2. **Decisiones**: D-04, D-06, D-24, D-33, D-34. **Injertos**: ninguno. **Objeciones**: ninguno. **Huecos**: ninguno. **X**: ninguno.

### §3 · Las notas de versión

`03-notas.md` · 178. **Contiene**: 3.1 qué lleva nota: la pregunta, la tabla de seis casos con ejemplos por versión y las tres puertas (D-05, D-06). 3.2 la forma de una entrada (D-07). 3.3 dónde se guarda, su relación con `docs/balance.md`, quién la escribe y quién la aprueba (D-08, D-10). 3.4 el candado, L1 a L5, con lo que no cubre (D-09). 3.5 dónde se lee, la frase que abre la página, el «desde» y el bloque `Your saved orders` (D-14, D-16). 3.6 las tres notas de ejemplo (D-12). 3.7 el pasado y la línea base (D-11, D-13). 3.8 el aviso del navegador (D-17). 3.9 cómo queda para E10 (D-18). **Escribe entero**: la tabla de 3.1; el tipo `EngineNote` con `Lever` y `EngineNoteText` (el bloque de D-07); los cinco cierres con su fichero y su mensaje; las tres notas con todos sus campos y sus cuatro cadenas (las dos de la v91 de incremental §3.6 con el `canDo` de D-12, y la de W4 de D-12), y por qué la de la migración 0043 no se publica; las diecisiete reglas de base en una tabla (`id`, `touches`, texto entero con sus marcadores, `test` o `checkedAt`, de dónde sale), con los textos de D-13 donde cambian y los de incremental §3.7 donde no, y de dónde salen los números (`engineCopies.ts`, D-13); la frase que abre la página, los tres textos del «desde» y los del bloque `Your saved orders` con su regla de casado (D-14, D-16); los textos del aviso (D-17). **Reparto** (cada cifra cuenta su título): 3.1, 17; 3.2, 55; 3.3, 6; 3.4, 12; 3.5, 14; 3.6, 24; 3.7, 28; 3.8, 9; 3.9, 4. **Forma**: el tipo de 3.2 son 46 líneas y se copia de D-07 sin añadirle nada; cada nota de 3.6 va en seis líneas, una con sus campos y una por cadena; las reglas de base de 3.7, una fila por regla. **Sale de**: incremental §3 entero (base); jugador §3.1 (las dos precisiones), §3.4 (la lista de `id` sellada, L3, el job y la declaración) y §3.6 (las hojas afectadas). **Decisiones**: D-00f, D-05 a D-14, D-16 a D-18. **Injertos**: I-04, I-10, I-12, I-15, I-16, I-17, I-21, I-29, I-30. **Objeciones**: O-03, O-05, O-06, O-09, O-13, O-16, O-19, O-24, O-31, O-34, O-35, O-37, O-43. **Huecos**: H-02, H-08, H-15, H-16, H-17. **X**: X-03, X-08, X-09, X-12, X-13, X-14, X-15, X-16, X-19, X-20.

### §4 · «Por qué perdí»: el `Debrief`

`04-debrief.md` · 232. **Contiene**: 4.1 alcance, entradas contadas en toques y los seis bloques, con lo que sustituyen de hoy (D-19, D-20, D-48). 4.2 el punto de giro y el hilo (D-21, D-22): la regla, la tabla de clases con sus cuentas medidas, las dos reglas del catálogo que salen de ahí, `came_back`, la etapa ganada, la crono, y por qué el primer intento era falso (jugador §4.2, en dos frases). 4.3 el catálogo (D-23) y las frases dudosas cerradas una a una (D-24). 4.4 el cruce de las once palancas (D-25), de quién era la orden (D-26) y la versión de la etapa (D-27). 4.5 lo que se dice cuando el dato no existe (D-28), el abandono y el fuera de control (D-29). 4.6 el recibo y lo que se le pide a `Watch` (D-30, D-32). 4.7 lo que se le pide al motor y el diseño sin ello (D-31). 4.8 el velo, en un párrafo que remite a §8.3, y el coste (D-33, D-35). **Escribe entero**: la tabla de clases de D-21; los cuatro textos del hilo y las cinco formas de su primera columna (D-22); el catálogo en una tabla de cinco columnas (código, dato y de dónde sale, condición exacta, plantilla en inglés, a dónde apunta), con las filas sin cambio copiadas de incremental §4.3 y las de D-23 con su texto, y con `src` y destino de §G.12; las reglas de redacción que son tests; la lista de D-24; los cinco estados con su definición; la tabla del cruce con todas sus frases (las de D-25 y, donde D-25 dice «igual», las de incremental §4.4) y sus códigos K; los tres textos del origen (D-26) y la frase de la crono (D-25); la tabla de lo que falta (la de incremental §4.5 con los cambios de D-28); los rótulos del recibo y su pie; `RiderWhy` y `CitaCode` con la frase de cada código (D-31) y la prueba de identidad. **Reparto** (cada cifra cuenta su título): 4.1, 15; 4.2, 29; 4.3, 65; 4.4, 37; 4.5, 19; 4.6, 17; 4.7, 36; 4.8, 6. **Forma**: el catálogo de 4.3, una fila por `code` de §G.12 que no sea K ni Y (44 filas); el cruce de 4.4, la tabla de D-25 con los códigos K de §G.12 en su primera columna; los códigos Y de 4.7, una fila por código. **Sale de**: incremental §4.1, §4.3, §4.4, §4.5, §4.6 y §4.7 (base); jugador §4.2 (casi entera), §4.3 (las familias `event`, `tried`, `mishap` y `points`, pasadas a segunda persona), §4.5 (la forma del gancho), §4.6 (casi entera) y §4.7. **Decisiones**: D-00c, D-00d, D-00e, D-04, D-19 a D-33, D-35. **Injertos**: I-01, I-02, I-03, I-05, I-06, I-07, I-08, I-13, I-14, I-18, I-19, I-20, I-21, I-23, I-27, I-28, I-32, I-33, I-34. **Objeciones**: O-01, O-02, O-03, O-04, O-05, O-07, O-10, O-11, O-14, O-15, O-21, O-22, O-23, O-27, O-30, O-31, O-32, O-33, O-39, O-40. **Huecos**: H-01, H-06, H-07, H-10, H-11, H-18. **X**: X-01, X-02, X-03, X-04, X-05, X-06, X-07, X-10, X-12.

### §5 · La regla de cuándo entra un cambio

`05-regla.md` · 84. **Contiene**: 5.1 las clases y su criterio (D-36, D-43), con un párrafo antes sobre las tres familias que pedía el encargo y lo que cuesta cada una en este juego (cualquier momento; solo en el cambio de temporada, que son cuatro ventanas al año y hasta 75 días reales de espera entre una y la siguiente; por clases, que es la que eligió el dueño, D-00b). 5.2 el cambio que no cae en ninguna clase y el que cae en dos (D-37). 5.3 qué es «entrar», la ventana y los dos tiempos (D-38, D-39). 5.4 la antelación, una vuelta a medias, la urgencia y la excepción (D-40, D-41, D-42). 5.5 quién decide la clase, y lo que un test comprueba y lo que no (D-45, DD-12). 5.6 dónde vive la regla y los textos (D-44). **Escribe entero**: la tabla de las cinco clases (criterio, cuándo entra, nota, ejemplos por versión); las tres preguntas y la de `world`; los doce de ninguna clase y los tres de dos, con sus versiones; las 26 versiones de la v66 a la v91 con su clase; la ventana con sus fechas de producción y las dos cuentas del día; la tabla de antelaciones con sus dos constantes; el texto de `override`; los cuatro textos de D-44 (los dos de `/engine`, la frase de `Terms` y el párrafo de `How to play`). **Reparto** (cada cifra cuenta su título): 5.1, 17; 5.2, 14; 5.3, 10; 5.4, 14; 5.5, 9; 5.6, 12. **Forma**: las 26 versiones, en una tabla de una fila por clase. **Sale de**: incremental §5 entero (base) y §3.1 (la clase de cada versión); jugador §5.1 (las tres preguntas), §5.2 (los casos que se pisan) y §5.4. **Decisiones**: D-00a, D-00b, D-36 a D-45. **Injertos**: I-12, I-26, I-29, I-31, I-35. **Objeciones**: O-08, O-13, O-20, O-25, O-29, O-42. **Huecos**: H-04, H-08, H-14, H-16. **X**: X-15, X-17, X-19.

### §6 · Cómo encajan las tres

`06-encaje.md` · 17. **Contiene**: el registro como eje y los cuatro puntos de incremental §6, con los cambios de la síntesis: de la explicación a las notas (X7, `Changed since this stage`, y la validez de una regla de base para la versión de la etapa, D-27); de las notas a las etapas (el «desde» sin escritura y las hojas afectadas, D-14 y D-16); de la regla a las dos; y la auditoría a toro pasado (D-45). **Escribe entero**: los dos textos de X7 y la frase X8. **Forma**: sin subsecciones; los cuatro puntos, en una lista. **Sale de**: incremental §6. **Decisiones**: D-14, D-16, D-27, D-45. **Injertos**: I-22, I-26, I-30. **Objeciones**: O-16. **Huecos**: H-05. **X**: X-08, X-15.

### §7 · Datos y migraciones

`07-datos.md` · 28. **Contiene**: que el diseño base no migra nada (D-02); la tabla de lo que se lee (§G.2); lo único que se escribe y dónde (`cs.engine.seen`, D-15); qué se congela al correr y qué se calcula al leer (D-33); la columna del PR 11 (D-31) y el valor nuevo de `notice_log.kind` en el PR 10; qué sobrevive a un reinicio del mundo (las notas sí, las explicaciones no). **Escribe entero**: la tabla de §G.2 con una columna más, «por qué no hace falta otra cosa». **Forma**: sin subsecciones. **Sale de**: incremental §7. **Decisiones**: D-02, D-15, D-17, D-31, D-33. **Injertos**: I-06, I-14. **Objeciones**: O-24, O-30. **Huecos**: ninguno. **X**: X-18.

### §8 · La API

`08-api.md` · 116. **Contiene**: 8.1 las tres rutas y dónde vive cada pieza: el constructor, la parte pura y el cruce con el acta (D-46, D-47). 8.2 el contrato. 8.3 el velo (D-34): el orden en que decide la ruta del `Debrief`, las dos declaraciones, `gate` en `B1B_VEIL`, §11.18 antes que el código, y lo que la síntesis no abrió de las letras. 8.4 añadir es un despliegue y quitar son dos (D-46). **Escribe entero**: la tabla de rutas (qué devuelve, clase y velo, coste); el bloque de contrato de D-46 (`LEVERS`, `line`, `lever`, `threadRow`, `stageRef`, `stageDebriefSchema`, `stageDebriefResponseSchema` y `engineSeenSchema`) con un comentario en la línea de cada campo que lo necesite; las formas canónicas de `lever.value` (de incremental §8: `'cazaetapas'`, `'80'`, `'climb:last:duro'`); los cinco pasos de la puerta. **Reparto** (cada cifra cuenta su título): 8.1, 12; 8.2, 80; 8.3, 12; 8.4, 4. **Forma**: el bloque de 8.2 son 67 líneas y se copia de D-46. **Sale de**: incremental §8 (base); jugador §8 (la puerta y su política, casi entera). **Decisiones**: D-00f, D-14, D-16, D-22, D-26, D-34, D-46, D-47, D-49. **Injertos**: I-01, I-03, I-09, I-11, I-14, I-27, I-30. **Objeciones**: O-07, O-11, O-12, O-16, O-17, O-26, O-38. **Huecos**: H-05. **X**: X-01, X-08, X-11.

### §9 · Las pantallas

`09-pantallas.md` · 120. **Contiene**: 9.1 `Debrief`, dibujada en texto a 360 px con una etapa llana que acaba al sprint y un corredor que se soltó antes (el ejemplo de incremental §9.1, rehecho con los seis bloques, el hilo, los recibos y el cruce de D-25). 9.2 `Race engine`, dibujada a 360 px en sus dos pestañas: una nota con su bloque `Your saved orders`, el panel `Coming with Season {n}` y los grupos de reglas de base (D-16, D-48). 9.3 los seis retoques (D-48), con el `Notice` de la portada y el párrafo de `How to play`. 9.4 los estados de cada pantalla en una tabla: cargando y error, quien no ha corrido, la puerta en sus dos formas, la etapa que no empezó o sin correr, sin línea, otra versión del motor, crono, abandono, fuera de control y etapa ganada. 9.5 lo que se pide a E3: nada, con la lista de componentes que ya existen. **Escribe entero**: los dos dibujos, con textos reales de §G.10 y frases de §G.12, sin puntos suspensivos; la tabla de estados con cada texto; los rótulos de clase y de estado; la frase que abre `How it races today` y los títulos de sus grupos (D-48); los textos del `Notice` de la portada (D-48). El párrafo de `How to play` va entero en §5.6 y aquí solo se cita. **Reparto** (cada cifra cuenta su título): 9.1, 45, con un dibujo de unas 40 líneas; 9.2, 35, con uno de unas 30; 9.3, 11; 9.4, 17; 9.5, 4. **Sale de**: incremental §9 (base); jugador §9.1 (el hilo, el recibo y los estados de la puerta) y §9.2 (las hojas afectadas). **Decisiones**: D-03, D-14, D-16, D-17, D-20, D-22, D-25, D-30, D-44, D-48, D-49. **Injertos**: I-09, I-21, I-22, I-23, I-27, I-28, I-30, I-31, I-32. **Objeciones**: O-15, O-17, O-18, O-23, O-38, O-39, O-41. **Huecos**: H-10, H-16. **X**: ninguno.

### §10 · Constantes

`10-constantes.md` · 40. **Contiene**: la única tabla entera de constantes: nombre, valor, fichero y por qué ese valor, con lo que es medido y lo que es estimado (§G.5 y D-50); las copias del motor que entran en `engineCopies.ts` y qué texto las usa (D-13); lo que se lee del motor sin copiar; y las que no entran, con su motivo. **Escribe entero**: esa tabla. **Forma**: sin subsecciones; una fila por constante de §G.5. **Sale de**: incremental §10 (base); jugador §10 (las cuatro que entran). **Decisiones**: D-13, D-50. **Injertos**: I-03, I-04, I-27, I-34, I-35. **Objeciones**: O-33. **Huecos**: ninguno. **X**: ninguno.

### §11 · Tests

`11-tests.md` · 40. **Contiene**: los tests de §G.14, cada uno con su fichero, su PR y lo que comprueba, marcando con F los que defienden contra la frase falsa; el arnés que trae el PR 3 y por qué las seis etapas congeladas no bastan (D-51, H-03); cómo se hacen los tests de identidad sin tocar el motor (D-13); los tests de hoy que se re-sellan. **Escribe entero**: la tabla de tests. **Forma**: sin subsecciones; una fila por test de §G.14. **Sale de**: incremental §11 (base); jugador §11 (los marcados con F y los que se re-sellan). **Decisiones**: D-09, D-13, D-21, D-26, D-51. **Injertos**: I-01, I-02, I-04, I-05, I-09, I-10, I-13, I-26, I-35, I-36. **Objeciones**: ninguno. **Huecos**: H-03, H-15. **X**: ninguno.

### §12 · El plan por PR, tests primero

`12-plan.md` · 42. **Contiene**: la tabla de los once PR como el §18 de `docs/cuenta.md`: qué entra, sus tests antes que su código, de qué depende, coste estimado, qué ve el dueño al acabarlo y cómo se vuelve atrás (D-52, §G.15); las dos cadenas que no se esperan; la condición que adelanta el PR 11; qué decisión del dueño hace falta antes de cada PR (§16). **Escribe entero**: la tabla, con cinco columnas (el PR, qué entra, de qué depende, coste estimado y cómo se vuelve atrás), y debajo una línea por PR con los tests que se escriben antes que su código y lo que ve el dueño al acabarlo. Se parte de la tabla de incremental §12 y se le añade lo que cada injerto pone en su PR (D-52). **Forma**: sin subsecciones y como el §18 de `docs/cuenta.md` (l. 2349 a 2459), en pequeño: tres reglas del plan; la tabla, una fila por PR; cada PR en una línea, con sus tests primero y lo que ve el dueño; y las dos cadenas. **Sale de**: incremental §12 (base); jugador §12 (lo que se re-sella en cada paso). **Decisiones**: D-31, D-32, D-39, D-52. **Injertos**: I-06, I-07, I-11, I-12, I-24, I-29, I-31, I-36. **Objeciones**: O-12, O-26. **Huecos**: H-03, H-13. **X**: ninguno.

### §13 · Riesgos y lo que se mide

`13-riesgos.md` · 35. **Contiene**: una tabla de riesgos con su señal y su respuesta: una frase falsa que pase los tests; el coste de un `Debrief` de punta a punta (D-35); dos PR abiertos que chocan en la huella del fuente (D-09); el candado que avisa y no impide (DD-14); un despliegue fuera de la ventana (D-45); que el dueño lea A0 como un fallo (D-52); la identidad de una repetición, de la que depende el relleno (D-31); la base de producción sin mirar. Y lo que se mide y con qué: `scripts/medir-debrief.mjs`, las cuentas del hilo, el número de entradas `silent`. **Forma**: sin subsecciones; la tabla de riesgos, un párrafo con lo que se mide y la lista de doce puntos de lo no comprobado, uno por línea. **Sale de**: incremental §13; jugador §13; el final de `00-decisiones.md` («Lo que esta síntesis no ha podido comprobar»), entero. **Decisiones**: D-09, D-31, D-35, D-45, D-52. **Injertos**: ninguno. **Objeciones**: O-01. **Huecos**: H-04, H-06, H-07, H-11. **X**: ninguno.

### §14 · Fronteras

`14-fronteras.md` · 21. **Contiene**: la tabla de fronteras de incremental §14 con las precisiones de D-54: la táctica (R22.G y lo que el motor no lee), E2 (solo la URL, D-32), E3 (nada), E4 (la frase de `Terms` y el catálogo de avisos), E6 (dónde cuelgan las entradas), E7, E9 (los corredores de un equipo) y E10; y lo que acota a E5 (D-00f). **Forma**: sin subsecciones. **Sale de**: incremental §14; jugador §14; `00-encargo.md` §5. **Decisiones**: D-00f, D-32, D-54. **Injertos**: ninguno. **Objeciones**: O-40. **Huecos**: H-09, H-19. **X**: ninguno.

### §15 · Lo que hoy dice algo falso y hay que corregir

`15-falso.md` · 22. **Contiene**: los nueve puntos de D-53 en una tabla: qué dice, dónde (fichero y línea), por qué es falso y quién lo arregla (el PR o el encargo). **Escribe entero**: esa tabla. **Forma**: sin subsecciones. **Sale de**: mapa 02 §1 y §7; mapa 03 §4; incremental §1; D-53. **Decisiones**: D-53. **Injertos**: I-11. **Objeciones**: O-25, O-26. **Huecos**: H-09, H-13, H-19. **X**: ninguno.

### §16 · Decisiones del dueño

`16-dueno.md` · 32. **Contiene**: lo que el dueño ya decidió el 23 de diciembre de 2026 (D-00a a D-00f, con su cita textual de `00-encargo.md` §9) y las catorce DD en una tabla, como la sección «Decisiones del dueño» de `docs/cuenta.md` (l. 2605 a 2690; es su §21, aunque `03-fase-sintesis.md` la llama §20): la decisión, las opciones, el valor por defecto razonado, qué cambia si elige otra cosa y antes de qué PR hace falta la respuesta. Las opciones y lo que votó cada juez están en `veredicto.json`, `decisiones_del_dueno`. Cierra con una frase: con los valores por defecto el diseño ya funciona, y ninguna DD se da por contestada (mapa 03 §5). **Escribe entero**: esa tabla. **Forma**: sin subsecciones; lo ya decidido en un párrafo y las DD en una tabla de catorce filas. **Sale de**: `00-decisiones.md` (§0 y §DD); `veredicto.json`; incremental §15; jugador §15. **Decisiones**: D-00a, D-00b, D-00c, D-00d, D-00e, D-00f, DD-01 a DD-14. **Injertos**: I-25. **Objeciones**: O-08, O-18, O-24, O-28, O-36, O-37, O-42. **Huecos**: H-04, H-12, H-14. **X**: ninguno.

### §17 · Apéndices

`17-apendices.md` · 86. **Contiene**: 17.1 dónde cayó cada cosa: una tabla con una fila por subsección del documento que recibió algo y, en ella, sus injertos (cada uno con su origen y de tres a seis palabras), sus objeciones, sus huecos y sus contradicciones de hecho; tienen que estar los 36, las 43, los 19 y las 20, y sale de §D.1 a §D.4 de este esqueleto, corregida con los bloques de cierre de las secciones ya escritas. 17.2 lo desestimado: lo que no entra de cada propuesta y por qué (D-01), y las decisiones que ningún juez midió (`veredicto.json`, `decisiones_sin_evidencia_de_los_jueces`). 17.3 la cobertura del encargo: la tabla §D.5 de este esqueleto, tal cual. 17.4 los nombres de las propuestas y su nombre canónico: una frase que remite a §G.17. **Escribe entero**: las tablas de 17.1 y 17.3. **Reparto** (cada cifra cuenta su título): 17.1, 39; 17.2, 9; 17.3, 26; 17.4, 4. **Sale de**: `veredicto.json`; §D de este esqueleto; §G.17. **Decisiones**: D-01. **Injertos**: ninguno. **Objeciones**: ninguno. **Huecos**: ninguno. **X**: ninguno.

---

## C. El lote

Un solo lote y un solo redactor, en el orden de §B. Ninguna sección espera a otra: los nombres, los valores y los textos ya están en el glosario y en las decisiones. Tres avisos de orden: §4 se escribe con §3.7 delante, porque el cruce cita las reglas de base por su `id`; §9 dibuja con las frases que §4.3 y §4.4 ya han fijado; y §17 se escribe al final, con los bloques de cierre de las demás a la vista.

| Sección | Lee, además de los cuatro ficheros |
| --- | --- |
| §1, §2 | incremental §1 y §2; jugador §1 y §2; `00-encargo.md` §2; mapa 00; mapa 01 §3 y §5 a §8; mapa 02 §1 y §4; mapa 03 §1, §3 y §4 |
| §3 | incremental §3; jugador §3.1, §3.4 y §3.6; `docs/balance.md` l. 17909 a 17981 |
| §4 | incremental §4; jugador §4.2, §4.3, §4.5, §4.6 y §4.7; mapa 01 §2, §3 y §8 |
| §5, §6, §7 | incremental §5, §6 y §7; jugador §5.1, §5.2 y §5.4; mapa 01 §7; mapa 03 §3.2 |
| §8, §9 | incremental §8 y §9; jugador §8, §9.1 y §9.2; mapa 02 §6 y §10; `docs/retransmision.md` §11.18 |
| §10, §11, §12 | incremental §10, §11 y §12; jugador §10, §11 y §12; `docs/cuenta.md` §18 (l. 2349 a 2459) |
| §13 a §17 | incremental §13, §14 y §15; jugador §13, §14 y §15; mapa 02 §7; mapa 03 §4 y §5; `docs/cuenta.md` §21 (l. 2605 a 2690); `veredicto.json` entero |

---

## D. Trazabilidad

Cada tabla dice a qué secciones va cada cosa; las mismas listas están, por sección, en los párrafos de §B. El «qué» va recortado donde acaba en «(…)»: el texto entero, con su porqué, su evidencia y su resolución, está en `juicios/veredicto.json`, y es ese el que el redactor aplica.

### D.1 Injertos → sección

| Injerto | Origen | Qué | Sección | Decisión |
| --- | --- | --- | --- | --- |
| I-01 | jugador §4.2 | La clase del momento por posición, con sus dos reglas (…) | §4.2, §4.3, §8.2, §11 | D-21 |
| I-02 | jugador §4.2 y §11 | `came_back` y la propiedad del test: tras un `dropped` o un `passed`, el reloj de su grupo es peor que el del (…) | §4.2, §11 | D-21 |
| I-03 | jugador §4.6 y §10 | `watchKm` y `WATCH_LEAD_KM`: traducir el km del hecho al km de la cabeza de carrera, añadido al contrato (…) | §4.6, §8.2, §10 | D-30 |
| I-04 | jugador §4.4 y §11 | Los números de las reglas leídos de las constantes al pintar, y `checkedAt` igual a `ENGINE_VERSION` (…) | §3.7, §10, §11 | D-13 |
| I-05 | jugador §11 | El test que enumera las columnas de `stage_orders` y falla si a una le falta su fila del cruce, y el que (…) | §4.4, §11 | D-51 |
| I-06 | jugador §4.5 | La forma del gancho: un campo aparte y opcional en `StageOutput` y una columna `jsonb` anulable en su mismo (…) | §4.7, §7, §12 | D-31 |
| I-07 | jugador §4.5 | El relleno de las etapas ya corridas con la 91 antes de la subida siguiente, con una condición que `jugador` (…) | §4.7, §12 | D-31 |
| I-08 | jugador §4.7 | El fuera de control por inferencia (…) | §4.3, §4.5 | D-29 |
| I-09 | jugador §8 | La puerta (`gate`, letra G, con su entrada en `B1B_VEIL` y en §11.18 de docs/retransmision.md) en lugar del (…) | §8.1, §8.3, §9.4, §11 | D-34 |
| I-10 | jugador §3.3 y §3.4 | L3: la línea `Nota del jugador: <id>` en la sección de docs/balance.md, comprobada en las dos direcciones, en (…) | §3.3, §3.4, §11 | D-08, D-09 |
| I-11 | jugador §8 y §12 | Retirar el respaldo que re-simula (packages/db/src/raceReport.ts l. 192 a 194), en el PR 8 de la base. | §8.4, §12, §15 | D-52, D-53 |
| I-12 | jugador §5.4 | L4 como job: con la regla en `open`, el CI lee `gameDay` de `GET /health`, en lugar de pegar a mano la salida (…) | §3.4, §5.5, §12 | D-09, D-45 |
| I-13 | jugador §4.3 y §11 | «Una negación solo sale de un contador»: cada plantilla declara si niega y de qué campo. | §4.3, §11 | D-23 |
| I-14 | incremental §4.4 y §7 (se conserva de la base) | El origen de la orden sale de la forma del snapshot (incremental §1 y §4.4): hay clave effort si y solo si (…) | §4.4, §7, §8.2 | D-26 |
| I-15 | incremental §3.2, §3.4 y §3.6 (se conserva de la base) | Varias entradas por versión y la clase silent (incremental §3.2): L1 pasa de «exactamente una» a (…) | §3.2, §3.4, §3.6 | D-07, D-09, D-12 |
| I-16 | incremental §3.4 (se conserva de la base) | contradicts obligatorio en toda fix, con el texto de pantalla o el fichero y la línea (incremental §3.2), y (…) | §3.2, §3.4 | D-07, D-09 |
| I-17 | incremental §3.4 (se conserva de la base) | La huella del fuente del motor (incremental §3.4, prueba 3) para el cambio que no sube la versión, si el juez (…) | §3.4 | D-09 |
| I-18 | incremental §4.4 (se conserva de la base) | Los estados prudentes del cruce (incremental §4.4). En When I go (…) | §4.4 | D-25 |
| I-19 | incremental §4.3 (se conserva de la base) | «went clear» en vez de «attacked» para winner_went (incremental, D3), y la pájara dicha con su orden respecto (…) | §4.3 | D-23, D-24 |
| I-20 | incremental §4.7 (se conserva de la base) | La crono con sus controles (incremental, X3) (…) | §4.3, §4.5 | D-28 |
| I-21 | incremental §4.4, tarjetas de regla (se conserva de la base) | Las reglas en prosa y en términos de juego, una entrada por palanca que se abre con (i) en su fila (…) | §3.7, §4.4, §9.1 | D-13 |
| I-22 | incremental §6 y §9.1 (se conserva de la base) | «Changed since this stage: {title}» en la fila de la palanca que una nota posterior toca (…) | §6, §9.1 | D-27 |
| I-23 | incremental §15, D-2, y todas las plantillas (se conserva de la base) | La segunda persona (incremental §4.3 entero): «You were in {winner}'s group until km {km}.» | §4.3, §4.4, §9.1 | D-04 |
| I-24 | incremental §12 (se conserva de la base) | El PR 1 de incremental: lo primero, que Your last race deje de decir lo que no sabe (…) | §12 | D-52 |
| I-25 | incremental §5.2 y §15 (se conserva de la base) | Subir al dueño el arreglo que cambia lo que hace una orden (incremental, D-2), con la espera medida de cada (…) | §16 | DD-01, DD-03, DD-10 |
| I-26 | incremental §5.4 y §11 (se conserva de la base) | rule.test.ts con las 26 versiones de la v66 a la v91 como tabla de casos con su clase (incremental §11), el (…) | §5.4, §6, §11 | D-42, D-45, D-51 |
| I-27 | jugador §4.2, «El hilo en pantalla» | El hilo como tabla de puntos fijos (…) | §4.2, §8.2, §9.1, §10 | D-22 |
| I-28 | jugador §4.3, filas `event`, `tried` y `mishap` | Todos los sucesos propios de la etapa en el bloque `What you did`, con su km, y no solo los que caen en la (…) | §4.3, §9.1 | D-20, D-23 |
| I-29 | jugador §3.4, último párrafo | La línea `Player note: <id>` o `Player note: none` en el cuerpo de todo PR, comprobada por el job `nota` del (…) | §3.1, §3.4, §5.6, §12 | D-06, D-09 |
| I-30 | jugador §3.2 (`affects`), §9.2 (`Your saved orders`) y §9.3 (`Review your orders`) | El bloque `Your saved orders` de una nota: las hojas guardadas del jugador para etapas sin correr que casan (…) | §3.5, §6, §8.1, §9.2 | D-16 |
| I-31 | jugador §5.5 y §12, PR 8 | Un párrafo en `How to play` que dice qué es el motor de carrera, que tiene versiones y dónde se leen sus (…) | §5.6, §9.3, §12 | D-44 |
| I-32 | jugador §4.1, «Entradas, contadas en toques» | Las entradas al `Debrief` contadas en toques: 1 desde la portada, 2 desde la ficha y 3 desde `My races`. | §4.1, §9.3 | D-48 |
| I-33 | jugador §4.7 | Las frases de reserva de cuando falta el dato: el corredor que deja la carrera sin suceso que diga por qué (…) | §4.5 | D-28 |
| I-34 | jugador §4.2 (`He lost most of it…`) y §10 (`LOSS_SHARE_TO_SAY`) | La frase del tramo en que perdió la mayor parte del hueco, solo si un tramo entre dos filas del hilo se lleva (…) | §4.3, §10 | D-23 |
| I-35 | jugador §10, «la ventana de temporada» | La ventana entre temporadas calculada del calendario, con un test que fija los dos números de hoy (308 y 7) (…) | §5.3, §10, §11 | D-38 |
| I-36 | jugador §11, «Las pantallas» y «Los de hoy que se re-sellan» | Un texto sellado por cada `id` del catálogo, y la lista de los tests de hoy que el plan re-sella. | §11, §12 | D-51 |

### D.2 Objeciones → sección

| Objeción | Contra | Qué | Sección | Decisión |
| --- | --- | --- | --- | --- |
| O-01 | incremental §4.2 y §13 | Los tipos `apart` y `split` salen del origen del grupo y dejan al 3,7 % sin su hecho. Se resuelve con (…) | §4.2, §13 | D-21 |
| O-02 | incremental §4.4 y §4.6 | `Who was drawn to start it is not saved.` es falsa. La fila de la cita tiene que nombrar al primer (…) | §4.4 | D-24, D-25 |
| O-03 | incremental §3.7 y §4.4 | `base-banners` («work the same way») y las dos filas de disputar: la volante es del grupo de cabeza y la cima (…) | §3.7, §4.4 | D-13, D-25 |
| O-04 | incremental §4.3 | X2 no cubre al cuarto eliminado por fuera de control ni a los siguientes. | §4.3, §4.5 | D-29 |
| O-05 | incremental §4.6 | El gancho va dentro del parte y su lista de vetos está incompleta: faltan el reservón que se guarda y los dos (…) | §3.7, §4.7 | D-13, D-31 |
| O-06 | incremental §3.4 | La huella: su alcance por carpeta deja fuera el grabador de producción; todo PR que toque el motor edita la (…) | §3.4 | D-07, D-09 |
| O-07 | incremental §4.6 | El enlace `km=N` lleva el km del hecho sin traducir al km de la cabeza. | §4.6, §8.2 | D-30 |
| O-08 | incremental §5.3 | La `fix` con `touches` espera a un día sin vueltas a medias: hasta 47 días de juego (11,75 reales) más su (…) | §5.4, §16 | D-41, DD-03 |
| O-09 | incremental §3.7 | `base-effort` cuenta uno de los tres efectos de `effort`, y `base-time-trial` y `base-day-goal` salen de un (…) | §3.7 | D-13 |
| O-10 | incremental §4.4 | `You never shared a move with {teams}.`, dicha como `not in play`, es falsa si compartieron el pelotón: el (…) | §4.4 | D-25 |
| O-11 | incremental §4.4 y §8 | Dos valores de origen (`sheet` y `automatic`) para tres fuentes: al corredor sin equipo que el planificador (…) | §4.4, §8.2 | D-26 |
| O-12 | incremental §8 y §12 | La letra del velo de `engine/seen` está sin decidir; el contrato trae hojas sin lector nombrado (…) | §8.1, §8.2, §8.3, §12 | D-34, D-46, D-47, D-52 |
| O-13 | incremental §3.2 y §5.4 | `announcedOn` y `mergedOn` se teclean en el mismo fichero: el test de los 7 días compara dos declaraciones. (…) | §3.4, §5.5 | D-09, D-45 |
| O-14 | incremental §4.4 | La cita del tiempo se da por `not in play` con `weather.spans`, que la propuesta no ha comprobado contra la (…) | §4.4 | D-25 |
| O-15 | incremental §4.1 y §4.3, A1 | El bloque `Where the stage went` sustituye a `What happened to you` y pierde casi todo lo propio: solo enseña (…) | §4.3, §9.1 | D-20, D-23 |
| O-16 | incremental §3.2 y §6 | El «desde» de una nota es una fecha real tecleada (`mergedOn`), y el jugador cuenta en días de juego. | §3.5, §6, §8.1 | D-14 |
| O-17 | incremental §8 | El contrato `stage` no lleva origen ni destino, y la cabecera de una etapa los lleva hoy. | §8.2, §9.1 | D-49 |
| O-18 | incremental §9.1 | `Stage report` choca con la pestaña `Report` y con el componente `StageReport.tsx`. | §9.1, §16 | D-03, DD-07 |
| O-19 | incremental §3.6 | La nota de la migración 0043 publica el techo y el valor `83`, que el juego no enseña nunca. | §3.6 | D-12 |
| O-20 | incremental §5.1 | `fix` admite como texto incumplido «una banda de `targets.ts`»: una calibración pasaría por arreglo. | §5.1 | D-36 |
| O-21 | incremental §4.4 | `Not read by the engine (v{n})` afirma de la versión de la etapa lo que solo se sabe de la de hoy. | §4.4, §4.5 | D-27 |
| O-22 | incremental §4.3, P4 y P6 | `{p} % of the energy you used` dice más que el dato: los cinco conceptos del parte no suman el depósito. | §4.3 | D-24 |
| O-23 | incremental §9.1 | La foto del km siguiente en cifras no se lee a 360 px. | §4.2, §9.1 | D-22 |
| O-24 | incremental §3.8 y §7 | El jugador solo se entera de una nota por un `Notice` guardado en `localStorage`: en un aparato nuevo (…) | §3.8, §7, §16 | D-15, D-17, DD-05 |
| O-25 | incremental §5 | No cita la única regla escrita antes (`MVP.md` l. 180, «parches semanales que solo tocan constantes y UI») (…) | §5.6, §15 | D-44, D-53 |
| O-26 | incremental §8 y §12 | No nombra el respaldo que vuelve a simular una etapa sin sucesos guardados con el motor de hoy. | §8.4, §12, §15 | D-52, D-53 |
| O-27 | incremental §4.3, A4 | Un percance solo sale si cae en los 5 km anteriores al momento de la decisión. | §4.3 | D-23 |
| O-28 | incremental §15, D-2 | La decisión que se le presenta al dueño calla la espera de la `fix` con hojas. | §16 | DD-03 |
| O-29 | incremental §5.4 | «El día de juego de producción solo está en su base de datos» lo desmiente su propio guion. | §5.5 | D-09, D-45 |
| O-30 | jugador §4.4 y §7 | La columna orders_from y su parte de la migración sobran, y (…) | §4.4, §7 | D-26 |
| O-31 | jugador §4.4, R6 y fila contestClimbs | Es falso que una cima solo la dispute el grupo de cabeza. «At the summit … only the front group contests it» (…) | §3.7, §4.4 | D-13, D-25 |
| O-32 | jugador §4.4, fila When I go | Did not happen se decide con los sucesos attack_go que le nombran, y el suceso no nombra a todos. | §4.4 | D-25 |
| O-33 | jugador §4.4, filas Effort y del hombre | Happened por haber quemado cerillos, que se queman con cualquier esfuerzo, y por seguir con su hombre hasta (…) | §4.4, §10 | D-25 |
| O-34 | jugador §3.1 y §3.4, L1 | «Exactamente una» nota live por versión: junta los dos defectos de la v91 bajo un título que nombra uno, pide (…) | §3.4, §3.6 | D-09, D-12 |
| O-35 | jugador §3.6 | La nota de la v91 lleva una unidad que el juego no enseña («6.3 units of energy burned in matches»), una (…) | §3.4, §3.6 | D-09, D-12 |
| O-36 | jugador §5.1, §5.2 y §15 | Cierra sola lo que el dueño no ha contestado: la v72 y la v91 son fix (…) | §16 | DD-03, DD-06 |
| O-37 | jugador §4.4, tarjetas | Publica los multiplicadores y umbrales del motor («Stage hunter 1, Free 0.45», «Sprint 70 or more», «72 %») (…) | §3.7, §16 | D-13, DD-09 |
| O-38 | jugador §8, §5.3 y §9.3 | GET /api/engine-notes se declara safe y lleva affected «solo de etapas sin correr»: si eso se decide por la (…) | §8.1, §9.2 | D-16, D-46 |
| O-39 | jugador §4.6 y §9.1 | El recibo enseña dos km distintos en una línea («km 143.2 · Watch from km 141»). A 360 px, y sin saber qué es (…) | §4.6, §9.1 | D-30 |
| O-40 | jugador §15, D-6 | La alternativa (que E2 añada Debrief al final de Watch) le pide a Watch más que el enlace: va contra la (…) | §4.6, §14 | D-32 |
| O-41 | jugador §3.6, §3.8, §5.3 y §9.3 | Cita etapas sin origen ni destino en la nota, en el aviso y en la línea del corte (…) | §9.1, §9.2 | D-49 |
| O-42 | jugador §5.4 y §15, D-13 | El mundo pasa a open solo con el último reinicio, y no hay alternativa escrita. Si los probadores llegan (…) | §5.3, §16 | D-39, DD-01 |
| O-43 | incremental §3.6 | El `canDo` de la nota del cazaetapas da por general una sugerencia que la pantalla de órdenes solo hace si la (…) | §3.6 | D-12 |

### D.3 Huecos → sección

| Hueco | Qué | Sección | Decisión |
| --- | --- | --- | --- |
| H-01 | La cita del tiempo: ninguna dice con qué dato guardado se prueba que llovió o que se abrió el abanico (…) | §4.4, §4.7 | D-25, D-31 |
| H-02 | Qué hace `effort` entero: la tolerancia (simulate.ts l. 6166 a 6176), un cerillo más (l. 1633 a 1635) y el presupuesto del equipo (…) | §3.7 | D-13 |
| H-03 | El arnés de los tests: las etapas congeladas no guardan parte, resultados ni entrada con órdenes, así que las frases del parte y (…) | §11, §12 | D-51, D-52 |
| H-04 | El momento del despliegue: qué lo dispara y si un CI en rojo impide fusionar no están en el repositorio; los candados y la (…) | §5.5, §13, §16 | D-45, DD-14 |
| H-05 | La versión de cada etapa de una carrera: `jugador` pinta el corte de versión sin ruta que lo sirva, e `incremental` solo lo dice (…) | §6, §8.1 | D-27, D-46 |
| H-06 | El coste de punta a punta: las órdenes se leerían cargando `stage_snapshots.input` entero (de 102 a 121 KB, mapa 01 §8); ninguna (…) | §4.8, §13 | D-35 |
| H-07 | La identidad de una repetición con un pelotón de producción no está medida, ni lo que cuesta un gancho nuevo por bloque (…) | §4.7, §13 | D-31 |
| H-08 | Una subida de versión cambia la semilla de toda etapa posterior (mapa 01 §5): un arreglo a mitad de vuelta cambia también el azar (…) | §3.7, §5.4 | D-13, D-41 |
| H-09 | R22.G no se cierra: el consejo de antes de correr (raceOrdersAdvice) lo debía cerrar el informe ([DOC 10]); las dos lo dejan a la (…) | §14, §15 | D-54 |
| H-10 | «Qué cambiar» se queda en reglas: ninguna lleva al jugador desde una fila del cruce a la hoja de su próxima etapa con esa palanca (…) | §4.4, §9.1 | D-25 |
| H-11 | Para quién tiró ([DUEÑO 16]): las dos dan los km al frente (kmAlFrente) sin beneficiario, y el gancho que piden al motor (…) | §4.3, §13 | D-24 |
| H-12 | El reinicio: la lista de «lo que solo se puede cambiar en el reset» ([DOC 18]) sigue sin abrir y ninguna propone qué conserva un (…) | §16 | DD-13 |
| H-13 | Los documentos y la página que hoy mienten: SPEC.md l. 307 (el replay «se regenera bajo demanda», C8 del mapa 03) y las dos (…) | §15, §12 | D-53 |
| H-14 | El cambio del mundo ya anunciado ([DUEÑO 8]: los bots de cinco estrellas, «a 0» cuando haya humanos buenos): ninguna lo nombra, y (…) | §5.1, §16 | D-43 |
| H-15 | Una regla falsa pasa los dos candados: las dos escriben mal quién disputa una meta. checkedAt obliga a releer y evidence nombra (…) | §3.7, §11 | D-13, D-51 |
| H-16 | Nadie le dice al jugador qué es «the race engine»: las dos lo usan en títulos, cabeceras («Raced on engine 91») y avisos, y How (…) | §3.5, §5.6, §9.2 | D-16, D-44 |
| H-17 | El motor lee `effort` en un cuarto sitio que ni las propuestas ni los jueces nombran: el deber de relevo (…) | §3.7 | D-13 |
| H-18 | El contrato guarda una sexta forma de `When I go`, `attack` (`packages/shared/src/contracts.ts` l. 1512), que la pantalla no (…) | §4.4 | D-25 |
| H-19 | `STAGE.ordenes.grupetoGiveUpKmToGo` (`packages/engine/src/constants.ts` l. 6070) no lo lee nadie, y la pantalla de órdenes (…) | §14, §15 | D-53, D-54 |

### D.4 Contradicciones de hecho → decisión → sección

| X | Tema | Quién tenía razón | Decisión | Sección |
| --- | --- | --- | --- | --- |
| X-01 | De quién era la orden que corrió | Tiene razón incremental, con un matiz que es de motor-coste. | D-26 | §4.4, §8.2 |
| X-02 | La clase del momento en que se le fue la etapa | Tiene razón jugador. Los dos jueces coinciden; sus dos cuentas de la regla de incremental (72 y 106) son ciertas las (…) | D-21 | §4.2 |
| X-03 | Quién disputa una meta volante y una cima | Las dos se equivocan, cada una por un lado. | D-13, D-25 | §3.7, §4.4 |
| X-04 | A qué km de `Watch` lleva una frase | Tiene razón jugador. | D-30 | §4.6 |
| X-05 | Qué se sabe de un movimiento que arrancó en la ventana de la cita | Las dos fallan. En lo que discrepan los jueces (…) | D-24, D-25 | §4.3, §4.4 |
| X-06 | La forma de lo que se le pide al motor | Tiene razón jugador (motor-coste, I-motor-coste-06; cobertura deja la forma al juez de coste). | D-31 | §4.7 |
| X-07 | Cómo se sabe que un corredor quedó fuera de control | Tiene razón jugador. | D-29 | §4.3, §4.5 |
| X-08 | El «desde» de una nota | Ninguna gana entera: la de incremental no cuesta nada y la de jugador habla en la unidad del jugador. | D-14 | §3.5, §6, §8.1 |
| X-09 | Cuántas notas en vigor puede llevar una versión | Tiene razón incremental (cobertura, O-cobertura-05). | D-09 | §3.4 |
| X-10 | Cuándo actúa `Teams I will not work with` | Tiene razón jugador. | D-25 | §4.4 |
| X-11 | Qué responde la ruta de una etapa sin ver | Tiene razón jugador (motor-coste, I-motor-coste-09). | D-34 | §8.3 |
| X-12 | Cuántas formas de `When I go` no lee el motor | Las dos dicen verdad de cosas distintas. | D-13, D-25 | §3.7, §4.4 |
| X-13 | Qué hace `Effort` | Las dos se quedan cortas (cobertura, C13; motor-coste, H-motor-coste-02). | D-13 | §3.7 |
| X-14 | Dónde vive el test del candado | Tiene razón jugador (motor-coste, O-motor-coste-06 y decisión 11). | D-09 | §3.4 |
| X-15 | Dónde está el día de juego de producción | Tiene razón jugador, y el propio guion de incremental (cobertura, C11). | D-09, D-45 | §3.4, §5.5, §6 |
| X-16 | Cómo entra la v91 en el registro | Tiene razón incremental (cobertura, I-cobertura-02). | D-12 | §3.6 |
| X-17 | Si un arreglo que toca hojas guardadas espera a que no haya vueltas a medias | Tiene razón jugador (motor-coste, O-motor-coste-08; cobertura midió la espera, C8). | D-41, DD-03 | §5.4 |
| X-18 | Dónde se guarda que una nota está leída | Decide la síntesis, como proponía motor-coste (decisión 8). | D-15 | §7 |
| X-19 | La clase de un cambio dormido (v76, v80) | Tiene razón incremental (cobertura, O-cobertura-05: pedir nota a la subida que nadie nota va contra su propia pregunta). | D-05, D-36 | §3.1, §5.1 |
| X-20 | Cuántos commits posteriores a la v91 habrían pedido una entrada | Las dos cuentas son ciertas y ninguna es la del alcance que se adopta. | D-09 | §3.4 |

### D.5 El encargo (`00-encargo.md` §1 y §3) → sección

| Lo que el encargo pide | Sección |
| --- | --- |
| Notas: qué cambios merecen nota y cuáles no | §3.1 |
| Notas: quién la escribe, cuándo y quién la aprueba; una fuente o dos con `docs/balance.md`, y cómo no divergen | §3.3 y §3.4 (L3) |
| Notas: dónde se guarda y dónde se lee; su forma (título, qué cambia, qué notarás, desde cuándo, qué puedes hacer) | §3.2, §3.3 y §3.5; el «desde», también §6 |
| Notas: qué prueba obliga a que una subida de versión no llegue sin su nota | §3.4 |
| Notas: hacia atrás, o un «así corre hoy» | §3.7 |
| Notas: el aviso del navegador y cómo queda para E10 | §3.8 y §3.9 |
| Explicación: de qué etapas y de quién; si vale para «por qué gané» | §4.1 y §4.2 |
| Explicación: con qué datos, pieza a pieza, y qué frase sale de cada dato | §4.3 |
| Explicación: la estructura (la orden, lo que pasó, dónde se decidió, por qué, qué cambiar) | §4.1, §4.2 y §4.4; el consejo de antes de correr es de la táctica (§14) |
| Explicación: qué es «verificable» sin entregar la entrada de la etapa | §4.6 |
| Explicación: qué se dice cuando el dato no existe; las etapas sin línea, las cronos, los abandonos y las corridas con otra versión | §4.5 y §9.4 |
| Explicación: cuánto cuesta servirla | §4.8 y §13 |
| Explicación: el horizonte, nada de una etapa velada | §8.3 |
| Regla: las tres familias y lo que cuesta cada una; qué clases hay, quién decide y con qué criterio | §5.1, §5.2 y §5.5 |
| Regla: qué es «entrar», y qué vale mientras el mundo sea de pruebas | §5.3 |
| Regla: una vuelta a medias y la antelación del aviso | §5.4 |
| Regla: dónde vive y la frase de `Terms` | §5.6 |
| Cómo encajan las tres | §6 |
| Cada pantalla con sus textos enteros, cada dato con su tipo y cada constante con su valor | §9, §8.2, §3.2 y §10 |
| El plan por PR con sus tests antes que su código; las decisiones del dueño, los riesgos y las fronteras | §11 y §12; §16, §13 y §14 |
| Lo que decidió el dueño el 23 de diciembre (`00-encargo.md` §9) | §16, y en su sitio: §5.3, §5.1, §4.7 y §4.6 |

---

## E. Lo que este esqueleto fija por su cuenta

De forma: el título del documento; diecisiete secciones en un solo lote y el §0 al cierre, sin fichero; dónde se escribe entero cada tipo y cada tabla (regla 7); §10 como única tabla de constantes; los tamaños de §B como techo, contando las líneas en blanco y los cierres, y el bloque de cierre en cuatro líneas seguidas, para que el total no pase de 1.200 con el §0; el reparto por subsección de las seis secciones grandes; que el apéndice sea una tabla por subsección y no cuatro tablas por id, y que lleve también los huecos y las contradicciones de hecho; y que el modelo de §16 sea el §21 de `docs/cuenta.md`, que es donde están hoy sus decisiones del dueño.

De fondo, y está dicho en `00-decisiones.md` con la marca **[sin evidencia]** donde ningún juez lo midió: los nombres `Debrief` y `Race engine` (D-03); los seis bloques y su orden (D-20); el ritmo de un cambio `world` (D-43); dónde se cruza el acta con el constructor (D-47). Y, sin marca porque salen de comprobaciones de la síntesis: que los números de las reglas de base entran por `packages/shared/src/engineCopies.ts` y no importando el motor en la web (D-13); que una cita posicional queda en `unknown` hasta el PR 11 porque el motor no exporta `kmDeLaCita` (D-25); que el `canDo` de la nota del cazaetapas dice lo que hace el código de la pantalla de órdenes, que cambia la mentalidad y no la sugiere (D-12); que `base-effort`, `base-mishaps` y `base-sprint` se reescriben contra el código, la última con el peso del papel en la meta, que incremental callaba y jugador traía en su tarjeta R7 con los multiplicadores, y que aquí va en palabras por DD-09 (D-13); la tercera comprobación del job `nota`, que ata la huella del fuente a una entrada nueva (D-09); los códigos K e Y de las frases del cruce y del gancho, y la familia S en lugar de E (§G.12); la constante `DEBRIEF_THREAD_TO_GO_KM` (D-50); los títulos de los grupos de reglas de base que no son una palanca (D-48); y los rótulos de `src` que `jugador` no traía (D-30).

Lo que el redactor NO puede dar por sabido está al final de `00-decisiones.md`, en «Lo que esta síntesis no ha podido comprobar»: va a §13, entero.

# E5 · Anexo del orquestador: el ritmo de las versiones del motor, medido con git

Este anexo no es un mapa de cartógrafo: es una medida mecánica que el orquestador hizo el 23 de
diciembre de 2026, cuando el clon dejó de ser superficial (`git fetch --unshallow origin main`: 712
commits en `main`, del 30 de julio al 23 de diciembre de 2026). Completa la tabla de versiones del
mapa 03, que sale de `docs/balance.md`, con la fecha en que cada versión llegó a `main`.

## Cómo se midió

Para cada commit de `main` que toca `packages/engine/src/constants.ts`, en orden, se lee el valor de
`ENGINE_VERSION` en ese commit (`git show <commit>:packages/engine/src/constants.ts`) y se anota la
primera vez que aparece cada valor, con la fecha del commit en UTC (`%cd`, que en un PR fusionado
con squash es la hora de la fusión). Tres límites: la fecha es la de la entrada en `main`, no la del
despliegue, que git no guarda; una fila puede traer varias versiones a la vez (de la 36 se pasa a la
42 en un solo commit); y antes de los PR con squash hay commits sueltos, así que en agosto una fila
no siempre es una fusión.

## Lo que sale

1. **Las 91 versiones entraron en `main` en 63 veces**, entre el 30 de julio y el 2 de octubre de
   2026: 1 en julio, 36 en agosto, 24 en septiembre y 2 en octubre. Al acabar agosto el motor iba en
   la v43; al acabar septiembre, en la v89.
2. **La v91 entró el 2 de octubre de 2026 a las 19:05 UTC** (commit `e303a0d`), unas doce horas
   después de nacer el mundo de producción (el 2 de octubre a las 07:18:31 UTC, `00-encargo.md`
   §2.5).
3. **Desde entonces `ENGINE_VERSION` no ha cambiado**: 82 commits en `main` hasta el 23 de diciembre
   (81 días reales, casi toda la vida del mundo de hoy, que va por el día de juego 329) y ninguna
   subida. E2, E3 y E4 enteros se hicieron sin subirla.
4. **Diez de esos 82 commits tocan `packages/engine/src` sin subir la versión** (los ganchos de la
   sonda de E2, el grabador de la línea, el final del primer grupo, y otros que el mapa 01 tiene que
   clasificar): es la doctrina de «observar no sube la versión» puesta en práctica, y también el
   sitio donde mirar si alguno de ellos cambió algo que un jugador pudiera notar.
5. Por tanto hay **dos ritmos**, y el diseño de la regla tiene que valer para los dos: el del motor
   en construcción (91 versiones en 64 días, más de una al día) y el del motor en reposo (ninguna en
   81 días). El dueño dijo que pasaría lo segundo («El motor no debe cambiar tanto una vez que el
   juego lo consideremos acabado, testeado, y hagamos el reset.», `docs/agenda.md` l. 353 a 354). La
   agenda le contestó con tres datos de cuando el motor iba por la v68 (l. 355 a 362) y con una razón
   que no depende del ritmo: los defectos que ningún banco reproduce se verán cuando haya muchos
   jugadores (l. 364 a 368). Lo medido aquí da la razón al dueño en los 81 días que lleva este mundo,
   y no dice nada de lo que pasará con jugadores dentro.

## Cada versión, con la fecha en que llegó a `main` (UTC)

```text
v1   2026-07-30 23:37  372c45b  Pasos 3 y 4: esqueleto del monorepo y despliegue /health en Railway (#1)
v2   2026-08-06 14:56  6418a26  fix(engine): el turno de relevos se decide por rol y frescura, no por el orden del array
v3   2026-08-06 19:17  35f284b  motor: integra el Cambio 0 con la limpieza previa y recalibra
v4   2026-08-07 04:00  9c4baf8  motor: los sectores de pave reales entran en el recorrido (engine_version 4)
v5   2026-08-07 06:30  4cef592  motor: la clasica larga deja de saturar la erosion (engine_version 5)
v6   2026-08-08 16:24  f748d11  motor: que cuente lo que sabe — telemetría de la criba y del boquete (v6)
v7   2026-08-08 19:19  185e28f  motor: el final de etapa deja de decidirlo un solo atributo (§12, v7)
v8   2026-08-09 03:36  2b3d9af  motor: tiempos de grupo reales, criba narrada sin repetir y reagrupamiento visible
v9   2026-08-09 06:07  47ab4d6  motor: existen los ataques — el intento de movimiento (§13, reglas 1-7, v9)
v10  2026-08-09 10:23  51630e3  motor: la caza depende del CAMPO que persigue, no de que exista un sprinter (v10)
v11  2026-08-09 11:47  0bfca35  motor: ENGINE_VERSION 11 y el banco de medida de la atribución
v12  2026-08-10 06:45  6e2d4ba  motor: la selección deja de ser cosa solo de la montaña (pavé y descenso)
v13  2026-08-10 07:43  d0738b2  motor: el journal cuenta por qué se tira, y deja de repetirse (v13)
v14  2026-08-10 10:07  d6966fc  motor: abandono automático dentro de la etapa (colapso y fuera de control)
v15  2026-08-10 12:36  f2ed6f7  motor: el plan de equipo, con las individualidades por encima (v15, §V.1)
v16  2026-08-10 17:07  2624272  motor: el tiempo del descolgado sale de la física, no de una constante
v17  2026-08-10 21:11  c9b3c83  motor: el pelotón no se resigna — la mayoría en la carretera entra en droppedCommit
v18  2026-08-11 07:47  9911090  crono: el reloj de carrera, la silla del mejor tiempo, los parciales y el alcance
v19  2026-08-11 11:34  2cd57d3  motor: la ley de velocidad deja de ser el doble de inclinada de lo que es
v20  2026-08-11 14:47  31bc2cd  SPEC VI.3: el 45 % del fuera de control no lo sostiene el ciclismo, y un invariante para la mezc…
v21  2026-08-11 16:33  36e10e2  motor: la criba lejos de meta tiene evento propio (v21)
v22  2026-08-12 08:20  207bec2  motor: la meta admite llegada agrupada si lo dice el modelo de final, no un every
v23  2026-08-12 17:07  7b004f9  motor: la fuga del día no es un intento que el pelotón esté cerrando
v24  2026-08-12 18:54  2323129  motor: en un sprint se puede llegar mal colocado (engine_version 24)
v25  2026-08-12 20:49  e817588  motor: la fuga del diario no es la fuga de la carretera (engine_version 25)
v26  2026-08-13 09:14  759ac24  motor: el puerto se sube a TU ritmo — deriva y reserva (engine_version 26)
v27  2026-08-13 13:25  ab8d814  motor: el boquete no se mide contra un grupeto de descolgados (26 -> 27)
v28  2026-08-13 20:42  0058cf4  v28: una persecución la hacen equipos, no tres señores
v29  2026-08-13 21:11  57f8350  v29: el pelotón es quien lleva la gente, no quien lleva la etiqueta
v30  2026-08-14 03:49  122233d  v30: un final en alto tiene que subir, no solo medir
v31  2026-08-14 05:45  5d7b4c5  v31: la desobediencia se cuenta donde se ve, no en el km 0
v32  2026-08-15 17:16  94dbd6c  motor v32: el maillot no se va en la fuga del día
v33  2026-08-16 09:58  74dd41b  motor v33: el arranque, el tren del final y el que no colabora en la fuga de los suyos
v34  2026-08-18 09:37  bd426ff  motor v34: o tiras o no tiras (#188)
v36  2026-08-24 10:42  93b1313  Volver cuesta, y el equipo baja a por su jefe (motor v35 y v36) (#190)
v42  2026-08-30 17:28  51ee816  Motor v41 y v42: el viento y los abanicos, el clima, y los defectos vistos en producción (#193)
v43  2026-08-30 21:01  9c078f2  Motor v43: el clima llega a producción, y E3 empieza midiendo (#195)
v44  2026-09-01 14:33  e7082f0  El DNF de Race Guatemala, el reloj sin barrer y el sprint que no se llamaba sprint (#201)
v47  2026-09-05 06:12  bdf524c  El puerto vuelve a seleccionar, y la etapa cuenta lo que hizo cada uno (v47)
v48  2026-09-05 21:08  fc0e4a5  El maillot corría de cazaetapas, el ranking moría cada enero, y el 90 % del pelotón no podía…
v49  2026-09-06 11:08  fa227d8  El entrenador entrenaba 4 atributos de 10, y el banco estaba ciego a la mitad de la progresión …
v50  2026-09-07 08:53  b7cded6  Una columna que no se escribe nunca decidía los ascensos, las retiradas y la escuadra (G4) (#20…
v51  2026-09-07 12:58  bddbf8d  Ir por delante no es haber vuelto, y el maillot no da la cara al viento (motor v57) (#209)
v52  2026-09-07 22:34  1378a10  Siete cosas que el dueño vio en una tarde, las órdenes que no llegaban al motor, y cinco estre…
v66  2026-09-13 19:42  6482b19  La capa táctica, pasos 0 a 14: la red de medida, ocho racimos construidos y la colocación ence…
v68  2026-09-14 03:54  84242ff  Pasos 12 y 13: la caída como suceso social, y en este motor nadie pinchaba (motor v68) (#214)
v69  2026-09-14 06:18  fcc237c  Paso 15: el tren empieza a los quince y no a los tres (motor v69) (#216)
v70  2026-09-15 04:22  9f1d2e8  Paso 20: la carretera gira (motor v70) — el único paso que mueve la ley de velocidad (#218)
v71  2026-09-15 07:01  d4a3f04  El fugado tiene coche (motor v71), y las dos bandas del viento del paso 21 (#220)
v72  2026-09-16 13:34  c464ff8  Arreglar la Race Radio rota en producción (motor v72) + la reina del paso 21 (#221)
v73  2026-09-16 16:06  18f6ad7  La reina canónica vuelve, con el defecto que ella misma destapó arreglado (motor v73) (#222)
v78  2026-09-17 17:38  7287f73  Pasos 17 y 18 completos, y el 21 salvo el barrido (motor v73 → v78) (#224)
v79  2026-09-17 20:38  48b05d4  El maillot no se va en la fuga del día (motor v79), el paso 18b completo, y la séptima refutac…
v81  2026-09-20 06:55  25ecb3e  Se encienden las CINCO capas tácticas (motor v81)
v82  2026-09-20 21:18  8bd015a  El paso 21 se cierra entero, y la deuda de R19 por el otro lado (motor v82)
v83  2026-09-21 15:08  d5ebc04  Dos defectos de producción (motor v83) y el job de bancos en paralelo (#237)
v84  2026-09-21 20:53  13ed470  Administrar no es cazar: el cupo del que vigila una fuga inofensiva (motor v84) (#239)
v86  2026-09-22 11:05  bcd49bf  El que va de amarillo no da relevos (motor v86) (#241)
v87  2026-09-26 08:27  4dc06ab  Generador E1, pasos 8, 9 y 10: el calendario sale de la gramática (motor v87) (#258)
v88  2026-09-26 09:51  dacc992  Generador E1, cierre: motor v88 con dos bandas cerradas en las reinas, y la documentación final…
v89  2026-09-26 19:08  c39f450  Motor v89: las decisiones del dueño sobre el generador, aplicadas (#261)
v90  2026-10-01 18:46  acc3c03  Motor v90: maillot defensivo, favorito marcado, ley de la subida, puertos reales, puerta del ree…
v91  2026-10-02 19:05  e303a0d  Motor v91, entrenador sin estrellas, escala de estrellas, el don en la especialidad, arquetipos …
```

## Los diez commits que tocan el motor después de la v91, sin subir la versión

```text
2026-10-03 16:27  1516607  E2 paso 4a: los ganchos de la sonda del motor, sin cambiar un solo resultado (#275)
2026-10-03 19:47  bcf8db7  E2 paso 4b: el grabador de la línea temporal y su códec, sin cambiar una carrera (#278)
2026-10-08 09:31  ab710c8  E2: I1 compara el kind con los relojes en décimas y deja de poner lápidas falsas (#284)
2026-11-05 06:18  2a94087  E3 pasos 13a a 15: el plan (#323)
2026-11-05 07:23  4215565  E3 pasos 19a a 19d: la frontera (#325)
2026-11-06 05:32  7056217  W1 de la revisión de Watch: la coherencia de la barra (#329)
2026-11-06 16:46  9d0252d  W2b de la revisión de Watch: la voz con la palabra de la barra para cada grupo del que habla (#331)
2026-11-18 16:34  1d17a8b  W5a-1 de la revisión de Watch: la línea sabe leer y escribir su formato 2 (el final del primer grupo …
2026-11-18 17:26  533af5f  W5a-2 de la revisión de Watch: el motor devuelve el final del primer grupo y el grabador lo guarda en …
2026-11-19 07:29  2a29e6d  Las pruebas de reloj: la cobertura de noche sin sus dos rojos, y las puertas de latencia solas también…
```

De ellos, cuatro tocan `packages/engine/src/constants.ts`
(`git rev-list --count e303a0d..origin/main -- packages/engine/src/constants.ts` da 4) sin cambiar
`ENGINE_VERSION`.

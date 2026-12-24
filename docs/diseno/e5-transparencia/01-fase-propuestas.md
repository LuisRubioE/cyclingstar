# E5 · Fase 2: instrucciones comunes a las dos propuestas

Lee antes `00-encargo.md` entero (con su §9, lo que el dueño ya decidió y que manda sobre todo lo
demás), los **tres mapas** de `mapas/` enteros (01 el motor, el replay y las versiones; 02 lo que se
cuenta hoy, de dato a pantalla; 03 el corpus del dueño y de los documentos) y el anexo
`mapas/00-versiones-git.md`. Los mapas son la base de hechos: **no repitas su lectura del código
salvo para comprobar algo que te parezca dudoso**, y si compruebas y el mapa se equivoca, dilo con la
línea. Después lee el código que tu lente necesite de verdad.

Cada propuesta es un **diseño completo** de E5 (cubre TODO el encargo: las notas, «por qué perdí» y
la regla), organizado desde una lente distinta. No es un ensayo: es lo que dos jueces van a comparar
con la otra y lo que, si gana, se convierte en `docs/transparencia.md`. Tamaño: **300 a 500 líneas**.
Modelo de densidad: `docs/diseno/e4-cuenta/propuestas/incremental.md`.

## Las dos lentes

- **`jugador`**: E5 visto por una persona con un teléfono que acaba de perder una etapa y no entiende
  por qué, y que una mañana lee `Engine version 92` donde ponía 91. Diseña desde lo que esa persona
  lee: las pantallas y los textos primero, enteros y en inglés; cada frase de la explicación con el
  sitio al que puede ir a comprobarla; la fricción contada (toques, pantallas, lo que tiene que saber
  de antemano); y el peor caso como enemigo, que es una explicación falsa o inventada, peor que no
  dar ninguna. De cada dato se pregunta qué frase le sirve al jugador para correr mejor la siguiente.
- **`incremental`**: E5 visto desde lo que ya está guardado y lo que cuesta cambiarlo. Diseña desde
  lo que hoy existe (los sucesos congelados, el parte, la línea, `getRiderLastRaceReport`, las
  noticias, el catálogo de avisos) antes que nada nuevo, con el menor número de tablas y de
  migraciones, con PR pequeños que dejan producción mejor cada uno, con unas notas que cuesten casi
  nada de mantener a quien toca el motor, y sin pedirle al motor nada que los mapas no demuestren que
  hace falta. De cada pieza nueva se pregunta qué pasa si no se hace.

Una lente decide qué se mira primero y qué pesa más, no qué se deja fuera: las dos cubren las
secciones de abajo.

## Lo que el dueño ya decidió y los mapas han cambiado, y que ninguna propuesta puede pasar por alto

**Lo que el dueño ya decidió** (`00-encargo.md` §9; manda sobre todo lo demás; la quinta decisión,
la del enlace de `Watch`, está en el punto 5):

1. **El mundo de hoy se trata como mundo de pruebas.** Es una hipótesis que el dueño aceptó, no un
   hecho que haya afirmado: la regla tiene dos tiempos, y qué hecho marca el paso de uno a otro es
   una decisión suya con valor por defecto.
2. **La regla es por clases**: los arreglos de defectos entran cuando estén listos, con su nota; lo
   que cambia cuánto vale un atributo o una orden entra solo en el cambio de temporada, avisado
   antes; mientras el mundo sea de pruebas, todo entra cuando esté, con su nota. Falta convertirlo
   en clases con criterio comprobable.
3. **El motor solo puede observar más si los mapas demuestran que lo guardado no basta, y en un PR
   aparte.** Ese PR puede no llegar: el diseño tiene que valer sin él y decir qué gana con él.
4. **«Verificable» es que cada frase apunta a un momento guardado que el jugador puede ir a ver.**
   Sin sellos y sin darle la entrada de la etapa.

**Lo que los mapas han cambiado:**

5. **Hoy no hay adónde mandar al jugador a «verlo»** (mapa 02 §4). Desde W4 `Report` es la tabla del
   resultado, sin una frase; la radio no la sirve ninguna ruta; ninguna URL abre `Watch` en un km, en
   un segundo ni en otra temporada, y no se ha encontrado un modo que siga a un corredor. **El dueño
   ya contestó** (`00-encargo.md` §9.2): E5 puede pedirle a `Watch` un enlace que abra la etapa en un
   km concreto, y solo eso, en un PR aparte. Cada propuesta dice qué forma tiene ese enlace y cómo
   obedece al velo, y qué enseña la propia explicación mientras ese PR no esté.
6. **Mientras la versión no suba, la etapa guardada se puede volver a correr y da lo mismo** (mapa 01
   §4: medido, 8 de 8, en 1,4 a 4,9 s de JavaScript síncrono; por eso salió de la ruta del jugador).
   Deja de valer con la primera subida de versión. Lo que se quiera sacar volviendo a correr se saca
   al correr la etapa o antes de la subida siguiente, y se congela; nunca al leer.
7. **Los porqués de un corredor no salen del bucle** (mapa 01 §3): sus piernas del día (un factor de
   0,895 a 1,105 sobre sus diez atributos, que no deja rastro), su apetito de atacar, los cinco vetos
   del intento, el dado de la aduana, el déficit en el puerto, su puesto en la fila del abanico. De
   las 54 plantillas de suceso solo nueve llevan una causa, casi todas de equipo (mapa 01 §2). En las
   dos llanas medidas, dos de cada tres corredores no tienen ni un suceso ni una marca en el parte
   (mapa 01 §8): el catálogo de frases tiene que decir algo cierto también de ellos.
8. **El parte tiene trampas** (mapa 01 §1 y §8; mapa 02 §3): `kmEnFuga` cuenta los km por delante
   del grupo más numeroso, no en la fuga; `pajaraKm` no ve al que se vacía ya descolgado;
   `descuelgueKm` solo se apunta si pierde el grupo principal; la suma de `gasto` no es lo que falta
   en el depósito. Una frase dice lo que el dato mide, no lo que su nombre sugiere.
9. **La cita no es una orden que se cumple o no** (mapa 01 §3). El intento es del grupo, y la cita
   solo multiplica por 3 el peso del corredor en un sorteo que existe si su grupo tira intento en
   ese tramo. El ejemplo de R23.6 («tu apetito era 0,04») describe un número que no existe fuera del
   bucle y que ni siquiera se calcula en ese km si no hay intento.
10. **El motor no lee `chasePolicy` ni las formas `gap` y `attack` de la cita, y la pantalla de
    órdenes ofrece `chasePolicy` y `When the gap reaches` con su texto de efecto** (mapa 01 §1; mapa
    02 §2). El cruce de las once palancas tiene que decir algo cierto de una palanca sin efecto.
    Arreglar la pantalla de órdenes es de la táctica: se escribe la frontera.
11. **El snapshot guarda la orden que corrió, no de quién era** (mapa 02 §2): quien corrió con las
    automáticas las lee como `Your orders`. El tick sí sabe de dónde venía cada una
    (`stageOrdersFrom`, `packages/db/src/stageRun.ts` l. 213 a 237, fuera del motor). Y, deducido y
    no probado, el primer guardado escribe la hoja de todas las etapas que se ven: desde entonces
    las no tocadas corren `libre` y `reservon`, no las automáticas. (Corregido después: la forma de
    la orden guardada sí separa hoja de no hoja, mapa 02 §2.)
12. **Parte de lo que hoy cuenta `Your last race` es falso** (mapa 02 §1): `How the stage unfolded`
    contradice a la etapa guardada en 4 de las 6 congeladas; el veredicto no lee ni un suceso ni el
    parte y habla de un plan cumplido; al 58 % de los que llegan (539 de 923) les diría
    `You rode in the bunch without a decisive move.`; quien no acaba no tiene informe, aunque sí
    parte. El motor ya guarda cómo se ganó la etapa en `stage_win` (`won`, `field`, `finish`, `fuga`)
    y el informe no lo lee.
13. **Cambiar el contrato de `last-race` va en dos despliegues** (mapa 02 §1): la pestaña abierta
    valida con el esquema de ayer (`apps/api/src/routes/yesterday.test.ts`).
14. **De la versión, el jugador no ve nada** (mapa 02 §8): ninguna ruta de jugador dice con qué
    versión se corrió una etapa, y `Engine version` solo lo ve quien no ha entrado. La versión es un
    número que se cambia a mano en dos sitios (`constants.ts` l. 853 e `index.test.ts` l. 469), y lo
    que ata la conducta de un commit al siguiente son cuatro huellas que solo miran puesto y tiempo
    (mapa 01 §5): el candado de la nota tiene esos dos sitios donde agarrarse.
15. **El motor ha cambiado sin subir la versión y sin cambiar ninguna carrera** (mapa 01 §5;
    `mapas/00-versiones-git.md`): diez commits desde la v91, y medido, 24 de 24 corridas iguales.
    Uno, `533af5f`, añadió un campo a la salida. Las 91 versiones entraron en 64 días y en los 81
    siguientes no entró ninguna. El criterio de «qué lleva nota» tiene que clasificar las dos cosas.
16. **«Entrar» hoy es desplegar** (mapa 01 §6): la versión es una constante compilada, una por
    proceso, en dos servicios; el motor no recibe el día de juego y ningún interruptor llega a
    `simulateStage`; los precedentes de entrada cuidada congelan un dato por mundo, no una conducta.
    Que un cambio «empiece a valer el día de juego D» hoy solo se consigue desplegando en las 6 horas
    reales que separan dos ticks. Mantener dos conductas del motor a la vez sería obra en el motor, y
    no es de E5.
17. **El cambio de temporada cae en un hueco de 64 días de juego sin carreras, 16 reales, y ninguna
    carrera lo cruza** (mapa 01 §7). En producción va del 18 de diciembre de 2026 al 3 de enero de
    2027, y el día 364 es el 1 de enero a las 07:18:31 UTC. Un cambio desplegado en ese hueco no
    parte ninguna carrera. Son cuatro huecos al año.
18. **Los cinco canales de una nota piden obra y tienen puerta** (mapa 02 §6, §7 y §9): las noticias
    son 16 tipos cerrados, por mundo y fechados por día de juego, y el feed global no filtra por
    ámbito; los avisos son nueve, solo llegan a quien suscribió un aparato y exigen su gemelo en la
    web; `How to play` tiene dos frases que el código desmiente; `Terms` no tiene cómo volver a pedir
    la aceptación. Una ruta nueva declara `spoiler`, `veil` y `response` y entra en `TABLE`; una
    lista de notas cabe en `safe` con N solo si ninguna nota cita un resultado. Un componente nuevo
    entra por `docs/visual.md` §5.5.
19. **Nada borra snapshots, líneas ni partes salvo un reinicio del mundo** (mapa 01 §8), y las tablas
    de etapas van por la clave de la carrera con su temporada: las de la temporada 0 siguen ahí
    después del cambio. La web no manda nunca `?season=` (mapa 02 §4).
20. **Un gancho en el motor tiene precio medido** (mapa 01 §3): el precedente de E2 fueron dos PR con
    la identidad 58 de 58 medida a mano, y cada push que toca `packages/engine/` cuesta unos 86
    minutos de runner y 19 de reloj en el CI.

21. **El dueño solo ha dicho una frase sobre la regla, y es una objeción**: «El motor no debe cambiar
    tanto una vez que el juego lo consideremos acabado, testeado, y hagamos el reset.»
    (`docs/agenda.md` l. 353 a 354, 14 de septiembre de 2026). Ni las notas de versión ni el «por qué
    perdí» son peticiones suyas con esas palabras: nacen en la agenda (mapa 03 §1, [DUEÑO 1], y §5).
    El diseño no le atribuye lo que no dijo.
22. **Lo que sí ha pedido con sus palabras es entender lo que hizo su corredor** (mapa 03, [DUEÑO 9]
    a [DUEÑO 17]). Dio una orden, vio el gasto y no vio el hecho: «no hay ni una sola mención en el
    journal ni en la race radio… pero consumió un montón de energía; algo habrá hecho, digo yo». De
    las órdenes dijo que «el resultado es casi lo mismo ponga lo que ponga ahí». Y cuando la crónica
    le dio un porqué falso sobre su propio corredor, lo cazó porque conocía el hecho ([DUEÑO 11]): una
    frase de la explicación que diga más que su dato la va a cazar igual.
23. **Para él, entender una etapa es verla** (mapa 03, [DUEÑO 20] y [DUEÑO 21]): retiró la
    `Race Radio` y la crónica («ya los puedes tirar a la basura») y lo que espera es «CASI ver un
    video de la etapa». Un dato que falta lo lee como un fallo ([DUEÑO 15]). Y separa él mismo lo que pasa en
    la carrera de cómo se cuenta: «si lo que hace el motor está bien ahí, no cambies el motor, cambia
    el race radio» ([DUEÑO 7]).
24. **La tasa base de las notas** (mapa 03 §3.2): de la v66 a la v91 son 26 números en 19 subidas de
    `main` en veinte días, así que una nota por subida habrían sido 19 notas en veinte días; y desde
    el 2 de octubre, ninguna en 81 días. Con la regla aceptada: nueve son arreglos de defectos y siete
    cambian lo que vale un atributo o una orden, y esas dos cuentas se pisan (la v72 y la v91 están en
    las dos, y la v90 trae en un mismo número una recalibración y varios defectos). Doce no son ni lo
    uno ni lo otro: cinco cambian cómo corre el pelotón (entre ellas la v81, la mayor de la serie, que
    encendió cinco capas de una vez por orden del dueño), tres cambian los recorridos, dos solo el
    relato y dos no tenían efecto el día que entraron. La regla tiene que decir qué pasa con las doce
    y con las tres.
25. **El número de versión no mide lo que el jugador nota** (mapa 03 §3.2, §3.3, C5 y C10): siete
    números no fueron nunca el valor de `ENGINE_VERSION`, las cabeceras de la bitácora no coinciden
    con ese valor en un tramo, el criterio de qué sube la versión ha cambiado con el tiempo, y nueve
    cambios que un jugador habría notado no subieron nada (entre ellos el reinicio del mundo, la
    retirada de la radio y la migración que bajó a los bots). Una nota atada solo a la subida de
    `ENGINE_VERSION` se deja fuera esos nueve.
26. **Hay una regla escrita antes y un precedente en el código** (mapa 03, [DOC 6], [DOC 15], C1 y
    C14). La regla es el paso 47 del plan fundacional: «parches semanales que solo tocan constantes y
    UI (jamás el contrato del motor a mitad de temporada), notas de parche públicas» (`MVP.md`
    l. 180); choca con la aceptada, porque las constantes son justo lo que calibra un atributo. El
    precedente es la v87, el único cambio que entró con regla: las carreras de los diez días de juego
    siguientes conservaron el recorrido viejo (`packages/db/src/transicionE1.ts` l. 78). La práctica
    de septiembre fue más cuidadosa que «todo entra cuando esté».
27. **El mundo de hoy nació de un reinicio (2 de octubre de 2026) y los documentos anuncian más**, sin
    fecha y sin frase textual del dueño; tampoco hay fecha de la beta ni del lanzamiento (mapa 03,
    [DOC 16] y §5). `Terms` no avisa de que el motor cambia ni de que el mundo se reinicia, y ese
    aviso sigue como tarea para la beta (`docs/encargos.md` l. 801 a 802; mapa 03, [DOC 18] y C11).
    Los jugadores llegarán por tandas pequeñas ([DUEÑO 25]), y a ninguno se le puede avisar por
    correo ([DUEÑO 22]).
28. **Lo que el dueño no ha dicho** (mapa 03 §5, nueve puntos) son las decisiones del dueño de este
    diseño, cada una con su valor por defecto: cómo y dónde se leen las notas, qué es perder para
    quien corre de gregario, si se compensa a quien un cambio perjudica, cuál es el último reinicio,
    quién decide la clase de un cambio, con cuánta antelación se avisa, si hay notas hacia atrás, si
    el jugador con sesión ve la versión y qué se le dice a un probador del reinicio.

## Estructura obligatoria (misma numeración en las dos, para que los jueces crucen)

0. **Resumen** (15 a 25 l.): la idea central, en qué se distingue de lo obvio, qué resuelve y qué
   deja.
1. **Diagnóstico**: qué falla hoy, con cita a los mapas (no los repitas: apunta a ellos), ordenado
   por lo que más le cuesta al jugador.
2. **Principios** (4 a 7, cada uno con su consecuencia en el diseño).
3. **Las notas de versión.**
   - Qué cambios llevan nota y cuáles no, con un criterio que un test o una persona puedan comprobar
     (un cambio de conducta, una constante, una observación que no mueve ninguna carrera, un cambio
     del relato, un cambio solo de pantalla).
   - La forma de una nota, campo a campo y con su tipo; dónde se guarda; su relación con
     `docs/balance.md` (una fuente o dos, y cómo no divergen); quién la escribe, cuándo y quién la
     aprueba.
   - El candado: qué prueba impide que una subida de `ENGINE_VERSION` llegue a producción sin su
     nota, y qué pasa con el cambio que un jugador nota y no sube la versión.
   - Dónde se lee: la pantalla o las pantallas, con sus textos enteros en inglés.
   - **Una nota de ejemplo escrita entera, en inglés, sobre la v91** (`docs/balance.md` l. 17909 a
     17981), y otra sobre un cambio que no sube la versión, si tu criterio dice que lleva nota.
   - El pasado: si se escriben hacia atrás las 91 versiones, o se empieza con un «así corre hoy», y
     qué lleva ese texto.
   - Si una nota se anuncia con un aviso del navegador (por el catálogo de E4, con sus topes) y con
     qué texto, o si no se anuncia y por qué. Nunca por correo.
   - Cómo queda para E10: plantilla y datos, o texto.
4. **«Por qué perdí»: la explicación de una etapa.**
   - El alcance: de qué etapas, de qué corredor, dónde vive y desde dónde se llega.
   - La estructura de la explicación: la orden, lo que pasó, dónde se decidió, por qué y qué cambiar.
   - **El catálogo de frases**: cada frase con el dato del que sale (tabla y columna, suceso y clave),
     la condición exacta para decirla, su plantilla entera en inglés y el sitio al que apunta para
     comprobarla (`00-encargo.md` §9.1, punto 4). Una frase sin dato no existe.
   - **El cruce de la orden con lo hecho** (R23.6): para cada uno de los once campos de la hoja de
     órdenes, qué quiere decir «se cumplió» o «no se pudo», con qué dato se prueba, y qué se dice
     cuando no hay dato para saberlo.
   - Lo que se dice cuando el dato no existe: las etapas sin línea, las cronos, el abandono, la
     etapa corrida con otra versión del motor, y la etapa ganada.
   - Si hace falta que el motor guarde algo más (`00-encargo.md` §9.1, punto 3): qué, con qué gancho,
     la prueba de que ninguna carrera cambia, su precio, y **cómo queda el diseño sin ello**, porque
     ese PR va aparte y puede no llegar.
   - El velo: la política de destripe de cada ruta y el horizonte.
   - El coste: qué se calcula al correr la etapa y se congela, qué se calcula al leer, y cuánto
     tarda.
5. **La regla de cuándo entran los cambios.** El dueño ya eligió la familia (por clases, §9.1,
   punto 2). Falta lo demás:
   - Las clases, cada una con su criterio comprobable y con ejemplos de versiones de verdad (de la
     tabla del mapa 03); quién decide la clase de un cambio y dónde queda escrito.
   - Qué es «entrar»: desplegar, o empezar a valer un día de juego, con lo que el código de hoy
     permite (mapa 01) y lo que costaría lo otro.
   - Los dos tiempos: el mundo de pruebas de hoy y el mundo abierto de después del reinicio, y qué
     hecho marca el paso de uno a otro.
   - La antelación del aviso, en días de juego y en días reales; la vuelta que está a medias; la
     urgencia (un defecto que rompe carreras); y lo que pasa si un cambio de la clase que espera no
     puede esperar.
   - Dónde vive la regla para quien toca el motor (`Claude.md`, la plantilla del PR, un test), y la
     frase de las condiciones de uso, que se propone y es de E4 ponerla.
6. **Cómo encajan las tres**: la versión con que se corrió cada etapa, lo que une una nota con una
   explicación, y lo que ve el jugador en la portada donde hoy ve un número.
7. **Datos y migraciones**: cada tabla, columna, fichero o tipo nuevo o cambiado, con su migración de
   drizzle-kit, su valor para las filas que ya existen y su índice. Si no hay ninguna, dilo.
8. **La API**: cada ruta nueva o cambiada, con su contrato Zod, su política de destripe y su coste.
9. **Las pantallas**: cada una dibujada en texto a 360 px, con sus estados (vacío, sin dato, error) y
   sus textos enteros en inglés, los componentes del sistema de E3 que usa y lo que pide por la
   puerta del §5.5 de `docs/visual.md`.
10. **Constantes**, con valor e intención, y dónde vive cada una.
11. **Tests**: los nuevos (el candado de la nota, el canario del velo, la frase que no se inventa) y
    los de hoy que se re-sellan.
12. **Plan por PR, tests primero**, con orden, dependencias y coste estimado. Cada PR deja producción
    desplegable y mejor que antes, y dice lo que ve el dueño al acabarlo y su marcha atrás.
13. **Riesgos y lo que se mide** después, con qué y con qué umbral.
14. **Fronteras** con el motor, la táctica, E2, E3, E4, E6, E7, E9 y E10.
15. **Decisiones que son del dueño**, cada una con valor por defecto, su porqué y su consecuencia.
    Las de gusto (dónde se leen las notas, el tono de la explicación, si una nota avisa) llevan **dos
    o tres alternativas concretas**, con sus textos.

## Reglas

- Las de `00-encargo.md` §7 (castellano, citas de línea, medido frente a estimado, sin rayas ni
  guiones en medio de frase, valores concretos, todo lo que ve el jugador en inglés y entero, informe
  final de 12 líneas).
- **`ENGINE_VERSION` sigue en 91 y ninguna carrera cambia.** Nada de lo que propongas puede mover un
  resultado. Lo que el motor tenga que observar va en su PR aparte y con su prueba.
- **Nada destripa**: ninguna pantalla, ruta ni aviso enseña una etapa que el jugador no ha visto.
- Escribe solo tu fichero `propuestas/<lente>.md`. **No leas la otra propuesta.**
- Puedes ejecutar código en el scratchpad para medir o probar una idea (con el clon de
  `<scratchpad>/repo` o uno tuyo en `<scratchpad>/propuesta-<lente>/`). No modifiques el repositorio.
  Producción, solo GET de lectura.

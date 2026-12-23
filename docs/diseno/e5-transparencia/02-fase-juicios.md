# E5 · Fase 3: instrucciones comunes a los dos jueces

Lee antes `00-encargo.md` entero (con su §9, lo que el dueño ya decidió), `01-fase-propuestas.md`,
los tres mapas de `mapas/` con el anexo `mapas/00-versiones-git.md`, y las **dos propuestas** de
`propuestas/` enteras (`jugador.md` e `incremental.md`). Modelo de formato y densidad:
`docs/diseno/e4-cuenta/juicios/` (un `.md`, su `.json` y `veredicto.json`; míralos por encima, no
hace falta leerlos enteros).

Cada juez tiene un foco distinto y escribe dos ficheros: `juicios/<foco>.md` (120 a 200 líneas) y
`juicios/<foco>.json`. El segundo juez no lee el juicio del primero.

## Los dos focos

- **`motor-coste`**: el motor, el código y el coste. Cada afirmación de las propuestas sobre el
  código, contra el repositorio. **Cada frase del catálogo de «por qué perdí», contra su dato**: si
  el dato existe, si es de ESE corredor, si mide lo que la frase dice (las trampas del parte y de los
  sucesos, mapa 01 §2, §3 y §8) y qué diría la frase en las seis etapas congeladas o en un mundo de
  prueba (corre lo que haga falta en el scratchpad). El cruce de las once palancas, palanca a
  palanca, contra lo que el motor lee de verdad. Lo que cada propuesta le pide al motor: si cumple la
  condición del dueño (que los mapas demuestren que lo guardado no basta), su precio en el CI, la
  prueba de que ninguna carrera cambia, y si el diseño se sostiene sin ello. La regla: qué entiende
  cada una por «entrar» frente a lo que el código permite hoy (mapa 01 §6 y §7). El candado de la
  nota: si de verdad caza una subida sin nota, y qué hace con el cambio que no sube la versión. Las
  migraciones, la política de destripe de cada ruta frente a los tests del velo (mapa 02 §6), el
  cambio de contrato en dos despliegues, el coste de cada PR, y si cada paso deja producción
  desplegable.
- **`cobertura`**: la cobertura del encargo, la fidelidad al dueño y lo que lee el jugador. Los
  cuatro puntos de `00-encargo.md` §1, sus §2 y §3 (cada pregunta, contestada o no), y las cinco
  decisiones de §9: ninguna propuesta puede mandar una nota por correo, dar la entrada de la etapa,
  poner un sello criptográfico, meter el gancho del motor o el enlace de `Watch` en el mismo PR que
  lo demás, pedirle a `Watch` algo más que ese enlace, ni olvidar los dos tiempos de la regla. Los `[DUEÑO n]` y `[DOC n]` del mapa 03, uno a uno. Las fronteras con el
  motor, la táctica, E2, E3, E4, E6, E7, E9 y E10. Que nada destripe. Las decisiones que una
  propuesta toma sin decirlo y son del dueño. Y los textos: la nota de ejemplo de la v91, la
  explicación y las pantallas, leídas como las leería un jugador en un teléfono de 360 px que no
  sabe qué es el motor: si se entienden, si están en términos de juego, si le sirven para correr
  mejor la siguiente, y si alguna promete más de lo que el juego puede cumplir.

## Lo que contiene `juicios/<foco>.md`

1. **Tabla cruzada**: entre 12 y 20 ítems propios de tu foco (filas) por las dos propuestas
   (columnas), con una celda de una línea por cruce: qué propone y si vale.
2. **Comprobaciones**: al menos seis afirmaciones de las propuestas verificadas por ti contra el
   código o contra el corpus, midiendo o probando, con el resultado (cierta, falsa, a medias) y la
   evidencia. Resuelve las contradicciones de hecho entre las dos propuestas que caigan en tu foco.
3. **Puntuaciones** de 1 a 10 en cinco ejes para cada propuesta: cobertura del encargo; coherencia
   con el código y con los mapas; verdad de lo que se le dice al jugador (que ninguna frase diga más
   de lo que su dato prueba y que nada destripe); experiencia del jugador; y coste de hacerlo y de
   mantenerlo. Con una justificación de tres a cinco líneas por propuesta.
4. **Ganadora** como base de la síntesis, y por qué.
5. **Injertos**: lo que hay que traer de la otra a la ganadora, por sección y con su porqué.
   Concretos («de `incremental.md` §3, el candado en `index.test.ts`, porque…»). Entre 6 y 15.
6. **Objeciones a la ganadora** que la síntesis tiene que resolver, numeradas.
7. **Lo que ninguna de las dos resuelve** (los huecos).
8. **Las decisiones del dueño**: de las que proponen las dos (§15), cuáles son de verdad suyas y
   cuáles puede cerrar la síntesis; y para las de gusto, qué alternativas merecen llegar al documento
   final y cuál recomiendas como valor por defecto.

## Lo que contiene `juicios/<foco>.json`

```json
{
  "foco": "motor-coste | cobertura",
  "ganadora": "jugador | incremental",
  "puntuaciones": [
    {
      "propuesta": "…",
      "cobertura": 0,
      "coherencia": 0,
      "verdad": 0,
      "experiencia": 0,
      "coste": 0,
      "justificacion": "…"
    }
  ],
  "injertos": [{ "id": "I-<foco>-01", "de": "…", "seccion": "§4", "que": "…", "porque": "…" }],
  "objeciones": [{ "id": "O-<foco>-01", "seccion_ganadora": "§…", "que": "…", "evidencia": "…" }],
  "huecos": [{ "id": "H-<foco>-01", "que": "…" }],
  "comprobaciones": [
    {
      "afirmacion": "…",
      "propuesta": "…",
      "resultado": "cierta | falsa | a medias",
      "evidencia": "fichero l. n, o la medida"
    }
  ],
  "duenio": [{ "decision": "…", "de_quien": "dueño | síntesis", "opciones": ["…"], "defecto": "…" }]
}
```

## Reglas

- Las de `00-encargo.md` §7. Sé duro y concreto: un juicio que reparte ochos no sirve.
- Trabaja en `<scratchpad>/juez-<foco>/`; no modifiques `<scratchpad>/repo` ni el repositorio salvo
  tus dos ficheros. Producción, solo GET de lectura.
- Crea tus dos ficheros pronto y ve guardando: si la sesión se corta, lo escrito queda, y quien
  retome tu trabajo continúa desde ahí.

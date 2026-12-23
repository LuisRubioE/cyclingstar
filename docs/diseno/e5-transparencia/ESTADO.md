# E5 · Estado del proceso de diseño

Estado: **fase 0 hecha y fase 1 (los tres mapas) lanzada**, el 23 de diciembre de 2026. Las cuatro
preguntas de la fase 0 al dueño están sin contestar (`00-encargo.md` §9.1), y hacen falta antes de
la fase 2.

Empezado el 23 de diciembre de 2026 sobre `8e2eb4e` (`main`, «E4 PR 19»: E2 en producción y
encendido, E3 implementado, E4 implementado salvo su PR 15, y el motor v91). El documento final será
`docs/transparencia.md`. Este fichero se actualiza al terminar cada fase, con commit y push en la
rama `claude/charming-mendel-7mr051`, para poder retomar el trabajo si la sesión se corta.

## Hecho

- **Fase 0, el reconocimiento** (23 de diciembre de 2026): `00-encargo.md`, el brief de todos los
  agentes, con el encargo resumido en cuatro puntos y el inventario de lo que el código de hoy
  desmiente del encargo (§2). Lo principal:
  - `checkReplay` solo compara dos números de versión, no hay ningún sello en `stage_snapshots` y el
    snapshot no se le puede dar a un jugador, así que «verificable» no puede apoyarse en volver a
    correr la etapa (§2.1).
  - «Por qué perdí» ya existe a trozos en cuatro sitios (`Your last race`, el parte del corredor con
    el km del descuelgue y de la pájara, la línea temporal y el acta). Lo que falta es el cruce de la
    orden con lo hecho y su porqué, R23.6 de la táctica, que nadie hizo y que E2 dejó a E5 (§2.2 y
    §2.3).
  - De una versión, el jugador solo ve `Engine version 91` en la portada. No hay ninguna nota ni
    ningún canal para ella, y las condiciones no dicen que el motor cambia (§2.3).
  - Hoy un cambio del motor entra al fusionar su PR. Los dos precedentes de entrada cuidada son de la
    v87 (§2.3, punto 4).
  - Producción, por `GET /health`: motor v91, día de juego 329, un día de juego cada 6 horas, y el
    primer cambio de temporada con E2 encendido, hacia el 1 de enero de 2027 (§2.5).
- `00-fase-mapas.md`, las instrucciones de los tres cartógrafos.
- El entorno: un clon de `8e2eb4e` en `<scratchpad>/repo`, con `pnpm install --frozen-lockfile` y
  `pnpm exec tsc -b` hechos, y un test del motor en verde.

## Lo que queda

1. **Fase 1**: los tres mapas, uno a la vez (`mapas/01-motor-y-replay.md`,
   `02-lo-que-se-cuenta.md` y `03-corpus.md`).
2. **Las respuestas del dueño** a las cuatro preguntas de la fase 0, que ajustan el brief (§9).
3. **Fase 2**: dos propuestas independientes. Las lentes previstas: `jugador` (parte de lo que el
   jugador lee, entiende y puede comprobar) e `incremental` (parte de lo ya guardado y del menor
   cambio de código).
4. **Fase 3**: dos jueces (el motor y el coste; la cobertura y la fidelidad al dueño).
5. **Fase 4**: la síntesis, con un arquitecto (veredicto, glosario, decisiones `D-nn` y esqueleto) y
   un redactor.
6. **Fases 5 y 6**: dos refutadores (contra el motor y el código; por cobertura y contra el dueño),
   un corrector y un auditor.
7. **Fase 7**: la cabecera, el ensamblado en `docs/transparencia.md` y el PR en borrador.

## Decisiones del proceso

- **Modo ahorro desde el principio** (pedido del dueño): un solo agente a la vez, del mismo modelo
  que el orquestador; trece agentes en total (tres mapas, dos propuestas, dos jueces, un arquitecto,
  un redactor, dos refutadores, un corrector y un auditor), frente a los dieciocho de E4; documento
  de 700 a 1.200 líneas en un solo lote.
- **La sesión arrancó sobre otro repositorio** (`LuisRubioE/HIS`). El orquestador adjuntó
  `LuisRubioE/cyclingstar`, lo clonó en `/home/user/cyclingstar` y trabaja en la rama
  `claude/charming-mendel-7mr051`, que es el nombre de rama que la sesión asignó. `HIS` no se toca.
- **El clon es superficial**: sin historia de git. El ritmo de las versiones sale de
  `docs/balance.md`.
- **El PR del diseño se abre en borrador al ensamblar**, como en E4. Hasta entonces, cada fase se
  empuja a la rama.
- **Las fases que no dependen de las respuestas del dueño no esperan**: los mapas se lanzan a la vez
  que se le pregunta. Las propuestas sí esperan.

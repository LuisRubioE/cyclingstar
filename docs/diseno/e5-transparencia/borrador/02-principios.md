## 2. Principios

1. **Ninguna frase dice más que su dato.** Consecuencia: cada frase del catálogo lleva su dato y su condición exacta, con un test por fila; ninguna plantilla contiene `because` ni dice que una orden «se cumplió»; y una negación solo sale de un contador (§4.3, D-24). El dueño ya cazó un porqué falso sobre su corredor (mapa 03 §1, [DUEÑO 11]).
2. **Lo que falta se dice donde habría estado.** Consecuencia: no hay panel de cosas sin registrar. Cada hueco tiene su frase en su sitio (A0, P0, S0, X1b, X2b, X5 y el estado `unknown`), porque un dato que falta el dueño lo lee como un fallo (mapa 03 §1, [DUEÑO 15]).
3. **El `Debrief` explica y no aconseja.** Consecuencia: dice qué pasó, qué hizo el motor con cada orden y dónde cambiarla (el enlace `Race orders`). De una fila a «pon esto» no se llega con lo guardado. El consejo de antes de correr sigue siendo de la táctica (§14).
4. **Una nota no depende solo de que suba la versión.** Consecuencia: tres puertas (la versión, la huella del fuente y la declaración del PR) y cinco cierres, L1 a L5 (§3.4, D-06). La tercera puerta es una declaración y no una prueba, y así se dice.
5. **Nada nuevo se congela: todo se calcula al leer.** Consecuencia: el `Debrief` sale de cuatro tablas que ya están congeladas y no se guarda. Una plantilla que se corrige se corrige para todas las etapas a la vez, y nada se vuelve a simular con el motor de hoy (§4.8, D-33).
6. **La puerta se decide antes que nada.** Consecuencia: la ruta del `Debrief` mira el horizonte de quien pregunta antes de mirar si su corredor empezó la etapa, y de una etapa sin ver solo responde la puerta (§8.3, D-34).
7. **La regla se comprueba con tests, y lo que no se puede comprobar se dice.** Consecuencia: la clase sale de tres preguntas de sí o no, las 26 versiones de la v66 a la v91 son la tabla de casos, y que un despliegue cayó en la ventana se audita a toro pasado en la propia página (§5.5 y §6).
8. **La clase se escribe una vez y la leen todos.** Consecuencia: `cls`, `touches` y `contradicts` viven en la entrada del registro, y de ahí salen el test de la regla, el «desde» de la nota, el `Notice` de la portada y la marca `Changed since this stage` del `Debrief` (§6).
9. **Lo que se pide al motor y a `Watch` va aparte, y el diseño aguanta sin ello.** Consecuencia: los PR 1 a 8 no tocan `packages/engine/` y `ENGINE_VERSION` sigue en 91. Sin el PR 11, A0 y las filas de la cita dicen que el dato no se guarda; sin el PR 9, el recibo es texto y un enlace a la etapa (§4.6 y §4.7).
10. **El precio cuenta.** Consecuencia: ninguna tabla, ninguna columna, ninguna migración y ningún componente nuevo en el diseño base (§7 y §9.5). Las notas son un fichero que viaja en el PR del cambio y lo lee un test.

---

**Injertos aplicados.** ninguno.
**Objeciones resueltas.** ninguna.
**Huecos rellenados.** ninguno.
**Decisiones de esta sección.** 2-a: son diez principios; el octavo (la clase se escribe una vez) viene de incremental §2, punto 5, y no estaba en la lista del esqueleto.

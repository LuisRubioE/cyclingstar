## 14. Fronteras

| Vecino | Lo que E5 hace | Lo que deja |
| --- | --- | --- |
| El motor | lee lo que emite, clasifica sus cambios y los cuenta. `ENGINE_VERSION` sigue en 91 y ninguna carrera cambia. Del PR 1 al 10 no entra en `packages/engine/`, y L1, L3 y L4 viven en `apps/api` para no encender sus bancos (§3.4, X-14) | que apunte `legs` y `cita` (PR 11, una entrada `silent`; mientras falta, A0 y K15 dicen que el dato no se guarda). Correr con dos versiones no se pide |
| La táctica | hace el cruce de orden con hecho (R23.6) y reescribe `getRiderLastRaceReport` conservando el horizonte (`packages/db/src/raceReport.ts` l. 99 a 103). Dice `Not read` de lo que el motor no lee y le entrega dos cosas: la lista (`What we do with a breakaway`, `When the gap reaches`, `Ride in the grupetto`, `Save myself for later` y `Work for someone else`, más `STAGE.ordenes.grupetoGiveUpKmToGo`, que no lee nadie; H-19) y los tests que se ponen rojos el día que el motor empiece a leer una (`chase-policy-identity`, `gap-reads-as-blank` y `day-goal-table`, §11) | quitar o cablear esas cinco opciones: el día que lo haga será una `fix` con `touches`. El consejo de antes de correr (`orderAdvice`, `apps/web/src/domain/raceOrdersAdvice.ts` l. 26; R22.G) sigue siendo suyo y E5 no lo cierra: ninguna frase del `Debrief` dice que la pantalla de órdenes ya avisó (H-09) |
| E2, la retransmisión | lee el acta, la línea y `photoAt` a horizonte, y reutiliza las plantillas del acta sin cambiarlas. Le pide una sola cosa, la URL que abre `Watch` en un km (PR 9; D-00e, D-32): mientras falta, el recibo es texto (§4.6) | el formato de la línea, lo que se graba, `Watch` y el velo. Que `Watch` enseñe el `Debrief` al acabar no se le pide ni se ofrece como opción (O-40) |
| E3, el sistema visual | dos páginas con los componentes que ya hay (§9.5) | nada: ni componente ni token nuevo por `docs/visual.md` §5.5 |
| E4, la cuenta | propone la frase de `Terms` (§5.6); el aviso opcional `engine_change` entra por su catálogo, con su tope de 3 al día, su silencio de 22 a 8 y su gemelo en la web (PR 10) | colocar la frase, con su versión de `Terms`; el envío y el permiso. Mientras no la coloque, la regla la dice solo `/engine` |
| E6, la experiencia | dice qué pantallas hay, qué contesta cada una y por dónde se entra hoy (§9.3) | dónde cuelgan en los menús y el tutorial: por eso el `Debrief` no pide sitio en la barra inferior |
| E7, el gobierno | pone la regla y lo que se le cuenta al jugador. Publicar o corregir una nota es fusionar un PR, y su registro de auditoría es el `git log` del fichero | quién tiene permiso y con qué papel. Si E7 quiere notas que se corrijan sin desplegar, el registro pasa a tabla con los mismos campos |
| E9, entre personas | explica solo al corredor propio: las tres rutas son de sesión, y las dos del `Debrief` cuelgan de `/api/riders/me/` | lo que un mánager ve de los suyos y de las órdenes de otro. La función ya recibe `riderId`; la ruta, no |
| E10, el multiidioma | notas y frases viajan como clave y datos (§3.9 y §4.3): nada se guarda redactado | las lenguas |

Lo que E5 hace en la linde de cada vecino y lo que le deja (D-54): ninguna fila pide nada que el vecino no tenga ya, salvo las dos que el dueño aprobó (D-00c y D-00e), cada una en su PR aparte. **Lo que acota a E5 desde fuera** (D-00f): ninguna nota va por correo; un aviso solo sale por el catálogo cerrado de E4; nada destripa, así que toda ruta nueva entra en §11.18 y en sus canarios antes de existir (§8.3); una pantalla nueva pasa por la puerta de E3 (`docs/visual.md` l. 1327 a 1332), y las dos de E5 pasan sin pedir nada; y `ENGINE_VERSION` sigue en 91.

---

**Injertos aplicados.** Ninguno.
**Objeciones resueltas.** O-40 (la fila de E2).
**Huecos rellenados.** H-09 (la fila de la táctica), H-19 (la fila de la táctica).
**Decisiones de esta sección.** 14-a: lo que se entrega a la táctica son la lista de las cinco opciones y los tres tests de identidad de §11, no un documento aparte. 14-b: la fila de E6 incluye las entradas de hoy (§9.3), que E6 puede mover.

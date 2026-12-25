# E5 · Fases 5 a 7: refutación, corrección, auditoría y ensamblado

En modo ahorro, con **un agente a la vez**:

1. **Dos refutadores adversarios** sobre `borrador/transparencia-v0.md`, uno tras otro:
   - `motor-codigo`: cada afirmación sobre el código y sobre el motor, contra el repositorio; cada
     frase del catálogo contra su dato, intentando encontrar una etapa en que la frase sea falsa (las
     seis congeladas, o un mundo de prueba en el scratchpad); el candado de la nota, intentando
     colarle una subida sin nota y un cambio de conducta sin subida; la regla, contra lo que el
     despliegue de hoy permite; cada ruta contra los tests del velo; cada PR del plan, buscando el
     que deja producción rota o no se puede deshacer.
   - `cobertura-duenio`: el encargo de `docs/encargos.md` y `00-encargo.md` §1, §2, §3 y §9 enteros;
     el mapa 03, `[DUEÑO n]` a `[DUEÑO n]`; las fronteras; que nada contradiga lo que decidió el
     dueño ni decida por él sin decirlo; que nada destripe; que ningún texto de jugador prometa lo
     que el juego no cumple; y que un agente que implemente el plan sin poder preguntar tenga todo lo
     que necesita.

   Cada uno escribe `refutaciones/hallazgos-<foco>.json`: una lista de hallazgos
   `{ "id": "R<foco>-nnn", "seccion": "§N", "gravedad": "alta | media | baja", "que": "…",
"evidencia": "fichero l. n o la medida", "arreglo": "…" }`, y nada más. Sin hallazgos de estilo.
   El segundo no lee los hallazgos del primero.

   Los dos leen además `refutaciones/hallazgos-orquestador.json`, lo que el orquestador encontró al
   revisar el borrador contra el código antes de ensamblarlo, con el mismo esquema y los ids
   `Rorquestador-nnn`. No lo repiten; si alguno les parece falso, lo dicen como un hallazgo propio.
   El corrector lo aplica como los otros dos, y lee `borrador/dudas.md`, que dice qué hizo el
   orquestador con cada duda que el redactor dejó escrita.

2. **Un corrector** aplica los hallazgos en las secciones de `borrador/` y escribe
   `refutaciones/correcciones.json` (por hallazgo: aplicado, en parte o desestimado, con su porqué),
   incluida una pasada de coherencia entre secciones.
3. **Un auditor** vuelve a mirar cada hallazgo contra el texto corregido, no contra el informe del
   corrector, y escribe `refutaciones/resultado-final.json` con su veredicto por hallazgo y los
   recuentos.
4. El orquestador escribe la cabecera (`borrador/00-cabecera.md`, §0), ensambla
   `docs/transparencia.md` con `borrador/ensamblar.sh`, añade la sección de E5 a
   `docs/diseno/README.md` y abre el PR en borrador.

Reglas: las de `00-encargo.md` §7. Nadie edita fuera de `docs/diseno/e5-transparencia/` salvo el
orquestador; nadie hace commits salvo el orquestador. Cada agente crea su fichero pronto y lo va
guardando, y si al empezar ya existe, continúa desde él.

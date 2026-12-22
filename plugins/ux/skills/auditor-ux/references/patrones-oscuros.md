# Patrones oscuros

Un patrón oscuro (o *deceptive pattern*) es una decisión de interfaz que usa el conocimiento
de la psicología del usuario **en contra de sus propios intereses**. La misma ley de UX que
sirve para reducir fricción sirve para manipular: el efecto goal-gradient motiva a completar
un trámite útil y también a completar una compra que el usuario no quería.

**La línea:** persuasión legítima es hacer más fácil lo que el usuario quiere. Patrón oscuro
es hacer difícil lo que el usuario quiere, u obtener consentimiento que no daría si entendiera
lo que está aceptando.

En el reporte van en **sección propia**, siempre S3 o S4. No los mezcles con los hallazgos de
usabilidad: son un problema de otra naturaleza.

---

## Taxonomía

### Obstrucción
Hacer deliberadamente difícil una acción que el usuario quiere.
- **Roach motel:** fácil entrar, difícil salir. Suscribirse en un click, dar de baja por
  teléfono en horario laboral.
- **Laberinto de privacidad:** las opciones de privacidad repartidas en cinco pantallas.
- Auditá: contá los clicks para hacer X y para deshacer X. Si son asimétricos, hallazgo.

### Interferencia de interfaz
Manipular la percepción para dirigir la elección.
- **Botones falsos / jerarquía tramposa:** "Aceptar todo" gigante en color, "Rechazar" como
  texto gris chiquito. Es explotación deliberada de Von Restorff y Fitts.
- **Preselección:** checkboxes de newsletter, seguros o extras tildados por default.
- **Redacción confusa:** doble negación, "desmarque si no quiere no recibir".
- **Comparación tramposa:** planes presentados para que uno parezca obligatorio.
- Auditá: ¿las dos opciones de una decisión tienen peso visual equivalente? Si una acción
  destructiva para el negocio (cancelar, rechazar) está visualmente degradada, hallazgo.

### Acción forzada
Exigir algo no relacionado para obtener lo que se busca.
- Registro obligatorio para ver contenido, permisos innecesarios, datos de más en el
  formulario.
- Auditá: cada campo obligatorio, ¿es necesario *ahora* para esta tarea?

### Sneaking
Ocultar o insertar información relevante tarde.
- **Costos ocultos:** cargos que aparecen recién en el último paso del checkout.
- **Sneak into basket:** ítems agregados sin acción del usuario.
- **Continuidad forzada:** prueba gratis que pasa a pago sin aviso.
- Auditá: ¿el precio final está visible desde el primer paso?

### Urgencia y presión social
- Contadores falsos, "quedan 2 unidades" sin serlo, "12 personas están viendo esto".
- **Confirmshaming:** "No gracias, prefiero pagar de más".
- Auditá: si el dato es real y verificable, es información legítima. Si es decorativo, es
  manipulación.

### Diseño adictivo
Recompensas variables intermitentes, scroll infinito, autoplay, rachas que castigan
interrumpir. Relevante sobre todo si hay menores entre los usuarios.

---

## Estado regulatorio

Ya no es solo una cuestión ética.

- La **Digital Services Act** de la UE prohíbe los patrones oscuros y está plenamente en
  vigor desde 2024. La **Digital Fairness Act** está en preparación, apuntando
  específicamente a patrones oscuros, diseño adictivo y marketing de influencers.
- En EE.UU., la FTC viene actuando sobre esto; su regla **"click-to-cancel"** (expansión de
  la Negative Option Rule) exige que cancelar sea tan fácil como suscribirse.
- Sobre cookies y consentimiento: la práctica se está reencuadrando como violación directa
  de las leyes de privacidad, no solo como mala práctica de diseño.

Al reportar, si el proyecto tiene suscripciones, cobros recurrentes o consentimiento de
datos, marcá explícitamente que hay exposición regulatoria y no solo un problema de UX.

---

## Cuando lo encontrás en el código del usuario

Es raro que sea deliberado. Casi siempre es un patrón heredado de copiar cómo lo hace otro
producto, o una consecuencia no intencional (el "Cancelar" quedó gris porque el sistema de
diseño hace grises los botones secundarios, no porque alguien quisiera esconderlo).

Decilo sin dramatismo, mostrá por qué el efecto es ese aunque la intención no fuera esa, y
dá el arreglo. El objetivo del hallazgo es que se corrija, no que alguien se sienta acusado.

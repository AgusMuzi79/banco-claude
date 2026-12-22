# Leyes de UX y principios de Gestalt

Las 30 leyes vigentes de la colección de Jon Yablonski (lawsofux.com, libro en 2ª edición,
2024), más Gestalt aplicada a interfaz. No son heurísticas de diseño: son hallazgos de
psicología cognitiva, economía conductual y teoría de la percepción. Donde Nielsen te dice
**qué** rompe una interfaz, estas te dicen **por qué**.

Cinco de estas leyes *son* principios de Gestalt (proximidad, similitud, Prägnanz, región
común, conectividad uniforme); están integradas abajo, no duplicadas.

---

## A. Percepción y agrupamiento (Gestalt)

El principio de fondo: la mente organiza lo que ve en unidades antes de que el usuario piense
nada. Si el agrupamiento visual no coincide con el agrupamiento lógico, la interfaz miente y
el usuario tiene que corregirla con esfuerzo consciente. **Esa discrepancia es el hallazgo.**

**Ley de proximidad** — Los objetos cercanos se perciben como grupo. Le gana a la similitud
de color y de forma; solo la conectividad uniforme (más abajo) le gana a ella.
→ Auditá: ¿el label está más cerca de su campo que del campo de arriba? ¿El espaciado entre
grupos es mayor que dentro de cada grupo? Si no, es un hallazgo aunque "se vea prolijo".

**Ley de similitud** — Los elementos parecidos se perciben como del mismo tipo o función.
→ Auditá: ¿dos cosas que hacen lo mismo se ven distintas? ¿Dos que hacen cosas distintas se
ven iguales? Lo segundo es peor. Texto azul subrayado que no es link: S3.

**Ley de región común** — Los elementos dentro de un límite claro se perciben como grupo. Un
borde o un fondo crea un grupo aunque los elementos estén lejos.
→ Auditá: cards, paneles, secciones. ¿La caja agrupa lo que corresponde? Riesgo inverso:
demasiadas cajas anidadas destruyen la jerarquía.

**Ley de conectividad uniforme** — Los elementos conectados visualmente (una línea, un fondo
compartido, un color) se perciben como más relacionados que los meramente cercanos. Es el
agrupador más fuerte: le gana incluso a la proximidad.
→ Auditá: una línea o un fondo que une elementos que no tienen relación es un hallazgo, aunque
el espaciado esté bien.

**Ley de Prägnanz** — La gente interpreta las imágenes ambiguas o complejas de la forma más
simple posible, porque es la interpretación que menos esfuerzo cognitivo requiere.
→ Auditá: si una composición admite dos lecturas, el usuario va a tomar la simple. ¿Es la
correcta?

**Figura-fondo** — El cerebro separa lo que es objeto de lo que es contexto.
→ Auditá: modales sobre overlay, texto sobre imagen, contenido sobre fondos con textura.
¿Queda claro qué está adelante? Este es el punto donde figura-fondo y contraste WCAG se
tocan: verificá ambos.

**Cierre y continuidad** — El cerebro completa contornos incompletos y sigue líneas.
→ Auditá: carruseles y listas horizontales. Un ítem cortado en el borde indica "hay más";
una fila que termina justo en el borde indica "esto es todo" aunque haya más. Es la causa
número uno de contenido que nadie descubre.

---

## B. Carga cognitiva y memoria

**Carga cognitiva** — Los recursos mentales necesarios para entender e interactuar. Es la
métrica de fondo de casi todo lo demás.
→ Auditá: ¿cuánto tiene que sostener el usuario en la cabeza para completar esta tarea?

**Memoria de trabajo** — Sistema que retiene y manipula información temporalmente. Frágil,
limitada, se pierde con la interrupción.

**Ley de Miller** — La persona promedio retiene 7 (±2) elementos en memoria de trabajo.
→ **Cuidado:** es la ley más mal usada del set. El propio Yablonski advierte que no se use
para justificar límites de diseño arbitrarios ("el menú debe tener 7 ítems"). La
investigación posterior (Cowan) ubica la capacidad real más cerca de **4**. Usala para
argumentar *chunking*, no para poner números mágicos.

**Chunking** — Agrupar piezas sueltas de información en unidades con sentido.
→ Auditá: números de teléfono, tarjetas, DNI, códigos. ¿Se muestran en bloques o como una
tira? Formularios largos: ¿están seccionados?

**Reconocimiento sobre recuerdo** → ver Nielsen #6.

**Modelo mental** — La idea comprimida que el usuario tiene de cómo funciona el sistema.
→ Auditá: la brecha entre cómo funciona realmente y cómo el usuario cree que funciona. Los
errores repetidos de los usuarios son síntomas de esta brecha, no de torpeza.

---

## C. Atención

**Atención selectiva** — Enfocamos la atención solo en un subconjunto de los estímulos, en
general los relacionados con nuestro objetivo. Todo lo demás se descarta antes de llegar a
la conciencia. (Es la formalización del experimento del gorila invisible: la mitad de la
gente no lo ve.)
→ Auditá: **ceguera al banner.** Si un elemento parece publicidad — rectángulo colorido en
un costado, animado, con tipografía distinta al resto — el usuario no lo va a ver, aunque
sea información crítica. Un aviso importante con forma de banner es S3.
→ Auditá también: mensajes de éxito o error ubicados fuera del foco de la tarea.

**Efecto Von Restorff (aislamiento)** — Entre varios objetos similares, el que difiere es el
que se recuerda.
→ Auditá: ¿hay exactamente una acción primaria destacada por pantalla? Si hay tres botones
"importantes", no hay ninguno. Y si el elemento destacado se destaca *demasiado*, vuelve a
caer en ceguera al banner.
→ Nunca uses solo color para destacar: excluye a usuarios con daltonismo (WCAG SC 1.4.1).

**Efecto de posición serial** — Se recuerdan mejor el primero y el último de una serie.
→ Auditá: navegación y listas. Las acciones clave van en los extremos; lo secundario, al
medio.

**Punto focal / jerarquía** — Sin un punto de entrada visual claro, el ojo entra por donde
sea.
→ Auditá: mirá la pantalla entrecerrando los ojos. ¿Qué se ve primero? ¿Es lo que querés?
La jerarquía se construye con **tamaño, peso, color, espacio y posición** — no solo con
tamaño de fuente.

---

## D. Decisión y esfuerzo

**Ley de Hick** — El tiempo de decisión crece con el número y la complejidad de las opciones.
→ Auditá: contá opciones en menús, filtros, selects. Dividí tareas complejas en pasos.
Destacá la opción recomendada.

**Sobrecarga de opciones** — La tendencia a abrumarse frente a muchas opciones (paradoja de
la elección). Se diferencia de Hick en que acá el usuario no decide más lento: no decide.
→ Auditá: pantallas de planes, catálogos sin filtros, configuraciones.

**Ley de Fitts** — El tiempo para alcanzar un objetivo es función de su tamaño y la distancia.
→ Auditá con números: targets grandes, espaciados y en zonas alcanzables. Mínimo AA 24×24 px
CSS; Apple 44×44 pt; Material 48×48 dp. En mobile, la zona del pulgar (mitad inferior)
importa: acciones frecuentes ahí, destructivas lejos.
→ Bordes y esquinas de pantalla tienen tamaño efectivo infinito (el cursor se frena ahí).

**Navaja de Occam** — Entre soluciones que funcionan igual, la de menos supuestos.
→ Auditá: eliminá elementos hasta que sacar uno más rompa la función. Lo que quede es el
diseño.

**Ley de Tesler (conservación de la complejidad)** — Todo sistema tiene un núcleo de
complejidad irreducible. Alguien la absorbe: el sistema o el usuario.
→ Auditá: cuando encuentres complejidad, la pregunta no es "¿se puede simplificar?" sino
"¿quién la está pagando?". Si la paga el usuario y la podría pagar el sistema, es hallazgo.
→ Es el contrapeso de Hick y Occam. Cuando choquen, nombralo.

**Ley de Postel** — Sé liberal en lo que aceptás, conservador en lo que enviás.
→ Auditá inputs: ¿el campo de teléfono rechaza espacios o guiones? ¿El DNI con puntos falla?
Normalizá en el sistema en vez de exigirle formato al usuario. Esto es S3 y aparece siempre.

**Principio de Pareto** — El 80% de los efectos viene del 20% de las causas.
→ Auditá: ¿el 20% de funciones más usadas está en el camino más corto?

**Ley de Parkinson** — Toda tarea se infla hasta ocupar el tiempo disponible.
→ En interfaz: si el sistema puede responder rápido, mostralo rápido. No pongas demoras
artificiales "para que parezca que procesa".

---

## E. Tiempo y percepción del rendimiento

**Umbral de Doherty** — La productividad se dispara cuando el sistema y el usuario
interactúan a un ritmo menor a **400 ms**, porque ninguno espera al otro. Arriba de eso, la
atención se va a otra cosa.
→ Auditá: toda interacción sin feedback bajo 400ms. Y el inverso: transiciones y animaciones
demasiado lentas también rompen el umbral. Animaciones de UI arriba de ~300ms se sienten
lentas.

**Flow** — Estado de inmersión total en la actividad.
→ Auditá interrupciones: modales que aparecen sin que el usuario los pida, pedidos de
permisos al inicio, popups de newsletter. Cada uno rompe el flow y tiene un costo real.

---

## F. Aprendizaje y expectativa

**Ley de Jakob** — Los usuarios pasan la mayor parte del tiempo en *otros* sitios. Prefieren
que el tuyo funcione igual que los que ya conocen.
→ Auditá: componentes reinventados. Un date picker propio, un select custom, un carrito que
no está arriba a la derecha. Innovar en un patrón conocido tiene que ganarse el costo de
reaprendizaje, y casi nunca se lo gana.
→ Es el argumento más fuerte que tenés contra "quería hacerlo distinto".

**Paradoja del usuario activo** — Los usuarios nunca leen los manuales; empiezan a usar el
software de una.
→ Auditá: onboardings largos, tours de 8 pasos, tooltips secuenciales obligatorios. Nadie
los lee. La interfaz tiene que enseñarse sola.

**Efecto de usabilidad estética** — Un diseño estéticamente agradable se percibe como más
usable, y la gente tolera mejor los problemas *menores*.
→ Úsalo con cuidado en el reporte: no cancela hallazgos S3/S4. Sí explica por qué un test
de usuarios puede no revelar fricciones menores en una interfaz linda.

---

## G. Motivación y memoria de la experiencia

**Efecto goal-gradient** — La tendencia a acercarse a la meta aumenta con la proximidad.
→ Auditá: procesos multi-paso sin indicador de progreso. Un progreso visible (incluso con
avance inicial regalado) sube la tasa de completado.

**Efecto Zeigarnik** — Se recuerdan mejor las tareas incompletas o interrumpidas que las
terminadas.
→ Auditá: perfiles al 60%, carritos abandonados, borradores. Mostrar lo incompleto motiva
a completarlo.

**Regla de pico-fin** — La experiencia se juzga por el momento más intenso y por el final,
no por el promedio. Y lo negativo se recuerda con más viveza que lo positivo.
→ Auditá los finales: pantalla de confirmación, mensaje de éxito, último paso del checkout.
Es donde menos esfuerzo se pone y más pesa en el recuerdo.
→ Auditá los picos negativos: el momento de mayor fricción del flujo define el recuerdo
entero.

**Sesgo cognitivo** — Error sistemático de juicio que afecta percepción y decisión.
→ Es la categoría paraguas. Relevante para la auditoría cuando el diseño *explota* un sesgo
en contra del usuario → eso ya no es una ley, es un patrón oscuro. Ver
`patrones-oscuros.md`.

# Heurísticas de Nielsen — checklist operativo

Las 10 heurísticas de Nielsen & Molich (1990, refinadas por Nielsen en 1994 sobre un análisis
factorial de 249 problemas de usabilidad; NN/g actualizó la redacción en 2020, los principios
no cambiaron). Son **reglas generales, no guías específicas** — por eso abajo de cada una hay
sub-checks concretos. Auditá contra los sub-checks; la heurística sola es demasiado vaga para
encontrar nada.

## Cómo funciona el método (y sus límites)

Datos que conviene tener presentes al reportar:

- Un evaluador individual encuentra en promedio **~35% de los problemas** de una interfaz
  (Nielsen 1992, seis casos). La probabilidad de detectar un problema **grave** dado es 42%;
  uno **menor**, 32%.
- Entre **3 y 5 especialistas** cubren 74-87%. Cinco no expertos, apenas 50%.
- Por eso: **una auditoría heurística no reemplaza el test con usuarios.** Encuentra lo que
  rompe reglas conocidas. No encuentra lo que confunde a la gente por razones que nadie
  anticipó. Si el usuario está por tomar una decisión cara sobre un flujo, decile que esto no
  alcanza.

Cuando reportes, aclarás que es una pasada única y que la cobertura real es parcial.

---

## 1. Visibilidad del estado del sistema

*El sistema mantiene informado al usuario de qué está pasando, con feedback apropiado en un
tiempo razonable.*

Auditá:
- ¿Toda acción que tarda más de ~400ms tiene feedback? (umbral de Doherty)
- ¿Los botones tienen estado `loading` / `disabled` mientras la request está en vuelo?
- ¿Se puede hacer doble submit? Es un clásico y suele ser S3.
- ¿El usuario sabe en qué paso de un proceso multi-paso está? ¿Cuántos faltan?
- ¿Hay confirmación visible después de una acción exitosa, o el estado cambia en silencio?
- Skeletons y spinners: ¿aparecen antes de los 400ms o después de un freeze?
- Filtros, orden y búsqueda activos: ¿son visibles, o el usuario ve una lista filtrada sin
  saber que está filtrada? Este último es S3 y se pasa por alto siempre.

## 2. Relación entre el sistema y el mundo real

*Habla el lenguaje del usuario, con palabras y conceptos familiares, en un orden natural.*

Auditá:
- ¿Hay jerga técnica, nombres de tablas, códigos de error crudos, IDs internos en pantalla?
- ¿Los términos coinciden con los que usa el usuario en su dominio real? (en un club: "socio",
  "cuota", "carnet" — no "user", "subscription", "credential")
- ¿Las metáforas de íconos son reconocibles sin label?
- ¿El orden de los campos sigue el orden mental de la tarea, o el orden del modelo de datos?
- Fechas, moneda y formatos numéricos: ¿en convención local (AR: `dd/mm/aaaa`, `$1.234,56`)?

## 3. Control y libertad del usuario

*El usuario necesita una salida de emergencia claramente marcada, sin pasar por una secuencia
de pasos. Deshacer y rehacer.*

Auditá:
- ¿Toda acción destructiva tiene confirmación **o** deshacer? (deshacer es mejor que confirmar)
- ¿Los modales se cierran con Escape y con click afuera?
- ¿Se puede salir de un proceso multi-paso sin perder lo cargado?
- ¿El botón "atrás" del navegador hace lo esperado, o rompe el estado?
- ¿Se puede editar o cancelar algo ya enviado?
- ¿Hay flujos de los que solo se sale recargando la página? S3 automático.

## 4. Consistencia y estándares

*El usuario no debería preguntarse si palabras o acciones distintas significan lo mismo.
Seguí las convenciones.*

Auditá:
- **Consistencia interna:** el mismo concepto, ¿se llama igual en toda la app? ¿"Cuota",
  "pago", "abono" para la misma cosa? El mismo tipo de acción, ¿usa el mismo componente?
- **Consistencia externa (ley de Jakob):** ¿el patrón se comporta como en el resto de la web?
  Un carrito, un login, un date picker que se comportan distinto cuestan aprendizaje.
- Colores semánticos: ¿verde = confirmar, rojo = destructivo, consistentemente?
- Posición de acciones primarias: ¿siempre en el mismo lugar del modal / formulario?
- ¿La navegación cambia de lugar entre secciones?

## 5. Prevención de errores

*Mejor que un buen mensaje de error es un diseño que evita que el error ocurra.*

Auditá:
- Validación **en tiempo real** vs. al hacer submit. Que el usuario descubra 6 errores después
  de enviar es S3.
- ¿Los formatos esperados están indicados antes de escribir, no después de fallar?
- Inputs restringidos donde corresponde: date picker en vez de texto libre, `type="tel"`,
  `inputmode="numeric"`, máscara de formato.
- Acciones destructivas: ¿están lejos de las constructivas? ¿El botón "Eliminar" está pegado
  a "Guardar"?
- Defaults sensatos: ¿el estado inicial es el que el usuario quiere el 80% de las veces?
- ¿Se previene el error o solo se avisa? Avisar bien es #9; prevenir es #5. No los confundas.

## 6. Reconocimiento antes que recuerdo

*Hacé visibles los objetos, acciones y opciones. El usuario no debería recordar información de
una parte del proceso a otra.*

Auditá:
- En un flujo multi-paso, ¿los datos del paso anterior siguen visibles cuando importan?
  (el clásico: checkout que pide confirmar sin mostrar qué se está comprando)
- ¿Hay que memorizar códigos, IDs o valores entre pantallas?
- ¿Las instrucciones están a la vista en el momento en que se necesitan?
- Labels de formulario: ¿son labels reales o placeholders? **Un placeholder que hace de label
  desaparece al escribir** — rompe #6 y además #9 (no podés verificar qué cargaste). S3.
- ¿Hay autocompletado, historial, recientes, favoritos donde ahorrarían memoria?

## 7. Flexibilidad y eficiencia de uso

*Aceleradores invisibles para el novato que agilizan al experto. Permitir personalizar acciones
frecuentes.*

Auditá:
- Para usuarios de alta frecuencia (portería, secretaría, admin): ¿hay atajos de teclado?
  ¿Enter envía el formulario? ¿Tab recorre en orden lógico?
- ¿Se pueden hacer acciones en lote, o hay que repetir 40 veces la misma?
- ¿Se guardan filtros, búsquedas o configuraciones frecuentes?
- ¿La ruta más común es la más corta? Contá los clicks del caso de uso dominante.
- Cuidado con el sesgo inverso: acelerador que confunde al novato porque está demasiado
  visible.

## 8. Estética y diseño minimalista

*Los diálogos no deben contener información irrelevante o poco usada. Cada unidad extra compite
con la relevante y le baja la visibilidad relativa.*

Auditá:
- ¿Cuántos elementos compiten por atención al mismo nivel visual? Contalos.
- ¿Hay una única acción primaria evidente por pantalla?
- Texto: ¿se puede decir lo mismo con la mitad de palabras?
- Densidad: ¿hay respiro entre grupos, o todo está pegado?
- Ojo con el malentendido común: minimalista **no** es "esconder cosas". Esconder algo que el
  usuario necesita es peor que mostrarlo. Si dudás, es #8 vs #6 y suele ganar #6.

## 9. Ayudar a reconocer, diagnosticar y recuperarse de errores

*Mensajes en lenguaje claro, que indican el problema con precisión y sugieren una solución
constructiva.*

(Nombre completo — en muchos materiales aparece truncado como "ayudar a reconocer".)

Auditá cada mensaje de error contra estas tres:
1. ¿Dice **qué** pasó, en lenguaje humano? (no "Error 422", no "Invalid input")
2. ¿Dice **dónde**? (¿qué campo específico?)
3. ¿Dice **cómo arreglarlo**? (acción concreta, no "revise los datos")

Además:
- ¿El error aparece cerca del campo que falló, o solo arriba de todo?
- ¿Se pierde lo ya cargado cuando falla el submit? S4.
- ¿Hay estados de error de red y de servidor, o solo de validación?
- El error, ¿culpa al usuario? ("Usted ingresó mal...") Reformulá.

## 10. Ayuda y documentación

*Aunque el sistema se pueda usar sin documentación, puede hacer falta. Fácil de buscar,
enfocada en la tarea del usuario, con pasos concretos y no demasiado extensa.*

Auditá:
- ¿Hay ayuda contextual donde el usuario se traba, o solo un manual aparte?
- Tooltips, textos de ayuda, ejemplos en línea: ¿están donde ocurre la duda?
- ¿La ayuda está organizada por tarea del usuario o por feature del sistema? Lo segundo es
  el error típico.
- **Paradoja del usuario activo:** nadie lee manuales, todos empiezan a usar directamente.
  Documentación excelente no compensa una interfaz que necesita documentación.

---

## Errores frecuentes al aplicar estas heurísticas

- **Confundir #5 con #9.** Prevenir el error y explicarlo bien son cosas distintas. Un
  mensaje de error impecable en un error que no debería poder ocurrir sigue siendo una
  violación de #5.
- **Usar #8 para justificar esconder cosas.** Ver arriba.
- **Reportar #4 sin evidencia comparativa.** "Es inconsistente" requiere mostrar los dos
  lugares donde difiere.
- Las heurísticas de **salidas (#3) y errores (#9)** son históricamente las más difíciles de
  aplicar para los evaluadores. Prestales atención extra: es donde más se te van a escapar
  cosas.

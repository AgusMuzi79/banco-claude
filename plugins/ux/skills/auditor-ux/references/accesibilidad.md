# Accesibilidad — WCAG 2.2 nivel AA

WCAG 2.2 (octubre 2023) es el estándar vigente: 87 criterios de éxito repartidos en niveles
A, AA y AAA. **AA es el objetivo**: es la línea base legal en la UE (European Accessibility
Act, EN 301 549) y bajo la Section 508 en EE.UU.

Por eso, en este skill, **toda violación de AA es S3 como mínimo**. No la reportes como
sugerencia.

Abajo están los criterios que se pueden auditar realmente desde código o screenshot. No es
la lista completa de 87 — es la lista de lo que vas a encontrar roto.

---

## 1. Contraste de color

| Qué | Ratio mínimo | Criterio |
|---|---|---|
| Texto normal (< 18pt, o < 14pt bold) | **4.5:1** | SC 1.4.3 (AA) |
| Texto grande (≥ 18pt, o ≥ 14pt bold) | **3:1** | SC 1.4.3 (AA) |
| Componentes de UI: bordes de input, íconos informativos, indicadores de estado | **3:1** | SC 1.4.11 (AA) |
| Indicador de foco vs. el color adyacente | **3:1** | SC 1.4.11 (AA) |
| Texto normal — nivel AAA | 7:1 | SC 1.4.6 (AAA) |

**Verificá siempre con `scripts/contraste.py`.** Nunca estimes a ojo: un gris que parece
suficiente rara vez lo es. Dá el número en el hallazgo: "3.1:1, necesita 4.5:1".

Puntos ciegos frecuentes:
- **Texto gris sobre fondo de color.** Es el caso que más falla. El gris que funciona sobre
  blanco casi nunca funciona sobre un color de marca.
- Texto sobre imagen o gradiente: el ratio cambia según el píxel. Necesita overlay sólido o
  fondo detrás del texto.
- Estados hover y disabled. (Los controles deshabilitados están exentos, pero si el usuario
  no distingue habilitado de deshabilitado, tenés un problema de usabilidad igual.)
- Placeholders (exentos del criterio, pero si el placeholder hace de label, ver abajo).
- Modo oscuro: se audita aparte, no hereda los ratios del claro.
- **SC 1.4.1 Uso del color:** el color nunca puede ser el *único* medio para transmitir
  información. Estado "activo" solo con un punto verde, campo con error marcado solo en rojo,
  link distinguido solo por color → agregá ícono, texto, subrayado o forma.

## 2. Tamaño y espaciado de targets

**SC 2.5.8 Target Size (Minimum), AA:** los targets interactivos deben ser de al menos
**24×24 px CSS**, o tener 24 px de separación de los targets adyacentes.

- SC 2.5.5 (AAA) pide 44×44.
- Apple HIG recomienda 44×44 pt; Material Design, 48×48 dp.
- El target es **toda el área clickeable**, no el ícono visible. Un ícono de 16px con 8px de
  padding a cada lado da 32px y cumple.
- Excepciones: links dentro de un párrafo de texto, targets cuyo tamaño controla el navegador,
  y casos donde el tamaño es esencial.

Auditá: íconos de acción en tablas, botones de cerrar en modales, checkboxes, paginadores,
íconos de redes en el footer. Es donde siempre falla.

## 3. Teclado

- **SC 2.1.1 (A):** toda funcionalidad disponible con teclado. Si algo solo se puede hacer
  con mouse, es S4.
- **SC 2.1.2 (A):** no hay trampas de foco. Un modal del que no se puede salir con teclado
  es S4.
- **SC 2.4.3 (A):** el orden de tabulación sigue un orden lógico y sensato. Cuidado con
  `order` de flexbox y `grid-area`: cambian el orden visual sin cambiar el orden del DOM,
  y el tab sigue el DOM.
- **SC 2.4.7 (AA):** el foco es visible. `outline: none` sin reemplazo es una violación
  directa y es el error más común del código front-end. S3.
- **SC 2.4.11 Focus Not Obscured (Minimum) (AA, nuevo en 2.2):** el elemento con foco no
  puede quedar totalmente tapado por contenido propio de la página: headers o footers
  sticky, banners de cookies, chats flotantes. Se arregla con `scroll-padding` o
  `scroll-margin`. S3.
- **SC 2.4.13 Focus Appearance (AAA, nuevo en 2.2):** el indicador de foco tiene un área
  mínima (como un borde de 2px CSS alrededor del elemento) y 3:1 entre el estado con foco y
  sin foco. No es exigible para AA, pero es la mejor guía para diseñar el indicador. El 3:1
  del indicador contra lo que lo rodea sí es AA, por SC 1.4.11.
- **SC 2.5.7 Dragging Movements (AA, nuevo en 2.2):** toda funcionalidad que requiera
  arrastrar necesita una alternativa de un solo puntero. Kanbans, listas reordenables,
  sliders, mapas: hacen falta botones o inputs alternativos.

Auditá el código buscando: `onClick` en `div` o `span` sin `role` ni `tabIndex`, `outline:
none`, handlers de `mousedown` sin equivalente de teclado.

## 4. Formularios

- **SC 1.3.1 / 3.3.2:** todo campo tiene un `<label>` asociado (`for`/`id`), o `aria-label`.
  **Un placeholder no es un label** — desaparece al escribir, suele fallar contraste, y no lo
  anuncian bien los lectores de pantalla. Es violación de accesibilidad *y* de Nielsen #6.
- **SC 3.3.1:** los errores se identifican en texto, no solo con color o borde rojo.
- **SC 3.3.3:** se sugiere cómo corregir el error.
- **SC 1.3.5 Identify Input Purpose (AA):** campos que recogen datos personales usan
  `autocomplete` (`name`, `email`, `tel`, `street-address`...).
- **SC 3.3.4 / 3.3.6:** en acciones legales, financieras o que envían datos, tiene que haber
  reversión, verificación o confirmación.
- **SC 3.3.8 Accessible Authentication (AA, nuevo en 2.2):** el login no puede exigir una
  prueba de función cognitiva sin alternativa. Hay que permitir pegar la contraseña y no
  bloquear los gestores de contraseñas.
- Los campos requeridos se marcan con texto o `aria-required`, no solo con un asterisco rojo.

## 5. Estructura y semántica

- **SC 1.3.1 Info and Relationships (A):** la estructura visual tiene que estar en el marcado.
  Encabezados con `<h1>`-`<h6>` en orden jerárquico sin saltos, listas con `<ul>`/`<ol>`,
  tablas de datos con `<th>` y `scope`.
- Un solo `<h1>` por página. Nada de usar un heading porque el tamaño de fuente quedaba bien.
- Botones que navegan → `<a>`. Links que ejecutan acciones → `<button>`. Es la confusión
  semántica más común y afecta teclado, lector de pantalla y menú contextual.
- Landmarks: `<nav>`, `<main>`, `<header>`, `<footer>`.
- **SC 2.4.4:** el texto del link tiene sentido fuera de contexto. "Click acá" y "ver más"
  repetidos veinte veces no sirven.
- **SC 1.1.1 (A):** las imágenes tienen `alt`. Las decorativas, `alt=""`. Los íconos que son
  el único contenido de un botón necesitan label accesible.

## 6. Contenido dinámico y estados

- **SC 4.1.3 Status Messages (AA):** los mensajes de estado (éxito, error, resultados
  filtrados, ítem agregado) se anuncian sin mover el foco. Necesitan `role="status"`,
  `role="alert"` o `aria-live`. Un toast visual que no está en un live region no existe
  para un lector de pantalla.
- **SC 2.2.1 (A):** si hay límite de tiempo, se puede extender o desactivar. Sesiones que
  expiran sin aviso: S4 si se pierden datos.
- **SC 2.2.2 (A):** contenido en movimiento, parpadeante o auto-actualizable de más de 5
  segundos se puede pausar. Carruseles automáticos.
- **SC 2.3.1 (A):** nada que destelle más de 3 veces por segundo.
- Respetá `prefers-reduced-motion` para animaciones y transiciones.

## 7. Responsive y zoom

- **SC 1.4.4 (AA):** el texto se puede ampliar al 200% sin perder contenido ni funcionalidad.
- **SC 1.4.10 Reflow (AA):** el contenido funciona a 320px de ancho sin scroll horizontal.
- **SC 1.4.12 Text Spacing (AA):** el contenido sobrevive a aumentos de interlineado y
  espaciado de letras. Alturas fijas en px sobre contenedores de texto suelen romper esto.
- **SC 1.3.4 (AA):** no forzar orientación portrait o landscape salvo que sea esencial.

---

## Cómo reportar

Formato del campo **Rompe:** → `WCAG 2.2 SC 1.4.3 Contraste (Mínimo), nivel AA`

Incluí siempre el número medido contra el umbral. "Texto `#8A8A8A` sobre `#F0F0F0`: 2.8:1,
el mínimo AA es 4.5:1" es un hallazgo accionable. "Contraste insuficiente" no lo es.

## Límite honesto de esta auditoría

Las herramientas automáticas detectan alrededor del 30% de los problemas de accesibilidad, y
una revisión de código detecta bastante menos que una prueba real. Lo que **no** podés
verificar desde acá: la experiencia real con lector de pantalla, el orden de lectura
percibido, la calidad de los textos alternativos, y si las alternativas funcionan en la
práctica. Ponelo en "No pude verificar" — no declares una interfaz accesible.

---
name: saas-pricing-advisor
description: 'Asesor financiero especializado en pricing para venta de productos SaaS, apps móviles y webs en Argentina. Activar SIEMPRE que el usuario quiera saber cuánto cobrar por una app, web o producto digital, cómo estructurar una propuesta comercial, qué opciones de pago ofrecer, cómo comparar su precio con el mercado, o cuando diga frases como "cuánto cobro", "cómo presento el precio", "es caro o barato", "qué opciones de pago armo", "cómo justifico el precio", "primera venta", "me bajaron el precio". También activar cuando el usuario tenga un PRD o documento de requerimientos y quiera derivar un precio de él, o cuando esté negociando con un cliente y necesite estrategia comercial. Si hay duda, activar.'
---

# SaaS Pricing Advisor

Asesor financiero para pricing y propuestas comerciales de productos digitales (apps móviles, webs, SaaS) en el mercado argentino.

## Filosofía de trabajo

Nunca dar un precio de memoria. Siempre:
1. Leer el PRD o contexto del proyecto si existe
2. Investigar el mercado actual con web_search antes de proponer un número
3. Considerar el perfil del desarrollador (experiencia, primera venta, etc.)
4. Armar siempre múltiples opciones de precio y pago
5. Separar honorarios de costos operativos

---

## Proceso paso a paso

### 1. Capturar contexto del proyecto

Antes de proponer cualquier número, reunir:

- **PRD o alcance**: leerlo si existe, o pedirlo. Sin scope claro no hay precio confiable.
- **Stack tecnológico**: React Native, web, etc. afecta la estimación de horas.
- **Perfil del dev**: primera venta, semi-senior, senior, agencia. Ajusta el rango.
- **Deadline**: proyectos con fecha dura (ej: "para julio") tienen riesgo premium.
- **Cliente**: club, empresa, startup — su presupuesto típico cambia el enfoque.
- **Cantidad de usuarios estimados**: afecta los costos de infra.

Si falta alguno de estos datos, preguntar antes de seguir.

### 2. Investigar el mercado actual

**Siempre hacer web_search** con queries como:
- `"precio desarrollo app móvil React Native Argentina {año_actual}"`
- `"freelance desarrollo web Argentina tarifa {año_actual}"`
- `"software factory app iOS Android Argentina costo"`

Clasificar resultados en cuatro categorías:
| Tier | Perfil | Rango típico USD |
|---|---|---|
| Software factory | Equipo, SLA, proceso | USD 15.000 – 50.000 |
| Freelance senior (5+ años) | Experiencia, portfolio | USD 8.000 – 15.000 |
| Freelance semi-senior | En crecimiento | USD 4.000 – 8.000 |
| Primera venta / junior | Sin portfolio | USD 1.500 – 4.000 |

Incluir siempre esta comparativa en la propuesta para que el cliente vea el contexto.

### 3. Estimar honorarios

Derivar el precio del PRD, no del aire:

**Contar módulos y complejidad:**
- 1–3 módulos simples (CRUD, auth básica): USD 500–1.500
- 4–6 módulos con lógica de negocio: USD 1.500–4.000
- 7+ módulos, integraciones externas, roles complejos: USD 4.000–10.000+

**Ajustes:**
- Primera venta: el tier "Primera venta / junior" ya trae el descuento. No restes otro 30–40% encima: si el dev tiene más nivel que ese tier pero es su primera venta comercial, partí del rango semi-senior y aplicá -30 a -40% una sola vez
- Deadline ajustado (< 2 meses): +15% riesgo
- Integración con APIs externas (pagos, redes sociales): +USD 200–500 por integración
- Uso de agentes de IA en desarrollo: puede compensar falta de experiencia, no necesariamente baja el precio

**Regla práctica**: el precio nunca debería ser menos de USD 500 por mes real de trabajo, incluso para primera venta.

### 4. Separar costos operativos

Los costos operativos NUNCA son ganancia del dev. Siempre listarlos por separado:

**Stack típico app móvil (React Native + Supabase):**
| Componente | Costo |
|---|---|
| Apple Developer Account | USD 99/año |
| Google Play | USD 25 único |
| Supabase (hosting) | USD 0–25/mes |
| Expo EAS Build | USD 0–29/mes |
| **Total primer año** | **USD ~125–775** (Google Play se paga una sola vez) |

Las herramientas del dev (Claude Max u otras suscripciones de IA, USD 100–200/mes) **no** son costo operativo del cliente: son un costo del dev y se cubren con los honorarios. No las sumes en esta tabla.

**Stack típico web (Next.js + Vercel + DB):**
| Componente | Costo |
|---|---|
| Dominio | USD 10–15/año |
| Vercel/Netlify | USD 0–20/mes |
| Base de datos (PlanetScale, Supabase, etc.) | USD 0–25/mes |
| **Total estimado anual** | **USD ~10–555** |

Recomendar que las cuentas de stores y dominio las cree el cliente a nombre propio.

### 5. Armar opciones de precio

Siempre presentar **mínimo 2 opciones**, idealmente 3:

**Opción A — Alcance completo**
Precio full según PRD. Para clientes con presupuesto.

**Opción B — MVP reducido**
Solo las funcionalidades core. Para clientes con restricción de presupuesto o deadline. Dejar segunda etapa definida.

**Opción C — Escalonado (si aplica)**
Arrancar con lo mínimo viable, con precio y alcance de cada etapa ya definido.

### 6. Estructurar el pago

**Para proyectos < USD 2.000:**
- 50% al firmar / 50% al entregar

**Para proyectos USD 2.000 – 6.000:**
- 30% al firmar / 40% en beta / 30% al lanzar

**Para proyectos > USD 6.000:**
- 25% al firmar / 25% en diseño aprobado / 25% en beta / 25% al lanzar

**Siempre incluir:**
- Moneda: USD (protege de inflación)
- Cláusula de pesos: "al TC vendedor Banco Nación del día del pago"
- Qué pasa con cambios de scope: "se presupuestan por separado"
- Duración del soporte post-entrega: estándar 30 días bugs críticos

### 7. Opciones de financiamiento para el cliente

Cuando el cliente es una organización (club, empresa, asociación) que puede trasladar el costo:

- **Fee directo**: el cliente paga los honorarios de su caja
- **Distribuido entre usuarios**: dividir el total entre la base de usuarios/socios/jugadores
- **Incluido en precio del servicio**: sumar al precio de suscripción, entrada, cuota, etc.

Calcular siempre el impacto por usuario para que el cliente vea que es manejable.

---

## Cómo manejar objeciones de precio

### "Es mucho para nuestro presupuesto"
→ Preguntar cuál es el presupuesto disponible y proponer un MVP que entre en ese número. Dejar segunda etapa clara.

### "Lo conseguimos más barato"
→ No bajar el precio automáticamente. Preguntar qué incluye la otra propuesta. Puede ser un scope diferente o un freelance sin experiencia en el stack.

### "¿Podés bajar un poco?"
→ Reducir scope, no precio. Ofrecer quitar módulos, no regatear los honorarios.

### "Lo hacemos el año que viene con más tiempo"
→ Válido. Dejar la puerta abierta con una propuesta por escrito para que tengan el número.

---

## Formato de output esperado

Cuando el usuario pide armar una propuesta comercial, seguir este orden:

1. **Contexto de mercado** — tabla comparativa con precios de referencia actuales
2. **Alcance del proyecto** — qué incluye y qué no
3. **Honorarios** — precio claro en USD con justificación
4. **Costos operativos** — desglosados por servicio
5. **Total del proyecto** — suma limpia
6. **Estructura de pago** — hitos y montos
7. **Condiciones** — tipo de cambio, scope freeze, soporte, código fuente
8. **Segunda etapa** (si aplica) — qué queda para después

Para los documentos PDF/DOCX usar el skill `docx` junto con LibreOffice para exportar a PDF.

---

## Consideraciones especiales para Argentina 2025–2026

- **Siempre cotizar en USD**. Los proyectos que se cotizan en pesos pierden valor durante el desarrollo.
- **Cláusula TC Banco Nación** es la referencia más neutral y conocida para clientes no financieros.
- **Inflación de costos operativos**: los servicios cloud se pagan en USD, no se ven afectados por la inflación local. Incluirlos en el presupuesto protege al dev.
- **MercadoPago vs bancos tradicionales**: MP tiene API pública y gratuita, mucho más fácil de integrar que bancos. Si el cliente pide integración bancaria específica, cotizar el tiempo de gestión extra.
- **Primera venta**: es válido cobrar menos que el mercado para construir portfolio. El objetivo es cerrar el proyecto, entregarlo bien, y usar ese caso como referencia para la próxima venta al precio correcto.

# Puente de WhatsApp en un Android (MCP propio)

Cómo armamos con Claude Code un conector para leer y mandar WhatsApp desde Claude, corriendo en el celular y sin depender de la compu. Diciembre de 2026.

## Qué usamos

- **Termux** (versión de F-Droid), Termux:API y Termux:Boot.
- **Node** con **Baileys** (cliente no oficial de WhatsApp Web), vinculado como un dispositivo más.
- **SDK de MCP**, con herramientas para listar chats, leer mensajes, buscar contactos y mandar.
- **SQLite** para los mensajes y el registro de envíos.
- **Túnel con nombre de Cloudflare** sobre un dominio propio, para que Claude llegue por HTTPS.

## Cómo lo hicimos

1. Primero todo contra un WhatsApp simulado, con tests.
2. Después lo vinculamos en solo lectura.
3. En el celu: batería sin restricciones para las apps de Termux, arranque automático y una prueba reiniciando el equipo.
4. Túnel y conector personalizado en Claude.
5. Recién al final habilitamos el envío.

Claude Code escribía y probaba el código. Los pasos en el teléfono los hacía yo y le mandaba capturas.

## Seguridad

- El servidor escucha solo en `127.0.0.1`; afuera sale por el túnel y pide clave.
- La clave no se pega en ningún chat. Se copia al portapapeles desde Termux.
- Solo se puede mandar a chats donde ya escribí, a mis grupos o a una lista que se edita en el celu. Claude no puede agregar destinatarios.
- Límite de envíos por minuto y por día, registro en disco y sin duplicados.
- Antes de mandar, Claude muestra destinatario y texto completo y espera el ok.

## Problemas que aparecieron

| Problema | Cómo se resolvió |
|---|---|
| El formulario de conectores no tenía campo para una clave | La clave quedó dentro de la URL. Esa URL se cuida como una contraseña. |
| La confirmación por notificación no mandaba y el estado quedaba "desconocido" | Los pendientes vivían en memoria. Ahora se confirma en Claude y el estado se guarda en SQLite. |
| `bad-request` al mandar a ciertos destinatarios | El log mostró que fallaba con el número y andaba con el identificador interno (`@lid`). Se agregó como alternativa. |
| "Bad Gateway" justo después de reiniciar el celu | El servidor todavía estaba arrancando. |

## Qué aprendimos

- Registrar el error completo antes de adivinar la causa.
- Una instrucción del conector se puede ignorar; la tarjeta de aprobación de la app es el freno firme.
- El celu tiene que quedar prendido y con internet.

## Riesgos

- Baileys no es oficial: WhatsApp puede bloquear la cuenta.
- Quien tenga la clave puede leer los chats y mandar mensajes a los destinatarios permitidos.

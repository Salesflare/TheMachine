---
title: Gmail
area: connections
summary: Lee tus correos y redacta respuestas con tu estilo. Solo envía un correo cuando lo apruebas.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e7ded62932a048af
---
## Qué lee

Todos tus correos: los últimos 7 días cuando conectas la cuenta y, después, todos los nuevos, tanto los que recibes como los que envías. Los correos nuevos llegan a tu Machine en aproximadamente un minuto. También cuenta los que envías para aprender cómo escribes y qué prometiste.

Primero echa un vistazo rápido a los correos de Promociones, newsletters, Actualizaciones y Foros: remitente, asunto y unas pocas palabras, a muchos a la vez. Si alguno importa, lo lee completo y puede convertirse en una tarea. No se pasa nada por alto.

## Qué puede enviar

Un correo a partir de una tarea, y solo cuando lo apruebas. **Hazlo** prepara un borrador; **Revisar y enviar** lo abre listo para editar y no se envía nada hasta que pulses **Enviar ahora**. **Iniciar sesión con Google** también pide permiso a Google para enviar. Si usas tu propia app en tu propio ordenador, el inicio de sesión es de solo lectura hasta que configures el envío por tu cuenta.

**De** en la revisión es un selector pequeño cuando Gmail permite que este buzón envíe como un alias tuyo (uno marcado como **Míos** en Ajustes, [Tus direcciones](settings.md#your-addresses)). Si respondes a un correo recibido en ese alias, la respuesta sale desde él; los correos nuevos salen desde la dirección de tu buzón. Justo antes de enviar, vuelve a consultar a Gmail: si no confirma la dirección, no se envía nada.

La respuesta se añade al hilo del correo al que responde. Si se envía desde otro de tus buzones distinto de aquel en el que recibiste ese correo, la tarea te lo indica antes de enviarla. Aun así, la respuesta aparece en el hilo de la otra persona.

Después de enviar una respuesta, el hilo sale de tu bandeja de entrada y queda unos días con la etiqueta Pospuesto (3, salvo que la tarea indique otra cosa). Después vuelve, o antes si alguien responde. Nunca permanece fuera después de la fecha límite de la tarea: vuelve el día laborable anterior y, si vence hoy, se queda en tu bandeja de entrada. La revisión te lo indica antes de enviar. Ese es tu buzón: si la respuesta solo promete que harás el trabajo, la tarea sigue abierta.

## Conectarlo

En una Machine alojada:

1. Abre tu página de configuración en app.themachine.computer/setup.
2. En **Correo y calendario**, pulsa **Conectar Google** e inicia sesión. En la pantalla de Google aparece Salesflare, la empresa que creó The Machine.
3. Gmail y Google Calendar se conectan a la vez.

¿Te registraste con Google y diste permiso para Gmail y Calendar en esa pantalla? Se conectan automáticamente. Solo se envía algo cuando pulsas Enviar.

También puedes hacerlo desde el panel: **Conexiones**, **Correo**, selecciona Gmail y pulsa **Iniciar sesión con Google**. Cuando termines, volverás al panel.

En tu propio ordenador, una vez que esté [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer):

1. En el panel, abre **Conexiones**, luego **Correo** y selecciona Gmail.
2. Pulsa **Iniciar sesión con Google** e inicia sesión en la pestaña que se abre. Gmail y Google Calendar se conectan a la vez.

Si no está vinculado o usas tu propio cliente OAuth de Google, abre **Usar tu propia app** ahí o ejecuta `assistant connect gmail`. Pulsa **Abrir Google**, inicia sesión y pega la dirección a la que te redirija Google. También se conecta Google Calendar para esa misma dirección.

Es posible que un administrador de Google Workspace tenga que autorizar la app primero en la consola de administración.

## Desconectarlo

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en tu página de configuración. Se desconectan Gmail y Calendar para esa dirección y tu Machine olvida el inicio de sesión. Las demás Machines lo conservan. En el panel, **Desconectar ↗** en Conexiones te lleva a esa página. Allí, **Reconectar** te permite iniciar sesión de nuevo sin salir del panel.
- En tu propio ordenador: abre **Conexiones**, selecciona Gmail, pulsa **Detalles** y luego **Desconectar**. Dejará de leer tus correos. Conserva lo que ya había importado. Si ningún otro servicio lo usa para iniciar sesión en Google, lo olvida. Las demás Machines conservan sus conexiones.

## Desinstalarla en Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Quita Salesflare (Iniciar sesión con Google o alojada) o tu propia app.

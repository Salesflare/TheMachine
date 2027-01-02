---
title: Google Calendar
area: connections
summary: Tus reuniones, para que vayas preparado y puedas hacer seguimiento. No cambia nada si no tocas el botón.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 6fa8137b21e893e8
---
## Qué lee

Tus eventos de los últimos 7 días y de los próximos 30, incluidos los eventos recurrentes. Los días posteriores se leen cuando los abres o preguntas por ellos, y los eventos que añade The Machine aparecen de inmediato. Aparecen en la pestaña [Calendario](calendar.md) y en las tareas relacionadas con una reunión. Los archivos adjuntos a una invitación se conservan solo con su título y enlace.

## Qué puede hacer

Nada por su cuenta. Nunca responde a una invitación y solo invita a personas cuando lo apruebas con su nombre y dirección.

Si el inicio de sesión permite hacer cambios en calendarios, puedes añadir, cambiar o eliminar un evento sin invitados, en tu propio calendario o en uno compartido que puedas editar. Tú confirmas cada cambio con un toque: en [Calendario](calendar.md) o desde una tarea que te lo ofrezca.

**Conectar Google**, **Iniciar sesión con Google** y `assistant connect calendar` solo piden a Google permiso de lectura. En tu propio ordenador, un inicio de sesión con `gog` al que tú mismo hayas dado permiso para hacer cambios en el calendario puede modificarlo.

En tu propio ordenador, una tarea también puede ofrecerte cambiar un evento de otro calendario de esa cuenta de Google, que no esté en **Conexiones**. Indica el calendario y la cuenta, y no cambia nada hasta que toques el botón. Si pides el cambio directamente, tu Machine también puede hacerlo.

Con un inicio de sesión que permita hacer cambios, también puedes invitar a personas desde el formulario de [Calendario](calendar.md). El botón indica quién recibe una invitación o cuántas personas la reciben, y Google envía las invitaciones al tocarlo.

### Invitar a personas desde una tarea

Esto requiere un inicio de sesión que permita hacer cambios. Pídelo en una tarea, por ejemplo: «Ponlo el jueves a las 3 e invita a Sam». La tarea muestra a cada invitado con su nombre y dirección, y el botón indica quién o cuántas personas: **Añadir e invitar a Sam** o **Añadir e invitar a 2**.

Google les envía la invitación cuando lo apruebas, no antes. Si desde entonces han cambiado los invitados, la hora o el título del evento, no se envía nada: la tarea te lo indica y tienes que volver a pedirlo.

- También puede añadir invitados a un evento que organices o quitarlos. Si el evento ya tiene invitados, no cambia nada más desde una tarea.
- **Editar** permite [añadir invitados o quitarlos](calendar.md) antes de que se envíe nada. También puedes decirlo en el chat de la tarea, por ejemplo: «Invita también a Kim».
- Di los nombres de los invitados como lo harías al hablar: «invita a Sam», «invita también a mi hija». Busca la dirección en tu [Graph](graph.md), así que no tienes que deletrearla. Si hay varias direcciones, usa aquella a la que ya invitaste a esa persona o, si no, la que más usáis entre los dos.
- Si hay varias personas con ese nombre, elige a alguien de tu familia o a quien tengas más confianza. Si aún no lo tiene claro, te pregunta una vez a quién te refieres y, mientras tanto, deja listo el evento con los demás.
- Si hay varios eventos, hasta 12, aparecen en una sola lista con un único botón, por ejemplo, **Añadir 9 eventos e invitar a 2**. La lista muestra todas las fechas. Si no se puede hacer algo con un evento, la línea correspondiente indica el motivo y el botón permite volver a intentarlo solo con ese evento.
- Si el evento ya está en tu calendario con algunos de esos invitados, te ofrece añadir a los demás para no invitar a nadie dos veces.
- En [Hablar](talk-live.md), la pregunta indica quiénes son los invitados y respondes que sí. Si hay más de cinco invitados, tienes que confirmarlo en pantalla.
- Funciona en tu propio calendario. En un calendario que alguien haya compartido contigo, te ofrece el evento sin invitados y te lo indica. The Machine no puede cambiar eventos en calendarios de Outlook.

## Conectarlo

En una Machine alojada, se conecta a la vez que Gmail: en la página de configuración, ve a **Correo y Calendario** y pulsa **Conectar Google**.

En tu propio ordenador, cuando esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Calendario**, elige Google Calendar y pulsa **Iniciar sesión con Google**. Se conecta a la vez que Gmail.

Para usar tu propia app: ejecuta `assistant connect calendar` o abre **Usar tu propia app**. Te pregunta qué calendario quieres leer.

## Desconectarlo

- En una Machine alojada: ábrela en **Conexiones**, luego ve a **Detalles** y pulsa **Desconectar**. Así se eliminan Gmail y Calendario de esa dirección.
- En tu propio ordenador: abre **Conexiones**, el calendario y **Detalles**; luego pulsa **Desconectar**.

## Eliminarla de Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Después, elimina la app. Consulta [Gmail](gmail.md).

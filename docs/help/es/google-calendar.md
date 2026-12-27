---
title: Google Calendar
area: connections
summary: Tus reuniones, para que vayas preparado y puedas hacer seguimiento. No cambia nada si no tocas el botón.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 74b3287cf49fcc96
---
## Qué lee

Tus eventos de los últimos 7 días y de los próximos 30, incluidas todas las repeticiones. Aparecen en la pestaña [Calendario](calendar.md) y ayudan con las tareas relacionadas con una reunión. De los archivos adjuntos a una invitación, solo se guardan el título y el enlace.

## Qué puede hacer

Nada por su cuenta. Nunca responde a una invitación y solo invita a personas cuando lo apruebas con su nombre y dirección.

Si el inicio de sesión permite modificar calendarios, puedes añadir, cambiar o eliminar un evento sin invitados, en tu propio calendario o en uno compartido que tengas permiso para editar. Cada cambio requiere que lo confirmes con un toque, desde [Calendario](calendar.md) o desde una tarea que ofrezca esa opción. Si inicias sesión con **Conectar Google**, solo se leen los datos.

En tu propio ordenador, una tarea también puede ofrecerte cambiar un evento de otro calendario de esa cuenta de Google, que no esté en **Conexiones**. Indica el calendario y la cuenta, y no cambia nada hasta que toques el botón. Si pides el cambio directamente, tu Machine también puede hacerlo.

En tu propio calendario, también puedes invitar a personas desde el formulario de [Calendario](calendar.md). El botón indica cuántas personas recibirán una invitación, y Google la envía al tocarlo.

### Invitar a personas desde una tarea

Pídelo en una tarea, por ejemplo: «Pon esto el jueves a las 3 e invita a Sam». La tarea muestra a cada invitado con su nombre y dirección, y el botón indica cuántas personas son: **Añadir e invitar a 2**. Google les envía la invitación por correo cuando la apruebas, no antes. Si han cambiado los invitados, la hora o el título del evento, no se envía nada. La tarea te lo indica y tendrás que volver a pedirlo.

- También puede añadir invitados a un evento que organices o quitarlos. Si el evento ya tiene invitados, no cambia nada más desde una tarea.
- Los invitados pueden ser personas de los mensajes de la tarea o alguien cuyo nombre indiques o cuya dirección escribas. Si alguien tiene dos direcciones o dos personas tienen el mismo nombre, te pregunta cuál elegir.
- Si hay varios eventos, hasta 12, aparecen en una sola lista con un único botón, por ejemplo, **Añadir 9 eventos e invitar a 2**. La lista muestra todas las fechas. Si no se puede hacer algo con un evento, la línea correspondiente indica el motivo y el botón permite volver a intentarlo solo con ese evento.
- Si el evento ya está en tu calendario con algunos de esos invitados, te ofrece añadir a los demás para no invitar a nadie dos veces.
- En [Habla en directo](talk-live.md), la pregunta indica quiénes son los invitados y respondes que sí. Si hay más de cinco invitados, tienes que confirmarlo en pantalla.
- Funciona en tu propio calendario si el inicio de sesión permite modificarlo. En un calendario que alguien haya compartido contigo, ofrece el evento sin invitados y te lo indica. No se pueden modificar calendarios de Outlook desde The Machine.

## Conectarlo

En una Machine alojada, se conecta a la vez que Gmail: en la página de configuración, ve a **Correo y Calendario** y pulsa **Conectar Google**.

En tu propio ordenador, cuando esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Calendario**, elige Google Calendar y pulsa **Iniciar sesión con Google**. Se conecta a la vez que Gmail.

Para usar tu propia app: ejecuta `assistant connect calendar` o abre **Usar tu propia app**. Te pregunta qué calendario quieres leer.

## Desconectarlo

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en la página de configuración. Esto elimina Gmail y Calendar para esa dirección.
- En tu propio ordenador: abre **Conexiones**, el calendario y **Detalles**; luego pulsa **Desconectar**.

## Eliminarla de Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Después, elimina la app. Consulta [Gmail](gmail.md).

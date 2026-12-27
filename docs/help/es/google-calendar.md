---
title: Google Calendar
area: connections
summary: Tus reuniones, para que vayas preparado y hagas seguimiento. No cambia nada a menos que lo toques.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 1f6790b2877df070
---
## Qué lee

Tus eventos de los últimos 7 días y de los próximos 30, con los eventos recurrentes incluidos. Aparecen en la pestaña [Calendario](calendar.md) y ayudan con las tareas relacionadas con una reunión. De los archivos adjuntos a una invitación solo guarda el título y el enlace.

## Qué puede hacer

Nada por su cuenta. Nunca responde a una invitación y solo invita a personas cuando das tu visto bueno con el nombre y la dirección de cada una.

Si el inicio de sesión tiene permiso para modificar calendarios, puedes añadir, cambiar o eliminar un evento sin invitados, en tu calendario o en uno compartido que puedas editar. Cada cambio requiere que lo toques: en [Calendario](calendar.md) o en una tarea que lo ofrezca. El inicio de sesión desde **Conectar Google** solo permite leer.

En tu propio ordenador, una tarea también puede ofrecerte cambiar un evento de otro calendario de esa cuenta de Google, que no esté en **Conexiones**. Indica el calendario y la cuenta, y no cambia nada hasta que lo toques. Si pides el cambio, tu Machine también puede hacerlo directamente.

En tu propio calendario, también puedes invitar a personas desde el formulario de [Calendario](calendar.md). El botón indica cuántas personas recibirán una invitación y Google la envía al tocarlo.

### Invitar a personas desde una tarea

Pídelo en una tarea, por ejemplo: «Pon esto el jueves a las 3 e invita a Sam». La tarea muestra a cada invitado con su nombre y dirección, y el botón indica cuántos son: **Añadir e invitar a 2**. Google les envía la invitación por correo cuando das tu visto bueno, no antes. Si han cambiado los invitados, la hora o el título del evento, no se envía nada: la tarea te lo indica y tienes que volver a pedirlo.

- También puede añadir invitados a un evento que organizas o quitarlos. Si el evento ya tiene invitados, no se cambia nada más desde una tarea.
- Los invitados son personas que aparecen en los mensajes de la tarea, o alguien cuyo nombre o dirección escribas. Si alguien tiene dos direcciones o dos personas tienen el mismo nombre, te pregunta cuál quieres.
- Si el evento ya está en tu calendario con algunos de esos invitados, te ofrece añadir el resto para que nadie reciba dos invitaciones.
- En [Hablar](talk-live.md), la pregunta indica quiénes son los invitados y respondes que sí. Si hay más de cinco invitados, se quedan en pantalla.
- Funciona en tu propio calendario si el inicio de sesión tiene permiso para modificarlo. En un calendario que alguien haya compartido contigo, te ofrece el evento sin invitados y te lo indica. No se pueden cambiar calendarios de Outlook desde The Machine.

## Conectarlo

En una Machine alojada, se conecta junto con Gmail: en tu página de configuración, en **Correo y calendario**, pulsa **Conectar Google**.

En tu propio ordenador, cuando ya esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones** y luego **Calendario**, elige Google Calendar y pulsa **Iniciar sesión con Google**. Se conecta junto con Gmail.

Con tu propia app: ejecuta `assistant connect calendar` o abre **Usar tu propia app**. Te pregunta qué calendario quieres leer.

## Desconectarlo

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en tu página de configuración. Se desconectan Gmail y Calendar para esa dirección.
- En tu propio ordenador: abre **Conexiones**, el calendario y **Detalles**; luego pulsa **Desconectar**.

## Desinstalarlo en Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con apps y servicios de terceros. Elimina la app. Consulta [Gmail](gmail.md).

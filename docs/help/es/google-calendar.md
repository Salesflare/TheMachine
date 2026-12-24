---
title: Google Calendar
area: connections
summary: Tus reuniones, para que vayas con todo preparado y puedas hacer seguimiento. No cambia nada si no tocas nada.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: b0a93849ef62743a
---
## Qué lee

Tus eventos de los últimos 7 días y de los próximos 30, incluidos los eventos recurrentes. Aparecen en la pestaña [Calendario](calendar.md) y ayudan con las tareas relacionadas con una reunión. De los archivos adjuntos a una invitación, solo se guardan el título y el enlace.

## Qué puede hacer

Nada por su cuenta. Nunca responde a una invitación y solo invita a las personas que añadas tú.

Si el acceso permite modificar calendarios, puedes añadir, cambiar o eliminar un evento sin invitados en tu calendario o en uno compartido que puedas editar. Cada cambio requiere que lo toques: en [Calendario](calendar.md) o en una tarea que ofrezca esa opción. Una conexión iniciada con **Conectar Google** solo permite leer.

En tu propio calendario, también puedes invitar a personas desde el formulario de [Calendario](calendar.md). El botón indica cuántas personas recibirán una invitación, y Google la envía cuando lo tocas. Una tarea nunca invita a nadie.

## Conéctalo

En una Machine alojada, se conecta junto con Gmail: en la página de configuración, en **Correo y calendario**, pulsa **Conectar Google**.

En tu propio ordenador, cuando la hayas [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Calendario**, elige Google Calendar y pulsa **Iniciar sesión con Google**. Se conecta junto con Gmail.

Con tu propia app: ejecuta `assistant connect calendar` o abre **Usar tu propia app**. Te preguntará qué calendario quieres leer.

## Elimínalo

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en la página de configuración. Así se eliminan Gmail y Calendario para esa dirección.
- En tu propio ordenador: abre **Conexiones**, selecciona el calendario, pulsa **Detalles** y luego **Desconectar**.

## Desinstálalo en Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Desde ahí, elimina la app. Consulta [Gmail](gmail.md).

---
title: Google Calendar
area: connections
summary: Tus reuniones, para que vayas con todo preparado y puedas hacer seguimiento. No cambia nada si no lo pulsas.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 8c52314dfe5009eb
---
## Qué lee

Tus eventos desde 7 días atrás hasta 30 días adelante, incluidos los eventos recurrentes. Aparecen en la pestaña [Calendario](calendar.md) y ayudan con las tareas relacionadas con una reunión. De los archivos adjuntos a una invitación, solo guarda el título y el enlace.

## Qué puede hacer

Nada por su cuenta. Nunca responde a una invitación y solo invita a las personas que indiques tú.

Si el inicio de sesión permite modificar calendarios, puedes añadir, cambiar o eliminar un evento sin invitados en tu propio calendario o en uno compartido que puedas editar. Para cada cambio tienes que pulsar tú, desde [Calendario](calendar.md) o desde una tarea que ofrezca esa opción. El inicio de sesión con **Conectar Google** solo permite leer.

En tu propio ordenador, una tarea también puede ofrecerte modificar otro calendario de esa cuenta de Google que no esté en **Conexiones**. Te indica el nombre del calendario y de la cuenta, y no cambia nada hasta que pulses. Si pides tú el cambio, tu Machine también puede hacerlo directamente.

En tu propio calendario, también puedes invitar a personas desde el formulario de [Calendario](calendar.md). El botón indica cuántas personas recibirán una invitación y Google la envía cuando lo pulsas. Una tarea nunca invita a nadie.

## Conéctalo

En una Machine alojada, se conecta junto con Gmail: en la página de configuración, ve a **Correo y calendario** y pulsa **Conectar Google**.

En tu propio ordenador, cuando tu Machine esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer), abre **Conexiones**, luego **Calendario**, elige Google Calendar y pulsa **Iniciar sesión con Google**. Se conecta junto con Gmail.

Con tu propia app: ejecuta `assistant connect calendar` o abre **Usar tu propia app**. Te preguntará qué calendario quieres leer.

## Elimínalo

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en la página de configuración. Así se eliminan Gmail y Calendario para esa dirección.
- En tu propio ordenador: abre **Conexiones**, entra en el calendario y selecciona **Detalles** y luego **Desconectar**.

## Elimínalo de Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Después, elimina la app. Consulta [Gmail](gmail.md).

---
title: Google Calendar
area: connections
summary: Tus reuniones, para que vayas preparada y hagas seguimiento. No cambia nada a menos que pulses.
covers: connector:calendar
code: onboarding.py, google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 61cfc2dcb28df876
---
## Qué consulta

Tus eventos de los últimos 7 días y de los próximos 30, incluidos los eventos recurrentes. Aparecen en la pestaña [Calendario](calendar.md) y ayudan con las tareas relacionadas con una reunión. De los archivos adjuntos a una invitación, solo se guardan el título y el enlace.

## Qué puede hacer

No hace nada por su cuenta. Nunca responde a una invitación y solo invita a las personas que indiques tú.

Si el inicio de sesión permite modificar calendarios, puedes añadir, cambiar o eliminar eventos sin invitados en tu calendario o en uno compartido que puedas editar. Cada cambio requiere que lo confirmes tú: desde [Calendario](calendar.md) o desde una tarea que ofrezca esa opción. El inicio de sesión desde **Conectar Google** solo permite consultar datos.

En tu propio calendario también puedes invitar a personas desde el formulario de [Calendario](calendar.md). El botón indica cuántas personas recibirán una invitación y Google las envía cuando lo pulsas. Una tarea nunca invita a nadie.

## Conectarlo

En una Machine alojada, se conecta junto con Gmail: en la página de configuración, en **Correo y calendario**, pulsa **Conectar Google**.

En tu propio ordenador, cuando la hayas [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones**, luego **Calendario**, elige Google Calendar y pulsa **Iniciar sesión con Google**. Se conecta junto con Gmail.

Con tu propia app: ejecuta `assistant connect calendar` o abre **Usar tu propia app**. Te preguntará qué calendario quieres consultar.

## Quitarla

- En una Machine alojada: pulsa **Desconectar** junto a la dirección en la página de configuración. Así se quitan Gmail y Calendar para esa dirección.
- En tu propio ordenador: abre **Conexiones**, el calendario y **Detalles**; luego pulsa **Desconectar**.

## Desinstalarla en Google

En tu cuenta de Google, abre Seguridad y luego Tus conexiones con aplicaciones y servicios de terceros. Quita la app. Consulta [Gmail](gmail.md).

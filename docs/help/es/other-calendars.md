---
title: iCloud y otros calendarios (CalDAV)
area: connections
summary: Reuniones de Calendario de iCloud o de cualquier calendario CalDAV, como Fastmail, Nextcloud o Zoho. Solo lectura.
covers: connector:icloud_calendar, connector:caldav
code: machine/sources/caldav_calendar.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 14
translated: 265ca7be3a970814
---
## Qué lee

Tus reuniones, con sus invitados, salas y notas: la última semana y el próximo mes al conectarlo, y después cada cambio. Aparecen en Calendario y en la preparación de reuniones, igual que las reuniones de Google o Outlook. Se leen todos los calendarios de la cuenta o solo el que indiques.

Es de solo lectura: nunca añade, mueve ni elimina reuniones.

## Conectar Calendario de iCloud

1. Crea una contraseña específica para apps en [appleid.apple.com](https://appleid.apple.com), en **Inicio de sesión y seguridad**. También sirve la que creaste para iCloud Mail.
2. En el panel, abre **Conexiones**, luego **Calendario** y elige **Calendario de iCloud**.
3. Introduce tu ID de Apple y la contraseña específica para apps, y pulsa **Conectar**.

## Conectar otro calendario

1. Abre **Conexiones**, luego **Calendario** y elige **Otro calendario**.
2. Introduce tu correo y contraseña. Muchos proveedores requieren una contraseña de aplicación, que puedes crear en los ajustes de tu cuenta.
3. Pulsa **Conectar**.

Se detecta automáticamente el servidor de Fastmail, Yahoo, Zoho y los servidores que lo anuncian. ¿No encuentras el tuyo? Abre **Ajustes del servidor** e introduce su dirección CalDAV, como `nextcloud.example.com/remote.php/dav`. **Solo este calendario** lee un calendario por su nombre.

¿Tienes calendarios de Google o Microsoft? Elige **Google Calendar** o **Calendario de Outlook**.

## Si deja de funcionar

- **El servidor de calendario rechazó la contraseña**: la has cambiado o se ha eliminado la contraseña de aplicación. Vuelve a conectarlo con una nueva.
- **No se pudo llegar al servidor de calendario**: se volverá a intentar automáticamente. Si sigue fallando, comprueba la dirección en **Ajustes del servidor**.

## Eliminarlo

Abre **Conexiones**, el calendario y **Detalles**; después, pulsa **Desconectar**. Lo que ya se haya importado se conserva. Elimina también la contraseña de aplicación en tu proveedor.

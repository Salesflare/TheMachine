---
title: Proton Calendar y enlaces de calendario (ICS)
area: connections
summary: Reuniones de un calendario mediante su enlace para compartir: Proton Calendar, calendarios publicados y calendarios escolares o deportivos. Solo lectura.
covers: connector:proton_calendar, connector:ics
code: machine/sources/ics_feed.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 15
translated: 4d06005da669f706
---
## Qué datos lee

Los eventos del calendario al que lleva el enlace, incluidos los eventos recurrentes y las zonas horarias: los de la semana pasada y el próximo mes, y después, cada cambio. Aparecen en Calendario y en la preparación de reuniones.

El enlace solo permite leer el calendario, así que nunca modifica una reunión. Comprueba el enlace como máximo cada 15 minutos. Proton indica que los cambios pueden tardar unas horas en aparecer en el enlace.

## Conectar Proton Calendar

Proton Calendar no ofrece otra forma de conectarlo con aplicaciones, así que se usa un enlace para compartir.

1. Abre Proton Calendar en la web, en calendar.proton.me. No puedes crear enlaces para compartir desde sus aplicaciones para móvil.
2. Ve a **Ajustes**, **Todos los ajustes**, **Calendarios** y elige el calendario.
3. En **Compartir con cualquiera**, pulsa **Crear enlace** y elige **Vista completa**. La vista limitada solo muestra cuándo estás ocupado.
4. Pulsa **Copiar enlace**.
5. En el panel de control, abre **Conexiones** y luego **Calendario**. Elige **Proton Calendar**, pega el enlace y pulsa **Conectar**.

## Conectar el enlace de cualquier otro calendario

Elige **Enlace de calendario (ICS)** y pega el enlace: una dirección https o webcal que termine en .ics, como la de un calendario público de iCloud, un calendario publicado de Outlook o el calendario escolar de tu hijo.

## Mantén el enlace privado

Cualquiera que tenga el enlace puede leer el calendario. The Machine lo guarda como si fuera una contraseña: nunca aparece en un registro ni en pantalla. Para dejar de compartirlo, elimina el enlace donde lo creaste y luego pulsa **Desconectar** aquí.

## Si deja de funcionar

- **El enlace del calendario dejó de funcionar**: se eliminó o cambió el enlace. Crea uno nuevo y vuelve a conectarlo.
- **No se pudo llegar al servidor de calendario**: se vuelve a intentar automáticamente.

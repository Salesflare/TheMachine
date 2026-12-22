---
title: Exchange Server
area: connections
summary: Reuniones de un Exchange Server de tu empresa (de 2013 a 2019 o Subscription Edition). Solo lectura.
covers: connector:exchange
code: machine/sources/ews_calendar.py, machine/sources/calendar_setup.py
order: 16
translated: 13b3e249b4e7a640
---
## Qué lee

Tus reuniones, con invitados, salas y notas: las de la semana anterior y el próximo mes cuando te conectas, y después, cada cambio. Aparecen en Calendario y en la preparación de reuniones.

Es de solo lectura: nunca añade, mueve ni elimina reuniones. Todavía no lee el correo de Exchange Server.

## ¿Microsoft 365 o Exchange Server?

Exchange Server se ejecuta en tu empresa. Microsoft 365 (Exchange Online) es la nube de Microsoft: en ese caso, elige **Calendario de Outlook**.

Escribe primero tu dirección. Si es de Microsoft 365, el formulario te lo indica y muestra **Iniciar sesión con Microsoft** en lugar del campo de contraseña. Se abre el inicio de sesión de Outlook Calendar, sin contraseña. ¿No se encuentra en unos segundos o tu empresa tiene su propio servidor? Se mantiene el formulario de contraseña.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Calendario** y elige **Exchange Server**.
2. Escribe tu dirección de correo del trabajo y tu contraseña de Windows.
3. Pulsa **Conectar**.

El servidor se detecta a partir de tu dirección (Autodiscover). ¿No se encuentra? Abre **Ajustes del servidor** y escribe el servidor que te indique el equipo de TI para Outlook, como `mail.example.com`. ¿Inicias sesión con un nombre distinto al de tu dirección? Escríbelo en **Nombre de usuario** como `DOMAIN\name`.

La conexión usa NTLM o Basic, solo a través de https.

## Si deja de funcionar

- **El servidor de calendario rechazó la contraseña**: tu contraseña de Windows ha cambiado. Vuelve a conectarlo.
- **Un buzón de Microsoft 365**: tu buzón se ha trasladado a Microsoft 365. Desconecta este calendario y conecta **Calendario de Outlook**.
- **No se pudo llegar al servidor de calendario**: vuelve a intentarlo automáticamente. Solo se puede acceder a algunos servidores desde la red de la empresa o mediante una VPN.

## Eliminarlo

Abre **Conexiones**, selecciona el calendario y pulsa **Detalles** y luego **Desconectar**. Lo que ya haya importado se mantiene.

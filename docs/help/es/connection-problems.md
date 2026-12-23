---
title: Una conexión necesita ayuda
area: troubleshooting
summary: Una fuente indica que necesita tu ayuda o deja de recibir datos. Qué puedes probar.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: af9a2cc691f572ce
---
## Comprueba el estado

Abre **Conexiones**. Cada fuente indica cómo va:

- **Reconectando automáticamente**: es un problema pasajero. Lo intenta de nuevo por su cuenta.
- **Esperando la primera sincronización**: acabas de conectarla. Espera unos minutos.
- **Próxima lectura a las** 07:00: X y LinkedIn solo consultan datos durante el día. No tienes que hacer nada.
- **Aún no está configurado**: todavía nadie ha iniciado sesión aquí. Pulsa **Conectar**. Se iniciará en menos de un minuto.
- **Necesita tu ayuda**: abre **Detalles**. Ahí se explica qué ha fallado y qué puedes hacer.
- **Bloqueado por tu organización**: las políticas de Microsoft de tu empresa impiden que The Machine acceda. Pregúntale al administrador. Consulta [Si tu organización bloquea el acceso](microsoft.md#if-your-organization-blocks-it).
- **Teléfono desconectado**: tu teléfono Android no se comunica con tu Machine. Abre la app The Machine en el teléfono, o la app OpenClaw si lo conectaste de esa forma.

Si una fuente lleva más de lo habitual sin recibir datos, indica **Esperando una nueva sincronización**. El mensaje desaparece cuando se completa una sincronización.

El número que aparece en **Conexiones** solo cuenta las fuentes que necesitan tu ayuda.

## Soluciones habituales

- «Inicia sesión en Google otra vez» (o en Microsoft): pulsa **Reconectar** una vez para volver a conectar todas las fuentes de esa cuenta, como Gmail y Calendar.
- «necesita que vuelvas a iniciar sesión»: pulsa **Reconectar** e inicia sesión.
- «necesita un programa que no está en este ordenador»: ejecuta el comando de su tarjeta en un terminal de ese ordenador. Te dirá qué instalar o buscará un programa que se haya movido.
- Microsoft todavía está configurando el acceso: lo intenta de nuevo por su cuenta.
- «Vuelve a conectar Microsoft To Do» (u otra fuente): pulsa **Reconectar** e inicia sesión.
- «rechazó una solicitud», «No se pudo leer» o «No se pudo conectar»: lo intenta de nuevo por su cuenta. Si sigue apareciendo el mensaje, envía un informe desde **Ayuda**, **Informar de un error**.
- Slack o Zoom: pulsa **Reconectar**. Si la conexión es antigua, pulsa **Inicia sesión con Slack** o **Inicia sesión con Zoom** y usa la misma cuenta.
- Android: abre la app OpenClaw en el teléfono y permite que acceda a las notificaciones.

En tu propio ordenador, `assistant doctor` comprueba todas las fuentes e indica cómo solucionar cada problema.

¿Sigues sin poder avanzar? Consulta [Pedir ayuda](get-support.md).

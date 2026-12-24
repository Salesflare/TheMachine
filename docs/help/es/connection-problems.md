---
title: Una conexión necesita ayuda
area: troubleshooting
summary: Una fuente indica Necesita tu ayuda o deja de traer información. Esto es lo que puedes probar.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 19541a85c00787a2
---
## Comprueba su estado

Abre **Conexiones**. Cada fuente indica cómo está:

- **Reconectando automáticamente**: un fallo puntual. Lo intenta de nuevo por su cuenta.
- **Esperando la primera sincronización**: acaba de conectarse. Espera unos minutos.
- **Vuelve a leer a las** 07:00: X y LinkedIn solo leen durante el día. No tienes que hacer nada.
- **Aún no está configurado**: todavía nadie ha iniciado sesión aquí. Pulsa **Conectar**. La conexión se inicia en menos de un minuto.
- **Necesita tu ayuda**: abre **Detalles**. Ahí se explica qué ha fallado y qué tienes que hacer.
- **Bloqueado por tu organización**: las reglas de Microsoft de tu empresa impiden que The Machine acceda. Pídele ayuda a tu administrador. Consulta [Si tu organización bloquea el acceso](microsoft.md#if-your-organization-blocks-it).
- **Teléfono desconectado**: tu teléfono Android no se está comunicando con tu Machine. Abre la app The Machine en el teléfono o, si lo conectaste de esa manera, la app OpenClaw.

Si una fuente no trae nada durante más tiempo de lo normal, aparece **Esperando una nueva sincronización**. El aviso desaparece cuando se completa una sincronización.

El número de **Conexiones** solo cuenta las fuentes que necesitan tu ayuda.

## Soluciones habituales

- «Inicia sesión en Google de nuevo» (o en Microsoft): pulsa **Reconectar** una vez para recuperar todas las fuentes de esa cuenta, como Gmail y Calendar.
- «necesita que vuelvas a iniciar sesión»: pulsa **Reconectar** e inicia sesión.
- «necesita un programa que no está en este ordenador»: ejecuta en un terminal de ese ordenador el comando que aparece en su tarjeta. Indica qué tienes que instalar o busca un programa que se haya cambiado de ubicación.
- Microsoft sigue configurando el acceso: lo intentará de nuevo por su cuenta.
- «Vuelve a conectar Microsoft To Do» (u otra fuente): pulsa **Reconectar** e inicia sesión.
- «rechazó una solicitud», «No se pudo leer» o «No se pudo acceder»: lo intentará de nuevo por su cuenta. Si sigue apareciendo el mensaje, envía un informe desde **Ayuda**, **Informar de un error**.
- Slack o Zoom: pulsa **Reconectar**. Si es una conexión antigua, pulsa **Inicia sesión con Slack** o **Inicia sesión con Zoom** y usa la misma cuenta.
- Android: abre la app The Machine en el teléfono y permite que acceda a las notificaciones. Si lo conectaste a través de la app OpenClaw, hazlo allí.

En tu propio ordenador, `assistant doctor` comprueba todas las fuentes e indica cómo solucionar cada problema.

¿Sigues sin poder conectarte? Consulta [Pedir ayuda](get-support.md).

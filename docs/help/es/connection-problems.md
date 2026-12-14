---
title: Una conexión necesita ayuda
area: troubleshooting
summary: Una fuente indica «Necesita tu ayuda» o deja de traer datos. Qué puedes probar.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: c5792be7ad320c1c
---
## Comprueba su estado

Abre **Conexiones**. Cada fuente indica cómo va:

- **Reconectando automáticamente**: un fallo pasajero. Lo intenta de nuevo automáticamente.
- **Esperando la primera sincronización**: acaba de conectarse. Espera unos minutos.
- **Vuelve a leer a las** 07:00: X y LinkedIn solo leen durante el día. No tienes que hacer nada.
- **Aún no está configurado**: nadie ha iniciado sesión aquí todavía. Pulsa **Conectar**. La conexión se inicia al cabo de un minuto.
- **Necesita tu ayuda**: abre **Detalles**. Ahí se explica qué ha fallado y qué hacer.
- **Teléfono desconectado**: tu móvil Android no consigue conectarse a tu Machine. Abre la app OpenClaw en él.

Una fuente que no trae nada durante más tiempo de lo habitual indica **Esperando una nueva sincronización**. El aviso desaparece cuando se completa una sincronización.

El número de **Conexiones** solo cuenta las fuentes que necesitan tu ayuda.

## Soluciones habituales

- «Vuelve a iniciar sesión en Google» (o Microsoft): pulsa **Reconectar** una vez para recuperar todas las fuentes de esa cuenta, como Gmail y Calendar.
- «Necesita que vuelvas a iniciar sesión»: pulsa **Reconectar** e inicia sesión.
- «Necesita un programa que no está en este ordenador»: ejecuta el comando de su tarjeta en un terminal de ese ordenador. Te indica qué instalar o encuentra un programa que se ha movido.
- Microsoft todavía está configurando el acceso: lo intenta de nuevo automáticamente.
- «Vuelve a conectar Microsoft To Do» (u otra fuente): pulsa **Reconectar** e inicia sesión.
- «Rechazó una solicitud», «No se pudo leer» o «No se pudo conectar»: lo intenta de nuevo automáticamente. Si sigue apareciendo el mensaje, envía un informe desde **¿Algo va mal?**.
- Slack o Zoom: pulsa **Reconectar**. Si la conexión es antigua, pulsa **Inicia sesión con Slack** o **Inicia sesión con Zoom** y usa la misma cuenta.
- Android: abre la app OpenClaw en el móvil y permite que acceda a las notificaciones.

En tu propio ordenador, `assistant doctor` comprueba todas las fuentes e indica cómo solucionar cada problema.

¿Sigues sin poder resolverlo? Consulta [Contactar con soporte](get-support.md).

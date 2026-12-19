---
title: Una conexión necesita ayuda
area: troubleshooting
summary: Una fuente indica Necesita tu ayuda o deja de importar información. Qué puedes probar.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 8ebecc90a678034d
---
## Comprueba su estado

Abre **Conexiones**. Cada fuente indica cómo está:

- **Reconectando automáticamente**: un fallo breve. Lo vuelve a intentar por su cuenta.
- **Esperando la primera sincronización**: se acaba de conectar. Espera unos minutos.
- **Vuelve a leer a las** 07:00: X y LinkedIn solo leen durante el día. No tienes que hacer nada.
- **Aún no está configurado**: aún no se ha iniciado sesión aquí. Pulsa **Conectar**. Empezará en menos de un minuto.
- **Necesita tu ayuda**: abre **Detalles**. Ahí se explica qué ha fallado y qué tienes que hacer.
- **Teléfono desconectado**: tu teléfono Android no se está conectando con tu Machine. Abre la app OpenClaw en él.

Si una fuente no importa nada durante más tiempo de lo habitual, aparece **Esperando una nueva sincronización**. Desaparece por sí solo cuando se completa una sincronización.

El número de **Conexiones** solo cuenta las fuentes que necesitan tu ayuda.

## Soluciones habituales

- «Vuelve a iniciar sesión en Google» (o Microsoft): pulsa **Reconectar** una vez para volver a conectar todas las fuentes de esa cuenta, como Gmail y Calendario.
- «Tienes que volver a iniciar sesión»: pulsa **Reconectar** e inicia sesión.
- «Necesita un programa que no está en este ordenador»: ejecuta en un terminal de ese ordenador el comando que aparece en su tarjeta. Ahí se indica qué instalar o se busca un programa que se haya movido.
- Microsoft sigue configurando el acceso: vuelve a intentarlo automáticamente.
- «Vuelve a conectar Microsoft To Do» (u otra fuente): pulsa **Reconectar** e inicia sesión.
- «Ha rechazado una solicitud», «No se ha podido leer» o «No se ha podido conectar»: vuelve a intentarlo automáticamente. Si sigue apareciendo, envía un informe desde **Ayuda** > **Informar de un error**.
- Slack o Zoom: pulsa **Reconectar**. Si es una conexión antigua, pulsa **Inicia sesión con Slack** o **Inicia sesión con Zoom** y usa la misma cuenta.
- Android: abre la app OpenClaw en el teléfono y permite que acceda a las notificaciones.

En tu propio ordenador, `assistant doctor` comprueba todas las fuentes e indica cómo solucionar cada problema.

¿Sigues atascado? Consulta [Contactar con soporte](get-support.md).

---
title: Una conexión necesita ayuda
area: troubleshooting
summary: Una fuente indica que necesita tu ayuda o deja de recibir datos. Qué puedes probar.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: cab0fbfc3fefde71
---
## Consulta su estado

Abre **Conexiones**. Cada fuente indica su estado:

- **Reconectando automáticamente**: es un fallo momentáneo. Lo intenta de nuevo por su cuenta.
- **Esperando la primera sincronización**: acaba de conectarse. Espera unos minutos.
- **Vuelve a leer a las** 07:00: X y LinkedIn solo leen durante el día. No tienes que hacer nada.
- **Aún no está configurado**: nadie ha iniciado sesión aquí todavía. Pulsa **Conectar**. Empezará en menos de un minuto.
- **Necesita tu ayuda**: abre **Detalles**. Ahí se explica qué ha fallado y qué puedes hacer.
- **Bloqueado por tu organización**: las reglas de Microsoft de tu empresa impiden que The Machine acceda. Pregunta a la persona administradora. Consulta [Si tu organización bloquea el acceso](microsoft.md#if-your-organization-blocks-it).
- **Teléfono desconectado**: tu teléfono Android no se conecta con tu Machine. Abre la app de OpenClaw en el teléfono.

Si una fuente no recibe nada durante más tiempo de lo habitual, indica **Esperando una nueva sincronización**. El aviso desaparece cuando se completa una sincronización.

El número de **Conexiones** solo cuenta las fuentes que necesitan tu ayuda.

## Soluciones habituales

- «Vuelve a iniciar sesión en Google» (o Microsoft): pulsa **Reconectar** una vez para recuperar todas las fuentes de esa cuenta, como Gmail y Calendario.
- «Necesita que vuelvas a iniciar sesión»: pulsa **Reconectar** e inicia sesión.
- «Necesita un programa que no está en este ordenador»: ejecuta el comando que aparece en su ficha en un terminal de ese ordenador. Te indica qué instalar o encuentra un programa que se ha movido.
- Microsoft aún está configurando el acceso: lo vuelve a intentar automáticamente.
- «Vuelve a conectar Microsoft To Do» (u otra fuente): pulsa **Reconectar** e inicia sesión.
- «Ha rechazado una solicitud», «No se ha podido leer» o «No se ha podido conectar»: lo vuelve a intentar automáticamente. Si sigue apareciendo, envía un informe desde **Ayuda**, **Informar de un error**.
- Slack o Zoom: pulsa **Reconectar**. Si la conexión es antigua, pulsa **Inicia sesión con Slack** o **Inicia sesión con Zoom** y usa la misma cuenta.
- Android: abre la app de OpenClaw en el teléfono y permite que acceda a las notificaciones.

En tu propio ordenador, `assistant doctor` comprueba todas las fuentes e indica cómo solucionar cada problema.

¿Sigues teniendo problemas? Consulta [Pedir ayuda](get-support.md).

---
title: Una conexión necesita ayuda
area: troubleshooting
summary: Una fuente indica que necesita tu ayuda o deja de recibir datos. Esto es lo que puedes probar.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 5ebf56b2b34eb999
---
## Comprueba su estado

Abre **Conexiones**. Cada fuente indica cómo va:

- **Reconectando automáticamente**: un problema puntual. Lo intenta de nuevo automáticamente.
- **Esperando la primera sincronización**: acaba de conectarse. Espera unos minutos.
- **Vuelve a leer a** las 07:00: X y LinkedIn solo leen durante el día. No tienes que hacer nada.
- **Aún no está configurado**: nadie ha iniciado sesión aquí todavía. Pulsa **Conectar**. Empezará en menos de un minuto.
- **Necesita tu ayuda**: abre **Detalles**. Ahí se explica qué ha fallado y qué puedes hacer.
- **Bloqueado por tu organización**: las reglas de Microsoft de tu empresa impiden el acceso de The Machine. Habla con tu administrador. Consulta [Si tu organización bloquea el acceso](microsoft.md#if-your-organization-blocks-it).
- **Teléfono desconectado**: tu móvil Android no se comunica con tu Machine. Abre en él la app de The Machine o la app de OpenClaw, si lo conectaste de esa forma.

Si una fuente no recibe datos durante más tiempo de lo habitual, indica **Esperando una nueva sincronización**. El aviso desaparece automáticamente cuando se completa una sincronización.

El número de **Conexiones** solo cuenta las fuentes que necesitan tu ayuda.

## Soluciones habituales

- «Vuelve a iniciar sesión en Google» (o Microsoft): pulsar **Reconectar** una vez restablece todas las fuentes de esa cuenta, como Gmail y Calendar. Este aviso aparece cuando caduca la sesión o cuando quitas el acceso de The Machine en tu cuenta de Google o Microsoft.
- «necesita que vuelvas a iniciar sesión»: pulsa **Reconectar** e inicia sesión.
- «necesita un programa que no está en este ordenador»: ejecuta en un terminal de ese ordenador el comando de su tarjeta. Te indica qué instalar o encuentra un programa que se ha movido.
- Microsoft aún está configurando el acceso: lo intenta de nuevo automáticamente.
- «Vuelve a conectar Microsoft To Do» (u otra fuente): pulsa **Reconectar** e inicia sesión.
- «rechazó una solicitud», «No se pudo leer» o «No se pudo establecer la conexión»: lo intenta de nuevo automáticamente. Si el aviso sigue apareciendo, envía un informe desde **Ayuda** > **Informar de un error**.
- Slack o Zoom: pulsa **Reconectar**. Si la conexión es antigua, pulsa **Iniciar sesión con Slack** o **Iniciar sesión con Zoom** y usa la misma cuenta.
- Android: abre la app de The Machine en el móvil y permite que acceda a las notificaciones. Si lo conectaste mediante la app de OpenClaw, hazlo allí.

En tu propio ordenador, `assistant doctor` comprueba todas las fuentes e indica cómo solucionar cada problema.

¿Sigues teniendo problemas? Consulta [Contactar con soporte](get-support.md).

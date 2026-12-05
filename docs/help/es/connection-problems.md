---
title: Una conexión necesita ayuda
area: troubleshooting
summary: Una fuente indica que necesita tu ayuda o deja de recibir datos. Esto es lo que puedes probar.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: beb27938b59d4bf1
---
## Comprueba su estado

Abre **Conexiones**. Cada fuente indica cómo está:

- **Reconectando automáticamente**: un fallo breve. Lo intenta de nuevo por su cuenta.
- **Esperando la primera sincronización**: acaba de conectarse. Espera unos minutos.
- **Vuelve a leer a las** 07:00: X y LinkedIn solo leen durante el día. No tienes que hacer nada.
- **Aún no está configurado**: nadie ha iniciado sesión aquí todavía. Pulsa **Conectar**. Empezará en menos de un minuto.
- **Necesita tu ayuda**: abre **Detalles**. Ahí se indica qué ha fallado y qué puedes hacer.
- **Teléfono desconectado**: tu teléfono Android no se está comunicando con tu Machine. Abre la app OpenClaw en el teléfono.

Si una fuente no recibe nada durante más tiempo de lo habitual, muestra **Esperando una nueva sincronización**. Desaparece por sí solo cuando se completa una sincronización.

El número de **Conexiones** solo cuenta las fuentes que necesitan tu ayuda.

## Soluciones habituales

- «Inicia sesión en Google de nuevo» (o en Microsoft): pulsa **Reconectar** una vez para recuperar todas las fuentes de esa cuenta, como Gmail y Calendario.
- «Necesitas iniciar sesión de nuevo»: pulsa **Reconectar** e inicia sesión.
- «Necesita un programa que no está en este ordenador»: ejecuta en un terminal de ese ordenador el comando de su tarjeta. Indica qué instalar o busca un programa que se haya movido.
- Microsoft aún está configurando el acceso: lo intentará de nuevo por su cuenta.
- «Vuelve a conectar Microsoft To Do» (u otra fuente): pulsa **Reconectar** e inicia sesión.
- «Se rechazó una solicitud», «No se pudo leer» o «No se pudo conectar»: lo intentará de nuevo por su cuenta. Si el mensaje sigue apareciendo, envía un informe desde **¿Algo va mal?**.
- Slack: pulsa **Reconectar**. ¿Te has conectado con una clave de Maton? Comprueba la clave y la conexión de Slack en Maton.
- Android: abre la app OpenClaw en el teléfono y permite que acceda a las notificaciones.

En tu propio ordenador, `assistant doctor` comprueba todas las fuentes e indica cómo solucionar cada problema.

¿Sigues sin poder resolverlo? Consulta [Contactar con soporte](get-support.md).

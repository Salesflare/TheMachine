---
title: Microsoft Teams
area: connections
summary: Chats de Teams, chats de reuniones y notas de reuniones de una cuenta de trabajo o de estudios. Solo responde cuando das tu visto bueno.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: b60338585f792a6a
---
## Qué lee

Tus chats individuales, grupales y de reuniones en Teams: los últimos 7 días cuando te conectas y, después, los mensajes nuevos cada pocos minutos. Más adelante se importan poco a poco alrededor de un año de chats antiguos y de hilos de canales, si tu administrador da el visto bueno, como [historial](history.md), sin retrasar nada.

Si tu administrador da el visto bueno, también lee:

- Los hilos de canales de tus equipos.
- Las transcripciones de las reuniones que organizaste.
- Las notas de reuniones y las acciones pendientes de Copilot, si tienes una licencia de Microsoft 365 Copilot.

Cada transcripción o conjunto de notas aparece en la reunión correspondiente de tu Calendario, con la etiqueta **De Teams**. Si no hay transcripción ni notas, el chat de la reunión sigue disponible.

Se excluyen los bots, las aplicaciones y los mensajes del sistema.

## Qué puede hacer

Responder en el chat individual, grupal o de reunión del que procede una tarea. The Machine redacta la respuesta, que solo se envía cuando la revisas y pulsas **Enviar ahora**, en tu nombre y en ese chat. Nunca inicia un chat nuevo.

No publica en canales. Para responder en un hilo de canal, ábrelo con **Abrir en Teams**.

Enviar y retirar reacciones en los chats en los que tu conexión de Teams puede enviar respuestas. Los mensajes de los canales no tienen selector de reacciones porque la conexión no tiene permiso para enviar mensajes allí.

## Qué permisos solicita

Microsoft te pide permiso para que The Machine lea tus chats y tu perfil, y envíe mensajes de chat en tu nombre. No hace falta la aprobación de un administrador.

Si conectaste Teams antes de que pudiera enviar mensajes, en su tarjeta aparecerá **Vuelve a conectar para enviar respuestas.** Pulsa **Reconectar** y vuelve a dar el visto bueno. Hasta entonces, el borrador queda ahí para que lo envíes desde Teams.

Para acceder a los canales, las transcripciones y las notas de Copilot, el administrador de tu organización debe aprobar el acceso una vez. Hasta que lo haga, la tarjeta de Teams indica qué no puede leer todavía y por qué.

Solo funciona con una cuenta de Microsoft de trabajo o de estudios. Las cuentas personales no tienen chats de Teams que se puedan leer de esta forma.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones** y, después, **Chat** para **Microsoft Teams** o **Reuniones** para **Reuniones de Teams**. En ambos casos se inicia sesión de la misma forma.
2. Pulsa **Iniciar sesión con Microsoft** y da el visto bueno. Volverás al panel.
3. Para acceder a los canales y las notas de reuniones, envía a tu administrador el enlace que aparece en la página de inicio de sesión. Cuando lo apruebe, vuelve a conectar Teams.

Durante la configuración, la página también incluye **Conectar Microsoft Teams**.

En tu propio ordenador, una vez que lo hayas [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones** y, después, **Chat** o **Reuniones**. Elige **Microsoft Teams** o **Reuniones de Teams** y pulsa **Iniciar sesión con Microsoft**. Ahí puede leer tus chats y los chats de reuniones. Por ahora, los canales y las notas de reuniones no están disponibles.

## Quitar la conexión

En el panel, abre **Conexiones**, selecciona Microsoft Teams, pulsa **Detalles** y, después, **Desconectar**. En una Machine alojada, **Quitar ↗** abre la página de configuración. Allí, pulsa **Quitar**. La información que ya se haya importado se conserva.

## Revocar el acceso en Microsoft

Abre myapps.microsoft.com y quita The Machine. Si Outlook está conectado con la misma dirección, también se desconectará.

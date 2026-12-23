---
title: Microsoft Teams
area: connections
summary: Chats de Teams, chats de reuniones y notas de reuniones de una cuenta de trabajo o centro educativo. Solo responde cuando das tu visto bueno.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: ed251e9c4aa37cfd
---
## Qué lee

Tus chats individuales, de grupo y de reuniones en Teams: los de los últimos 7 días cuando conectas la cuenta y, después, los mensajes nuevos cada pocos minutos. Más adelante, se importan poco a poco, sin interrumpir nada, alrededor de un año de chats anteriores y de hilos de canales, si tu administrador da su visto bueno, como [historial](history.md).

Si tu administrador da su visto bueno, también lee:

- Los hilos de los canales de tus equipos.
- Las transcripciones de las reuniones que organizaste.
- Las notas de reuniones y las tareas de Copilot, si tienes una licencia de Microsoft 365 Copilot.

Cada transcripción o conjunto de notas aparece en la reunión correspondiente de tu Calendario, con la marca **De Teams**. Aunque no haya transcripción ni notas, el chat de la reunión sigue ahí.

Se excluyen los bots, las aplicaciones y los mensajes del sistema.

## Qué puede hacer

Responder en el chat individual, de grupo o de reunión donde surgió una tarea. The Machine redacta la respuesta, que solo se envía después de que la revises y pulses **Enviar ahora**. Se envía en tu nombre y en ese chat. Nunca inicia un chat nuevo.

No publica en canales. Para responder en un hilo de un canal, ábrelo con **Abrir en Teams**.

Enviar y retirar reacciones en los chats donde tu conexión de Teams puede enviar respuestas. Los mensajes de los canales no tienen selector de reacciones porque la conexión no tiene permiso para enviar mensajes allí.

## Qué permisos solicita

Microsoft te pide permiso para que The Machine lea tus chats y tu perfil, y envíe mensajes de chat en tu nombre. No hace falta la aprobación de un administrador.

Si conectaste Teams antes de que pudiera enviar mensajes, en su tarjeta aparece **Vuelve a conectar para enviar respuestas.** Pulsa **Reconectar** y vuelve a dar tu visto bueno. Hasta entonces, el borrador queda disponible para que lo envíes en Teams.

Los canales, las transcripciones y las notas de Copilot requieren la aprobación del administrador de tu organización. Hasta que la dé, la tarjeta de Teams indica qué no puede leer todavía y por qué.

Solo funciona con una cuenta de Microsoft de trabajo o de un centro educativo. Las cuentas personales no tienen chats de Teams que se puedan leer de esta forma.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones** y, después, **Chat** para **Microsoft Teams** o **Reuniones** para **Reuniones de Teams**. En ambos casos, iniciarás sesión con la misma cuenta.
2. Pulsa **Iniciar sesión con Microsoft** y da tu visto bueno. Volverás al panel.
3. Para los canales y las notas de reuniones, envía a tu administrador el enlace que aparece en la página de inicio de sesión. Cuando dé su aprobación, vuelve a conectar Teams.

Durante la configuración, también aparece **Conectar Microsoft Teams** en la página de configuración.

En tu propio ordenador, cuando ya esté [vinculado a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones** y, después, **Chat** o **Reuniones**. Elige **Microsoft Teams** o **Reuniones de Teams** y pulsa **Iniciar sesión con Microsoft**. En ese ordenador, podrá leer tus chats y los chats de reuniones. Por ahora, los canales y las notas de reuniones no están disponibles.

## Desconectarlo

En el panel: abre **Conexiones**, selecciona Microsoft Teams y, después, **Detalles** y **Desconectar**. Se conserva lo que ya se había importado.

## Revocar el acceso en Microsoft

Abre myapps.microsoft.com y quita The Machine. Si Outlook está conectado con la misma dirección, también se desconectará.

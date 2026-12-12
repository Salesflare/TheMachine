---
title: Microsoft Teams
area: connections
summary: Chats de Teams, chats de reuniones y notas de reuniones de una cuenta de trabajo o educativa. Las respuestas solo se envían cuando las apruebas.
covers: connector:teams
code: connectors/teams.py, teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 3fddcd89a70e6d15
---
## Qué lee

Tus chats individuales, grupales y de reuniones en Teams: los últimos 7 días cuando conectas la cuenta y, después, los mensajes nuevos cada pocos minutos. Más adelante se importan poco a poco, sin interrumpir nada, aproximadamente un año de chats anteriores y de hilos de canales, si tu administrador da su visto bueno. Se importan como [historial](history.md).

Si tu administrador da su visto bueno, también lee:

- Los hilos de los canales de tus equipos.
- Las transcripciones de las reuniones que organizaste.
- Las notas y tareas de Copilot de las reuniones, si tienes una licencia de Microsoft 365 Copilot.

Cada transcripción o conjunto de notas aparece en la reunión correspondiente de tu calendario, con la etiqueta **De Teams**. Si no hay transcripción ni notas, el chat de la reunión sigue estando disponible.

Se excluyen los bots, las aplicaciones y los mensajes del sistema.

## Qué puede hacer

Responder en un chat individual, grupal o de reunión del que provenga una tarea. The Machine redacta la respuesta, pero solo la envía después de que la revises y pulses **Enviar ahora**. La envía como si fueras tú, en ese chat. Nunca inicia un chat nuevo.

No publica en los canales. Para responder en un hilo de un canal, ábrelo con **Abrir en Teams**.

Puede enviar y retirar reacciones en los chats donde la conexión de Teams puede enviar respuestas. Los mensajes de los canales no tienen selector de reacciones porque la conexión no tiene permiso para enviar mensajes allí.

## Qué permisos solicita

Microsoft solicita permiso para que The Machine lea tus chats y tu perfil, y envíe mensajes de chat como si fueras tú. No hace falta que lo apruebe un administrador.

Si conectaste Teams antes de que pudiera enviar respuestas, la tarjeta muestra **Reconecta para enviar respuestas.** Pulsa **Reconectar** y vuelve a dar tu visto bueno. Hasta entonces, puedes enviar el borrador desde Teams.

Para acceder a los canales, las transcripciones y las notas de Copilot, el administrador de tu organización tiene que aprobar el acceso una vez. Hasta que lo haga, la tarjeta de Teams indica a qué no puede acceder todavía y por qué.

Solo funciona con una cuenta de Microsoft de trabajo o educativa. Las cuentas personales no tienen chats de Teams que se puedan leer de esta forma.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones** y, después, **Chat** para **Microsoft Teams** o **Reuniones** para **Reuniones de Teams**. Ambas opciones usan el mismo inicio de sesión.
2. Pulsa **Iniciar sesión con Microsoft** y da tu visto bueno. Volverás al panel.
3. Para los canales y las notas de reuniones, envía a tu administrador el enlace que aparece en la página de inicio de sesión. Cuando lo apruebe, vuelve a conectar Teams.

Durante la configuración, también aparece **Conectar Microsoft Teams** en la página de configuración.

En tu propio ordenador, una vez que hayas [vinculado tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones** y, después, **Chat** o **Reuniones**. Elige **Microsoft Teams** o **Reuniones de Teams** y pulsa **Iniciar sesión con Microsoft**. Así podrá leer tus chats y los chats de reuniones. Por ahora, los canales y las notas de reuniones no están disponibles.

## Desconectarlo

En el panel: abre **Conexiones**, selecciona Microsoft Teams, pulsa **Detalles** y, después, **Desconectar**. La información que ya se haya importado se conservará.

## Revocar el acceso en Microsoft

Abre myapps.microsoft.com y quita The Machine. Si Outlook está conectado con la misma dirección, también se desconectará.

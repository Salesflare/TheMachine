---
title: Microsoft Teams
area: connections
summary: Chats, chats de reuniones y notas de reuniones de una cuenta profesional o educativa. Las respuestas solo se envían cuando las apruebas.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 1bff400d8ba71d9c
---
## Qué lee

Tus chats individuales, grupales y de reuniones en Teams: los últimos 7 días cuando conectas la cuenta y, después, los mensajes nuevos cada pocos minutos. Más adelante, se importa aproximadamente un año de chats anteriores y de hilos de canales, si tu administrador da el visto bueno, como [historial](history.md), poco a poco y sin retrasar nada.

Con el visto bueno de tu administrador, también lee:

- Hilos de canales de tus equipos.
- Transcripciones de las reuniones que organizaste.
- Notas y tareas pendientes de reuniones de Copilot, si tienes una licencia de Microsoft 365 Copilot.

Cada transcripción o conjunto de notas aparece en la reunión correspondiente de tu Calendar, con la etiqueta **De Teams**. Si no hay transcripción ni notas, el chat de la reunión sigue disponible.

Se excluyen los bots, las aplicaciones y los mensajes del sistema.

## Qué puede hacer

Responder en el chat individual, grupal o de reunión del que salió una tarea. The Machine prepara un borrador de la respuesta. Solo se envía cuando la revisas y pulsas **Enviar ahora**, en tu nombre y en ese chat. Nunca inicia un chat nuevo.

No publica en canales. Para responder en un hilo de canal, ábrelo con **Abrir en Teams**.

Enviar y retirar reacciones en los chats donde tu conexión de Teams puede enviar respuestas. Los mensajes de canal no tienen selector porque la conexión no tiene permiso para enviar mensajes allí.

## Qué permisos necesita

Microsoft te pide permiso para que The Machine lea tus chats y tu perfil, y envíe mensajes de chat en tu nombre. Para eso no hace falta la aprobación de un administrador.

Si conectaste Teams antes de que pudiera enviar respuestas, en su tarjeta aparece **Vuelve a conectar para enviar respuestas.** Pulsa **Reconectar** y vuelve a dar el visto bueno. Hasta entonces, el borrador queda listo para que lo envíes en Teams.

Tu administrador tiene que autorizar una vez los canales, las transcripciones y las notas de Copilot. Hasta que lo haga, la tarjeta de Teams indica qué no puede leer todavía y por qué.

Solo funciona con una cuenta profesional o educativa de Microsoft. Las cuentas personales no tienen chats de Teams que se puedan leer de esta forma.

## Conectarlo

En una Machine alojada:

1. En el panel, abre **Conexiones** y, después, **Chat** para **Microsoft Teams** o **Reuniones** para **Reuniones de Teams**. En ambos casos se usa el mismo inicio de sesión.
2. Pulsa **Iniciar sesión con Microsoft** y da el visto bueno. Volverás al panel.
3. Para los canales y las notas de reuniones, envía a tu administrador el enlace que aparece en la página de inicio de sesión. Cuando lo autorice, vuelve a conectar Teams.

Durante la configuración, también aparece **Conectar Microsoft Teams** en la página de configuración.

En tu propio ordenador, una vez que esté [vinculada a tu cuenta](friends.md#a-machine-on-your-own-computer): abre **Conexiones** y, después, **Chat** o **Reuniones**. Elige **Microsoft Teams** o **Reuniones de Teams** y pulsa **Iniciar sesión con Microsoft**. Allí lee tus chats y los chats de reuniones. Por ahora, los canales y las notas de reuniones no están disponibles.

## Desconectarlo

En el panel: abre **Conexiones**, selecciona Microsoft Teams, pulsa **Detalles** y, después, **Desconectar**. Lo que ya se importó se conserva.

## Revocar el acceso en Microsoft

Abre myapps.microsoft.com y quita The Machine. Si Outlook está conectado con la misma dirección, esa conexión también se desconectará.

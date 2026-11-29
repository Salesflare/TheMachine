---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha consumido.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 1ea849d773157d19
---
**Ajustes**, **Modelo** muestra qué modelo de IA hace el **Trabajo en segundo plano** y cómo has iniciado sesión, por ejemplo, con ChatGPT.

En una Machine alojada con una cuenta de ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. **Te necesita** te avisa tres días antes, y también recibes un correo. Cuando termina, recibes una notificación y, si aún no se había enviado, ese correo. Hasta que vuelvas a iniciar sesión, se quedan en espera las comprobaciones de mensajes nuevos. **Volver a iniciar sesión** lo soluciona en un paso y las comprobaciones se reanudan enseguida.

Los planes personales de ChatGPT o Claude pueden usar tus chats para entrenar modelos de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta el aviso.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo aparecen los modelos y niveles que ofrece tu cuenta.

Un nivel de razonamiento más alto ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y es el que más consume. Las Machine nuevas empiezan con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir **Ajustes** para seguir la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan con antelación usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, aquí puedes ver cuánto has consumido y cuándo se reinicia cada límite. Consultar esta información no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta que se alcanza aproximadamente el 90 % del límite semanal; el resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Las cuentas sin límites, como las que usan una clave de API, nunca se pausan.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Con una cuenta de ChatGPT y una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol. En ese caso, la versión 6.2 no reutiliza las instrucciones guardadas en la caché, así que consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats mantienen el modelo que hayas elegido.

Antes de cada comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción. Así, las comprobaciones consumen menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Los mensajes de una persona, las facturas, las alertas de seguridad y los códigos de inicio de sesión siempre se comprueban.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un aviso breve cuando el trabajo en segundo plano se ralentiza: al alcanzar aproximadamente el 65 % del límite de 5 horas o el 90 % del límite semanal. El aviso indica cuánto has consumido y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta el aviso hasta que se restablezca ese límite. Si no te quedan reinicios, no aparece ningún aviso.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex en tu Machine ha iniciado sesión en la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esta opción abre el paso de Codex en la página de configuración, donde inicias sesión con un código, igual que con tu cuenta de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo queda en espera y después continúa desde donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. Si tienes una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre tu página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo en otro plan o proveedor, este toma el relevo cuando se alcanza un límite y no se queda nada en espera. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, vuelven las pausas.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

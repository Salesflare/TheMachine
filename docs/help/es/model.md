---
title: Modelo
area: settings
summary: Qué modelo de IA te responde, cuánto razona y qué parte de los límites de tu plan has usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 03987b180b9f0964
---
**Ajustes**, **Modelo** muestra qué modelo de IA realiza el **Trabajo en segundo plano** y cómo has iniciado sesión, por ejemplo, con ChatGPT.

En una Machine alojada con una sesión de ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

En una Machine alojada, una sesión de Claude dura alrededor de un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. **Te necesita** te avisa con tres días de antelación y recibirás un correo. Cuando termine, recibirás una notificación y también ese correo si aún no se había enviado. Hasta que vuelvas a iniciar sesión, el trabajo en segundo plano queda en pausa. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

De forma predeterminada, un plan personal de ChatGPT o Claude puede usar tus chats para entrenar sus modelos. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Modelo y razonamiento en los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y la ayuda. Solo verás los modelos y niveles que ofrece tu sesión.

Cuanto más razona el modelo, mejor responde a las preguntas difíciles, pero tarda más y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y es la opción que más consume. Las nuevas Machine empiezan con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Si vuelves a elegir la opción de Ajustes, el chat seguirá los Ajustes.

Las comprobaciones, tu perfil y los borradores preparados con antelación usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, verás cuánto has usado y cuándo se restablece cada límite. Consultar esta información no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando llegas aproximadamente al 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta alrededor del 90 % del límite semanal; el resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Las sesiones sin límites, como las que usan una clave de API, nunca se pausan.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión con ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol. En esa versión, GPT-6.2 no reutiliza las instrucciones almacenadas en caché, así que consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats mantienen el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren atención, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión siempre se comprueban.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra una línea breve cuando el trabajo en segundo plano se ralentiza: al llegar aproximadamente al 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta la línea hasta que se restablezca ese límite. Si no te quedan reinicios, no aparecerá nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex en tu Machine ha iniciado sesión con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esta opción abre el paso de Codex en tu página de configuración, donde inicias sesión con un código, igual que al iniciar sesión en ChatGPT.

## Cuando se alcanza un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo queda en espera y después continúa donde lo dejó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** restablece los límites. Si tienes una Machine alojada y no has iniciado sesión en Codex, **Activar reinicios** abre tu página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, lo usa cuando se alcanza un límite y el trabajo no queda en espera. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, se vuelven a aplicar las pausas.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, puedes cambiarlo en tu página de configuración, en Tu IA. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

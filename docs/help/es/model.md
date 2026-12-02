---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha consumido.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c2289071402c44b
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. La línea de cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se encarga de todo.

## IA incluida o tuya

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya**, y cambiar de opción cuando quieras. La opción incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción tuya usa los modelos más potentes de tu plan. La barra muestra cuánto has consumido este mes de la cuota incluida y cuándo se renueva.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La opción incluida sigue funcionando hasta que conectes un modelo propio. Cuando se agota la cuota incluida del mes, también aparece **Conecta tu propio modelo**.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea muestra **The Machine mantiene la sesión iniciada**. La sesión se renueva con antelación, en un momento tranquilo y nunca mientras hay algo en marcha. Si la línea indica que no funciona o que sigue fallando, tu sesión continúa activa y el equipo se entera. Si ChatGPT cierra tu sesión, **Te necesita** te lo indica.

En una Machine alojada, la sesión de Claude dura aproximadamente un año. Con `claude auth login`, vence unas cuatro semanas después de que hayas iniciado sesión. Tres días antes, **Te necesita** te avisa y recibes un correo. Cuando venza, recibirás una notificación y también ese correo si aún no te había llegado. El trabajo en segundo plano se pausa hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda de inmediato.

Es posible que, de forma predeterminada, los planes personales de ChatGPT o Claude usen tus chats para entrenar sus modelos: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente y **Hecho** oculta la línea.

## Modelo y razonamiento en los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y para Ayuda. Solo verás los modelos y niveles que ofrece tu inicio de sesión.

Un mayor nivel de razonamiento ayuda a responder mejor las preguntas difíciles, pero tarda más y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y consume más que los demás niveles. Las nuevas Machine empiezan con **Razonamiento bajo**: buenos resultados por mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores preparados con antelación usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has consumido y cuándo se renueva cada límite. Consultar no consume nada de tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se ha consumido aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta llegar a aproximadamente el 90 % del límite semanal; el resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Las sesiones sin límites, como las iniciadas con una clave de API, nunca se pausan.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión con ChatGPT y usas una versión de OpenClaw anterior a 2026.11.10, se usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol: GPT-6.2 no reutiliza las instrucciones almacenadas en caché y, por eso, consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats mantienen el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT y Haiku con Claude) aparta los boletines, las promociones y los avisos de apps que claramente no requieren atención, para que las comprobaciones consuman menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de alguien que te escribe, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de llegar a un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un aviso breve cuando el trabajo en segundo plano se ralentiza: al llegar a aproximadamente el 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto has consumido y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta el aviso hasta que se renueve ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando inicias sesión en Codex desde tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esta opción abre el paso de Codex en la página de configuración, donde inicias sesión con un código, igual que con tu sesión de ChatGPT.

## Al llegar a un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se renueva. El trabajo se pausa y luego continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. Si usas una Machine alojada sin haber iniciado sesión en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de tu primera revisión, Tareas te lo indica y la primera revisión empieza automáticamente cuando se renueva el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito con tu proveedor; la primera revisión empezará automáticamente en unos minutos.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo asociado a otro plan o proveedor, lo usa cuando se alcanza un límite y el trabajo no se pausa. En la parte superior del panel se muestra «Límite de ChatGPT alcanzado, se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, vuelven las pausas.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y cuánto ha consumido de los límites de tu plan.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: b57673949ff04127
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. La línea de cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se encarga de todo.

## IA incluida o tu propio modelo

Si tu cuenta alojada lo ofrece, **IA** te permite elegir entre **Incluida** y **Tuya**, y cambiar de opción cuando quieras. La opción incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción tuya usa los modelos más potentes de tu plan. La barra muestra cuánto has consumido este mes y cuándo se reinicia el límite.

Con la opción incluida, se preparan menos tareas por adelantado, a un ritmo que evita agotar el uso mensual.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. Mientras no conectes uno propio, la opción incluida seguirá funcionando. Cuando se agote el uso incluido del mes, también aparecerá **Conecta tu propio modelo**. Si cambias a la opción incluida después de alcanzar el límite de tu plan, el trabajo puede continuar de inmediato: los límites de tu plan no afectan a la opción incluida.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras haya algo en marcha. Si la línea indica que no funciona o que sigue dando errores, tu sesión sigue funcionando y el equipo se entera. Si ChatGPT cierra tu sesión, **Te necesita** te lo indica.

En una Machine alojada, una sesión iniciada en Claude dura alrededor de un año. Con `claude auth login`, termina unas cuatro semanas después de que inicies sesión. Tres días antes, **Te necesita** te avisa y recibes un correo. Cuando haya terminado, recibirás una notificación y, si aún no se había enviado, también ese correo. El trabajo en segundo plano se detiene hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un solo paso y el trabajo se reanuda enseguida.

Es posible que, de forma predeterminada, un plan personal de ChatGPT o Claude use tus chats para entrenar modelos. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente, y **Hecho** oculta la línea.

## Modelo y razonamiento en los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y la sección Ayuda. Solo verás los modelos y niveles disponibles con tu sesión.

Un mayor nivel de razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y consume más que cualquier otro nivel. Las nuevas Machines empiezan con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. El cambio se aplica a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento que aparece debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores preparados por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de los planes de ChatGPT o Claude, se muestra cuánto has consumido y cuándo se reinicia cada límite. Consultar no consume nada de tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta alcanzar aproximadamente el 90 % del límite semanal; el resto del trabajo consume alrededor de una séptima parte del límite semanal al día. Una sesión sin límites, como una clave de API, nunca se pausa.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol: en ese caso, 6.2 no reutiliza las instrucciones almacenadas en caché y consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats conservan el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren atención, para que las comprobaciones consuman menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra una línea breve cuando el trabajo en segundo plano empieza a ralentizarse: al alcanzar aproximadamente el 65 % del límite de 5 horas o el 90 % del límite semanal. Indica cuánto has consumido y cuántos reinicios te quedan. **Usar un reinicio** reinicia los límites después de que lo confirmes. × oculta la línea hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex ha iniciado sesión en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esta opción abre el paso de Codex en la página de configuración, donde inicias sesión con un código, igual que con ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo espera y luego continúa donde se quedó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** reinicia los límites. Si tienes una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de la primera revisión, Tareas te lo indica y la primera revisión se inicia automáticamente cuando se reinicia el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito con tu proveedor. La primera revisión se iniciará automáticamente en unos minutos. Una clave de API sin límites de uso que consultar, como una clave gratuita de Gemini, se considera limitada si el proveedor la rechaza continuamente: en ese caso, el trabajo espera media hora entre intentos.

Cuando se alcanza un límite en una Machine alojada que ofrece IA incluida, aparece esta pregunta: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe de inmediato. También aparece el mismo mensaje en el paso de IA de la página de configuración.

Tu propio modelo sigue siendo el principal. La IA incluida solo lo sustituye mientras dure el límite, y el panel indica: «Usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicie el límite, tu propio modelo volverá a usarse automáticamente. Cuando se agote el uso incluido del mes, el trabajo volverá a esperar como antes.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo asociado a otro plan o proveedor, lo usa cuando se alcanza un límite y el trabajo no se detiene. En la parte superior del panel aparece: «Se ha alcanzado el límite de ChatGPT. Usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, puedes cambiarlo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión**, en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

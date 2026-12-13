---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3ae29b050dcdb1f1
---
En **Ajustes**, **Modelo** puedes ver qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En cada línea se indica para qué se usa el modelo: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un mismo modelo se encarga de todo.

## IA incluida o tu propio modelo

Si tu cuenta alojada lo permite, **IA** te deja elegir entre **Incluida** y **Tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, suficientes para el día a día: GPT-6.1 Terra para los borradores y GPT-6 Luna para todo lo demás. La tuya usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia el límite.

La barra aparece llena cuando lo que queda del mes no basta para la siguiente solicitud.

Con la IA incluida se preparan menos tareas por adelantado, a un ritmo que evita consumir todo el límite del mes.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La IA incluida sigue funcionando hasta que conectes un modelo propio. Cuando se agota el uso mensual de la IA incluida, también aparece **Conecta tu propio modelo**. Si cambias a la IA incluida después de alcanzar el límite de tu plan, el trabajo puede continuar de inmediato: los límites de tu plan no afectan a la IA incluida.

El modelo propio no empieza a usarse hasta que responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y en **IA** se indica el motivo, por ejemplo: «Tu IA no ha respondido a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con tu modelo propio.

Si una Machine alojada no tiene una IA operativa, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, lo indica en **Te necesita**. **Volver a iniciar sesión** abre la sección Tu IA, y **Usar la IA incluida** reanuda el trabajo con una sola pulsación.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si se cierra tu sesión de ChatGPT, **Te necesita** te lo indica. Durante el horario laboral, tu Machine también te avisa una vez por notificación al móvil, Telegram y correo, según tus ajustes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. Lo mismo ocurre con las sesiones de otros modelos.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea muestra **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo, y nunca mientras hay algo en marcha. Si la línea indica que la renovación no está activa o sigue fallando, tu sesión continúa funcionando y el equipo recibe el aviso.

En una Machine alojada, la sesión de Claude dura aproximadamente un año. Con `claude auth login`, caduca unos cuatro semanas después de iniciar sesión. **Te necesita** te avisa con tres días de antelación y recibes un correo. Cuando caduca, recibes una notificación y, si aún no se había enviado, también ese correo. El trabajo en segundo plano se detiene hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda de inmediato.

Es posible que, de forma predeterminada, un plan personal de ChatGPT o Claude use tus chats para entrenar sus modelos. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente, y **Hecho** oculta la línea.

## Modelo y razonamiento en los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y la Ayuda. Solo verás los modelos y niveles disponibles con tu sesión.

Un mayor nivel de razonamiento ayuda a responder mejor a preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y es el que más consume. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. El cambio se aplica a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para seguir los ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado mantienen su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. La comprobación de mensajes nuevos continúa hasta aproximadamente el 90 % del límite semanal; el resto del trabajo consume alrededor de una séptima parte del límite semanal al día. Si inicias sesión con una cuenta sin límites, como una clave de API, el trabajo nunca se pausa.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si iniciaste sesión en ChatGPT y tu versión de OpenClaw es anterior a 2026.11.10, usa GPT-6.1 Sol, aunque tu modelo principal sea GPT-6.2 Sol: en ese caso, GPT-6.2 no reutiliza sus instrucciones almacenadas en caché y consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats mantienen el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren atención, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de una persona, una factura, una alerta de seguridad o un código de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra una breve notificación cuando el trabajo en segundo plano se ralentiza: al alcanzar aproximadamente el 65 % del límite de 5 horas o el 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** reinicia los límites después de que lo confirmes. × oculta la notificación hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex en tu Machine ha iniciado sesión con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex de tu página de configuración, donde inicias sesión con un código, igual que con ChatGPT.

## Cuando se alcanza un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo espera y después se reanuda donde se quedó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** reinicia los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre tu página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de que hagas la primera revisión, Tareas te lo indica y la primera revisión empieza automáticamente cuando se reinicia el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito con el proveedor. La primera revisión empezará automáticamente en unos minutos. Una clave de API sin límites de uso consultables, como una clave gratuita de Gemini, se considera limitada si el proveedor sigue rechazándola: el trabajo espera media hora entre intentos.

Los límites de las claves gratuitas son demasiado bajos para tu Machine, y esperar no lo soluciona. Cuando una clave gratuita, o una clave de Gemini que no puede completar una prueba breve, alcanza su límite, **Te necesita** indica: «Tu clave de IA alcanza sus límites continuamente, como ocurre con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre la sección Tu IA, y **Usar la IA incluida** cambia de opción con una sola pulsación.

Si se alcanza otro tipo de límite, una Machine alojada que ofrece IA incluida te pregunta: «Se ha alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe de inmediato. También aparece el mismo mensaje en el paso de IA de tu página de configuración.

Tu modelo propio sigue siendo el principal. La IA incluida solo lo sustituye mientras dure el límite, y el panel indica: «Se está usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicia el límite, tu modelo propio vuelve a usarse automáticamente. Cuando se agota el uso mensual de la IA incluida, el trabajo vuelve a esperar, como antes.

Si la IA incluida es tu modelo principal y se agota el uso mensual, el trabajo espera hasta el mes siguiente. En la parte superior del panel se indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». Para continuar antes, cambia a tu modelo propio en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, se usa al alcanzar un límite y el trabajo no se detiene. En la parte superior del panel se indica: «Se ha alcanzado el límite de ChatGPT. Se está usando tu modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en tu página de configuración, en Tu IA, o con **Cambiar inicio de sesión**, en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

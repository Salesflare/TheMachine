---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 192cfa6041a3aa67
---
En **Ajustes**, **Modelo** puedes ver qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En la línea de cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se encarga de todo.

## IA incluida o tu propio modelo

Si tu cuenta alojada lo permite, **IA** te deja elegir entre **Incluida** y **Tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. Tu propio modelo usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has usado este mes y cuándo se reinicia.

Con la IA incluida, se preparan menos tareas por adelantado, a un ritmo que evita agotar el uso mensual.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La IA incluida sigue funcionando hasta que conectes un modelo propio. Cuando se agota el uso mensual de la IA incluida, también aparece **Conecta tu propio modelo**. Si cambias a la IA incluida cuando alcanzas el límite de tu propio plan, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la IA incluida.

Tu propio modelo solo se activa cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no ha respondido a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con tu propio modelo.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, lo indica en **Te necesita**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** permite reanudar el trabajo con una sola pulsación.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si The Machine renueva automáticamente tu inicio de sesión en ChatGPT, la línea muestra **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras hay algo en marcha. Si la línea indica que la renovación no está activa o que sigue fallando, puedes seguir usando tu sesión y el equipo recibe un aviso. Si ChatGPT cierra tu sesión, lo indica en **Te necesita**.

En una Machine alojada, el inicio de sesión en Claude dura aproximadamente un año. Con `claude auth login`, termina aproximadamente cuatro semanas después de iniciar sesión. **Te necesita** te avisa con tres días de antelación y recibirás un correo. Cuando termine, recibirás una notificación y, si aún no se había enviado, ese correo. El trabajo en segundo plano se detiene hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Es posible que, de forma predeterminada, tu plan personal de ChatGPT o Claude use tus chats para entrenar modelos: **Desactivar el entrenamiento con tus datos** abre esa opción en el servicio correspondiente y **Hecho** oculta la línea.

## Modelo y razonamiento en los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y la sección Ayuda. Solo verás los modelos y niveles disponibles con tu inicio de sesión.

Un nivel de razonamiento más alto ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a modelos auxiliares para las preguntas más difíciles y es el que más consume. Una Machine nueva empieza con **Razonamiento bajo**, que ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiar el modelo o el nivel de razonamiento solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores preparados por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar esta información no consume tu plan.

## Deja espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando llegas aproximadamente al 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal; el resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Si inicias sesión con una opción sin límites, como una clave de API, el trabajo nunca se pausa.

El trabajo en segundo plano nunca usa GPT-6 Astra. Si inicias sesión con ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol: en ese caso, GPT-6.2 no reutiliza las instrucciones almacenadas en caché y consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats conservan el modelo que hayas elegido.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra una breve indicación cuando el trabajo en segundo plano empieza a ralentizarse: aproximadamente al llegar al 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios quedan. **Usar un reinicio** reinicia los límites después de que lo confirmes. × oculta la indicación hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando has iniciado sesión en Codex en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esta opción abre el paso de Codex en la página de configuración, donde puedes iniciar sesión con un código, como haces con ChatGPT.

## Cuando se alcanza un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo queda en espera y después continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** reinicia los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de consultar la información por primera vez, Tareas te lo indica y la primera consulta empieza automáticamente cuando se reinicia el límite. Si la cuenta de una clave de API se queda sin créditos, añádelos en el servicio correspondiente; la primera consulta empezará automáticamente en unos minutos. Una clave de API sin límites de uso consultables, como una clave gratuita de Gemini, se considera limitada si el servicio sigue rechazándola: en ese caso, el trabajo espera media hora entre intentos.

Cuando se alcanza el límite, una Machine alojada que ofrece IA incluida te pregunta: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe enseguida. También aparece el mismo aviso en el paso de IA de la página de configuración.

Tu propio modelo sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite, y el panel indica «Usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicia el límite, tu propio modelo vuelve a usarse automáticamente. Si se agota el uso mensual de la IA incluida, el trabajo vuelve a quedar en espera como antes.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o servicio, se activa cuando se alcanza un límite y el trabajo no queda en espera. En la parte superior del panel se indica «Se ha alcanzado el límite de ChatGPT; se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

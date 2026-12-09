---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razonamiento usa y qué parte de los límites de tu plan ha consumido.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: add3e117906dbbbe
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, en ChatGPT. En cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se encarga de todo.

## IA incluida o tu propio modelo

Si tu cuenta alojada lo permite, **IA** te deja elegir entre **Incluida** y **Tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere que inicies sesión y usa modelos más pequeños, suficientes para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. Tu modelo usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia.

Con la IA incluida, se preparan menos tareas por adelantado y se distribuyen para que nunca agoten el límite mensual.

**Tuya** usa la sesión iniciada en ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La IA incluida sigue funcionando hasta que conectes tu propio modelo. Cuando se agota el uso mensual de la IA incluida, también aparece **Conecta tu propio modelo**. Si cambias a la IA incluida después de alcanzar el límite de tu propio plan, el trabajo continúa enseguida: los límites de tu plan no afectan a la IA incluida.

Tu propio modelo solo se hace cargo cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no ha respondido a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con tu propio modelo.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, lo indica en **Te necesita**. **Volver a iniciar sesión** abre la sección Tu IA y **Usar la IA incluida** permite seguir trabajando con un solo toque.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol, que responde más rápido que GPT-6.1 Sol por el mismo precio.

Si The Machine renueva por su cuenta tu sesión de ChatGPT, aparece **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras hay algo en marcha. Si el mensaje indica que la renovación no está activa o sigue fallando, tu sesión iniciada sigue funcionando y el equipo recibe un aviso. Si ChatGPT cierra tu sesión, lo indica en **Te necesita**.

En una Machine alojada, la sesión iniciada en Claude dura alrededor de un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. **Te necesita** te avisa con tres días de antelación y recibes un correo. Cuando termina, recibes una notificación y también un correo si aún no se había enviado. Hasta que vuelvas a iniciar sesión, el trabajo en segundo plano queda en espera. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Puede que, de forma predeterminada, un plan personal de ChatGPT o Claude use tus chats para entrenar sus modelos. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente y **Hecho** oculta el aviso.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y la sección Ayuda. Solo verás los modelos y niveles que ofrece tu sesión iniciada.

Un mayor nivel de razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y es el que más consume. Una Machine nueva empieza con **Razonamiento bajo**, que da buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has consumido y cuándo se reinicia cada límite. Consultar no consume nada de tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa al llegar a aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta llegar a aproximadamente el 90 % del límite semanal. El resto del trabajo usa alrededor de una séptima parte del límite semanal al día. Una sesión iniciada sin límites, como una clave de API, nunca se pausa.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol. En ese caso, GPT-6.2 no reutiliza las instrucciones guardadas en caché y consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats mantienen el modelo que hayas elegido.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT y Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren atención. Así, las comprobaciones consumen menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes escritos por personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un breve aviso cuando el trabajo en segundo plano empieza a ralentizarse: al llegar a aproximadamente el 65 % del límite de 5 horas o al 90 % del límite semanal. El aviso indica cuánto has consumido y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites cuando lo confirmes. × oculta el aviso hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex ha iniciado sesión en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex de tu página de configuración, donde inicias sesión con un código, igual que en ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo queda en espera y luego continúa donde lo dejó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre tu página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de hacer tu primera revisión, Tareas te lo indica y la primera revisión se inicia automáticamente cuando se reinicia el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito en el servicio correspondiente. La primera revisión se inicia automáticamente unos minutos después. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el servicio no deja de rechazarla. En ese caso, el trabajo queda en espera media hora entre intentos.

Cuando una Machine alojada ofrece IA incluida, al alcanzar el límite pregunta: «Has alcanzado el límite de ChatGPT. ¿Quieres seguir con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe enseguida. El mismo aviso aparece en el paso de IA de tu página de configuración.

Tu propio modelo sigue siendo el principal. La IA incluida solo lo sustituye mientras dura el límite y el panel indica: «Usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicie el límite, tu propio modelo vuelve a hacerse cargo automáticamente. Cuando se agota el uso mensual de la IA incluida, el trabajo queda en espera como antes.

Si la IA incluida es tu modelo principal y se agota el uso mensual, el trabajo queda en espera hasta el mes siguiente. La parte superior del panel lo indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». Para continuar antes, cambia a tu propio modelo en Ajustes, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o servicio, se hace cargo cuando se alcanza un límite y el trabajo no queda en espera. En la parte superior del panel aparece: «Se ha alcanzado el límite de ChatGPT. Se está usando tu modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en tu página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

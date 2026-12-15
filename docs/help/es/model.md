---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y cuánto has usado de los límites de tu plan.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c88f881ec6ca5322
---
En **Ajustes**, **Modelo** puedes ver qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectados a tu Machine, son independientes: añadirlas, cambiar de una a otra o quitarlas no afecta a esta configuración. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tuya

Si tu cuenta alojada lo permite, **IA** te deja elegir entre **Incluida** o **Tuya**, y cambiar de opción cuando quieras. La opción incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el día a día: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción tuya usa los modelos más potentes de tu plan. Mientras se usa la opción incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia.

La barra aparece llena cuando queda tan poco del mes que no alcanza para la siguiente solicitud.

Con la opción incluida, se preparan menos tareas por adelantado, a un ritmo que evita agotar el uso mensual.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La opción incluida sigue funcionando hasta que conectes una IA propia. Cuando se agota el uso incluido del mes, también aparece **Conecta tu propio modelo**. Si cambias a la opción incluida después de alcanzar el límite de tu plan, el trabajo puede continuar de inmediato: los límites de tu plan no afectan a la opción incluida.

La IA propia solo empieza a usarse cuando responde a un mensaje de prueba. Si no responde, la opción incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con tu IA.

Si una Machine alojada no tiene una IA funcionando, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, lo indica en **Te necesita**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** reanuda el trabajo con un solo toque.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si se cierra tu sesión de ChatGPT, **Te necesita** te lo indica. Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación en el móvil, Telegram y correo, según tus ajustes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. Lo mismo ocurre con las sesiones de otros modelos.

Si The Machine renueva automáticamente tu sesión de ChatGPT, aparece **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento de poca actividad y nunca mientras haya algo en marcha. Si el mensaje indica que la renovación no se está ejecutando o que sigue fallando, tu sesión continúa funcionando y el equipo recibe un aviso.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. Tres días antes, **Te necesita** te avisa y recibes un correo. Cuando la sesión haya terminado, recibirás una notificación y, si aún no se había enviado, ese correo. El trabajo en segundo plano se detiene hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda de inmediato.

Es posible que un plan personal de ChatGPT o Claude use tus chats para entrenar sus modelos de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta el mensaje.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo verás los modelos y niveles disponibles para la sesión con la que has iniciado sesión.

Un mayor nivel de razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y consume más que cualquier otro nivel. Las nuevas Machines empiezan con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. El cambio se aplica a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado mantienen su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal; el resto del trabajo consume alrededor de una séptima parte del límite semanal al día. Una sesión sin límites, como una clave de API, nunca se pausa.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol: en ese caso, la versión 6.2 no reutiliza las instrucciones almacenadas en caché y consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats mantienen el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de apps que claramente no requieren atención, para que las comprobaciones consuman menos de tu plan. Siguen disponibles en las búsquedas. Siempre se comprueban los mensajes de una persona, una factura, una alerta de seguridad o un código de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un aviso breve cuando el trabajo en segundo plano se ralentiza: aproximadamente al alcanzar el 65 % del límite de 5 horas o el 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** vuelve a iniciar los límites después de que lo confirmes. × oculta el aviso hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando se inicia sesión en Codex con la misma cuenta de ChatGPT que en tu Machine. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex en la página de configuración, donde puedes iniciar sesión con un código, igual que con tu cuenta de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo queda en espera y luego continúa donde se quedó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** vuelve a iniciar los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. Si no, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de la primera revisión, Tareas te lo indica y la primera revisión se inicia automáticamente cuando se reinicia el límite. Si una cuenta de clave de API se queda sin créditos, añade créditos en el proveedor; la primera revisión se inicia automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el proveedor la sigue rechazando: en ese caso, el trabajo espera media hora entre intentos.

Los límites de una clave gratuita son demasiado bajos para tu Machine, y esperar no lo soluciona. Si una clave gratuita, o una clave de Gemini que no supera una prueba breve, alcanza su límite, **Te necesita** muestra «Tu clave de IA alcanza sus límites continuamente, como ocurre con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** cambia de opción con un solo toque.

Si tu proveedor de IA rechaza la clave de API antes de la primera revisión, por ejemplo, porque se ha eliminado, la revisión queda en espera. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Añade una clave nueva o usa otra IA». En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** cambia de opción con un solo toque. Cuando la clave nueva responde a una prueba breve, la primera revisión se inicia automáticamente.

Para otros límites, una Machine alojada que ofrece la IA incluida pregunta una vez alcanzado el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe de inmediato. También aparece el mismo mensaje en el paso de IA de la página de configuración.

Tu modelo propio sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite, y el panel indica «Se está usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicia el límite, tu modelo propio vuelve a usarse automáticamente. Cuando se agota el uso incluido del mes, el trabajo vuelve a quedar en espera como antes.

Cuando la IA incluida es tu modelo principal y se agota el uso del mes, el trabajo queda en espera hasta el mes siguiente. La parte superior del panel lo indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». Para continuar antes, cambia a tu modelo propio en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo en otro plan o proveedor, se activa al alcanzar un límite y el trabajo no se detiene. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, vuelven las pausas.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y cuánto has consumido de los límites de tu plan.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 9cff4d9ebc0e5d1a
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. La línea de cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se ocupa de todo.

Las IA con las que chateas, como Claude o ChatGPT conectada a tu Machine, son independientes: añadir una, cambiar de una a otra o quitarla no afecta a nada de aquí. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tuya

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La tuya usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se restablece.

La barra aparece llena cuando lo que queda del mes no alcanza para la siguiente solicitud.

Con la IA incluida se preparan menos tareas por adelantado, a un ritmo que evita consumir todo el mes.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre Tu IA en tu cuenta, donde puedes iniciar sesión. Hasta que conectes uno propio, la IA incluida seguirá funcionando. Cuando se agote el uso incluido del mes, también aparecerá **Conecta tu propio modelo**. Si cambias a la IA incluida después de alcanzar el límite de tu propio plan, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la IA incluida.

La tuya solo toma el relevo cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** explica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con la tuya.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se completó el inicio de sesión de ChatGPT o Claude, aparece un aviso en la parte superior de **Tareas**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** pone el trabajo en marcha con una sola pulsación.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si termina tu sesión de ChatGPT, **Te necesita** te avisa. Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación en el móvil, Telegram y correo, según tus ajustes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. El mismo aviso se aplica a otras sesiones de modelos.

Si The Machine renueva tu sesión de ChatGPT automáticamente, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo, nunca mientras hay algo en marcha. Si la línea indica que no funciona o que sigue fallando, tu sesión sigue funcionando y el equipo recibe el aviso.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. Tres días antes, **Te necesita** te avisa y recibes un correo. Cuando termine, recibirás una notificación y también ese correo si aún no te había llegado. Hasta que vuelvas a iniciar sesión, el trabajo en segundo plano queda en pausa. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Es posible que un plan personal de ChatGPT o Claude use tus chats para entrenar sus modelos de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para los chats de tareas y la ayuda. Solo verás los modelos y niveles que ofrece tu inicio de sesión.

Cuando salga una versión más reciente de un modelo que ya está en tu lista, tu Machine puede añadirla al selector. Lo comprueba a diario y después de una actualización o de iniciar sesión. El modelo que tienes seleccionado sigue seleccionado y los modelos que quites no vuelven a aparecer. La IA incluida mantiene sus propios modelos.

Un mayor razonamiento permite responder mejor a las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y consume más que cualquier otro nivel. Las nuevas Machine empiezan con **Razonamiento bajo**: buenos resultados con mucho menos consumo de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para seguir la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado mantienen su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has consumido y cuándo se restablece cada límite. Consultar no consume nada de tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta alcanzar aproximadamente el 90 % del límite semanal; el resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Si has iniciado sesión con una cuenta sin límites, como una clave de API, el trabajo nunca se pausa.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente de tu lista que cumpla los requisitos y sea del mismo proveedor. Si la lista no tiene ningún modelo Sol, tu Machine añade uno cuando encuentra un modelo que cumple los requisitos. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano sigue usando tu modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats conservan el modelo que elegiste.

Si has iniciado sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol cuando está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones guardadas en la caché, por lo que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren atención, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de una persona, una factura, una alerta de seguridad o un código de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra una línea breve cuando el trabajo en segundo plano se ralentiza: al alcanzar aproximadamente el 65 % del límite de 5 horas o el 90 % del límite semanal. Indica cuánto has consumido y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta la línea hasta que se restablezca ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex en tu Machine ha iniciado sesión con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex de la página de configuración, donde inicias sesión con un código, igual que con tu sesión de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo queda en espera y luego se reanuda donde lo dejó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** restablece los límites. Si tienes una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de la primera revisión, Tareas te lo indica y la primera revisión se inicia automáticamente cuando se restablece el límite. Si una cuenta con clave de API se queda sin créditos, añade créditos con tu proveedor; la primera revisión se inicia automáticamente unos minutos después. Si no se pueden consultar los límites de uso de una clave de API, como una clave gratuita de Gemini, se considera que tiene un límite cuando el proveedor la rechaza repetidamente: entonces el trabajo espera media hora entre cada intento.

Los límites de una clave gratuita son demasiado bajos para tu Machine, y esperar no lo soluciona. Cuando una clave gratuita, o una clave de Gemini que no puede completar una prueba breve, alcanza su límite, **Te necesita** muestra «Tu clave de IA alcanza sus límites continuamente, como suele ocurrir con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** permite cambiar con una sola pulsación.

Si tu proveedor de IA no responde a tiempo a la prueba breve o OpenClaw sigue iniciándose, Tareas muestra «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si tu proveedor de IA rechaza tu clave de API o la facturación antes de la primera revisión, por ejemplo, porque se ha eliminado la clave, la revisión queda en espera. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Comprueba los créditos, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** permite cambiar con una sola pulsación. Cuando la clave nueva responda a una prueba breve, la primera revisión se inicia automáticamente.

Con otros límites, una Machine alojada que ofrezca IA incluida te pregunta al alcanzar el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se restablezca?». **Usar la IA incluida** permite que el trabajo continúe enseguida. La misma línea aparece en el paso de IA de la página de configuración.

Tu propio modelo sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite, y el panel indica «Se está usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Después del restablecimiento, tu modelo vuelve a tomar el relevo automáticamente. Cuando se agota el uso incluido del mes, el límite vuelve a dejar el trabajo en espera como antes.

Cuando la IA incluida es tu modelo principal y se agota el uso del mes, el trabajo queda en espera hasta el mes siguiente. En la parte superior del panel aparece un aviso, como «Se ha alcanzado el límite de uso de la IA incluida. Se restablece el 1 de enero». Cambia a tu propio modelo en **Ajustes**, **Modelo** para continuar antes.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, toma el relevo cuando se alcanza un límite y el trabajo no queda en espera. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está sobrecargado o deja de responder por un momento, la tarea continúa con un modelo alternativo que funcione y que hayas configurado, aunque ya haya empezado a usar herramientas. Si no hay ningún modelo alternativo que funcione, espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen empezando con tu modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

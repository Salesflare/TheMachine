---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y cuánto ha usado de los límites de tu plan.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 348eef000b7ea857
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen tu trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un mismo modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectada a tu Machine, son independientes. Añadirlas, cambiar de una a otra o quitarlas no cambia nada aquí. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tuya

Si tu cuenta alojada lo ofrece, **IA** te permite elegir **Incluida** o **Tuya** y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el día a día: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La tuya usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se restablece el límite.

La barra aparece llena cuando lo que queda del mes no basta para la siguiente solicitud.

Con la IA incluida, se preparan menos tareas por adelantado y se distribuyen para que nunca se agote el uso del mes.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. Hasta que conectes uno propio, la IA incluida sigue funcionando. Cuando se agota el uso incluido del mes, también aparece **Conecta tu propio modelo**. Si cambias a la IA incluida después de alcanzar el límite de tu plan, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la IA incluida.

La tuya solo toma el relevo cuando responde a un mensaje de prueba. Si no lo hace, la IA incluida sigue funcionando y **IA** explica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con la tuya.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se terminó de iniciar sesión en ChatGPT o Claude, lo indica en la parte superior de **Tareas**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** pone el trabajo en marcha con un solo toque.

En una Machine alojada con una sesión de ChatGPT iniciada, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si termina tu sesión de ChatGPT, **Te necesita** te avisa. Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación al móvil, Telegram y correo, según tus ajustes. Si sigues sin iniciar sesión tres días después, recibirás otro correo con el número de mensajes pendientes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones de otros modelos.

Si The Machine renueva tu sesión de ChatGPT por su cuenta, en la línea aparece **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras haya algo en marcha. Si la línea indica que no funciona o que sigue fallando, tu sesión continúa activa y el equipo se entera.

En una Machine alojada, una sesión de Claude dura alrededor de un año. Con `claude auth login`, termina unas cuatro semanas después de iniciar sesión. **Te necesita** te avisa con tres días de antelación y recibirás un correo. Cuando termine, recibirás una notificación y ese correo, si aún no lo habías recibido. El trabajo en segundo plano espera hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Un plan personal de ChatGPT o Claude puede usar tus chats para entrenar sus modelos de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Directamente en ChatGPT

En un ordenador propio, tu Machine puede ofrecer **Continuar con ChatGPT** en **Ajustes**, **Modelo** (desactivado por ahora, `chatgpt_own_sign_in` en config.json). Lo que pidas se envía directamente a ChatGPT, así que las respuestas llegan antes: respuestas, preguntas en Buscar y Ayuda, y cambios en un borrador. Como siempre, cuenta para tu plan de ChatGPT.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. Una pregunta de alguien de tu familia nunca usa esta sesión.

Inicia sesión con un navegador en el ordenador donde funciona tu Machine. Lo harás en la página de ChatGPT y tu Machine guardará la sesión solo en ese ordenador.

Cuando hayas iniciado sesión, **También para el trabajo que hace por su cuenta** es una segunda opción, desactivada hasta que la actives: revisiones, informes y borradores que prepara. Estos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver qué han usado tus aplicaciones y establecer un límite para cada una. Si aparece **Límite de uso alcanzado**, esas respuestas esperan hasta que ChatGPT vuelva a tener capacidad.

**Cerrar sesión** la cierra en ChatGPT y en tu ordenador. Tu otra sesión de ChatGPT no cambia.

## Modelo y razonamiento en los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo verás los modelos y niveles que ofrece tu sesión.

Cuando sale una versión nueva de un modelo que ya está en tu lista, tu Machine puede añadirla al selector. Lo comprueba a diario y después de una actualización o de iniciar sesión. El modelo que tienes seleccionado no cambia, y los modelos que quites seguirán fuera de la lista. La IA incluida conserva sus propios modelos.

Un mayor nivel de razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a modelos auxiliares para las preguntas más difíciles y es el que más consume. Una Machine nueva empieza con **Razonamiento bajo**: buenos resultados con mucho menos consumo del plan. El cambio se aplica a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento que aparece debajo del cuadro de mensaje. Elige de nuevo la opción de Ajustes para seguir lo indicado en Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado mantienen su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de cinco horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se restablece cada límite. Consultar no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de cinco horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal. El resto del trabajo usa aproximadamente una séptima parte del límite semanal cada día. Una sesión sin límites, como una clave de API, nunca se pausa.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente de tu lista que cumpla los requisitos y sea del mismo proveedor. Si no hay ningún Sol en la lista, tu Machine añade uno cuando encuentra un modelo que cumple los requisitos. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano sigue usando tu modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats conservan el modelo que elegiste.

Si has iniciado sesión en ChatGPT y usas una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en vez de GPT-6.2 Sol cuando está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones almacenadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta boletines, promociones y avisos de aplicaciones que claramente no requieren atención. Así, las comprobaciones consumen menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión siempre se comprueban.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un aviso breve cuando el trabajo en segundo plano se ralentiza: al llegar a aproximadamente el 65 % del límite de cinco horas o al 90 % del límite semanal. El aviso indica cuánto has usado y cuántos reinicios quedan. **Usar un reinicio** vuelve a poner los límites a cero después de que lo confirmes. × oculta el aviso hasta que se restablezca ese límite. Si no tienes reinicios, no aparece ningún aviso.

En una Machine alojada, tu Machine puede ver y usar los reinicios cuando hayas iniciado sesión en Codex en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, en Tareas y Ajustes aparece **Activar reinicios**. Abre el paso de Codex en la página de configuración, donde inicias sesión con un código, como en ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo espera y luego continúa donde lo dejó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** vuelve a poner los límites a cero. Si tienes una Machine alojada y no has iniciado sesión en Codex, **Activar reinicios** abre la página de configuración. De lo contrario, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de que consultes por primera vez, Tareas te lo indica y la primera consulta se inicia automáticamente cuando se restablece el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito con el proveedor. La primera consulta se iniciará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada cuando el proveedor la rechaza repetidamente: el trabajo espera media hora entre cada intento.

Los límites de las claves del nivel gratuito son demasiado bajos para tu Machine, y esperar no lo soluciona. Si una clave del nivel gratuito, o una clave de Gemini que no puede superar una prueba breve, alcanza su límite, **Te necesita** muestra «Tu clave de IA alcanza sus límites continuamente, como suele ocurrir con las claves del nivel gratuito». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** permite cambiar con un solo toque.

Si tu IA no responde a tiempo a la prueba breve o OpenClaw todavía se está iniciando, Tareas muestra «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si tu proveedor de IA rechaza tu clave de API o la facturación antes de tu primera consulta, por ejemplo, porque se ha eliminado la clave, la consulta queda en espera. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** permite cambiar con un solo toque. Cuando la clave nueva responda a una prueba breve, la primera consulta se iniciará automáticamente.

Para otros límites, una Machine alojada que ofrece IA incluida pregunta una vez que se alcanza el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres seguir con la IA incluida hasta que se restablezca?». **Usar la IA incluida** permite que el trabajo continúe enseguida. El mismo mensaje aparece en el paso de IA de la página de configuración.

Tu modelo sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite, y el panel muestra «Se está usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Cuando se restablezca, tu modelo volverá a tomar el relevo automáticamente. Cuando se agote el uso incluido del mes, se volverá a esperar como antes.

Cuando la IA incluida es tu modelo principal y se agota el uso del mes, el trabajo espera hasta el mes siguiente. En la parte superior del panel se indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se restablece el 1 de enero». Para continuar antes, cambia a tu modelo en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo con otro plan o proveedor, toma el relevo cuando se alcanza un límite y no hay que esperar. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, vuelven las pausas.

Si el servicio de IA de una tarea está sobrecargado o deja de responder por un momento, la tarea continúa con un modelo alternativo que hayas configurado y que funcione, aunque ya haya empezado a usar herramientas. Si no hay ningún modelo alternativo que funcione, la tarea espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen iniciándose con el modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión**, en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

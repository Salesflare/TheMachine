---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y cuánto ha consumido de los límites de tu plan.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: a7f5958c8b2930d4
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen tu trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. La línea de cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectadas a tu Machine, son independientes: añadir una, cambiar de IA o quitar una no afecta a nada de aquí. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tuya

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya** y cambiar de opción cuando quieras. La opción incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción tuya usa los modelos más potentes de tu plan. Mientras funciona la opción incluida, una barra muestra cuánto has usado este mes y cuándo se restablece.

La barra aparece llena cuando lo que queda de mes no alcanza para la siguiente solicitud.

Con la opción incluida se preparan menos tareas por adelantado, a un ritmo que evita consumir todo el uso del mes.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. Hasta que conectes una IA propia, la opción incluida seguirá funcionando. Cuando se agote el uso incluido del mes, también aparecerá **Conecta tu propio modelo**. Si cambias a la opción incluida después de alcanzar el límite de tu propio plan, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la opción incluida.

La opción tuya solo se activa cuando responde a un mensaje de prueba. Si no responde, la opción incluida sigue funcionando y **IA** explica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Has alcanzado el límite de uso de tu IA». **Reintentar** vuelve a probar con tu IA.

Si una Machine alojada no tiene ninguna IA que funcione, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, aparecerá un aviso en la parte superior de **Tareas**. **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** reanuda el trabajo con una sola pulsación.

En una Machine alojada con una sesión de ChatGPT iniciada, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si caduca tu sesión de ChatGPT, **Te necesita** te avisa. Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación en el móvil, Telegram y correo, según tus ajustes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones iniciadas en otros modelos.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea muestra **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo, nunca mientras se está ejecutando algo. Si la línea indica que no funciona o que sigue fallando, tu sesión continúa activa y el equipo se entera.

En una Machine alojada, la sesión de Claude dura aproximadamente un año. Con `claude auth login`, caduca unas cuatro semanas después de iniciar sesión. **Te necesita** te avisa con tres días de antelación y recibirás un correo. Cuando caduque, recibirás una notificación y también ese correo, si aún no se había enviado. El trabajo en segundo plano se queda en pausa hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Es posible que los planes personales de ChatGPT o Claude usen tus chats para entrenar sus modelos de forma predeterminada. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Directamente en ChatGPT

En un ordenador propio, tu Machine puede ofrecer **Continuar con ChatGPT** en **Ajustes**, **Modelo** (desactivado por ahora, `chatgpt_own_sign_in` en config.json). Lo que pidas irá directamente a ChatGPT, así que recibirás respuestas antes: respuestas, preguntas en Buscar y Ayuda, y cambios en un borrador. Como siempre, cuenta para el uso de tu plan de ChatGPT.

Inicia sesión con un navegador en el ordenador donde funciona tu Machine. Lo harás en la página de ChatGPT y tu Machine guardará la sesión solo en ese ordenador.

Cuando hayas iniciado sesión, **También para el trabajo que hace por su cuenta** aparecerá como segunda opción, desactivada hasta que la actives. Se aplica a las revisiones, los informes y los borradores que prepara.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver cuánto han usado tus aplicaciones y establecer un límite para cada una. Cuando aparezca **Límite de uso alcanzado**, las respuestas quedarán en espera hasta que ChatGPT vuelva a tener capacidad.

**Cerrar sesión** la cierra en ChatGPT y en tu ordenador. La sesión que tengas iniciada en otros dispositivos no cambia.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y para Ayuda. Solo verás los modelos y niveles que permita tu sesión.

Cuando salga una versión más reciente de un modelo que ya esté en tu lista, tu Machine puede añadirla al selector. Lo comprueba a diario y después de cada actualización o inicio de sesión. Se mantiene seleccionado el modelo que estés usando, y los modelos que quites no vuelven a aparecer. La IA incluida conserva sus propios modelos.

Un mayor nivel de razonamiento ayuda a responder mejor a las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y consume más que los demás niveles. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. El cambio se aplica a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para seguir usando los ajustes.

Las comprobaciones, tu perfil y los borradores preparados por adelantado tienen su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de los planes de ChatGPT o Claude, verás cuánto has usado y cuándo se restablece cada uno. Consultar no consume el uso de tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal; el resto del trabajo consume alrededor de una séptima parte del límite semanal al día. Las sesiones sin límites, como las que usan una clave de API, nunca se pausan.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente que cumpla los requisitos de tu lista y sea del mismo proveedor. Si no hay ningún modelo Sol en la lista, tu Machine añade uno cuando encuentra un modelo que cumple los requisitos. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano sigue usando el modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats conservan el modelo que hayas elegido.

Si has iniciado sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol cuando está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones guardadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT y Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si aún tienes reinicios disponibles en tu plan de ChatGPT, Tareas muestra un aviso breve cuando el trabajo en segundo plano empieza a ralentizarse: aproximadamente al alcanzar el 65 % del límite de 5 horas o el 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta el aviso hasta que se restablezca ese límite. Si no tienes reinicios, no aparecerá nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando has iniciado sesión en Codex en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Abre el paso de Codex en la página de configuración, donde puedes iniciar sesión con un código, igual que con tu sesión de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo se queda en espera y luego continúa donde se quedó. No se pierde nada. Si tienes reinicios en tu plan de ChatGPT, **Usar un reinicio** restablece los límites. En una Machine alojada sin una sesión de Codex iniciada, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de la primera revisión, Tareas te lo indica y la primera revisión empieza automáticamente cuando se restablece el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito con tu proveedor. La primera revisión empezará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el proveedor la sigue rechazando. En ese caso, el trabajo espera media hora entre intentos.

Los límites de las claves gratuitas son demasiado bajos para tu Machine, y esperar no lo soluciona. Si una clave gratuita o una clave de Gemini que no puede completar una prueba breve alcanza su límite, **Te necesita** indica: «Tu clave de IA sigue alcanzando sus límites, como ocurre con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** cambia de opción con una sola pulsación.

Si tu IA no responde a la prueba breve a tiempo o OpenClaw aún se está iniciando, Tareas muestra: «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repetirá automáticamente.

Si tu proveedor de IA rechaza tu clave de API o la facturación antes de la primera revisión, por ejemplo, porque se ha eliminado la clave, la revisión se queda en espera. **Te necesita** indica: «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** cambia de opción con una sola pulsación. Cuando la clave nueva responda a una prueba breve, la primera revisión empezará automáticamente.

Para otros límites, una Machine alojada que ofrezca IA incluida te preguntará cuando se alcance el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se restablezca?». **Usar la IA incluida** permite que el trabajo continúe enseguida. El mismo aviso aparece en el paso de IA de la página de configuración.

Tu modelo sigue siendo el principal. La IA incluida solo lo sustituye mientras dure el límite y el panel indica: «Se está usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Cuando se restablezca, tu propio modelo volverá a activarse automáticamente. Cuando se agote el uso incluido del mes, el límite volverá a dejar el trabajo en espera.

Si la IA incluida es tu modelo principal y se agota el uso del mes, el trabajo se queda en espera hasta el mes siguiente y en la parte superior del panel aparecerá un aviso, como «Se ha alcanzado el límite de uso de la IA incluida. Se restablece el 1 de enero». Para continuar antes, cambia a tu propio modelo en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, se activa cuando se alcanza un límite y el trabajo no se queda en espera. En la parte superior del panel aparecerá: «Se ha alcanzado el límite de ChatGPT, se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está saturado o deja de responder brevemente, la tarea continúa con un modelo alternativo que funcione y que hayas configurado, aunque ya haya empezado a usar herramientas. Si no hay ningún modelo alternativo que funcione, la tarea se queda en espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen empezando con el modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, puedes cambiarlo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3207943318029064
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. La línea de cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** cuando un solo modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectadas a tu Machine, son independientes. Añadirlas, cambiarlas o quitarlas no afecta a esto. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tu propia IA

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya**, y cambiar de opción cuando quieras. La opción incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción tuya usa los modelos más potentes de tu plan. Mientras se usa la opción incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia.

La barra aparece llena cuando lo que queda del mes no alcanza para la siguiente solicitud.

Con la opción incluida se preparan menos tareas por adelantado, a un ritmo que evita agotar el uso mensual.

**Tuya** usa la sesión de ChatGPT, Claude u otra IA que hayas iniciado. **Conecta tu propio modelo** abre Tu IA en tu cuenta, donde puedes iniciar sesión. Hasta que conectes una IA propia, la opción incluida seguirá funcionando. Cuando se agote el uso incluido del mes, también aparecerá **Conecta tu propio modelo**. Si cambias a la opción incluida después de alcanzar el límite de tu plan, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la opción incluida.

La opción tuya solo se activa cuando responde a un mensaje de prueba. Si no responde, la opción incluida sigue funcionando y **IA** explica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con tu IA.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se completó el inicio de sesión de ChatGPT o Claude, lo indica en **Te necesita**. **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** reanuda el trabajo con un solo clic.

En una Machine alojada con una sesión de ChatGPT iniciada, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si caduca tu sesión de ChatGPT, **Te necesita** te lo indica. Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación en el móvil, Telegram y correo, según tus ajustes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones de otros modelos.

Cuando The Machine renueva por su cuenta tu sesión de ChatGPT, la línea muestra **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras se está ejecutando algo. Si la línea indica que no funciona o que sigue fallando, tu sesión sigue funcionando y el equipo recibe el aviso.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, caduca unas cuatro semanas después de iniciar sesión. **Te necesita** te avisa con tres días de antelación y recibes un correo. Cuando caduca, recibes una notificación y también ese correo si aún no se había enviado. El trabajo en segundo plano queda en pausa hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Es posible que un plan personal de ChatGPT o Claude use tus chats para entrenar modelos de forma predeterminada. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo verás los modelos y niveles que ofrece la sesión que hayas iniciado.

Cuando salga una versión más reciente de un modelo que ya tengas en la lista, tu Machine puede añadirla al selector. Lo comprueba a diario y después de una actualización o de iniciar sesión. El modelo que tengas seleccionado seguirá seleccionado, y los modelos que quites seguirán fuera de la lista. La IA incluida mantiene sus propios modelos.

Un mayor razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a modelos auxiliares para las preguntas más difíciles y consume más que las demás opciones. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro del mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar no consume el uso de tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal. El resto del trabajo consume alrededor de una séptima parte del uso semanal al día. Una sesión sin límites, como una clave de API, nunca se pausa.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente de tu lista que cumpla los requisitos y sea del mismo proveedor. Si la lista no tiene ningún modelo Sol, tu Machine añade uno cuando encuentra uno que cumple los requisitos. Hasta entonces, o si quitas el único modelo Sol, el trabajo en segundo plano sigue usando el modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats mantienen el modelo que hayas elegido.

Si has iniciado sesión con ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, cuando sea posible, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones guardadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción. Así, las comprobaciones consumen menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de una persona, una factura, una alerta de seguridad o un código de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un mensaje breve cuando el trabajo en segundo plano empieza a ralentizarse: al llegar a aproximadamente el 65 % del límite de 5 horas o al 90 % del límite semanal. El mensaje indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** reinicia los límites después de que lo confirmes. × oculta el mensaje hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece ningún mensaje.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando has iniciado sesión en Codex en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esta opción abre el paso de Codex en la página de configuración, donde puedes iniciar sesión con un código, como haces con ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo queda en pausa y luego continúa donde se quedó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** reinicia los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de que mires por primera vez, Tareas te lo indica y la primera revisión se inicia automáticamente cuando se reinicia el límite. Si una cuenta con clave de API se queda sin crédito, añade crédito con tu proveedor. La primera revisión se iniciará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada cuando el proveedor la rechaza continuamente. En ese caso, el trabajo espera media hora entre intentos.

Los límites de una clave gratuita son demasiado bajos para tu Machine, y esperar no lo soluciona. Cuando una clave gratuita, o una clave de Gemini que no puede completar una prueba breve, alcanza su límite, **Te necesita** muestra «Tu clave de IA alcanza continuamente sus límites, como ocurre con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** cambia de opción con un solo clic.

Si tu proveedor de IA rechaza tu clave de API antes de la primera revisión, por ejemplo, porque se ha eliminado, la revisión queda en pausa. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Añade una clave nueva o usa otra IA». En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva. **Usar la IA incluida** cambia de opción con un solo clic. Cuando la clave nueva responde a una prueba breve, la primera revisión se inicia automáticamente.

Para otros límites, una Machine alojada que ofrezca la IA incluida te pregunta una vez alcanzado el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres seguir con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe enseguida. El mismo mensaje aparece en el paso de IA de la página de configuración.

Tu modelo sigue siendo el principal. La IA incluida solo lo sustituye mientras dure el límite, y el panel indica «Usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicie el límite, tu modelo volverá a activarse automáticamente. Cuando se agote el uso incluido del mes, se aplicará el mismo límite de antes.

Si la IA incluida es tu modelo principal y se agota el uso del mes, el trabajo queda en pausa hasta el mes siguiente. La parte superior del panel lo indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». Para continuar antes, cambia a tu modelo en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, este se activa al alcanzar un límite y el trabajo no se pone en pausa. La parte superior del panel indica «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a ponerse en pausa.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

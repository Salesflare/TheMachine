---
title: Modelo
area: settings
summary: Qué modelo de IA te responde, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: de5e77a04b52f393
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectado a tu Machine, son independientes. Añadirlas, cambiar de una a otra o eliminarlas no afecta a esto. Consulta [Cambiar de IA o añadir una](ai-connections.md#switch-or-add-an-ai).

## IA incluida o la tuya

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La tuya usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia el límite.

La barra se muestra llena cuando queda tan poco del límite mensual que no alcanza para la siguiente solicitud.

Con la IA incluida se preparan menos tareas por adelantado, a un ritmo que evita agotar el límite mensual.

**Tuya** usa la sesión iniciada de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La IA incluida sigue funcionando hasta que conectes una propia. Cuando se agota el límite mensual de la IA incluida, también aparece **Conecta tu propio modelo**. Si cambias a la IA incluida después de alcanzar el límite de tu plan, el trabajo puede continuar de inmediato: los límites de tu plan no afectan a la IA incluida.

Tu modelo solo pasa a usarse cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** explica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con tu modelo.

Si una Machine alojada no tiene una IA operativa, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, lo indica en **Te necesita**. **Volver a iniciar sesión** abre la sección Tu IA y **Usar la IA incluida** permite reanudar el trabajo con un solo toque.

En una Machine alojada con una sesión iniciada de ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si caduca tu sesión de ChatGPT, **Te necesita** te lo indica. Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación en el móvil, Telegram y correo, según tus ajustes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. Lo mismo ocurre con las sesiones iniciadas de otros modelos.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento de poca actividad y nunca mientras hay algo en marcha. Si la línea indica que no funciona o que sigue dando error, tu sesión iniciada sigue funcionando y el equipo recibe un aviso.

En una Machine alojada, una sesión iniciada de Claude dura aproximadamente un año. Con `claude auth login`, caduca unas cuatro semanas después de iniciar sesión. Tres días antes, **Te necesita** te lo indica y recibes un correo. Cuando caduque, recibirás una notificación y ese correo si todavía no lo habías recibido. El trabajo en segundo plano se queda en pausa hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda de inmediato.

Es posible que, de forma predeterminada, un plan personal de ChatGPT o Claude use tus chats para entrenar modelos. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo verás los modelos y niveles que ofrece tu sesión iniciada.

Cuando aparece una versión más reciente de un modelo que ya está en tu lista, tu Machine puede añadirla al selector. Lo comprueba a diario y después de una actualización o de iniciar sesión. El modelo que estés usando sigue seleccionado y los modelos que elimines siguen eliminados. La IA incluida tiene sus propios modelos.

Cuanto más razona, mejor responde a las preguntas difíciles, pero también tarda más y consume más de tu plan. **Razonamiento ultra** usa modelos auxiliares para las preguntas más difíciles y consume más que cualquier otro nivel. Una Machine nueva empieza con **Razonamiento bajo**, que ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiar el modelo o el nivel de razonamiento de un solo chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para seguir la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta cerca del 90 % del límite semanal. El resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Una sesión iniciada sin límites, como una clave de API, nunca se pausa.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente que cumpla los requisitos de tu lista y sea del mismo proveedor. Si no hay ningún Sol en la lista, tu Machine añade uno cuando encuentra un modelo que cumple los requisitos. Hasta entonces, o si eliminas el único Sol, el trabajo en segundo plano sigue usando el modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats siguen usando el modelo que hayas elegido.

Si iniciaste sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol cuando está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones almacenadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño, GPT-6 Luna con ChatGPT o Haiku con Claude, aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción. Así las comprobaciones consumen menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Los mensajes de personas, las facturas, las alertas de seguridad y los códigos para iniciar sesión siempre se comprueban.

## Antes de alcanzar un límite

Si aún te quedan reinicios en tu plan de ChatGPT, Tareas muestra un breve aviso cuando el trabajo en segundo plano empieza a ralentizarse: al llegar aproximadamente al 65 % del límite de 5 horas o al 90 % del límite semanal. El aviso indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** vuelve a iniciar los límites después de que lo confirmes. × oculta el aviso hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece ningún aviso.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex está conectado en tu Machine a la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esta opción abre el paso de Codex en la página de configuración, donde inicias sesión con un código, igual que con tu sesión de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo espera y luego continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** vuelve a iniciar los límites. Si tienes una Machine alojada sin Codex conectado, **Activar reinicios** abre la página de configuración. Si no, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de que hagas la primera comprobación, Tareas te lo indica y la primera comprobación se inicia automáticamente cuando se reinicia el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito en el proveedor. La primera comprobación se iniciará automáticamente en unos minutos. Una clave de API sin límites de uso consultables, como una clave gratuita de Gemini, se considera limitada si el proveedor sigue rechazándola. En ese caso, el trabajo espera media hora entre cada intento.

Los límites de una clave gratuita son demasiado bajos para tu Machine, y esperar no lo soluciona. Cuando una clave gratuita o una clave de Gemini que no supera una prueba breve alcanza su límite, **Te necesita** muestra «Tu clave de IA alcanza constantemente sus límites, como ocurre con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre la sección Tu IA y **Usar la IA incluida** permite cambiar con un solo toque.

Si tu IA no responde a tiempo a una prueba breve o OpenClaw todavía se está iniciando, Tareas muestra «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si tu proveedor de IA rechaza tu clave de API o la facturación antes de que hagas la primera comprobación, por ejemplo, porque se ha eliminado la clave, la primera comprobación espera. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre la sección Tu IA, donde puedes pegar una clave nueva. **Usar la IA incluida** permite cambiar con un solo toque. Cuando la clave nueva responde a una prueba breve, la primera comprobación se inicia automáticamente.

Para otros límites, una Machine alojada que ofrece IA incluida pregunta al alcanzarlos: «Has alcanzado el límite de ChatGPT. ¿Quieres seguir con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite reanudar el trabajo de inmediato. El mismo aviso aparece en el paso de IA de la página de configuración.

Tu modelo sigue siendo el principal. La IA incluida solo lo sustituye mientras dure el límite, y el panel muestra «Se está usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Después del reinicio, tu modelo vuelve a usarse automáticamente. Cuando se agota el uso mensual de la IA incluida, el trabajo vuelve a esperar como antes.

Si la IA incluida es tu modelo principal y se agota el uso mensual, el trabajo espera hasta el mes siguiente y la parte superior del panel lo indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». Para continuar antes, cambia a tu propio modelo en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, este se activa cuando se alcanza un límite y el trabajo no se queda esperando. En la parte superior del panel se muestra «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, vuelven las pausas.

Si el servicio de IA de una tarea está sobrecargado o deja de responder durante un rato, la tarea continúa con un modelo alternativo que hayas configurado y que funcione, aunque ya haya empezado a usar herramientas. Si no hay ningún modelo alternativo que funcione, la tarea espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen empezando con el modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión**, en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha consumido.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8eaef1e8ef13437c
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En la línea de cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectado a tu Machine, son independientes: añadirlas, cambiar de una a otra o quitarlas no afecta a nada de aquí. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tuya

Si tu cuenta alojada lo permite, **IA** te deja elegir entre **Incluida** y **Tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La tuya usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se restablece.

La barra aparece llena cuando queda tan poco de mes que no alcanza para la siguiente solicitud.

Con la IA incluida, se preparan menos tareas por adelantado y se distribuyen para que no se agote el uso mensual.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. Hasta que conectes una IA propia, **IA** lo indica y la IA incluida sigue funcionando. Cuando se agota el uso incluido del mes y aún no tienes una IA propia, también aparece **Conecta tu propio modelo**.

Si cambias a la IA incluida después de alcanzar el límite de tu plan, el trabajo puede continuar de inmediato: los límites de tu plan no afectan a la IA incluida.

Tu modelo propio solo empieza a usarse cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con tu modelo.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se completó el inicio de sesión de ChatGPT o Claude, aparece un aviso en la parte superior de **Tareas**: **Volver a iniciar sesión** abre la sección Tu IA y **Usar la IA incluida** pone el trabajo en marcha con una sola pulsación.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si se cierra tu sesión de ChatGPT, **Te necesita** te avisa. Durante el horario laboral, tu Machine también te lo notifica una vez por teléfono, Telegram y correo, según tus ajustes. ¿Sigues sin haber iniciado sesión tres días después? Recibirás otro correo con la cantidad de mensajes pendientes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones de otros modelos.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras se ejecuta algo. Si la línea indica que no funciona o que sigue fallando, podrás seguir usando tu sesión y el equipo se enterará.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. Tres días antes, **Te necesita** te avisa y recibes un correo. Cuando termine, recibirás una notificación y ese correo si todavía no lo habías recibido. El trabajo en segundo plano se detiene hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda de inmediato.

Es posible que un plan personal de ChatGPT o Claude use tus chats para entrenar sus modelos de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Directo a ChatGPT

En un ordenador propio, tu Machine puede ofrecer **Continuar con ChatGPT** en **Ajustes**, **Modelo** (desactivado por ahora, `chatgpt_own_sign_in` en config.json). Lo que escribas se envía directamente a ChatGPT para que recibas respuestas antes: respuestas, preguntas en Buscar y Ayuda, y cambios en un borrador. Como hasta ahora, cuenta para tu plan de ChatGPT.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. Las preguntas de alguien de tu familia no usan esta sesión.

El inicio de sesión se hace en la página de ChatGPT. En la app de The Machine, en tu móvil o en tu ordenador, y en el ordenador donde se ejecuta tu Machine, la sesión se inicia automáticamente al volver. En otro navegador, tienes que copiar una dirección al final: después de confirmar, aparece una página que no se abre. Copia su dirección y pégala en **Ajustes**, **Modelo**.

Tu Machine guarda la sesión solo en su propio ordenador. Cuando hayas iniciado sesión, podrás verla y cerrar sesión desde cualquier dispositivo.

Para usar un plan ChatGPT Business, primero hay que cambiar un ajuste: un administrador global debe abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) y establecer **Use ChatGPT plan** en **Allowed**. Hasta entonces, ChatGPT indica que tu organización restringe el acceso. ¿No eres administrador? **Copia una nota para ellos** incluye el texto que puedes enviar. Después, vuelve a pulsar **Continuar con ChatGPT**.

Cuando hayas iniciado sesión, **También para el trabajo que hace por su cuenta** es una segunda opción, desactivada hasta que la actives: se aplica a las revisiones, los informes y los borradores que prepara. Esos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver cuánto han usado tus apps y establecer un límite para cada una. Cuando aparece **Límite de uso alcanzado**, las respuestas esperan hasta que ChatGPT vuelva a tener margen.

**Cerrar sesión** la cierra allí y en tu ordenador. La sesión de ChatGPT que tengas en otros sitios no cambia.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para los chats de tareas y Ayuda. Solo verás los modelos y niveles que ofrece tu inicio de sesión.

Cuando salga una versión más reciente de un modelo que ya esté en tu lista, tu Machine puede añadirla al selector. La comprueba a diario, y también después de una actualización o de iniciar sesión. Se mantiene seleccionado el modelo actual y los modelos que quites siguen eliminados. La IA incluida conserva sus propios modelos.

Un razonamiento más profundo responde mejor a preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y consume más que los demás niveles. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. El cambio se aplica a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento que aparece debajo del cuadro de mensaje. Elige de nuevo la opción de Ajustes para que se apliquen los ajustes.

Las comprobaciones, tu perfil y los borradores preparados por adelantado conservan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se restablece cada uno. Consultar no consume tu plan.

## Margen para tus propios chats

El trabajo en segundo plano deja margen para tus propios chats. Se pausa al llegar a aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal. El resto del trabajo usa alrededor de una séptima parte del límite semanal cada día. Si inicias sesión con una cuenta sin límites, como una clave de API, el trabajo nunca se pausa.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol compatible más reciente de tu lista del mismo proveedor. Si la lista no incluye ningún Sol, tu Machine añade uno cuando encuentra un modelo compatible. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano sigue usando tu modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats conservan el modelo que hayas elegido.

Si has iniciado sesión con ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol cuando está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones guardadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de apps que claramente no requieren atención, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes escritos por una persona, las facturas, los avisos de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un aviso breve cuando el trabajo en segundo plano se ralentiza: al llegar a aproximadamente el 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** reinicia los límites después de que lo confirmes. × oculta el aviso hasta que se restablezca ese límite. Si no tienes reinicios, no aparece ningún aviso.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando has iniciado sesión en Codex con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Abre el paso de Codex en la página de configuración, donde puedes iniciar sesión con un código, igual que con tu sesión de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo espera y luego se reanuda donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** reinicia los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. Si no, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de tu primera revisión, Tareas te lo indica y la primera revisión se inicia automáticamente cuando se restablece el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito con el proveedor. La primera revisión se iniciará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el proveedor sigue rechazándola: en ese caso, el trabajo espera media hora entre intentos.

Los límites de las claves gratuitas son demasiado bajos para tu Machine y esperar no lo soluciona. Cuando una clave gratuita, o una clave de Gemini que no supera una prueba breve, alcanza el límite, **Te necesita** indica: «Tu clave de IA sigue alcanzando sus límites, como suele pasar con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre la sección Tu IA y **Usar la IA incluida** permite cambiar con una sola pulsación.

Si tu IA no responde a la prueba breve a tiempo o OpenClaw todavía se está iniciando, Tareas indica: «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si el proveedor de tu IA rechaza tu clave de API o la facturación antes de tu primera revisión, por ejemplo, porque se ha eliminado la clave, la revisión espera. **Te necesita** indica: «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre la sección Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** permite cambiar con una sola pulsación. Cuando la clave nueva responde a una prueba breve, la primera revisión se inicia automáticamente.

Para otros límites, una Machine alojada que ofrezca la IA incluida pregunta una vez que se alcanza el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres seguir con la IA incluida hasta que se restablezca?». **Usar la IA incluida** permite que el trabajo continúe de inmediato. El mismo aviso aparece en el paso de IA de la página de configuración.

Tu modelo propio sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite, y el panel indica: «Se está usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Después del restablecimiento, tu modelo propio vuelve a usarse automáticamente. Cuando se agote el uso incluido del mes, el trabajo volverá a esperar como antes.

Si se agota el uso mensual de la IA incluida y también tienes una sesión iniciada en ChatGPT o Claude, esa IA se encarga del trabajo hasta que empiece el mes nuevo. En la parte superior del panel aparece un aviso, por ejemplo: «Se ha agotado el uso de la IA incluida hasta el 1 de enero. ChatGPT se encarga del trabajo hasta entonces». Después, la IA incluida vuelve a usarse automáticamente. Una clave de API solo toma el relevo si ya se usaba para el modelo principal.

**Dejar de usar ChatGPT** lo detiene y se mantiene así en los meses siguientes. Vuelve a activarlo en Ajustes, **Modelo**.

Si no tienes una IA propia o también has alcanzado su límite, el trabajo espera. En la parte superior del panel aparece un aviso, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se restablece el 1 de enero».

## Con una alternativa

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, lo usa al alcanzar un límite y no se deja nada en espera. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, se reanudan las pausas.

Si el servicio de IA de una tarea está sobrecargado o deja de responder por un momento, la tarea continúa con una alternativa que hayas configurado y que funcione, aunque ya haya empezado a usar herramientas. Si no hay una alternativa que funcione, espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen empezando con el modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

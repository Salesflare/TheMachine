---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe618d84acdbdb10
---
En **Ajustes**, **Modelo** puedes ver qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En la línea de cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectadas a tu Machine, son independientes. Añadirlas, cambiar de una a otra o quitarlas no modifica nada aquí. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o propia

Si tu cuenta alojada lo permite, **IA** te deja elegir entre **Incluida** y **Tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el día a día: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La tuya usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se restablece el límite.

La barra aparece llena cuando lo que queda del mes no alcanza para la siguiente solicitud.

Con la IA incluida, se preparan menos tareas por adelantado, a un ritmo que evita agotar el uso mensual.

**Tuya** usa la sesión iniciada de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La IA incluida seguirá funcionando hasta que conectes una propia. Cuando se agote el uso incluido del mes y todavía no tengas una IA propia, también aparecerá **Conecta tu propio modelo**.

Si cambias a la IA incluida después de alcanzar el límite de tu propio plan, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la IA incluida.

La tuya solo toma el relevo cuando responde a un mensaje de prueba. Si no lo hace, la IA incluida sigue funcionando y **IA** explica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con la tuya.

Si una Machine alojada no tiene una IA operativa, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, lo indica en la parte superior de **Tareas**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** pone el trabajo en marcha con una sola pulsación.

En una Machine alojada con una sesión iniciada de ChatGPT, el modelo principal es GPT-6.2 Sol, que responde más rápido que GPT-6.1 Sol al mismo precio.

Si caduca tu sesión de ChatGPT, **Te necesita** te lo indica. Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación al móvil, Telegram y correo, según tus ajustes. ¿Sigues sin haber iniciado sesión tres días después? Recibirás otro correo con el número de mensajes pendientes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. Se aplica el mismo aviso a las sesiones iniciadas de otros modelos.

Si The Machine renueva por su cuenta tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras hay algo en marcha. Si la línea indica que no funciona o que sigue fallando, tu sesión iniciada continúa activa y el equipo se entera del problema.

En una Machine alojada, la sesión iniciada de Claude dura aproximadamente un año. Con `claude auth login`, caduca unas cuatro semanas después de que hayas iniciado sesión. **Te necesita** te avisa con tres días de antelación y recibirás un correo. Cuando caduque, recibirás una notificación y, si aún no se había enviado, también ese correo. El trabajo en segundo plano se detiene hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Es posible que los planes personales de ChatGPT o Claude usen tus chats para entrenar sus modelos de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Directamente en ChatGPT

En tu propio ordenador, tu Machine puede ofrecer **Continuar con ChatGPT** en **Ajustes**, **Modelo** (desactivado por ahora, `chatgpt_own_sign_in` en config.json). Lo que escribas irá directamente a ChatGPT, así que recibirás respuestas antes: respuestas, preguntas en Buscar y Ayuda, y cambios en un borrador. Como siempre, cuenta para tu plan de ChatGPT.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. Las preguntas de alguien de tu familia nunca usan esta sesión iniciada.

El inicio de sesión se hace en la página de ChatGPT. En la aplicación de The Machine, en tu móvil o ordenador y en el ordenador donde funciona tu Machine, la sesión se inicia automáticamente al volver. En otro navegador, copia una dirección al final: después de confirmar, aparece una página que no se abre. Copia su dirección y pégala en **Ajustes**, **Modelo**.

Tu Machine guarda la sesión iniciada solo en su propio ordenador. Una vez iniciada, puedes verla y cerrar sesión desde cualquier dispositivo.

Para usar un plan ChatGPT Business, primero hace falta cambiar un ajuste: un administrador global abre [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) y establece **Use ChatGPT plan** en **Allowed**. Hasta entonces, ChatGPT indica que tu organización restringe el acceso. ¿No eres administrador? **Copia una nota para ellos** contiene el texto que puedes enviar. Después, pulsa **Continuar con ChatGPT** otra vez.

Cuando hayas iniciado sesión, **También para el trabajo que hace por su cuenta** es una segunda opción, desactivada hasta que la actives: se aplica a las revisiones, los informes y los borradores que prepara. Esos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver cuánto han usado tus aplicaciones y establecer un límite para cada una. Cuando aparece **Límite de uso alcanzado**, esas respuestas esperan hasta que ChatGPT vuelva a tener margen.

**Cerrar sesión** la cierra allí y en tu ordenador. Tu otra sesión iniciada de ChatGPT no cambia.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para los chats de tus tareas y para Ayuda. Solo verás los modelos y niveles que ofrece tu sesión iniciada.

Cuando se publique una versión más reciente de un modelo que ya esté en tu lista, tu Machine puede añadirla al selector. Lo comprueba a diario y después de una actualización o de iniciar sesión. Se mantiene seleccionado el modelo actual y los modelos que quites seguirán fuera de la lista. La IA incluida tiene sus propios modelos.

Un mayor nivel de razonamiento permite responder mejor a preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** usa modelos auxiliares para las preguntas más difíciles y consume más que los demás niveles. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiar el modelo o el nivel de razonamiento solo en un chat, pulsa el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para que se aplique lo que hayas configurado allí.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado tienen su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, verás cuánto has usado y cuándo se restablece cada límite. Consultar esta información no consume tu plan.

## Margen para tus propios chats

El trabajo en segundo plano deja margen para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal. El resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Las sesiones iniciadas sin límites, como las que usan una clave de API, nunca se pausan.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente de tu lista que cumpla los requisitos y sea del mismo proveedor. Si no hay ningún Sol en la lista, tu Machine añade uno cuando encuentra un modelo que cumple los requisitos. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano sigue usando tu modelo principal. Astra no se usa como modelo alternativo en segundo plano. Tus chats siguen usando el modelo que elegiste.

Si has iniciado sesión en ChatGPT y usas una versión de OpenClaw anterior a 2026.11.10, cuando esté permitido el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol. En esa versión, GPT-6.2 Sol no reutiliza sus instrucciones guardadas en caché, por lo que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra una línea breve cuando el trabajo en segundo plano se ralentiza: al llegar aproximadamente al 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto se ha usado y cuántos reinicios quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta la línea hasta que se restablezca ese límite. Si no quedan reinicios, no aparecerá nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando has iniciado sesión en Codex en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esta opción abre el paso de Codex en tu página de configuración, donde inicias sesión con un código, igual que con tu sesión de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo espera y luego continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. En una Machine alojada sin una sesión iniciada de Codex, **Activar reinicios** abre tu página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de tu primera revisión, Tareas te lo indica y la primera revisión empieza automáticamente cuando se restablezca el límite. Si una cuenta asociada a una clave de API se queda sin crédito, añade crédito con tu proveedor; la primera revisión empezará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el proveedor la sigue rechazando: el trabajo espera media hora entre cada intento.

Los límites de las claves gratuitas son demasiado bajos para tu Machine, y esperar no lo soluciona. Cuando una clave gratuita, o una clave de Gemini que no puede completar una prueba breve, alcanza su límite, **Te necesita** muestra «Tu clave de IA sigue alcanzando sus límites, como ocurre con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** cambia de opción con una sola pulsación.

Si tu IA no responde a la prueba breve a tiempo o OpenClaw todavía se está iniciando, Tareas muestra «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si tu proveedor de IA rechaza tu clave de API o la facturación antes de tu primera revisión, por ejemplo, porque se ha eliminado la clave, la primera revisión queda en espera. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** cambia de opción con una sola pulsación. Cuando la clave nueva responde a una prueba breve, la primera revisión empieza automáticamente.

Para otros límites, si la Machine alojada ofrece IA incluida, al alcanzar el límite te pregunta una vez: «Has alcanzado el límite de ChatGPT. ¿Quieres seguir usando la IA incluida hasta que se restablezca?». **Usar la IA incluida** te permite continuar el trabajo enseguida. También aparece este aviso en el paso de IA de tu página de configuración.

Tu propio modelo sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite y el panel indica «Usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Cuando se restablezca, tu propio modelo vuelve a tomar el relevo automáticamente. Cuando se agote el uso incluido del mes, el trabajo vuelve a esperar como antes.

Cuando se agota el uso mensual de la IA incluida y también has iniciado sesión en ChatGPT o Claude, se usa ese modelo hasta el mes siguiente. En la parte superior del panel aparece un aviso, como «Se ha agotado el uso de la IA incluida hasta el 1 de ene. ChatGPT hará el trabajo hasta entonces». Después, la IA incluida vuelve a estar disponible automáticamente. Una clave de API solo toma el relevo si ya se usaba para el modelo principal.

**Dejar de usar ChatGPT** lo desactiva, también en los meses siguientes. Puedes volver a activarlo en **Ajustes**, **Modelo**.

Si no tienes una IA propia o también ha alcanzado su límite, el trabajo espera. En la parte superior del panel aparece un aviso, como «Se ha alcanzado el límite de uso de la IA incluida. Se restablece el 1 de ene.».

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo con otro plan o proveedor, toma el relevo cuando se alcanza un límite y el trabajo no se detiene. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando tu modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está sobrecargado o deja de responder brevemente, la tarea continúa con un modelo alternativo operativo que hayas configurado, aunque ya haya empezado a usar herramientas. Si no hay ningún modelo alternativo operativo, espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen empezando con el modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, puedes cambiarlo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

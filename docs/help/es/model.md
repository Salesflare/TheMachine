---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8cea10f01bcb6bb8
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. La línea de cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** cuando un mismo modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectados a tu Machine, son independientes: añadir una, cambiarla o quitarla no afecta a nada de aquí. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o la tuya

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya**, y cambiar de opción cuando quieras. Para la IA incluida no hace falta iniciar sesión y se usan modelos más pequeños, suficientes para el día a día: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La tuya usa los modelos más potentes de tu plan. **IA** indica cuál está haciendo el trabajo. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia.

La barra aparece llena cuando lo que queda de mes no basta para la siguiente solicitud.

Con la IA incluida, se preparan menos tareas por adelantado y se distribuyen para no agotar el uso del mes.

**Tuya** usa tu sesión iniciada de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre Tu IA en tu cuenta, donde puedes iniciar sesión. Hasta que conectes una IA propia, **IA** lo indica y la incluida sigue funcionando. Cuando se agota el uso mensual de la IA incluida y aún no tienes una IA propia, también aparece **Conecta tu propio modelo**.

Si cambias a la IA incluida después de alcanzar el límite de tu plan propio, el trabajo puede continuar al momento: los límites de tu plan no se aplican a la IA incluida.

La tuya solo toma el relevo cuando responde a un mensaje de prueba. Si no lo hace, la IA incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con la tuya.

Si una Machine alojada se queda sin una IA que funcione, por ejemplo, porque no se completó el inicio de sesión de ChatGPT o Claude, aparece un aviso en la parte superior de **Tareas**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** pone el trabajo en marcha con una sola pulsación.

En una Machine alojada con una sesión iniciada de ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si se cierra tu sesión de ChatGPT, **Te necesita** te lo indica. Si antes usaste la IA incluida en esta Machine, esta hará el trabajo hasta que vuelvas a iniciar sesión.

Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación en el móvil, Telegram y correo, según tus ajustes. ¿Sigues sin iniciar sesión tres días después? Recibirás otro correo con el número de mensajes pendientes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones de otros modelos.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo, y nunca mientras haya algo en marcha. Si la línea indica que no se está ejecutando o que sigue fallando, tu sesión sigue funcionando y el equipo recibe un aviso.

En una Machine alojada, una sesión de Claude dura alrededor de un año. Con `claude auth login`, termina unas cuatro semanas después de que inicies sesión. Tres días antes, **Te necesita** te avisa y recibes un correo. Cuando termina, recibes una notificación y, si aún no se había enviado, ese correo. El trabajo en segundo plano espera hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Es posible que un plan personal de ChatGPT o Claude use tus chats para entrenar el modelo de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Directamente en ChatGPT

Si tienes un plan de ChatGPT, puedes iniciar sesión para usar The Machine, en **Ajustes**, **Modelo**. Lo que pidas se enviará directamente a ChatGPT, así que las respuestas llegarán antes: respuestas, preguntas en Buscar y Ayuda, y cambios en un borrador. Como hasta ahora, cuenta para el uso de tu plan de ChatGPT. Solo está disponible con ChatGPT Go, Plus, Pro o Business, no con un plan gratuito.

Si tu Machine ya trabaja con tu plan de ChatGPT, puede aparecer una tarjeta en **Tareas** para pedirte que vuelvas a iniciar sesión. Hasta que lo hagas, todo seguirá funcionando como hasta ahora. **Más tarde** la oculta durante una semana y puedes usarla unas cuantas veces. El botón seguirá en **Ajustes**, **Modelo**.

Cuando inicies sesión, tu Machine cambiará automáticamente a esa opción. Si tu plan no incluye el modelo que has elegido o tu familia le hace preguntas a tu Machine, seguirá como estaba y **Ajustes**, **Modelo** explicará el motivo.

Si ChatGPT cierra la sesión, tu Machine volverá a funcionar como antes y te pedirá que inicies sesión de nuevo.

En **También para el trabajo que hace por su cuenta** eliges si esta sesión también se usa para las revisiones, los informes y los borradores.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. Si activas la opción, también se envía lo que lea para las revisiones, los informes y los borradores. Las preguntas que haga alguien de tu familia nunca usan esta sesión.

El inicio de sesión se hace en la página de ChatGPT. En la app de The Machine, en tu móvil u ordenador, y en el ordenador donde se ejecuta tu Machine, volverás automáticamente con la sesión iniciada. En otro navegador, tendrás que copiar una dirección al final: después de aceptar, aparecerá una página que no se abre. Copia su dirección y pégala en **Ajustes**, **Modelo**.

La sesión se guarda solo en el ordenador o servidor donde se ejecuta tu Machine. Una vez iniciada, puedes verla y cerrar sesión desde cualquier dispositivo.

Para usar un plan ChatGPT Business, primero hace falta cambiar un ajuste: un administrador global debe abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) y configurar **Use ChatGPT plan** como **Allowed**. Hasta entonces, ChatGPT indicará que tu organización restringe el acceso. ¿No eres administrador? **Copia una nota para ellos** incluye el texto que puedes enviar. Después, vuelve a iniciar sesión.

Una vez iniciada la sesión, **También para el trabajo que hace por su cuenta** es una segunda opción, desactivada hasta que la actives: sirve para las revisiones, los informes y los borradores que prepara. Esos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver qué han usado tus apps y establecer un límite para cada una. Cuando aparece **Límite de uso alcanzado**, las respuestas esperan hasta que ChatGPT vuelva a tener capacidad.

**Cerrar sesión** la cierra también en tu ordenador. Tu otra sesión de ChatGPT no cambia.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo aparecen los modelos y niveles que ofrece tu sesión.

Cuando sale una versión nueva de un modelo que ya está en tu lista, tu Machine puede añadirla al selector. Lo comprueba a diario y después de una actualización o de iniciar sesión. Se mantiene seleccionado el modelo que usas y los modelos que quites seguirán fuera de la lista. La IA incluida tiene sus propios modelos.

Un mayor razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a modelos auxiliares para las preguntas más difíciles y consume más que cualquier otro nivel. Una Machine nueva empieza con **Razonamiento bajo**: da buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiar el modelo o el nivel de razonamiento solo en un chat, pulsa el modelo o el nivel de razonamiento que aparece debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para que se apliquen los de Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando alcanza alrededor del 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta llegar a alrededor del 90 % del límite semanal. El resto del trabajo usa aproximadamente una séptima parte del límite semanal al día. Una sesión sin límites, como una clave de API, nunca se pausa.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente de la misma lista y el mismo proveedor que cumpla los requisitos. Si la lista no incluye ningún Sol, tu Machine añadirá uno cuando encuentre un modelo válido. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano seguirá usando tu modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats mantienen el modelo que has elegido.

Si has iniciado sesión en ChatGPT y usas una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en vez de GPT-6.2 Sol cuando se permite. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones guardadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de apps que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes escritos por una persona, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra una breve notificación cuando el trabajo en segundo plano se ralentiza: al llegar a alrededor del 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** reinicia los límites después de que lo confirmes. × oculta la notificación hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine puede consultar y usar los reinicios cuando Codex haya iniciado sesión en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex de la página de configuración, donde inicias sesión con un código, como cuando inicias sesión en ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo espera y luego continúa desde donde se quedó. No se pierde nada. Si tu plan de ChatGPT incluye reinicios, **Usar un reinicio** reinicia los límites. En una Machine alojada sin una sesión iniciada de Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de la primera revisión, Tareas lo indica y la primera revisión empieza automáticamente cuando se reinicia el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito con el proveedor; la primera revisión empezará automáticamente en unos minutos. Si una clave de API no tiene límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada cuando el proveedor sigue rechazándola. En ese caso, el trabajo espera media hora entre intentos.

Los límites de una clave gratuita son demasiado bajos para tu Machine, y esperar no lo soluciona. Si una clave gratuita o una clave de Gemini que no puede superar una prueba breve alcanza su límite, **Te necesita** indica: «Tu clave de IA alcanza sus límites constantemente, como ocurre con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** cambia a esa opción con una sola pulsación.

Si tu IA no responde a tiempo a una prueba breve o sigue iniciándose, Tareas indica: «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si tu proveedor de IA rechaza tu clave de API o la facturación antes de la primera revisión, por ejemplo, porque se ha eliminado la clave, la revisión tendrá que esperar. **Te necesita** indica: «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** cambia a esa opción con una sola pulsación. Cuando la clave nueva responda a una prueba breve, la primera revisión empezará automáticamente.

Para otros límites, una Machine alojada que ofrece IA incluida te pregunta cuando se alcanza el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres seguir con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe al momento. En **IA** también verás «Tu sesión funciona. El límite se reinicia a las 16:30». No hace falta que vuelvas a iniciar sesión cuando se alcanza un límite.

Después de volver a iniciar sesión en ChatGPT o Claude, **IA** lo comprueba con una pregunta breve. Indica «Funciona» o explica qué falla. Después de iniciar sesión en ChatGPT, tu Machine primero vuelve a arrancar. Tarda alrededor de un minuto.

Tu propio modelo sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite, y el panel indica «Se usa la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicie el límite, tu modelo volverá a usarse automáticamente. Si ya se ha agotado el uso mensual de la IA incluida, el límite volverá a detener el trabajo como antes.

Si se agota el uso mensual de la IA incluida y también has iniciado sesión en ChatGPT o Claude, ese modelo hará el trabajo hasta que empiece el mes siguiente. En la parte superior del panel aparecerá un aviso, por ejemplo: «Se ha agotado el uso de la IA incluida hasta el 1 de enero. Tu ChatGPT hará el trabajo hasta entonces». Después, la IA incluida volverá a estar disponible automáticamente. Una clave de API solo tomará el relevo si ya se usaba para el modelo principal.

**Dejar de usar ChatGPT** pone fin a eso y mantiene el cambio en los meses siguientes. Vuelve a activarlo en Ajustes, **Modelo**.

Si no tienes una IA propia o también has alcanzado su límite, el trabajo espera. En la parte superior del panel aparecerá un aviso, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». La línea puede tardar uno o dos minutos en aparecer.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, este toma el relevo cuando se alcanza un límite y el trabajo no se detiene. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se usa el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está sobrecargado o deja de responder por un momento, la tarea continúa con un modelo alternativo que hayas configurado y que funcione, aunque ya haya empezado a usar herramientas. Si no hay ningún modelo alternativo que funcione, espera e intenta de nuevo durante un máximo de seis horas. Las tareas nuevas siguen empezando con el modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambia tu IA**, debajo del modelo. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

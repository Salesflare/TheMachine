---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y cuánto ha consumido de los límites de tu plan.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5d858ea7e6019ec2
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En la línea de cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un mismo modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectada a tu Machine, van por separado. Añadirlas, cambiar de una a otra o quitarlas no cambia nada aquí. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o una propia

Si tu cuenta alojada lo permite, **IA** te deja elegir entre **Incluida** y **Tuya**, y cambiar de una a otra cuando quieras. La opción incluida no requiere iniciar sesión y usa modelos más pequeños, suficientes para el día a día: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción propia usa los modelos más potentes de tu plan. **IA** indica cuál está haciendo el trabajo. Mientras se usa la opción incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia el límite.

La barra aparece llena cuando lo que queda del mes no basta para la siguiente solicitud.

Con la opción incluida, se preparan menos tareas por adelantado para que no se agote el uso mensual.

La opción **Tuya** usa tu inicio de sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. Hasta que conectes una IA propia, **IA** lo indica y la opción incluida sigue funcionando. Cuando se agota el uso mensual incluido y aún no tienes una IA propia, también aparece **Conecta tu propio modelo**.

Si cambias a la opción incluida después de alcanzar el límite de tu plan propio, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la opción incluida.

Tu IA propia se activa solo cuando responde a un mensaje de prueba. Si no lo hace, la opción incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no ha respondido a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a intentarlo con tu IA propia.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, aparece un aviso en la parte superior de **Tareas**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** reanuda el trabajo con un toque.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si termina tu sesión de ChatGPT, **Te necesita** te avisa. Si ya habías usado la IA incluida en esta Machine, seguirá haciendo el trabajo hasta que vuelvas a iniciar sesión.

Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación al móvil, Telegram y correo, según tus ajustes. ¿Sigues sin haber iniciado sesión tres días después? Recibirás otro correo con el número de mensajes pendientes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones de otros modelos.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea muestra **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo, nunca mientras hay algo en marcha. Si la línea indica que no está funcionando o que sigue dando error, tu sesión sigue activa y el equipo recibe un aviso.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de iniciar sesión. **Te necesita** te avisa con tres días de antelación y recibirás un correo. Cuando la sesión haya terminado, recibirás una notificación y también ese correo si aún no se había enviado. El trabajo en segundo plano se detiene hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Es posible que, de forma predeterminada, un plan personal de ChatGPT o Claude entrene sus modelos con tus chats: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio y **Hecho** oculta la línea.

## Directo a ChatGPT

Con un plan de ChatGPT, puedes iniciar sesión para usar The Machine desde **Ajustes**, **Modelo**. Lo que escribas se envía directamente a ChatGPT para que recibas respuestas más rápido: respuestas, preguntas en Buscar y Ayuda, y cambios en un borrador. Se descuenta de tu plan de ChatGPT, como hasta ahora. Solo disponible con ChatGPT Go, Plus, Pro o Business.

Si tu Machine ya usa tu plan de ChatGPT, puede aparecer una tarjeta en **Tareas** que te pida iniciar sesión otra vez. Hasta que lo hagas, todo seguirá funcionando como hasta ahora. **Más tarde** la oculta durante una semana. Puedes hacerlo unas cuantas veces; el botón seguirá en **Ajustes**, **Modelo**.

Cuando inicies sesión, tu Machine cambiará automáticamente. Si tu plan no incluye el modelo que has elegido o tu familia hace preguntas a tu Machine, seguirá como estaba y **Ajustes**, **Modelo** te explicará el motivo.

Si ChatGPT termina la sesión, tu Machine volverá a funcionar como antes y te pedirá que inicies sesión otra vez.

En **También para el trabajo que hace por su cuenta**, eliges si esta sesión también se usa para revisiones, resúmenes y borradores.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. Si activas la opción, también se envía lo que lee para preparar revisiones, resúmenes y borradores. Las preguntas de alguien de tu familia nunca usan esta sesión.

El inicio de sesión se hace en la página de ChatGPT. En la app de The Machine, en tu móvil u ordenador, y en el ordenador donde funciona tu Machine, volverás automáticamente con la sesión iniciada. En otro navegador, tendrás que copiar una dirección al final: después de aceptar, aparecerá una página que no se abre. Copia su dirección y pégala en **Ajustes**, **Modelo**.

La sesión se guarda en el ordenador o servidor donde funciona tu Machine, y en ningún otro sitio. Cuando hayas iniciado sesión, podrás verla y cerrarla desde cualquier dispositivo.

Para usar un plan ChatGPT Business, primero hay que cambiar un ajuste: un administrador global debe abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) y seleccionar **Permitido** en **Usar el plan de ChatGPT**. Hasta entonces, ChatGPT indicará que tu organización restringe el acceso. ¿No eres administrador? **Copia una nota para ellos** incluye el texto que puedes enviar. Después, vuelve a iniciar sesión.

Cuando hayas iniciado sesión, **También para el trabajo que hace por su cuenta** será una segunda opción, desactivada hasta que la actives: se aplica a las revisiones, los resúmenes y los borradores que prepara. Esos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver qué han usado tus apps y establecer un límite para cada una. Si aparece **Límite de uso alcanzado**, las respuestas esperarán hasta que ChatGPT vuelva a tener capacidad.

**Cerrar sesión** la cierra también en tu ordenador. Tu otra sesión de ChatGPT seguirá igual.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y para Ayuda. Solo verás los modelos y niveles que ofrece tu inicio de sesión.

Cuando salga una versión más reciente de un modelo de tu lista, tu Machine podrá añadirla al selector. Lo comprueba cada día y después de una actualización o de iniciar sesión. El modelo que estés usando seguirá seleccionado y los modelos que quites seguirán fuera de la lista. La IA incluida tiene sus propios modelos.

Un mayor razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y es el que más consume. Una Machine nueva empieza con **Razonamiento bajo**: buenos resultados por mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento que aparece debajo del cuadro de mensaje. Elige de nuevo la opción de Ajustes para seguir la configuración general.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, verás cuánto has usado y cuándo se reinicia cada límite. Consultar no consume el plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se ha consumido aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta que se consume aproximadamente el 90 % del límite semanal. El resto del trabajo consume alrededor de una séptima parte del límite semanal al día. Una sesión sin límites, como una clave de API, nunca se pausa.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente que cumpla los requisitos de tu lista y sea del mismo proveedor. Si no hay ningún Sol en la lista, tu Machine añade uno cuando encuentra un modelo que cumple los requisitos. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano sigue usando el modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats siguen usando el modelo que elegiste.

Si has iniciado sesión en ChatGPT y usas una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol, si está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones almacenadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de apps que claramente no requieren ninguna acción. Así, las comprobaciones consumen menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si aún te quedan reinicios en tu plan de ChatGPT, Tareas muestra un aviso breve cuando el trabajo en segundo plano se ralentiza: al llegar aproximadamente al 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta el aviso hasta que se restablezca ese límite. Si no te quedan reinicios, no aparecerá nada.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex inicia sesión en la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex en tu página de configuración, donde inicias sesión con un código, igual que con ChatGPT.

## Cuando se alcanza un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo espera y luego continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre tu página de configuración. Si no, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de que consultes por primera vez, Tareas te lo indica y esa primera consulta se inicia automáticamente cuando se restablece el límite. Si una cuenta de clave de API se queda sin crédito, añade crédito con tu proveedor. La primera consulta se iniciará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el proveedor sigue rechazándola. En ese caso, el trabajo espera media hora entre intentos.

Los límites de una clave gratuita son demasiado bajos para tu Machine, y esperar no lo soluciona. Si una clave gratuita, o una clave de Gemini que no puede completar una prueba breve, alcanza su límite, **Te necesita** muestra «Tu clave de IA alcanza constantemente sus límites, como ocurre con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** cambia de opción con un toque.

Si tu IA no responde a tiempo a la prueba breve o aún se está iniciando, Tareas muestra «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si el proveedor de IA rechaza tu clave de API o la facturación antes de la primera consulta, por ejemplo, porque se ha eliminado la clave, la consulta tendrá que esperar. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva. **Usar la IA incluida** cambia de opción con un toque. Cuando la clave nueva responda a una prueba breve, la primera consulta se iniciará automáticamente.

Para otros límites, cuando se alcanza el límite de una Machine alojada que ofrece la IA incluida, aparece este mensaje: «Has alcanzado el límite de ChatGPT. ¿Quieres seguir con la IA incluida hasta que se restablezca?». **Usar la IA incluida** te permite continuar enseguida. En **IA** también verás «Tu sesión funciona. El límite se restablece a las 16:30». No tienes que volver a iniciar sesión cuando se alcanza un límite.

Cuando vuelvas a iniciar sesión en ChatGPT o Claude, **IA** lo comprueba con una pregunta breve. Indica «Funciona» o explica qué ocurre. Después de iniciar sesión en ChatGPT, tu Machine primero tiene que volver a arrancar, lo que tarda alrededor de un minuto.

Tu modelo propio sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite. En el panel aparece «Usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Cuando se restablezca, tu modelo propio volverá a encargarse del trabajo automáticamente. Cuando se agote el uso mensual incluido, se aplicará el límite como antes.

Cuando se agota el uso mensual de la IA incluida y también tienes una sesión iniciada en ChatGPT o Claude, esa IA se encarga del trabajo hasta el mes siguiente. En la parte superior del panel aparece un mensaje, como «Se ha agotado el uso de la IA incluida hasta el 1 de enero. ChatGPT se encarga del trabajo hasta entonces». Después, la IA incluida vuelve automáticamente. Una clave de API solo toma el relevo si ya se usaba para el modelo principal.

**Dejar de usar ChatGPT** lo desactiva también para los meses siguientes. Puedes volver a activarlo en **Ajustes**, **Modelo**.

Si no tienes una IA propia o la tuya también ha alcanzado su límite, el trabajo espera. En la parte superior del panel aparece un mensaje, como «Se ha alcanzado el límite de uso de la IA incluida. Se restablece el 1 de enero».

## Con una alternativa

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, toma el relevo cuando se alcanza un límite y el trabajo no se detiene. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando tu alternativa». Si la alternativa deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está sobrecargado o deja de responder por un momento, la tarea continúa con una alternativa configurada que funcione, aunque ya haya empezado a usar herramientas. Si no hay ninguna alternativa que funcione, espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen empezando con tu modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, puedes cambiarlo en tu página de configuración, en Tu IA, o con **Cambia tu IA**, debajo del modelo. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

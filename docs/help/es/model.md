---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: ae98b017b8d10fd6
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen tu trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un modelo lo hace todo.

Las IA con las que chateas, como Claude o ChatGPT conectado a tu Machine, son independientes: añadir una, cambiarla o quitarla no afecta a nada de aquí. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tu propia IA

Si tu cuenta alojada lo permite, **IA** te deja elegir entre **Incluida** y **Tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. Tu propia IA usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has usado este mes y cuándo se reinicia.

La barra se muestra completa cuando queda tan poco del mes que no alcanza para la siguiente solicitud.

Con la IA incluida, se preparan menos tareas por adelantado, a un ritmo que evita agotar el uso mensual.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. Hasta que conectes una IA propia, **IA** lo indica y la IA incluida sigue funcionando. Cuando se agota el uso mensual de la IA incluida y aún no tienes una IA propia, también aparece **Conecta tu propio modelo**.

Si cambias a la IA incluida después de alcanzar el límite de tu propio plan, el trabajo puede continuar de inmediato: los límites de tu plan no afectan a la IA incluida.

Tu propia IA solo empieza a usarse cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** explica el motivo, por ejemplo: «Tu IA no ha respondido a tiempo» o «Has alcanzado el límite de uso de tu IA». **Reintentar** vuelve a probar con tu IA.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, aparece un aviso en la parte superior de **Tareas**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** pone el trabajo en marcha con una sola pulsación.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si se cierra tu sesión de ChatGPT, **Te necesita** te avisa. Si ya habías usado la IA incluida en esta Machine, seguirá haciendo el trabajo hasta que vuelvas a iniciar sesión.

Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación al móvil, Telegram y correo, según tus ajustes. ¿Sigues sin haber iniciado sesión tres días después? Recibirás un correo más con el número de mensajes pendientes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones de otros modelos.

Si The Machine renueva por su cuenta tu sesión de ChatGPT, aparece **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras se está ejecutando algo. Si la línea indica que no funciona o que sigue fallando, tu sesión continúa activa y el equipo recibe un aviso.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, caduca unas cuatro semanas después de que hayas iniciado sesión. **Te necesita** te avisa tres días antes y recibirás un correo. Cuando caduque, recibirás una notificación y también ese correo si aún no se había enviado. El trabajo en segundo plano queda en pausa hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda de inmediato.

Un plan personal de ChatGPT o Claude puede usar tus chats para entrenar sus modelos de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Ir directamente a ChatGPT

Si tienes un plan de ChatGPT, puedes iniciar sesión para The Machine desde **Ajustes**, **Modelo**. Lo que preguntes se enviará directamente a ChatGPT, para que recibas respuestas antes: respuestas, preguntas en Buscar y Ayuda, y cambios en un borrador. Se contabiliza en tu plan de ChatGPT, como hasta ahora. Solo está disponible con ChatGPT Go, Plus, Pro o Business.

Si tu Machine ya usa tu plan de ChatGPT, puede aparecer una tarjeta en **Tareas** que te pida volver a iniciar sesión. Hasta que lo hagas, todo seguirá funcionando como hasta ahora. **Más tarde** la oculta durante una semana; puedes hacerlo unas cuantas veces. El botón seguirá en **Ajustes**, **Modelo**.

Cuando inicies sesión, tu Machine cambiará automáticamente. Si tu plan no incluye el modelo que has elegido o tu familia hace preguntas a tu Machine, seguirá funcionando como hasta ahora y **Ajustes**, **Modelo** explicará el motivo.

Si ChatGPT cierra la sesión, tu Machine volverá a funcionar como antes y te pedirá que inicies sesión de nuevo.

En **También para el trabajo que hace por su cuenta**, puedes elegir si las revisiones, los informes y los borradores también usan esta sesión.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. Si activas la opción, también se envía lo que lea para preparar revisiones, informes y borradores. Las preguntas de alguien de tu familia nunca usan esta sesión.

El inicio de sesión se hace en la página de ChatGPT. En la app de The Machine, en tu móvil u ordenador y en el ordenador donde se ejecuta tu Machine, volverás a la app con la sesión iniciada automáticamente. En otro navegador, tendrás que copiar una dirección al final: después de aceptar, se muestra una página que no se abre. Copia su dirección y pégala en **Ajustes**, **Modelo**.

La sesión se guarda solo en el ordenador o servidor donde se ejecuta tu Machine. Una vez que hayas iniciado sesión, podrás verla y cerrarla desde cualquier dispositivo.

Para usar un plan ChatGPT Business, primero hace falta cambiar un ajuste: un administrador global debe abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) y establecer **Usar el plan de ChatGPT** como **Permitido**. Hasta entonces, ChatGPT indicará que tu organización restringe el acceso. ¿No eres administrador? **Copia una nota para ellos** incluye el texto que puedes enviarles. Después, vuelve a iniciar sesión.

Cuando hayas iniciado sesión, **También para el trabajo que hace por su cuenta** será una segunda opción, desactivada hasta que la actives: se aplica a las revisiones, los informes y los borradores que prepara. Esos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver qué han usado tus apps y establecer un límite para cada una. Cuando aparezca **Límite de uso alcanzado**, las respuestas quedarán en espera hasta que ChatGPT vuelva a tener capacidad.

**Cerrar sesión** la cierra también en tu ordenador. Tu otra sesión de ChatGPT seguirá igual.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para los chats de tareas y Ayuda. Solo verás los modelos y niveles que ofrece tu sesión.

Cuando haya una versión nueva de un modelo que ya esté en tu lista, tu Machine podrá añadirla al selector. La lista se comprueba a diario y después de cada actualización o inicio de sesión. El modelo que estés usando seguirá seleccionado y los modelos que quites seguirán fuera de la lista. La IA incluida conserva sus propios modelos.

Un mayor razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más complicadas y es el que más consume. Las nuevas Machine empiezan con **Razonamiento bajo**: buenos resultados y mucho menos consumo de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar el ajuste general.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado conservan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar esta información no consume tu plan.

## Deja espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta cerca del 90 % del límite semanal; el resto del trabajo usa aproximadamente una séptima parte del límite semanal al día. Las sesiones sin límites, como las de una clave de API, no se pausan nunca.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente de tu lista que cumpla los requisitos y sea del mismo proveedor. Si no hay ningún Sol en la lista, tu Machine añade uno cuando encuentra un modelo que cumpla los requisitos. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano sigue usando tu modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats siguen usando el modelo que hayas elegido.

Si has iniciado sesión en ChatGPT y tu versión de OpenClaw es anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol cuando está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones almacenadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de apps que claramente no requieren atención, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Los mensajes de una persona, una factura, una alerta de seguridad o un código de inicio de sesión siempre se comprueban.

## Antes de alcanzar un límite

Si aún te quedan reinicios en tu plan de ChatGPT, Tareas muestra una línea breve cuando se ralentiza el trabajo en segundo plano: al alcanzar aproximadamente el 65 % del límite de 5 horas o el 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta la línea hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex en tu Machine ha iniciado sesión en la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex de la página de configuración, donde inicias sesión con un código, igual que en ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo queda en espera y después continúa donde se había quedado. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de que veas nada por primera vez, Tareas te lo indica y la primera revisión se inicia automáticamente cuando se reinicia el límite. Si la cuenta asociada a una clave de API se queda sin crédito, añade crédito con el proveedor; la primera revisión se iniciará automáticamente en unos minutos. Si no hay información sobre los límites de uso de una clave de API, como una clave gratuita de Gemini, se considera que tiene límites si el proveedor la sigue rechazando. En ese caso, el trabajo espera media hora entre intentos.

Los límites de las claves gratuitas son demasiado bajos para tu Machine, y esperar no lo soluciona. Si una clave gratuita, o una clave de Gemini que no puede completar una prueba breve, alcanza su límite, **Te necesita** muestra «Tu clave de IA alcanza sus límites continuamente, como suele ocurrir con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** cambia de opción con una sola pulsación.

Si tu IA no responde a tiempo a su prueba breve o todavía se está iniciando, Tareas muestra «Tu IA aún no ha respondido. Lo volverá a intentar en unos minutos». No tienes que hacer nada: la prueba se repetirá automáticamente.

Si el proveedor de tu IA rechaza tu clave de API o el pago antes de la primera revisión, por ejemplo, porque se ha eliminado la clave, la revisión queda en espera. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** cambia de opción con una sola pulsación. Cuando la clave nueva responda a una prueba breve, la primera revisión se iniciará automáticamente.

Para otros límites, una Machine alojada que ofrezca la IA incluida te preguntará al alcanzar el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe de inmediato. El mismo mensaje aparece en el paso de IA de la página de configuración.

Tu propio modelo seguirá siendo el principal. La IA incluida solo lo sustituye mientras dure el límite, y el panel muestra «Usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Después del reinicio, tu propio modelo volverá a usarse automáticamente. Cuando se agote el uso mensual de la IA incluida, el trabajo quedará en espera como antes.

Cuando se agote el uso mensual de la IA incluida y también hayas iniciado sesión en ChatGPT o Claude, esa IA se encargará del trabajo hasta que empiece el mes nuevo. En la parte superior del panel aparecerá un mensaje, como «Se ha agotado el uso de la IA incluida hasta el 1 de enero. ChatGPT se encargará del trabajo hasta entonces». Después, la IA incluida volverá a usarse automáticamente. Una clave de API solo se hará cargo si ya se usaba para el modelo principal.

**Dejar de usar ChatGPT** desactiva esta opción también para los meses siguientes. Puedes volver a activarla en Ajustes, **Modelo**.

Si no tienes una IA propia o también has alcanzado su límite, el trabajo queda en espera. En la parte superior del panel aparece un mensaje, como «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero».

## Con una alternativa

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, lo usa cuando se alcanza un límite y el trabajo no queda en espera. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está saturado o deja de responder por un momento, la tarea continúa con una alternativa que hayas configurado y que funcione, aunque ya haya empezado a usar herramientas. Si no hay ninguna alternativa disponible, queda en espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen iniciándose con el modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

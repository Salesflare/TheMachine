---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razonamiento aplica y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c357b2e294980c62
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen tu trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. La línea de cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un mismo modelo se encarga de todo. Si tu plan de ChatGPT o Claude no incluye el modelo elegido, el siguiente modelo más pequeño de tu plan hace el trabajo y la línea indica cuál es.

Claude Opus 5.6 necesita que Anthropic conserve tus datos durante [al menos 30 días](https://support.claude.com/en/articles/15425695). Si tu organización no lo permite, Claude Opus 5.5 hace el trabajo.

Las IA con las que chateas, como Claude o ChatGPT conectadas a tu Machine, son independientes: añadir, cambiar o quitar una no afecta a esta configuración. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## Elige tu IA

En una Machine alojada, puedes elegir tu IA en una sola ventana. **Elige tu IA**, **Cambia tu IA** y **Conecta tu propio modelo** abren esa ventana.

- **IA incluida**: modelos más pequeños, sin iniciar sesión. Pulsa **Usarla**.
- **ChatGPT** o **Claude**: pulsa **Iniciar sesión** y sigue los pasos. ¿Ya has iniciado sesión? Pulsa **Usarla**.
- **Usar una clave de API**: elige el servicio, pega la clave y pulsa **Conectar**.

Tu Machine hace primero una pregunta breve a la nueva IA. La IA que usas ahora sigue funcionando hasta que la nueva responda. ¿No responde? Entonces no cambia nada y la ventana explica el motivo. Mientras tanto, puedes cerrarla: el cambio se completará automáticamente.

## IA incluida o tuya

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **La tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, suficientes para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La tuya usa los modelos más potentes de tu plan. **IA** indica cuál está haciendo el trabajo. Mientras se usa la incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia.

La barra aparece llena cuando lo que queda del mes no alcanza para la siguiente solicitud.

Con la IA incluida se preparan menos tareas por adelantado, a un ritmo que evita agotar el uso del mes.

**La tuya** usa tu sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** te permite iniciar sesión ahí mismo o pegar una clave de API. Hasta que conectes una IA propia, **IA** te lo indica y la IA incluida sigue funcionando. Cuando se agota el uso mensual de la IA incluida y aún no tienes una IA propia, también aparece **Conecta tu propio modelo**.

Si cambias a la IA incluida después de alcanzar el límite de tu plan, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la IA incluida.

La tuya solo se activa cuando responde a un mensaje de prueba. Si no lo hace, la incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no ha respondido a tiempo» o «Has alcanzado el límite de uso de tu IA». **Reintentar** vuelve a probar con la tuya.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se terminó de iniciar sesión en ChatGPT o Claude, lo indica en la parte superior de **Tareas**: **Volver a iniciar sesión** te permite iniciar sesión ahí mismo y **Usar la IA incluida** pone el trabajo en marcha con una sola pulsación.

En una Machine alojada con una sesión de ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si termina tu sesión de ChatGPT, **Te necesita** te lo indica. Si antes usabas la IA incluida en esta Machine, esta se encarga del trabajo hasta que vuelvas a iniciar sesión.

Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación en el móvil, Telegram y correo, según tus ajustes. ¿Sigues sin iniciar sesión tres días después? Recibirás otro correo con el número de mensajes pendientes. **Volver a iniciar sesión** abre el panel con el inicio de sesión listo y reanuda el trabajo en segundo plano. El mismo aviso se aplica a otras sesiones de modelos.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo, y nunca mientras haya algo en marcha. Si la línea indica que no funciona o que sigue fallando, tu sesión sigue activa y el equipo recibe el aviso.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. **Te necesita** te avisa con tres días de antelación y recibirás un correo. Cuando termine la sesión, recibirás una notificación y también ese correo, si aún no se había enviado. El trabajo en segundo plano espera hasta que vuelvas a iniciar sesión.

**Volver a iniciar sesión** te guía paso a paso: **Abrir Claude** y, después, pegar el código que aparece. Tu Machine le hace una pregunta breve a Claude y te indica si funciona. Si te detienes a mitad del proceso o se rechaza el código, la sesión anterior sigue tal como estaba.

Es posible que, de forma predeterminada, un plan personal de ChatGPT o Claude use tus chats para entrenar modelos: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Cuando OpenClaw hace parte del trabajo

Se está probando en algunas Machine que la gente gestiona por su cuenta, así que puede que la tuya aún no lo haga. Con OpenClaw activado, The Machine hace su propio trabajo y OpenClaw le ayuda. Si un tipo de trabajo, como las rutinas o la lectura de mensajes nuevos, falla dos veces seguidas, OpenClaw se encarga durante un día. **Ajustes**, **Modelo** indica de qué trabajo se encarga y cuándo The Machine vuelve a intentarlo por su cuenta: al cabo de un día o con su próxima actualización.

Alcanzar un límite de uso, que caduque una sesión, quedarse sin internet o pulsar **Detener** no cuenta como un fallo. Si activaste o desactivaste `own_loop` por tu cuenta en `config.json`, se mantiene como lo configuraste. Consulta [Trabajar sin OpenClaw](without-openclaw.md).

## Directo a ChatGPT

Con un plan de ChatGPT, puedes iniciar sesión para The Machine desde **Ajustes**, **Modelo**. Lo que escribas irá directamente a ChatGPT, así que recibirás respuestas antes: respuestas a mensajes, preguntas en Buscar y Ayuda, y cambios en un borrador. Como siempre, cuenta para tu plan de ChatGPT. Solo funciona con ChatGPT Go, Plus, Pro o Business, no con un plan gratuito.

Si tu Machine ya trabaja con tu plan de ChatGPT, puede aparecer una tarjeta en **Tareas** que te pida iniciar sesión otra vez. Hasta que lo hagas, todo seguirá funcionando como hasta ahora. **Más tarde** la oculta durante una semana y puedes usarlo varias veces. El botón sigue disponible en **Ajustes**, **Modelo**.

Después de iniciar sesión, tu Machine cambia automáticamente. Si tu plan no incluye un modelo que hayas elegido o si tu familia hace preguntas a tu Machine, esta seguirá como estaba y **Ajustes**, **Modelo** explicará el motivo.

Si ChatGPT cierra la sesión, tu Machine vuelve a funcionar como antes y te pide que vuelvas a iniciar sesión.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. También se envía lo que lee para las revisiones, los resúmenes y los borradores cuando está activada la opción **También para el trabajo que hace por su cuenta**. Las preguntas que haga alguien de tu familia nunca usan esta sesión.

El inicio de sesión se hace en la página de ChatGPT. Al volver a la app de The Machine, en el móvil o el ordenador, o al ordenador donde se ejecuta tu Machine, la sesión ya estará iniciada.

En otro navegador, pulsa **Abrir en la app de The Machine** e inicia sesión allí. Si no tienes la app, inicia sesión directamente: después de aceptar, aparecerá una página que no se abrirá. Copia su dirección y pégala en la ventana que la espera antes de que pasen 30 minutos. Si pasa más tiempo, vuelve a iniciar sesión para obtener un enlace nuevo. Si la app no se abre, la ventana te muestra estos pasos automáticamente.

¿La has cerrado? **Mostrar**, en **Ajustes**, **Modelo**, vuelve a abrirla.

La sesión se guarda solo en el ordenador o servidor donde se ejecuta tu Machine. No se guarda en ningún otro sitio. Una vez iniciada la sesión, puedes verla y cerrarla desde cualquier dispositivo.

Para usar un plan de ChatGPT Business, un administrador global debe cambiar antes un ajuste: tiene que abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) y seleccionar **Permitido** en **Usar el plan de ChatGPT**. Hasta entonces, ChatGPT indica que tu organización restringe el acceso. ¿No eres administrador? **Copiar una nota para esa persona** incluye el texto que puedes enviar. Después, vuelve a iniciar sesión.

Una vez iniciada la sesión, **También para el trabajo que hace por su cuenta** aparece como segunda opción y está desactivada hasta que la actives. Se aplica a las revisiones, los informes y los borradores que prepara. Estos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver cuánto han usado tus apps y establecer un límite para cada una. Cuando aparezca **Límite de uso alcanzado**, esas respuestas esperarán hasta que ChatGPT vuelva a tener margen.

**Cerrar sesión** la cierra ahí y en tu ordenador. Tu otra sesión de ChatGPT no cambia.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y para Ayuda. Solo verás los modelos y niveles que ofrece tu sesión.

Cuando se publique una versión nueva de un modelo que ya está en tu lista, tu Machine puede añadirla al selector. Lo comprueba a diario, y también después de una actualización o de iniciar sesión. El modelo que estés usando seguirá seleccionado y los modelos que quites seguirán quitados. La IA incluida conserva sus propios modelos.

Un mayor nivel de razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento máximo** recurre a asistentes para las preguntas más difíciles y es la opción que más consume. Las nuevas Machine empiezan con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores preparados por adelantado conservan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de los planes de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar no consume tu plan.

## Margen para tus propios chats

El trabajo en segundo plano deja margen para tus propios chats. Se pausa cuando se ha usado aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta que se ha usado aproximadamente el 90 % del límite semanal. El resto del trabajo usa aproximadamente una séptima parte del límite semanal al día. Las sesiones sin límites, como una clave de API, nunca se pausan.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente de tu lista que cumpla los requisitos y sea del mismo proveedor. Si no hay ningún Sol en la lista, tu Machine añade uno cuando encuentra un modelo que cumple los requisitos. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano sigue usando tu modelo principal. Astra no se usa como alternativa en segundo plano. Tus chats siguen usando el modelo que elegiste.

Si has iniciado sesión en ChatGPT y usas una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol, cuando se permite. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones guardadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño, GPT-6 Luna con ChatGPT o Haiku con Claude, aparta los boletines, las promociones y los avisos de apps que claramente no requieren ninguna acción. Así, las comprobaciones consumen menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra una línea breve una vez que el trabajo en segundo plano se ralentiza: cuando se ha usado aproximadamente el 65 % del límite de 5 horas o el 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta la línea hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine puede ver y usar los reinicios cuando inicies sesión en Codex desde tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esta opción te permite iniciar sesión en Codex con un código, como en el inicio de sesión de ChatGPT.

## Cuando se alcanza un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo espera y después continúa desde donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. Si tienes una Machine alojada y aún no has iniciado sesión en Codex, **Activar reinicios** te permite iniciar sesión primero en Codex. Si no, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de que mires por primera vez, Tareas te lo indica y esa primera comprobación se inicia automáticamente cuando se reinicia el límite. Si una cuenta de clave de API se queda sin crédito, añade crédito con el proveedor. La primera comprobación se iniciará automáticamente en unos minutos. Si una clave de API no tiene límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera que tiene un límite cuando el proveedor la sigue rechazando. En ese caso, el trabajo espera media hora entre intentos.

Los límites de una clave del plan gratuito son demasiado bajos para tu Machine, y esperar no lo soluciona. Cuando una clave del plan gratuito, o una clave de Gemini que no supera una prueba breve, alcanza el límite, **Te necesita** indica: «Tu clave de IA no deja de alcanzar sus límites, como ocurre con las claves del plan gratuito». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** te permite elegir otra IA y **Usar la IA incluida** cambia a ella con una sola pulsación.

Si tu IA no responde a tiempo a la prueba breve o todavía se está iniciando, Tareas muestra «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si el proveedor de IA rechaza tu clave de API o la facturación antes de la primera comprobación, por ejemplo, porque se ha eliminado la clave, la primera comprobación queda en espera. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Comprueba tu saldo, añade una clave nueva o usa otra IA».

Si tu clave funciona, pero no puede usar el modelo principal, The Machine prueba primero otro modelo disponible para tu clave y la primera comprobación se inicia con ese modelo. Si no hay ninguno, **Te necesita** indica qué modelo tienes que permitir. Por ejemplo: «Tu clave de OpenAI no puede usar GPT-6.1 Sol. Permítelo en tu proyecto de OpenAI o usa otra IA».

En una Machine alojada, **Elige tu IA** te permite pegar una clave nueva y **Usar la IA incluida** cambia a ella con una sola pulsación. Cuando la clave nueva responde a una prueba breve, la primera comprobación se inicia automáticamente.

Con otros límites, una Machine alojada que ofrece IA incluida pregunta una vez alcanzado el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe enseguida. En **IA** también verás «Tu sesión funciona. El límite se reinicia a las 16:30». No hace falta que vuelvas a iniciar sesión por un límite.

Después de volver a iniciar sesión en ChatGPT o Claude, **IA** lo prueba con una pregunta breve. Si funciona, la ventana se cierra automáticamente y una breve indicación dice qué IA se encarga ahora del trabajo. Si no funciona, la ventana permanece abierta y explica el motivo. Después de iniciar sesión en ChatGPT, tu Machine se reinicia primero, lo que tarda aproximadamente un minuto.

Tu modelo sigue siendo el principal. La IA incluida solo lo sustituye mientras dure el límite, y el panel indica «Usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicie el límite, tu modelo vuelve a tomar el relevo automáticamente. Cuando se agote el uso mensual de la IA incluida, el límite vuelve a aplicarse como antes.

Cuando se agota la IA incluida del mes y también has iniciado sesión en ChatGPT o Claude, esa IA hace el trabajo hasta que empiece el mes nuevo. En la parte superior del panel se indica, por ejemplo: «Se ha agotado la IA incluida hasta el 1 de enero. ChatGPT hará el trabajo hasta entonces». Después, la IA incluida vuelve automáticamente. Una clave de API solo toma el relevo si ya se usaba para el modelo principal.

**Dejar de usar ChatGPT** lo desactiva y se mantiene así los meses siguientes. Vuelve a activarlo en **Ajustes**, **Modelo**.

Si no tienes una IA propia o también has alcanzado su límite, el trabajo queda en espera. En la parte superior del panel se indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». La línea puede tardar uno o dos minutos en aparecer.

ChatGPT no avisa a tu Machine cuando tu plan vuelve a tener margen, así que la línea no indica una hora. Lo que pediste sigue pendiente: la tarea muestra «Tu IA ha llegado al límite. Seguiré cuando haya espacio». Tu Machine vuelve a comprobarlo aproximadamente cada media hora y continúa automáticamente.

¿Necesitas recuperar margen antes? Pulsa **Hazlo** en una tarea o escribe en su chat: se intentará de inmediato, como máximo una vez por minuto, y, si funciona, el resto también continuará.

Cuando termina tu sesión de ChatGPT o Claude, una tarea queda en espera del mismo modo y muestra, por ejemplo: «ChatGPT ha cerrado sesión. Vuelve a iniciar sesión y seguiré». No se descarta nada de lo que hayas pedido.

## Con una alternativa

Si tu Machine tiene un modelo alternativo en otro plan o proveedor, lo usa cuando se alcanza un límite y el trabajo no queda en espera. En la parte superior del panel se indica: «Se ha alcanzado el límite de ChatGPT. Se está usando tu modelo alternativo». Si el modelo alternativo deja de funcionar, vuelven las pausas.

Si el servicio de IA de una tarea está sobrecargado o deja de responder por un momento, la tarea continúa con una alternativa que hayas configurado y que funcione, aunque ya haya empezado a usar herramientas. Si no hay una alternativa que funcione, espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen usando tu modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, **Cambia tu IA**, debajo del modelo, te permite elegir otra IA. Para elegir otro modelo de la misma IA, ve a la página de configuración de tu Machine, en Tu IA. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

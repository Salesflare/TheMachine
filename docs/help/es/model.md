---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y cuánto ha consumido de los límites de tu plan.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: db27d315713fcd0d
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen tu trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En la línea de cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un mismo modelo se encarga de todo. Si tu plan de ChatGPT o Claude no incluye el modelo elegido, el siguiente modelo más pequeño de tu plan se encarga del trabajo y la línea indica cuál es.

Las IA con las que chateas, como Claude o ChatGPT conectado a tu Machine, son independientes: añadir una, cambiarla o quitarla no modifica nada aquí. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tuya

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya**, y cambiar de opción cuando quieras. La opción incluida no requiere iniciar sesión y usa modelos más pequeños, suficientes para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción tuya usa los modelos más potentes de tu plan. **IA** indica cuál está haciendo el trabajo. Mientras se usa la opción incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia.

La barra aparece llena cuando lo que queda del mes no alcanza para la siguiente solicitud.

Con la opción incluida, se preparan menos tareas por adelantado y se distribuyen para no agotar el uso mensual.

**Tuya** usa la sesión iniciada de tu cuenta de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. Hasta que conectes una IA propia, **IA** lo indica y la opción incluida sigue funcionando. Cuando se agota el uso incluido del mes y aún no tienes una IA propia, también aparece **Conecta tu propio modelo**.

Si cambias a la opción incluida después de alcanzar el límite de tu propio plan, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la opción incluida.

La opción propia se activa solo cuando responde a un mensaje de prueba. Si no responde, la opción incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA alcanzó el límite de uso». **Reintentar** vuelve a probar con tu IA.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se completó el inicio de sesión de ChatGPT o Claude, lo indica en la parte superior de **Tareas**: **Volver a iniciar sesión** te permite iniciar sesión ahí mismo y **Usar la IA incluida** reanuda el trabajo con un solo toque.

En una Machine alojada con una sesión iniciada de ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si se cierra tu sesión de ChatGPT, **Te necesita** te lo indica. Si antes usaste la IA incluida en esta Machine, esta se encarga del trabajo hasta que vuelvas a iniciar sesión.

Durante el horario laboral, tu Machine también te avisa una vez por notificación al móvil, Telegram y correo, según tus ajustes. ¿Sigues sin haber iniciado sesión tres días después? Recibirás otro correo con la cantidad de mensajes que están esperando. **Volver a iniciar sesión** abre el panel con el inicio de sesión listo y reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones de otros modelos.

Cuando The Machine renueva por su cuenta tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo, nunca mientras hay algo en marcha. Si la línea indica que no funciona o que sigue fallando, tu sesión continúa funcionando y el equipo recibe un aviso.

En una Machine alojada, la sesión de Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de que inicies sesión. Tres días antes, **Te necesita** te lo indica y recibirás un correo. Cuando termine, recibirás una notificación y también ese correo si aún no se había enviado. El trabajo en segundo plano espera hasta que vuelvas a iniciar sesión.

**Volver a iniciar sesión** te guía paso a paso: **Abrir Claude** y, luego, pegar el código que aparece. Tu Machine le hace una pregunta breve a Claude y te indica si funciona. Si lo dejas a medias o Claude rechaza el código, tu sesión anterior no cambia.

Es posible que, de forma predeterminada, un plan personal de ChatGPT o Claude use tus chats para entrenar sus modelos: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Cuando OpenClaw se encarga de parte del trabajo

En una Machine que usas por tu cuenta, con OpenClaw activado, The Machine hace su propio trabajo y OpenClaw le echa una mano. Si una tarea de un tipo de trabajo, como las rutinas o la lectura de mensajes nuevos, falla dos veces seguidas, OpenClaw se encarga durante un día. **Ajustes**, **Modelo** indica de qué trabajo se ocupa y cuándo The Machine volverá a intentarlo por su cuenta: al cabo de un día o con la siguiente actualización.

Un límite de uso, una sesión cerrada, la falta de internet o que tú pulses **Detener** no cuentan como fallos. Si activaste o desactivaste `own_loop` en `config.json`, se mantiene tal como lo configuraste. Consulta [Trabajar sin OpenClaw](without-openclaw.md).

## Directamente en ChatGPT

Con un plan de ChatGPT, puedes iniciar sesión para The Machine en **Ajustes**, **Modelo**. Lo que pidas irá directamente a ChatGPT, así que recibirás antes las respuestas: respuestas a mensajes, preguntas en Buscar y Ayuda y cambios en un borrador. Como hasta ahora, cuenta para tu plan de ChatGPT. Solo está disponible con ChatGPT Go, Plus, Pro o Business, no con un plan gratuito.

Si tu Machine ya usa tu plan de ChatGPT, puede aparecer una tarjeta en **Tareas** que te pida iniciar sesión una vez más. Hasta que lo hagas, todo seguirá funcionando como ahora. **Más tarde** oculta la tarjeta durante una semana y puedes usarlo varias veces. El botón sigue en **Ajustes**, **Modelo**.

Después de iniciar sesión, tu Machine cambiará automáticamente. Si tu plan no incluye el modelo que elegiste o alguien de tu familia le hace preguntas a tu Machine, seguirá funcionando como antes y **Ajustes**, **Modelo** indicará el motivo.

Si ChatGPT cierra la sesión, tu Machine vuelve a funcionar como antes y te pide que inicies sesión de nuevo.

En **También para el trabajo que hace por su cuenta**, eliges si las revisiones, los resúmenes y los borradores también usan esta sesión.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. Si activas esta opción, también se envía lo que lea para preparar revisiones, resúmenes y borradores. Las preguntas que haga alguien de tu familia nunca usan esta sesión.

El inicio de sesión se hace en la página de ChatGPT. En la app de The Machine, en tu móvil u ordenador y en el ordenador donde se ejecuta tu Machine, la sesión se inicia automáticamente al volver. En otro navegador, copias una dirección al final: después de aceptar, aparece una página que no se abre. Copia su dirección y pégala en la ventana que está esperándola. ¿La has cerrado? **Mostrar**, en **Ajustes**, **Modelo**, vuelve a abrirla.

La sesión se guarda únicamente en el ordenador o servidor donde se ejecuta tu Machine. Una vez que hayas iniciado sesión, podrás verla y cerrarla desde cualquier dispositivo.

Los planes ChatGPT Business necesitan un ajuste previo: un administrador global debe abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) y establecer **Use ChatGPT plan** en **Allowed**. Hasta entonces, ChatGPT indica que tu organización restringe el acceso. ¿No eres el administrador? **Copia una nota para ellos** incluye el texto que puedes enviarle. Después, vuelve a iniciar sesión.

Una vez que hayas iniciado sesión, **También para el trabajo que hace por su cuenta** ofrece una segunda opción, desactivada hasta que la actives: las revisiones, los resúmenes y los borradores que prepara. Estos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver qué han usado tus aplicaciones y establecer un límite para cada una. Cuando aparece **Límite de uso alcanzado**, esas respuestas esperan hasta que ChatGPT vuelva a tener margen.

**Cerrar sesión** la cierra ahí y en tu ordenador. Tu otra sesión de ChatGPT no cambia.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y para Ayuda. Solo aparecen los modelos y niveles que ofrece tu sesión.

Cuando sale una versión nueva de un modelo que ya está en tu lista, tu Machine puede añadirla al selector. Lo comprueba a diario y después de una actualización o de iniciar sesión. El modelo que estás usando sigue seleccionado y los modelos que quites no vuelven a aparecer. La IA incluida tiene sus propios modelos.

Un nivel de razonamiento más alto ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y consume más que los demás niveles. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para seguir usando los ajustes.

Las comprobaciones, tu perfil y los borradores preparados por adelantado tienen su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has consumido y cuándo se reinicia cada uno. Consultar información no consume tu plan.

## Margen para tus propios chats

El trabajo en segundo plano deja margen para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal. El resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Una sesión sin límites, como una clave de API, nunca se pausa.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente de la misma lista y el mismo proveedor que cumpla los requisitos. Si no hay ningún Sol en la lista, tu Machine añade uno cuando encuentra un modelo que cumple los requisitos. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano sigue usando tu modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats mantienen el modelo que elegiste.

Si has iniciado sesión con ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol cuando está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones guardadas en la caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un breve aviso cuando el trabajo en segundo plano se ralentiza: al llegar a aproximadamente el 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto has consumido y cuántos reinicios quedan. **Usar un reinicio** reinicia los límites después de que lo confirmes. × oculta el aviso hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece ningún aviso.

En una Machine alojada, tu Machine ve y usa los reinicios una vez que Codex haya iniciado sesión en la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Te permite iniciar sesión en Codex con un código, igual que cuando inicias sesión en ChatGPT.

## Cuando se alcanza un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo espera y luego continúa donde se quedó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** reinicia los límites. Si tienes una Machine alojada y Codex no ha iniciado sesión, **Activar reinicios** te permite iniciar sesión en Codex primero. Si no, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de la primera revisión, Tareas lo indica y la primera revisión se inicia automáticamente cuando se reinicia el límite. Si una cuenta con clave de API se queda sin crédito, añade crédito a través del proveedor; la primera revisión se iniciará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el proveedor la sigue rechazando. En ese caso, el trabajo espera media hora entre intentos.

Los límites de las claves gratuitas son demasiado bajos para tu Machine y esperar no lo soluciona. Cuando se alcanza el límite de una clave gratuita o de una clave de Gemini que no puede completar una prueba breve, **Te necesita** indica: «Tu clave de IA alcanza sus límites continuamente, como ocurre con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** cambia de opción con un solo toque.

Si tu IA no responde a tiempo a la prueba breve o todavía se está iniciando, Tareas indica: «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si el proveedor de IA rechaza tu clave de API o la facturación antes de la primera revisión, por ejemplo, porque se ha eliminado la clave, la primera revisión espera. **Te necesita** indica: «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** cambia de opción con un solo toque. Cuando la clave nueva responda a una prueba breve, la primera revisión se iniciará automáticamente.

Para otros límites, una Machine alojada que ofrece la IA incluida pregunta al alcanzar el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe enseguida. En **IA** también aparece: «Tu sesión funciona. El límite se reinicia a las 16:30». No hace falta que vuelvas a iniciar sesión por un límite.

Después de volver a iniciar sesión en ChatGPT o Claude, **IA** comprueba que funciona con una pregunta breve. Indica «Funciona» o cuál es el problema. Después de iniciar sesión en ChatGPT, tu Machine se reinicia primero, lo que tarda aproximadamente un minuto.

Tu modelo propio sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite y el panel indica: «Se está usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicia el límite, tu modelo propio vuelve a encargarse del trabajo automáticamente. Si ya se ha agotado el uso incluido del mes, se aplica el límite como antes.

Cuando se agota la IA incluida del mes y también has iniciado sesión en ChatGPT o Claude, esa IA se encarga del trabajo hasta que empiece el mes nuevo. En la parte superior del panel aparece un aviso, por ejemplo: «Se ha agotado la IA incluida hasta el 1 de enero. ChatGPT se encarga del trabajo hasta entonces». Después, la IA incluida vuelve a estar disponible automáticamente. Una clave de API solo toma el relevo si ya se había usado para ejecutar tu modelo principal.

**Dejar de usar ChatGPT** lo desactiva y se mantiene así los meses siguientes. Vuelve a activarlo en **Ajustes**, **Modelo**.

Si no tienes una IA propia o la tuya también ha alcanzado su límite, el trabajo espera. En la parte superior del panel aparece un aviso, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». La línea puede tardar uno o dos minutos en aparecer.

ChatGPT no avisa a tu Machine cuando tu plan vuelve a tener margen, así que la línea no indica una hora. Lo que pediste sigue pendiente: la tarea indica «Tu IA ha alcanzado el límite. Continuaré cuando haya margen». Tu Machine vuelve a comprobarlo cada media hora, más o menos, y continúa automáticamente.

Si se cierra tu sesión de ChatGPT o Claude, una tarea queda pendiente de la misma manera y muestra, por ejemplo: «Se ha cerrado tu sesión de ChatGPT. Vuelve a iniciar sesión y continuaré». No se pierde nada de lo que pediste.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo en otro plan o proveedor, lo usa cuando se alcanza un límite y no deja ningún trabajo en espera. En la parte superior del panel aparece: «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está sobrecargado o deja de responder por un momento, la tarea continúa con un modelo alternativo que hayas configurado y que funcione, aunque ya haya empezado a usar herramientas. Si no hay ningún modelo alternativo que funcione, espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen usando el modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambia tu IA**, debajo del modelo. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

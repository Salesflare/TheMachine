---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan has usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 46f7ee2cb87c6b50
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen tu trabajo y cómo has iniciado sesión, por ejemplo con ChatGPT. En la línea de cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** cuando un solo modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectado a tu Machine, son independientes: añadir una, cambiarla o quitarla no afecta a nada de aquí. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tu propia IA

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya**, y cambiar de opción cuando quieras. La opción Incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción Tuya usa los modelos más potentes de tu plan. **IA** indica cuál está haciendo el trabajo. Mientras se usa la opción Incluida, una barra muestra cuánto has consumido este mes y cuándo se restablece.

La barra aparece llena cuando lo que queda del mes no basta para la próxima solicitud.

Con la opción Incluida se preparan menos tareas por adelantado, a un ritmo que evita consumir todo el uso del mes.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre Tu IA en tu cuenta, donde puedes iniciar sesión. Hasta que conectes una IA propia, **IA** lo indica y la opción Incluida sigue funcionando. Cuando se agota el uso incluido del mes y aún no tienes una IA propia, también aparece **Conecta tu propio modelo**.

Si cambias a la opción Incluida después de alcanzar el límite de tu propio plan, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la opción Incluida.

Tu IA propia solo se hace cargo cuando responde a un mensaje de prueba. Si no responde, la opción Incluida sigue funcionando y **IA** explica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con tu IA propia.

Si una Machine alojada no tiene ninguna IA operativa, por ejemplo porque no se completó el inicio de sesión de ChatGPT o Claude, aparece un aviso en la parte superior de **Tareas**: **Volver a iniciar sesión** te permite iniciar sesión ahí mismo y **Usar la IA incluida** reanuda el trabajo con una sola pulsación.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si termina tu sesión de ChatGPT, **Te necesita** te lo indica. Si ya habías usado la IA incluida en esta Machine, esta se encarga del trabajo hasta que vuelvas a iniciar sesión.

Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación en el móvil, Telegram y correo, según tus ajustes. ¿Sigues sin iniciar sesión tres días después? Recibirás otro correo con el número de mensajes pendientes. **Volver a iniciar sesión** abre el panel con el inicio de sesión listo y reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones de otros modelos.

Si The Machine mantiene renovada tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras se está ejecutando algo. Si la línea indica que no está funcionando o que sigue dando error, tu sesión sigue activa y el equipo recibe un aviso.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de iniciar sesión. Tres días antes, **Te necesita** te lo indica y recibes un correo. Cuando termine, recibirás una notificación y ese correo si aún no se había enviado. Hasta que vuelvas a iniciar sesión, el trabajo en segundo plano se detiene.

**Volver a iniciar sesión** te guía paso a paso: primero, **Abrir Claude** y, después, pegar el código que aparece. Tu Machine hace una pregunta breve a Claude y te indica si funciona. Si abandonas el proceso a medias o rechazan el código, tu sesión anterior no cambia.

Es posible que un plan personal de ChatGPT o Claude use tus chats para entrenar modelos de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste del proveedor y **Hecho** oculta la línea.

## Directo a ChatGPT

Con un plan de ChatGPT puedes iniciar sesión para The Machine, en **Ajustes**, **Modelo**. Lo que pidas se envía directamente a ChatGPT, así que recibes respuestas antes: respuestas, preguntas en Buscar y Ayuda, y cambios en un borrador. Como hasta ahora, cuenta para tu plan de ChatGPT. Solo está disponible con ChatGPT Go, Plus, Pro o Business, no con un plan gratuito.

Si tu Machine ya funciona con tu plan de ChatGPT, puede aparecer una tarjeta en **Tareas** para pedirte que vuelvas a iniciar sesión. Hasta entonces, todo funciona como ahora. **Más tarde** la oculta durante una semana. Puedes hacerlo unas cuantas veces; el botón sigue en **Ajustes**, **Modelo**.

Cuando inicies sesión, tu Machine cambiará automáticamente. Si tu plan no incluye un modelo que hayas elegido o si alguien de tu familia hace preguntas a tu Machine, seguirá funcionando como antes y **Ajustes**, **Modelo** explicará el motivo.

Si ChatGPT termina la sesión, tu Machine volverá a funcionar como antes y te pedirá que inicies sesión de nuevo.

En **También para el trabajo que hace por su cuenta** puedes elegir si las revisiones, los informes y los borradores también usan esta sesión.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. Si activas la opción, también se envía lo que lea para las revisiones, los informes y los borradores. Las preguntas de alguien de tu familia nunca usan esta sesión.

El inicio de sesión se realiza en la página de ChatGPT. En la aplicación de The Machine, en tu móvil u ordenador y en el ordenador donde se ejecuta tu Machine, la sesión se inicia automáticamente al volver. En otro navegador, copia una dirección al final del proceso: después de aceptar, aparece una página que no se abre. Copia su dirección y pégala en la ventana que está esperándola. ¿La has cerrado? **Mostrar**, en **Ajustes**, **Modelo**, la vuelve a abrir.

La sesión se guarda únicamente en el ordenador o servidor donde se ejecuta tu Machine. Una vez que has iniciado sesión, puedes verla y cerrarla desde cualquier dispositivo.

Un plan ChatGPT Business requiere que configures primero una opción: un administrador global debe abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) y establecer **Usar el plan de ChatGPT** como **Permitido**. Hasta entonces, ChatGPT indicará que tu organización restringe el acceso. ¿No eres el administrador? **Copia una nota para ellos** incluye el texto que puedes enviarle. Después, vuelve a iniciar sesión.

Una vez iniciada la sesión, **También para el trabajo que hace por su cuenta** es una segunda opción, desactivada hasta que la actives: se aplica a las revisiones, los informes y los borradores que prepara. Esos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver qué han usado tus aplicaciones y establecer un límite para cada una. Cuando aparece **Límite de uso alcanzado**, las respuestas esperan hasta que ChatGPT vuelva a tener capacidad.

**Cerrar sesión** la cierra ahí y en tu ordenador. Tu otra sesión de ChatGPT sigue igual.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo verás los modelos y niveles disponibles con tu sesión.

Cuando salga una versión nueva de un modelo que ya esté en tu lista, tu Machine puede añadirla al selector. Lo comprueba a diario y después de una actualización o de iniciar sesión. El modelo que tengas seleccionado seguirá seleccionado y los modelos que quites seguirán quitados. La IA incluida tiene sus propios modelos.

Un mayor razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a modelos auxiliares para las preguntas más difíciles y es la opción que más consume. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento que aparece debajo del cuadro de mensaje. Elige de nuevo la opción de Ajustes para seguir lo que hayas configurado allí.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se restablece cada límite. Consultar esta información no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal; el resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Las sesiones sin límites, como las de una clave de API, nunca se pausan.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente que cumpla los requisitos de tu lista y sea del mismo proveedor. Si no hay ningún modelo Sol en la lista, tu Machine añade uno cuando encuentra uno que cumple los requisitos. Hasta entonces, o si quitas el único modelo Sol, el trabajo en segundo plano sigue usando tu modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats conservan el modelo que hayas elegido.

Con una sesión de ChatGPT y una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol cuando está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones guardadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta boletines, promociones y avisos de aplicaciones que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de una persona, una factura, una alerta de seguridad o un código de inicio de sesión.

## Antes de alcanzar un límite

Si tu plan de ChatGPT aún tiene reinicios disponibles, Tareas muestra un breve aviso cuando el trabajo en segundo plano empieza a ralentizarse: aproximadamente al llegar al 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios quedan. **Usar un reinicio** reinicia los límites cuando lo confirmas. × oculta el aviso hasta que se restablezca ese límite. Si no tienes reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex en tu Machine ha iniciado sesión en la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Al pulsarlo, inicias sesión en Codex con un código, como al iniciar sesión en ChatGPT.

## Cuando se alcanza un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo espera y luego continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** reinicia los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** te permite iniciar sesión en Codex primero. Si no, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de que consultes la información por primera vez, Tareas te lo indica y la primera revisión empieza automáticamente cuando se restablece el límite. Si una cuenta con clave de API se queda sin crédito, añade crédito con tu proveedor; la primera revisión empezará automáticamente en unos minutos. Una clave de API sin límites de uso consultables, como una clave gratuita de Gemini, se considera limitada si el proveedor sigue rechazándola: en ese caso, el trabajo espera media hora entre intentos.

Los límites de una clave gratuita son demasiado bajos para tu Machine, y esperar no lo soluciona. Cuando una clave gratuita, o una clave de Gemini que no puede superar una prueba breve, alcanza su límite, **Te necesita** indica: «Tu clave de IA alcanza sus límites continuamente, como ocurre con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** permite cambiar con una sola pulsación.

Si tu IA no responde a tiempo a la prueba breve o todavía se está iniciando, Tareas indica: «Tu IA aún no ha respondido. Lo volverá a intentar en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si tu proveedor de IA rechaza tu clave de API o la facturación antes de la primera revisión, por ejemplo porque se ha eliminado la clave, la revisión queda en espera. **Te necesita** indica: «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** permite cambiar con una sola pulsación. Cuando la clave nueva supere una prueba breve, la primera revisión empezará automáticamente.

Para otros límites, una Machine alojada que ofrece IA incluida te lo pregunta al alcanzarse el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se restablezca?». **Usar la IA incluida** permite que tu trabajo continúe enseguida. En **IA** también verás «Tu sesión funciona. El límite se restablece a las 16:30». No hace falta que vuelvas a iniciar sesión por un límite.

Después de volver a iniciar sesión en ChatGPT o Claude, **IA** hace una prueba con una pregunta breve. Indica «Funciona» o explica qué falla. Después de iniciar sesión en ChatGPT, tu Machine primero vuelve a arrancar, lo que tarda aproximadamente un minuto.

Tu modelo propio sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite, y el panel indica «Usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Cuando se restablezca, tu modelo propio volverá a hacerse cargo automáticamente. Si ya se ha agotado el uso incluido del mes, el límite se aplica de nuevo como antes.

Cuando se agota la IA incluida del mes y también has iniciado sesión en ChatGPT o Claude, esa IA se encarga del trabajo hasta el mes siguiente. En la parte superior del panel se indica, por ejemplo: «La IA incluida se ha agotado hasta el 1 de enero. ChatGPT se encarga del trabajo hasta entonces». Después, la IA incluida vuelve a estar disponible automáticamente. Una clave de API solo se hace cargo si ya se usaba para tu modelo principal.

**Dejar de usar ChatGPT** lo desactiva y seguirá desactivado los meses siguientes. Vuelve a activarlo en Ajustes, **Modelo**.

Si no tienes una IA propia o también has alcanzado el límite de la tuya, el trabajo espera. En la parte superior del panel se indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se restablece el 1 de enero». El aviso puede tardar uno o dos minutos en aparecer.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, este se hace cargo al alcanzarse un límite y el trabajo no se detiene. En la parte superior del panel se indica: «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está sobrecargado o deja de responder durante un rato, la tarea continúa con un modelo alternativo operativo que hayas configurado, incluso si ya había empezado a usar herramientas. Si no hay un modelo alternativo operativo, la tarea espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen empezando con el modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambia tu IA**, debajo del modelo. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

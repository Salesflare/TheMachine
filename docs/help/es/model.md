---
title: Modelo
area: settings
summary: Qué modelo de IA te responde, cuánto razona y cuánto ha usado de los límites de tu plan.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 35f8614d48350083
---
En **Ajustes**, **Modelo** puedes ver qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un mismo modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectadas a tu Machine, son independientes. Añadirlas, cambiar de una a otra o eliminarlas no afecta a nada de aquí. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tuya

Si tu cuenta alojada lo ofrece, **IA** te permite elegir **Incluida** o **Tuya** y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La tuya usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se restablece.

La barra se llena del todo cuando lo que queda de mes no alcanza para la siguiente solicitud.

Con la IA incluida se preparan menos tareas por adelantado, a un ritmo que evita agotar el uso del mes.

**Tuya** usa tu sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La IA incluida sigue funcionando hasta que conectes un modelo propio. Cuando se agota el uso mensual incluido, también aparece **Conecta tu propio modelo**. Si cambias a la IA incluida después de alcanzar el límite de tu propio plan, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la IA incluida.

Tu modelo empieza a usarse solo cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** explica el motivo, por ejemplo: «Tu IA no ha respondido a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con tu modelo.

Si una Machine alojada no tiene ninguna IA operativa, por ejemplo, porque no se completó el inicio de sesión de ChatGPT o Claude, lo indica en **Te necesita**. **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** permite reanudar el trabajo con un solo toque.

En una Machine alojada con una sesión de ChatGPT, el modelo principal es GPT-6.2 Sol, que responde más rápido que GPT-6.1 Sol por el mismo precio.

Si termina tu sesión de ChatGPT, **Te necesita** te lo indica. Durante el horario laboral, tu Machine también te avisa una vez por notificación al móvil, Telegram y correo, según tus ajustes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. También se aplica el mismo aviso a las sesiones de otros modelos.

Si The Machine renueva tu sesión de ChatGPT automáticamente, aparece **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras haya algo en marcha. Si el mensaje indica que no está funcionando o que sigue fallando, tu sesión continúa activa y el equipo recibe un aviso.

En una Machine alojada, una sesión de Claude dura alrededor de un año. Con `claude auth login`, termina unas cuatro semanas después de iniciar sesión. **Te necesita** te avisa con tres días de antelación y recibirás un correo. Cuando termine, recibirás una notificación y también ese correo si todavía no te había llegado. Hasta que vuelvas a iniciar sesión, el trabajo en segundo plano queda en pausa. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Un plan personal de ChatGPT o Claude puede usar tus chats para entrenar modelos de forma predeterminada. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta el mensaje.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para los chats de tareas y Ayuda. Solo verás los modelos y niveles que ofrece tu sesión.

Cuando se publique una versión más reciente de un modelo que ya está en tu lista, tu Machine podrá añadirla al selector. Lo comprueba a diario y después de una actualización o de iniciar sesión. Se mantiene seleccionado el modelo que estés usando y los modelos que elimines seguirán eliminados. La IA incluida tiene sus propios modelos.

Un mayor nivel de razonamiento permite responder mejor a preguntas difíciles, pero tarda más y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y es el que más consume. Una Machine nueva empieza con **Razonamiento bajo**, que ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción **Ajustes** para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores preparados por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se restablece cada límite. Consultar el uso no consume tu plan.

## Espacio para tus chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se ha usado alrededor del 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta que se haya usado alrededor del 90 % del límite semanal. El resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Las sesiones sin límites, como las que usan una clave de API, no se pausan nunca.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente de tu lista que cumpla los requisitos y sea del mismo proveedor. Si la lista no tiene ningún Sol, tu Machine añade uno cuando encuentra un modelo que cumple los requisitos. Hasta entonces, o si eliminas el único Sol, el trabajo en segundo plano sigue usando tu modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats mantienen el modelo que has elegido.

Si has iniciado sesión en ChatGPT y tu versión de OpenClaw es anterior a 2026.11.10, cuando se permita, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones almacenadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT y Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueba si escribe una persona, llega una factura, hay una alerta de seguridad o se recibe un código de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios disponibles, Tareas muestra un breve aviso cuando el trabajo en segundo plano se ralentiza: cuando se ha usado alrededor del 65 % del límite de 5 horas o el 90 % del límite semanal. Indica cuánto se ha usado y cuántos reinicios quedan. **Usar un reinicio** restablece los límites cuando lo confirmas. × oculta el aviso hasta que se restablezca ese límite. Si no quedan reinicios, no aparece ningún aviso nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex está conectado en tu Machine a la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex en la página de configuración, donde puedes iniciar sesión con un código, igual que con tu sesión de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo queda en pausa y luego continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de la primera revisión, Tareas te lo indica y la primera revisión empieza automáticamente cuando se restablece el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito con tu proveedor. La primera revisión empezará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, cuenta como limitada si el proveedor la sigue rechazando. En ese caso, el trabajo espera media hora entre cada intento.

Los límites de las claves del nivel gratuito son demasiado bajos para tu Machine, y esperar no lo soluciona. Cuando una clave del nivel gratuito, o una clave de Gemini que no puede completar una prueba breve, alcanza su límite, **Te necesita** muestra «Tu clave de IA alcanza continuamente sus límites, como suele ocurrir con las claves del nivel gratuito». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** permite cambiar con un solo toque.

Si tu proveedor de IA rechaza tu clave de API antes de la primera revisión, por ejemplo, porque se ha eliminado, la revisión queda en pausa. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Añade una clave nueva o usa otra IA». En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** permite cambiar con un solo toque. Cuando la clave nueva responde a una prueba breve, la primera revisión empieza automáticamente.

Para otros límites, si una Machine alojada ofrece la IA incluida, al alcanzar el límite te pregunta: «Has alcanzado el límite de ChatGPT. ¿Quieres seguir con la IA incluida hasta que se restablezca?». **Usar la IA incluida** permite que el trabajo continúe enseguida. También aparece el mismo mensaje en el paso de IA de la página de configuración.

Tu modelo sigue siendo el principal: la IA incluida solo lo sustituye mientras dura el límite, y el panel indica «Usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Cuando se restablece el límite, tu modelo vuelve a usarse automáticamente. Cuando se agota el uso mensual incluido, el trabajo vuelve a quedar en pausa como antes.

Si la IA incluida es tu modelo principal y se agota el uso del mes, el trabajo queda en pausa hasta el mes siguiente. En la parte superior del panel se indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se restablece el 1 de enero». Para continuar antes, cambia a tu propio modelo en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, lo usa cuando se alcanza un límite y el trabajo no se detiene. En la parte superior del panel se indica «Se ha alcanzado el límite de ChatGPT. Usando tu modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está sobrecargado o deja de responder durante un tiempo, la tarea continúa con el modelo alternativo que hayas configurado, aunque ya haya empezado a usar herramientas. Si no hay ningún modelo alternativo operativo, la tarea queda en pausa y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen empezando con el modelo que usas habitualmente.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

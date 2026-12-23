---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c77c64bb09123d6
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen tu trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. La línea de cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** cuando un solo modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectados a tu Machine, son independientes: añadir una, cambiarla o quitarla no afecta a esto. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tuya

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya** y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, suficientes para el día a día: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La IA tuya usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia.

La barra se llena cuando lo que queda del mes no basta para la siguiente solicitud.

Con la IA incluida, se preparan menos tareas por adelantado y se distribuyen para que no consuman todo el uso mensual.

La IA **Tuya** usa tu inicio de sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre Tu IA en tu cuenta, donde puedes iniciar sesión. La IA incluida sigue funcionando hasta que conectes un modelo propio. Cuando se agota el uso mensual de la IA incluida, también aparece **Conecta tu propio modelo**. Si cambias a la IA incluida después de alcanzar el límite de tu plan propio, el trabajo puede continuar de inmediato: los límites de tu plan no afectan a la IA incluida.

La IA tuya solo toma el relevo cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a intentarlo con la IA tuya.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, aparece un aviso en la parte superior de **Tareas**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** permite reanudar el trabajo con un solo toque.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si se cierra tu sesión de ChatGPT, **Te necesita** te avisa. Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación al móvil, Telegram y correo, según tus ajustes. ¿Sigues sin haber iniciado sesión tres días después? Recibirás otro correo con el número de mensajes pendientes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones de otros modelos.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras se está ejecutando algo. Si la línea indica que no funciona o sigue fallando, podrás seguir usando tu sesión y el equipo se enterará.

En una Machine alojada, la sesión de Claude dura aproximadamente un año. Con `claude auth login`, caduca unas cuatro semanas después de iniciar sesión. **Te necesita** te avisa tres días antes y recibirás un correo. Cuando caduque, recibirás una notificación y ese correo si aún no se había enviado. El trabajo en segundo plano espera hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda de inmediato.

Es posible que un plan personal de ChatGPT o Claude use tus chats para entrenar modelos de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Directo a ChatGPT

En un ordenador propio, tu Machine puede mostrar **Continuar con ChatGPT** en **Ajustes**, **Modelo** (desactivado por ahora, `chatgpt_own_sign_in` en config.json). Lo que escribas irá directamente a ChatGPT, así que recibirás respuestas antes: respuestas, preguntas en Buscar y Ayuda, y cambios en un borrador. Como hasta ahora, cuenta para tu plan de ChatGPT.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. Las preguntas que haga alguien de tu Family nunca usan esta sesión.

El inicio de sesión se realiza en la página de ChatGPT, en un navegador del ordenador donde funciona tu Machine. El botón solo aparece ahí, no en tu móvil ni en otro ordenador, y tu Machine mantiene la sesión iniciada solo en ese ordenador. Cuando hayas iniciado sesión, podrás ver esta opción y cerrar sesión desde cualquier dispositivo.

Para usar un plan ChatGPT Business, primero hay que cambiar un ajuste: un administrador global debe abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) y cambiar **Use ChatGPT plan** a **Allowed**. Hasta entonces, ChatGPT indicará que tu organización restringe el acceso. ¿No eres el administrador? **Copia una nota para tu administrador** contiene el texto que puedes enviarle. Después, vuelve a pulsar **Continuar con ChatGPT**.

Cuando hayas iniciado sesión, **También para el trabajo que hace por su cuenta** aparecerá como segunda opción, desactivada hasta que la actives. Se aplica a las revisiones, los informes y los borradores que prepara. Esos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver qué han usado tus aplicaciones y establecer un límite para cada una. Cuando aparezca **Límite de uso alcanzado**, esas respuestas esperarán hasta que ChatGPT vuelva a tener capacidad.

**Cerrar sesión** la cierra también en tu ordenador. Tu otra sesión de ChatGPT no cambia.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y para Ayuda. Solo verás los modelos y niveles que ofrezca tu sesión.

Cuando se publique una versión nueva de un modelo que ya está en tu lista, tu Machine puede añadirla al selector. Lo comprueba a diario y después de una actualización o de iniciar sesión. El modelo que tienes seleccionado no cambia y los modelos que quites seguirán fuera de la lista. La IA incluida mantiene sus propios modelos.

Un mayor nivel de razonamiento permite responder mejor a preguntas difíciles, pero tarda más y consume más de tu plan. **Razonamiento ultra** usa modelos auxiliares para las preguntas más difíciles y consume más que los demás niveles. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para seguir los ajustes generales.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta alcanzar aproximadamente el 90 % del límite semanal; el resto del trabajo usa alrededor de una séptima parte del límite semanal al día. Una sesión sin límites, como una clave de API, nunca se pausa.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol apto más reciente de tu lista del mismo proveedor. Si no hay ningún modelo Sol en la lista, tu Machine añade uno cuando encuentra un modelo apto. Hasta entonces, o si quitas el único modelo Sol, el trabajo en segundo plano sigue usando tu modelo principal. Astra no se usa como modelo alternativo para el trabajo en segundo plano. Tus chats mantienen el modelo que has elegido.

Si has iniciado sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol cuando está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones almacenadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT y Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si todavía tienes reinicios disponibles en tu plan de ChatGPT, en Tareas aparecerá un breve aviso cuando el trabajo en segundo plano empiece a ralentizarse: al alcanzar aproximadamente el 65 % del límite de 5 horas o el 90 % del límite semanal. El aviso indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** reinicia los límites cuando lo confirmes. × oculta el aviso hasta que se reinicie ese límite. Si no tienes reinicios, no aparece ningún aviso.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando hayas iniciado sesión en Codex en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esta opción abre el paso de Codex en la página de configuración, donde puedes iniciar sesión con un código, igual que con tu sesión de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo espera y luego continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT incluye reinicios, **Usar un reinicio** reinicia los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. Si no, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de que puedas echar un primer vistazo, Tareas te lo indicará y ese primer vistazo empezará automáticamente cuando se reinicie el límite. Si una cuenta con clave de API se queda sin crédito, añade crédito con el proveedor. El primer vistazo empezará automáticamente en unos minutos. Si una clave de API no tiene límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada cuando el proveedor la rechaza una y otra vez. En ese caso, el trabajo espera media hora entre intentos.

Los límites de las claves gratuitas son demasiado bajos para tu Machine, y esperar no lo soluciona. Si una clave gratuita, o una clave de Gemini que no puede completar una prueba breve, alcanza el límite, **Te necesita** muestra «Tu clave de IA sigue alcanzando sus límites, como ocurre con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** cambia de opción con un solo toque.

Si tu IA no responde a tiempo a la prueba breve o OpenClaw todavía se está iniciando, Tareas indica: «Tu IA aún no ha respondido. Lo volverá a intentar en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si el proveedor de IA rechaza tu clave de API o la facturación antes de que puedas echar un primer vistazo, por ejemplo, porque se ha eliminado la clave, el primer vistazo espera. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** cambia de opción con un solo toque. Cuando la nueva clave responda a una prueba breve, el primer vistazo empezará automáticamente.

Para otros límites, una Machine alojada que ofrece la IA incluida te preguntará al alcanzarlos: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite reanudar el trabajo de inmediato. El mismo aviso aparece en el paso de IA de la página de configuración.

Tu modelo sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite, y el panel indica «Usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicie, tu modelo volverá a tomar el relevo automáticamente. Si se agota el uso mensual de la IA incluida, el trabajo volverá a esperar como antes.

Cuando la IA incluida sea tu modelo principal y se agote el uso mensual, el trabajo esperará hasta el mes siguiente. El panel lo indicará, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». Para continuar antes, cambia a tu modelo en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, este toma el relevo al alcanzar un límite y el trabajo no se detiene. En la parte superior del panel se indica: «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está sobrecargado o deja de responder por un momento, la tarea continúa con un modelo alternativo que hayas configurado y que funcione, aunque ya haya empezado a usar herramientas. Si no hay ningún modelo alternativo que funcione, espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen empezando con tu modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

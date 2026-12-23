---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y cuánto ha consumido de los límites de tu plan.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: bb980f6589511ca1
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. Cada línea indica para qué se usa cada modelo: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectado a tu Machine, son independientes. Añadir una, cambiarla o quitarla no afecta a esta sección. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tuya

Si tu cuenta alojada ofrece esta opción, **IA** te permite elegir **Incluida** o **Tuya** y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el día a día: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La tuya usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia el límite.

La barra se llena cuando lo que queda del mes no basta para la siguiente solicitud.

Con la IA incluida, se preparan menos tareas con antelación y el ritmo se ajusta para no agotar el límite mensual.

**Tuya** usa tu inicio de sesión de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre Tu IA en tu cuenta, donde puedes iniciar sesión. La IA incluida sigue funcionando hasta que conectes una propia. Cuando se agote el uso mensual incluido, también aparecerá **Conecta tu propio modelo**. Si cambias a la IA incluida después de alcanzar el límite de tu plan, el trabajo puede continuar al momento: los límites de tu plan no afectan a la IA incluida.

La tuya solo empieza a usarse cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Has alcanzado el límite de uso de tu IA». **Reintentar** vuelve a probar con la tuya.

Si una Machine alojada no tiene ninguna IA que funcione, por ejemplo, porque no se completó el inicio de sesión de ChatGPT o Claude, se indica en la parte superior de **Tareas**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** pone el trabajo en marcha con una sola pulsación.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si tu sesión de ChatGPT caduca, **Te necesita** te lo indica. Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación en el móvil, Telegram y correo, según tus ajustes. ¿Sigues sin haber iniciado sesión tres días después? Recibirás otro correo con el número de mensajes pendientes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. Lo mismo se aplica a las sesiones de otros modelos.

Si The Machine mantiene activa tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras hay algo en marcha. Si la línea indica que no funciona o que sigue fallando, tu sesión continúa activa y el equipo se entera.

En una Machine alojada, la sesión de Claude dura alrededor de un año. Con `claude auth login`, caduca unas cuatro semanas después de iniciar sesión. **Te necesita** te avisa con tres días de antelación y recibirás un correo. Cuando caduque, recibirás una notificación y también ese correo si aún no se había enviado. El trabajo en segundo plano se detiene hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda al momento.

Es posible que, de forma predeterminada, un plan personal de ChatGPT o Claude use tus chats para entrenar sus modelos: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente y **Hecho** oculta la línea.

## Directamente en ChatGPT

En un ordenador propio, tu Machine puede ofrecer **Continuar con ChatGPT** en **Ajustes**, **Modelo** (desactivado por ahora; `chatgpt_own_sign_in` en config.json). Lo que pidas se envía directamente a ChatGPT para que recibas respuestas antes: respuestas, preguntas en Buscar y Ayuda, y cambios en un borrador. Como hasta ahora, cuenta para el límite de tu plan de ChatGPT.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. Las preguntas que haga alguien de tu familia nunca usan esta sesión.

El inicio de sesión se hace en la página de ChatGPT. En la app de The Machine, en tu móvil u ordenador y en el ordenador donde funciona tu Machine, la sesión se inicia automáticamente al volver. En otro navegador, tendrás que copiar una dirección al final: después de aceptar, aparece una página que no se abre. Copia su dirección y pégala en **Ajustes**, **Modelo**.

Tu Machine guarda la sesión solo en su propio ordenador. Una vez iniciada, puedes verla y cerrarla desde cualquier dispositivo.

Para usar un plan ChatGPT Business, primero hace falta un ajuste: un administrador global debe abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) y cambiar **Use ChatGPT plan** a **Allowed**. Hasta entonces, ChatGPT indica que tu organización restringe el acceso. ¿No eres administrador? **Copia una nota para ellos** incluye el texto que puedes enviar. Después, vuelve a pulsar **Continuar con ChatGPT**.

Cuando hayas iniciado sesión, **También para el trabajo que hace por su cuenta** es una segunda opción, desactivada hasta que la actives. Se aplica a las revisiones, los resúmenes y los borradores que prepara. Esos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver cuánto han usado tus apps y fijar un límite para cada una. Si aparece **Límite de uso alcanzado**, esas respuestas esperan hasta que ChatGPT vuelva a tener capacidad.

**Cerrar sesión** la cierra allí y en tu ordenador. Tu otra sesión de ChatGPT no cambia.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo verás los modelos y niveles disponibles con tu sesión.

Cuando salga una versión nueva de un modelo que ya esté en tu lista, tu Machine puede añadirla al selector. La lista se comprueba a diario y después de una actualización o de iniciar sesión. El modelo que estés usando seguirá seleccionado y los modelos que quites no volverán a aparecer. La IA incluida tiene sus propios modelos.

Un mayor razonamiento mejora las respuestas a preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y consume más que los demás niveles. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento bajo el cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores preparados con antelación usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, verás cuánto has consumido y cuándo se reinicia cada uno. Consultar nunca consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se ha consumido alrededor del 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta que se consume alrededor del 90 % del límite semanal. El resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Las sesiones sin límites, como las de una clave de API, nunca se pausan.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente que cumpla los requisitos de tu lista y sea del mismo proveedor. Si no hay ningún Sol en la lista, tu Machine añade uno cuando encuentra un modelo que cumple los requisitos. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano sigue usando el modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats mantienen el modelo que elegiste.

Si has iniciado sesión en ChatGPT y usas una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en vez de GPT-6.2 Sol cuando está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones guardadas en caché, así que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT o Haiku con Claude) aparta boletines, promociones y avisos de apps que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Aun así, puedes buscarlos. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, **Tareas** muestra un aviso breve cuando el trabajo en segundo plano se ralentiza: al alcanzar alrededor del 65 % del límite de 5 horas o el 90 % del límite semanal. Indica cuánto has consumido y cuántos reinicios quedan. **Usar un reinicio** reinicia los límites después de que lo confirmes. × oculta el aviso hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece ningún aviso.

En una Machine alojada, tu Machine puede ver y usar los reinicios cuando Codex en tu Machine haya iniciado sesión en la misma cuenta de ChatGPT. Hasta entonces, **Tareas** y **Ajustes** muestran **Activar reinicios**. Se abre la sección de Codex de tu página de configuración, donde inicias sesión con un código, igual que con ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo espera y después continúa donde se quedó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** reinicia los límites. Si tienes una Machine alojada y no has iniciado sesión en Codex, **Activar reinicios** abre tu página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de tu primera revisión, **Tareas** lo indica y la primera revisión empieza automáticamente cuando se reinicia el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito con tu proveedor. La primera revisión empezará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el proveedor sigue rechazándola: en ese caso, el trabajo espera media hora entre intentos.

Los límites de las claves gratuitas son demasiado bajos para tu Machine y esperar no lo soluciona. Si una clave gratuita, o una clave de Gemini que no puede realizar una prueba breve, alcanza su límite, **Te necesita** indica: «Tu clave de IA alcanza sus límites constantemente, como suele pasar con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** permite cambiar con una sola pulsación.

Si tu IA no responde a tiempo a su prueba breve o OpenClaw todavía se está iniciando, **Tareas** indica: «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si tu proveedor de IA rechaza tu clave de API o la facturación antes de tu primera revisión, por ejemplo, porque se ha eliminado la clave, la primera revisión espera. **Te necesita** indica: «Tu clave de API ha dejado de funcionar. Comprueba el crédito, añade otra clave o usa otra IA».

En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** permite cambiar con una sola pulsación. Cuando la clave nueva responda a una prueba breve, la primera revisión empezará automáticamente.

Para otros límites, si tienes una Machine alojada con IA incluida, al alcanzar el límite se te pregunta una vez: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe al momento. El mismo aviso aparece en la sección de IA de tu página de configuración.

Tu modelo sigue siendo el principal. La IA incluida solo lo sustituye mientras dura el límite y el panel indica: «Usando la IA incluida hasta que se reinicie el límite de ChatGPT a las 18:30». Después del reinicio, el modelo propio vuelve a hacerse cargo automáticamente. Cuando se agote el uso mensual incluido, el trabajo vuelve a esperar como antes.

Si la IA incluida es tu modelo principal y se agota el uso del mes, el trabajo espera hasta el mes siguiente y la parte superior del panel lo indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». Para continuar antes, cambia a tu modelo en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, se hace cargo cuando se alcanza un límite y el trabajo no espera. En la parte superior del panel aparece: «Se ha alcanzado el límite de ChatGPT. Usando tu modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está sobrecargado o deja de responder por un momento, la tarea continúa con un modelo alternativo que hayas configurado y que funcione, aunque ya haya empezado a usar herramientas. Si no hay ningún modelo alternativo que funcione, espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen empezando con el modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en tu página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

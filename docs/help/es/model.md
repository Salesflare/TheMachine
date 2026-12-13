---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 56e0b18fb398fe3f
---
En **Ajustes**, **Modelo** puedes ver qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En la línea de cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un mismo modelo se encarga de todo.

## IA incluida o tu propio modelo

Si está disponible en tu cuenta alojada, **IA** te permite elegir entre **Incluida** y **Tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere que inicies sesión y usa modelos más pequeños, adecuados para el uso diario: para los borradores usa GPT-6.1 Terra y para todo lo demás, GPT-6 Luna. Tu propia IA usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra indica cuánto has usado este mes y cuándo se reinicia.

La barra aparece llena cuando lo que queda del mes no alcanza para la siguiente solicitud.

Con la IA incluida se preparan menos tareas de antemano, a un ritmo que evita agotar el uso del mes.

**Tuya** usa tu cuenta de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La IA incluida sigue funcionando hasta que conectes un modelo propio. Cuando se agota el uso de la IA incluida del mes, también aparece **Conecta tu propio modelo**. Si cambias a la IA incluida después de alcanzar el límite de tu propio plan, el trabajo puede continuar de inmediato: los límites de tu plan no afectan a la IA incluida.

Tu propio modelo solo se activa cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Tu IA alcanzó su límite de uso». **Reintentar** vuelve a probar con tu propio modelo.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no terminaste de iniciar sesión en ChatGPT o Claude, lo indica en **Te necesita**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** reanuda el trabajo con una sola pulsación.

En una Machine alojada con una cuenta de ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si se cierra tu sesión de ChatGPT, **Te necesita** te lo indica. Durante el horario laboral, tu Machine también te avisa una vez mediante una notificación en el móvil, Telegram y correo, según tus ajustes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones de otros modelos.

Cuando The Machine renueva por su cuenta tu sesión de ChatGPT, la línea muestra **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras se está ejecutando algo. Si la línea indica que no funciona o que sigue dando errores, tu sesión continúa funcionando y el equipo recibe un aviso.

En una Machine alojada, una sesión de Claude dura alrededor de un año. Con `claude auth login`, caduca unas cuatro semanas después de iniciar sesión. **Te necesita** te avisa tres días antes y recibes un correo. Cuando caduque, recibirás una notificación y, si aún no se había enviado, ese correo. El trabajo en segundo plano queda en espera hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda de inmediato.

Es posible que, de forma predeterminada, un plan personal de ChatGPT o Claude use tus chats para entrenar sus modelos: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente y **Hecho** oculta la línea.

## Modelo y razonamiento en los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo verás los modelos y niveles disponibles en tu cuenta.

Un mayor nivel de razonamiento permite responder mejor a preguntas difíciles, pero es más lento y usa más recursos de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y es el que más recursos usa. Las Machine nuevas empiezan con **Razonamiento bajo**, que ofrece buenos resultados y consume muchos menos recursos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción **Ajustes** para seguir la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores preparados de antemano conservan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar no consume recursos de tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal; el resto del trabajo consume alrededor de una séptima parte del límite semanal al día. Una sesión sin límites, como una clave de API, nunca se pausa.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, aunque tu modelo principal sea GPT-6.2 Sol: GPT-6.2 no reutiliza las instrucciones guardadas en caché, así que consume más recursos de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats conservan el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren atención. Así, las comprobaciones consumen menos recursos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión siempre se comprueban.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un breve aviso cuando el trabajo en segundo plano se ralentiza: al llegar aproximadamente al 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** reinicia los límites después de que lo confirmes. × oculta el aviso hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece ningún aviso.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando has iniciado sesión en Codex en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex en la página de configuración, donde inicias sesión con un código, como cuando inicias sesión en ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo queda en espera y después continúa donde se quedó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** reinicia los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de que hagas tu primera revisión, Tareas te lo indica y la primera revisión se inicia automáticamente cuando se reinicia el límite. Si una cuenta con clave de API se queda sin crédito, añade crédito con tu proveedor; la primera revisión se iniciará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el proveedor la rechaza repetidamente. En ese caso, el trabajo queda en espera media hora entre cada intento.

Los límites de las claves gratuitas son demasiado bajos para tu Machine, y esperar no lo soluciona. Si una clave gratuita, o una clave de Gemini que no puede completar una prueba breve, alcanza su límite, **Te necesita** muestra «Tu clave de IA alcanza sus límites continuamente, como suele ocurrir con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre Tu IA y **Usar la IA incluida** cambia de opción con una sola pulsación.

Si tu proveedor de IA rechaza tu clave de API antes de la primera revisión, por ejemplo, porque se ha eliminado, la revisión queda en espera. **Te necesita** muestra «Tu clave de API ha dejado de funcionar. Añade una clave nueva o usa otra IA». En una Machine alojada, **Elige tu IA** abre Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** cambia de opción con una sola pulsación. Cuando la clave nueva responda a una prueba breve, la primera revisión se iniciará automáticamente.

Para otros límites, cuando se alcanza el límite, una Machine alojada que ofrece IA incluida te pregunta: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe de inmediato. También aparece el mismo aviso en el paso de IA de la página de configuración.

Tu propio modelo sigue siendo el principal: la IA incluida solo lo sustituye mientras dura el límite y el panel muestra «Se está usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicia el límite, tu propio modelo vuelve a activarse automáticamente. Cuando se agota el uso mensual de la IA incluida, el trabajo queda en espera como antes.

Cuando la IA incluida es tu modelo principal y se agota el uso del mes, el trabajo queda en espera hasta el mes siguiente. La parte superior del panel lo indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». Para continuar antes, cambia a tu propio modelo en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo en otro plan o proveedor, este se activa al alcanzar un límite y el trabajo no queda en espera. La parte superior del panel muestra «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, vuelve a pausarse el trabajo.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 2ce0bdc7b0378a25
---
En **Ajustes**, **Modelo** puedes ver qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. Cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un mismo modelo se encarga de todo.

## IA incluida o tu propio modelo

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya**. Puedes cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, suficientes para el día a día: los borradores usan GPT-6.1 Terra y el resto, GPT-6 Luna. Tu propia IA usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se restablece el límite.

La barra aparece llena cuando lo que queda de mes no alcanza para la próxima solicitud.

Con la IA incluida se preparan menos tareas por adelantado y se distribuyen para no consumir todo el mes.

**Tuya** usa tu sesión de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre Tu IA en tu cuenta, donde puedes iniciar sesión. Mientras no conectes tu propio modelo, la IA incluida seguirá funcionando. Cuando se agote el uso incluido del mes, también aparecerá **Conecta tu propio modelo**. Si cambias a la IA incluida después de alcanzar el límite de tu plan, el trabajo puede continuar al momento: los límites de tu plan no afectan a la IA incluida.

Tu propio modelo solo se activa cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** explica el motivo, por ejemplo: «Tu IA no ha respondido a tiempo» o «Has alcanzado el límite de uso de tu IA». **Reintentar** vuelve a probar con tu propio modelo.

Si una Machine alojada se queda sin una IA que funcione, por ejemplo, porque no se completó el inicio de sesión con ChatGPT o Claude, lo indica en **Te necesita**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** permite reanudar el trabajo con una sola pulsación.

En una Machine alojada con una sesión de ChatGPT iniciada, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si se cierra tu sesión de ChatGPT, **Te necesita** te lo indica. Durante el horario laboral, tu Machine también te avisa una vez por notificación al móvil, Telegram y correo, según tus ajustes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. Lo mismo se aplica a las sesiones de otros modelos.

Si The Machine renueva tu sesión de ChatGPT automáticamente, aparece **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras hay algo en marcha. Si la línea indica que no funciona o que sigue fallando, tu sesión continúa activa y el equipo se entera.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, caduca unas cuatro semanas después de iniciar sesión. **Te necesita** te avisa con tres días de antelación y recibes un correo. Cuando caduque, recibirás una notificación y, si aún no se había enviado, ese correo. El trabajo en segundo plano queda en pausa hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda al momento.

Es posible que los planes personales de ChatGPT o Claude usen tus chats para entrenar modelos de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente y **Hecho** oculta la línea.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y la Ayuda. Solo verás los modelos y niveles disponibles con tu sesión.

Cuanto más razona, mejor responde a las preguntas difíciles, pero tarda más y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y es el que más consume. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. El cambio se aplica a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento que aparece debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado mantienen su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de los planes de ChatGPT o Claude, se muestra cuánto has usado y cuándo se restablece cada uno. Consultar no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal. El resto del trabajo consume aproximadamente una séptima parte del límite semanal cada día. Las sesiones sin límites, como las iniciadas con una clave de API, nunca se pausan.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión con ChatGPT y usas una versión de OpenClaw anterior a 2026.11.10, se usa GPT-6.1 Sol, aunque tu modelo principal sea GPT-6.2 Sol. En ese caso, GPT-6.2 no reutiliza sus instrucciones en caché y consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats conservan el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT y Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción. Así, las comprobaciones consumen menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de una persona, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un aviso breve cuando se ralentiza el trabajo en segundo plano: aproximadamente al alcanzar el 65 % del límite de 5 horas o el 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta el aviso hasta que se restablezca ese límite. Si no te quedan reinicios, no aparece ningún aviso.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando inicias sesión en Codex en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex de la página de configuración, donde inicias sesión con un código, igual que con tu cuenta de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo queda en pausa y luego continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. Si tienes una Machine alojada sin una sesión de Codex iniciada, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de la primera revisión, Tareas te lo indica y la primera revisión se inicia automáticamente cuando se restablece el límite. Si la cuenta de una clave de API se queda sin créditos, añade créditos en el servicio correspondiente. La primera revisión se iniciará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el servicio la sigue rechazando: el trabajo espera entonces media hora entre intentos.

Cuando se alcanza el límite, una Machine alojada que ofrece IA incluida te pregunta: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se restablezca?». **Usar la IA incluida** permite que el trabajo continúe al momento. El mismo aviso aparece en el paso de IA de la página de configuración.

Tu propio modelo sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite. En el panel aparece «Usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Cuando se restablezca, tu propio modelo volverá a usarse automáticamente. Si ya se ha agotado el uso incluido del mes, el trabajo se queda en pausa como antes.

Si la IA incluida es tu modelo principal y se agota el uso del mes, el trabajo espera hasta el mes siguiente. En la parte superior del panel aparece un aviso, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se restablece el 1 de enero». Para continuar antes, cambia a tu propio modelo en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, se activa al alcanzar un límite y el trabajo no se pausa. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando tu modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión**, en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

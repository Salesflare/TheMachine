---
title: Modelo
area: settings
summary: Qué modelo de IA te responde, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 19e90604f49b0503
---
En **Ajustes**, **Modelo** puedes ver qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En la línea de cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se encarga de todo.

## IA incluida o tu propio modelo

Si tu cuenta alojada lo permite, **IA** te deja elegir entre **Incluida** y **Tuya**, y cambiar de opción cuando quieras. La opción incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el día a día: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción tuya usa los modelos más potentes de tu plan. La barra muestra cuánto has consumido este mes de lo incluido y cuándo se reinicia.

La opción **Tuya** usa tu cuenta de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre Tu IA en tu cuenta, donde puedes iniciar sesión. Hasta que conectes uno propio, la opción incluida seguirá funcionando. Cuando se agote el uso incluido del mes, también aparecerá **Conecta tu propio modelo**. Si cambias a la opción incluida después de alcanzar el límite de tu plan, el trabajo puede continuar al momento: los límites de tu plan no afectan a la opción incluida.

En una Machine alojada con una cuenta de ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras hay algo en marcha. Si la línea indica que no funciona o sigue fallando, podrás seguir usando tu sesión y el equipo recibirá un aviso. Si ChatGPT cierra tu sesión, **Te necesita** te lo indica.

En una Machine alojada, la sesión de Claude dura alrededor de un año. Con `claude auth login`, caduca unas cuatro semanas después de iniciar sesión. Tres días antes, **Te necesita** te avisa y recibirás un correo. Cuando caduque, recibirás una notificación y, si todavía no se había enviado, ese correo. El trabajo en segundo plano queda en pausa hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda al momento.

Puede que, de forma predeterminada, tu plan personal de ChatGPT o Claude use tus chats para entrenar sus modelos: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente y **Hecho** oculta la línea.

## Modelo y razonamiento en los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo verás los modelos y niveles que ofrece tu sesión.

Un mayor nivel de razonamiento ayuda a responder mejor a preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y es la opción que más consume. Las nuevas Machine empiezan con **Razonamiento bajo**, que ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan con antelación usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se ha usado aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta que se ha usado aproximadamente el 90 % del límite semanal; el resto del trabajo consume alrededor de una séptima parte del límite semanal cada día. Una sesión sin límites, como una clave de API, nunca se pausa.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión con ChatGPT y usas una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol: en ese caso, 6.2 no reutiliza las instrucciones guardadas en caché y consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats conservan el modelo que hayas elegido.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Aun así, puedes encontrarlos en las búsquedas. Siempre se comprueban los mensajes escritos por personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un breve aviso cuando el trabajo en segundo plano empieza a ralentizarse: al llegar aproximadamente al 65 % del límite de 5 horas o al 90 % del límite semanal. El aviso indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** reinicia los límites después de que lo confirmes. × oculta el aviso hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece ningún aviso.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex en tu Machine ha iniciado sesión en la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esta opción abre el paso de Codex en la página de configuración, donde inicias sesión con un código, igual que con tu cuenta de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo queda en pausa y luego continúa donde se quedó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** reinicia los límites. Si tienes una Machine alojada sin haber iniciado sesión en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de tu primera consulta, Tareas te lo indica y la primera consulta se inicia automáticamente cuando se reinicie el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito en el servicio correspondiente; la primera consulta se iniciará automáticamente en unos minutos.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, lo usa cuando se alcanza un límite y el trabajo no se pausa. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT, se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, puedes cambiarlo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión**, en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

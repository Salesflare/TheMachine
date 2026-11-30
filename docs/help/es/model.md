---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 62c28f811a7c9bd7
---
En **Ajustes**, **Modelo** muestra qué modelo de IA se encarga de tu **Trabajo en segundo plano** y cómo has iniciado sesión, por ejemplo, con ChatGPT.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si The Machine renueva por su cuenta tu sesión de ChatGPT, verás **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras se está ejecutando algo. Si el mensaje indica que no funciona o sigue fallando, podrás seguir usando tu sesión y el equipo se enterará. Si ChatGPT cierra tu sesión, **Te necesita** te lo indicará.

En una Machine alojada, una sesión iniciada en Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. Tres días antes, **Te necesita** te lo indica y recibirás un correo. Cuando termine, recibirás una notificación y también ese correo si aún no te había llegado. Hasta que vuelvas a iniciar sesión, el trabajo en segundo plano queda en pausa. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Es posible que, de forma predeterminada, un plan personal de ChatGPT o Claude use tus chats para entrenar sus modelos: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta el mensaje.

## Modelo y razonamiento en los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y la Ayuda. Solo verás los modelos y niveles disponibles con tu sesión.

Un mayor nivel de razonamiento permite responder mejor a preguntas difíciles, pero tarda más y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y consume más que cualquier otro nivel. Las nuevas Machine empiezan con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para que el chat siga los ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan con antelación usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, verás cuánto has usado y cuándo se restablece cada límite. Consultar esta información no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se ha usado aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta que se ha usado aproximadamente el 90 % del límite semanal; el resto del trabajo consume alrededor de una séptima parte del límite semanal al día. Si inicias sesión sin límites, por ejemplo, con una clave de API, el trabajo nunca se pausa.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si iniciaste sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol: en ese caso, 6.2 no reutiliza las instrucciones guardadas en caché, así que consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats siguen usando el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta boletines, promociones y avisos de aplicaciones que claramente no requieren atención, para que las comprobaciones consuman menos de tu plan. Aun así, puedes buscarlos. Los mensajes de personas, las facturas, las alertas de seguridad y los códigos para iniciar sesión siempre se comprueban.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un mensaje breve cuando el trabajo en segundo plano empieza a ralentizarse: cuando se ha usado aproximadamente el 65 % del límite de 5 horas o el 90 % del límite semanal. El mensaje indica cuánto se ha usado y cuántos reinicios quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta el mensaje hasta que se restablezca ese límite. Si no te quedan reinicios, no aparecerá ningún mensaje.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando hayas iniciado sesión en Codex desde tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esto abre el paso de Codex en la página de configuración, donde inicias sesión con un código, como cuando inicias sesión en ChatGPT.

## Cuando se alcanza un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo espera y luego continúa donde se quedó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** restablece los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo incluido en otro plan o proveedor, lo usa cuando se alcanza un límite y el trabajo no se detiene. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

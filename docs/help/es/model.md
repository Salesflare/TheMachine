---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y cuánto ha usado de los límites de tu plan.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: b1f7b648785beeff
---
En **Ajustes**, **Modelo** muestra qué modelo de IA hace tu **Trabajo en segundo plano** y cómo has iniciado sesión, por ejemplo, con ChatGPT.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si The Machine renueva por su cuenta tu sesión de ChatGPT, aparece **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento de poca actividad y nunca mientras hay algo en marcha. Si indica que no está funcionando o que sigue fallando, tu sesión sigue activa y el equipo se entera. Si ChatGPT cierra tu sesión, **Te necesita** te lo indica.

En una Machine alojada, una sesión iniciada en Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. Tres días antes, **Te necesita** te avisa y recibes un correo. Cuando termina, recibes una notificación y ese correo si todavía no lo habías recibido. Hasta que vuelvas a iniciar sesión, el trabajo en segundo plano queda en espera. **Volver a iniciar sesión** lo soluciona en un paso y se reanuda enseguida.

Es posible que, de forma predeterminada, un plan personal de ChatGPT o Claude use tus chats para entrenar modelos: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y la Ayuda. Solo verás los modelos y niveles disponibles con tu inicio de sesión.

Cuanto más razona, mejor responde a las preguntas difíciles, pero tarda más y usa más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y es el que más recursos usa. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para que se apliquen los ajustes.

Las comprobaciones, tu perfil y los borradores preparados con antelación usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar esta información no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se ha usado alrededor del 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta que se ha usado alrededor del 90 % del límite semanal; el resto del trabajo usa aproximadamente una séptima parte del límite semanal al día. Si inicias sesión sin límites, por ejemplo, con una clave de API, nunca se pausa.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol: en ese caso, 6.2 no reutiliza las instrucciones almacenadas en caché, así que consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats conservan el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT y Haiku con Claude) aparta boletines, promociones y avisos de aplicaciones que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra una línea breve cuando el trabajo en segundo plano se ralentiza: cuando se ha usado alrededor del 65 % del límite de 5 horas o el 90 % del límite semanal. Indica cuánto se ha usado y cuántos reinicios quedan. **Usar un reinicio** restablece los límites, después de que lo confirmes. × oculta la línea hasta que se restablezca ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando inicias sesión en Codex desde tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esto abre el paso de Codex en la página de configuración, donde inicias sesión con un código, igual que con tu sesión de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo queda en espera y luego continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de tu primera revisión, Tareas te lo indica y la primera revisión se inicia automáticamente cuando se restablece el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito a través del proveedor. La primera revisión se iniciará automáticamente en unos minutos.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo con otro plan o proveedor, lo usa al alcanzar un límite y el trabajo no queda en espera. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, vuelve a pausarse el trabajo.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

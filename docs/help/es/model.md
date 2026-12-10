---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe4a1b1c61842c82
---
En **Ajustes**, **Modelo** puedes ver qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En la línea de cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se encarga de todo.

## IA incluida o tu propio modelo

Si está disponible en tu cuenta alojada, **IA** te permite elegir **Incluida** o **Tuya**, y cambiar de opción cuando quieras. La opción Incluida no necesita que inicies sesión y usa modelos más pequeños, suficientes para el uso diario: GPT-6.1 Terra se encarga de los borradores y GPT-6 Luna, de todo lo demás. La opción Tuya usa los modelos más potentes de tu plan. Mientras se usa la opción Incluida, una barra muestra cuánto has consumido este mes y cuándo se reinicia.

La barra aparece llena cuando queda tan poco del mes que no alcanza para la siguiente solicitud.

Con la opción Incluida, se preparan menos tareas por adelantado, a un ritmo que evita consumir todo el uso mensual.

**Tuya** usa tu cuenta de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La opción Incluida sigue funcionando hasta que conectes un modelo propio. Cuando se agota el uso mensual incluido, también aparece **Conecta tu propio modelo**. Si cambias a la opción Incluida después de alcanzar el límite de tu propio plan, el trabajo puede continuar enseguida: los límites de tu plan no afectan a la opción Incluida.

Tu propio modelo solo empieza a usarse cuando responde a un mensaje de prueba. Si no responde, la opción Incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no ha respondido a tiempo» o «Tu IA ha alcanzado su límite de uso». **Reintentar** vuelve a probar con tu propio modelo.

Si una Machine alojada no tiene una IA funcionando, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, aparece un aviso en **Te necesita**: **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** pone el trabajo en marcha con un solo toque.

En una Machine alojada con una cuenta de ChatGPT, el modelo principal es GPT-6.2 Sol, que responde más rápido que GPT-6.1 Sol al mismo precio.

Si The Machine renueva por su cuenta tu inicio de sesión en ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renovación se hace con antelación, en un momento tranquilo y nunca mientras haya algo en marcha. Si la línea indica que no funciona o que sigue fallando, tu inicio de sesión continúa funcionando y el equipo recibe un aviso. Si ChatGPT cierra tu sesión, **Te necesita** te lo indica.

En una Machine alojada, el inicio de sesión en Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. **Te necesita** te avisa con tres días de antelación y recibirás un correo. Cuando termine, recibirás una notificación y, si todavía no se había enviado, también un correo. Hasta que vuelvas a iniciar sesión, el trabajo en segundo plano queda en pausa. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda enseguida.

Es posible que un plan personal de ChatGPT o Claude use tus chats para entrenar modelos de forma predeterminada. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente y **Hecho** oculta la línea.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y la Ayuda. Solo verás los modelos y niveles disponibles con tu cuenta.

Cuanto más razona el modelo, mejor responde a preguntas difíciles, pero también tarda más y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y es la opción que más consume. Las Machines nuevas empiezan con **Razonamiento bajo**, que ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado conservan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se reinicia cada límite. Consultar no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal; el resto del trabajo usa alrededor de una séptima parte del límite semanal al día. Los inicios de sesión sin límites, como una clave de API, nunca se pausan.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, aunque tu modelo principal sea GPT-6.2 Sol: en ese caso, GPT-6.2 no reutiliza las instrucciones guardadas en la caché y consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats conservan el modelo que hayas elegido.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT y Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren ninguna acción. Así, las comprobaciones consumen menos de tu plan. Esos mensajes siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un breve aviso cuando el trabajo en segundo plano empieza a ralentizarse: aproximadamente al alcanzar el 65 % del límite de 5 horas o el 90 % del límite semanal. El aviso indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta el aviso hasta que se reinicie ese límite. Si no te quedan reinicios, no aparece ningún aviso nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando hayas iniciado sesión en Codex en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex en la página de configuración, donde inicias sesión con un código, igual que con tu cuenta de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se reinicia. El trabajo queda en espera y luego continúa donde lo dejó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. Si tienes una Machine alojada sin sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de que consultes la Machine por primera vez, Tareas te lo indica y esa primera consulta se inicia automáticamente cuando se reinicia el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito con tu proveedor; la primera consulta se iniciará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el proveedor la sigue rechazando: el trabajo espera media hora entre cada intento.

Si una Machine alojada ofrece IA incluida, al alcanzar el límite pregunta una vez: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se reinicie?». **Usar la IA incluida** permite que el trabajo continúe enseguida. El mismo aviso aparece en el paso de IA de la página de configuración.

Tu propio modelo sigue siendo el principal. La IA incluida solo lo sustituye mientras dure el límite y el panel muestra «Se está usando la IA incluida hasta que se reinicie tu límite de ChatGPT a las 18:30». Cuando se reinicia el límite, tu propio modelo vuelve a usarse automáticamente. Cuando se agota el uso mensual de la IA incluida, el límite vuelve a dejar el trabajo en espera.

Si la IA incluida es tu modelo principal y se agota el uso mensual, el trabajo queda en espera hasta el mes siguiente. La parte superior del panel lo indica, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se reinicia el 1 de enero». Para continuar antes, cambia a tu propio modelo en **Ajustes**, **Modelo**.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo con otro plan o proveedor, se hace cargo cuando se alcanza un límite y el trabajo no se detiene. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. En tu ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

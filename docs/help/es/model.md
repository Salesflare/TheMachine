---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha consumido.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6a43257c9456ca0c
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En la fila de cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un modelo se encarga de todo.

## IA incluida o tu propio modelo

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el día a día: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción **Tuya** usa modelos más potentes de tu plan. La barra muestra cuánto has consumido este mes de la cuota incluida y cuándo se renueva.

Con la IA incluida se preparan menos tareas por adelantado, a un ritmo que evita agotar la cuota del mes.

La opción **Tuya** usa tu cuenta de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La IA incluida sigue funcionando hasta que conectes un modelo propio. Cuando se agota la cuota incluida del mes, también aparece **Conecta tu propio modelo**. Si cambias a la IA incluida cuando alcanzas el límite de tu plan, el trabajo puede continuar de inmediato: los límites de tu plan no afectan a la IA incluida.

Si una Machine alojada no tiene una IA que funcione, por ejemplo, porque no se completó el inicio de sesión de ChatGPT o Claude, lo indica en **Te necesita**. **Volver a iniciar sesión** abre Tu IA y **Usar la IA incluida** permite continuar con solo pulsarlo.

En una Machine alojada con una cuenta de ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si The Machine renueva por su cuenta el inicio de sesión de ChatGPT, la fila lo indica con **The Machine mantiene la sesión iniciada**. La renovación se hace con antelación, en un momento de poca actividad, y nunca mientras se está ejecutando algo. Si la fila indica que no se está ejecutando o que sigue dando errores, tu sesión sigue funcionando y el equipo recibe un aviso. Si ChatGPT cierra tu sesión, lo indica en **Te necesita**.

En una Machine alojada, el inicio de sesión de Claude dura alrededor de un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. **Te necesita** te avisa con tres días de antelación y recibes un correo. Cuando termina, recibes una notificación y, si aún no lo habías recibido, también ese correo. El trabajo en segundo plano queda en espera hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda de inmediato.

Un plan personal de ChatGPT o Claude puede usar tus chats para entrenar los modelos de forma predeterminada: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente y **Hecho** oculta la fila.

## Modelo y razonamiento en los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y para Ayuda. Solo verás los modelos y niveles disponibles con tu inicio de sesión.

Un mayor nivel de razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** usa modelos auxiliares para las preguntas más difíciles y consume más que cualquier otro nivel. Una Machine nueva empieza con **Razonamiento bajo**: ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores preparados por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has consumido y cuándo se renueva cada límite. Consultar no consume cuota de tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta alcanzar aproximadamente el 90 % del límite semanal. El resto del trabajo consume aproximadamente una séptima parte del límite semanal al día. Los inicios de sesión sin límites, como una clave de API, nunca se pausan.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión en ChatGPT y usas una versión de OpenClaw anterior a 2026.11.10, se usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol: en ese caso, 6.2 no reutiliza sus instrucciones en caché y consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats conservan el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT y Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren atención, para que las comprobaciones consuman menos de tu plan. Aun así, puedes buscarlos. Los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión siempre se comprueban.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un aviso breve cuando el trabajo en segundo plano se ralentiza: al alcanzar aproximadamente el 65 % del límite de 5 horas o el 90 % del límite semanal. El aviso indica cuánto has consumido y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta el aviso hasta que se restablezca ese límite. Si no te quedan reinicios, no aparece ningún aviso.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex en tu Machine ha iniciado sesión en la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex de la página de configuración, donde inicias sesión con un código, igual que con ChatGPT.

## Al alcanzar un límite

La parte superior del panel indica qué límite se ha alcanzado y cuándo se restablece. El trabajo queda en espera y luego continúa donde lo dejó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de la primera revisión, Tareas te lo indica y la primera revisión se inicia automáticamente cuando se restablece el límite. Si la cuenta asociada a una clave de API se queda sin crédito, añade crédito en el servicio correspondiente. La primera revisión se iniciará automáticamente en unos minutos. Si una clave de API no tiene límites de uso que podamos consultar, como una clave gratuita de Gemini, se considera limitada cuando el servicio no deja de rechazarla. En ese caso, el trabajo espera media hora entre intentos.

Cuando se alcanza un límite en una Machine alojada que ofrece IA incluida, aparece este mensaje: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se restablezca?». **Usar la IA incluida** permite que el trabajo continúe de inmediato. El mismo mensaje aparece en el paso de IA de la página de configuración.

Tu modelo propio sigue siendo el principal. La IA incluida solo lo sustituye mientras dure el límite y el panel muestra «Usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Una vez restablecido el límite, tu modelo propio vuelve a usarse automáticamente. Cuando se agota la cuota incluida del mes, el trabajo vuelve a esperar como antes.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, este se encarga del trabajo cuando se alcanza un límite y nada queda en espera. La parte superior del panel muestra «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, se reanudan las pausas.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

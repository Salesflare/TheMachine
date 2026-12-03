---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha consumido.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: f04021c2e028f26a
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. La línea de cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un modelo se encarga de todo.

## IA incluida o tu propio modelo

Si tu cuenta alojada lo permite, **IA** te deja elegir entre **Incluida** y **Tuya**, y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el día a día: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. Tu propia IA usa los modelos más potentes de tu plan. La barra muestra cuánto has consumido este mes y cuándo se restablece el límite.

**Tuya** usa tu cuenta de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La IA incluida seguirá funcionando hasta que conectes un modelo propio. Cuando se agote el uso incluido del mes, también aparecerá **Conecta tu propio modelo**. Si cambias a la IA incluida cuando llegues al límite de tu plan, podrás seguir trabajando al momento: los límites de tu plan no afectan a la IA incluida.

En una Machine alojada con una cuenta de ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si The Machine renueva automáticamente tu sesión de ChatGPT, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras se está ejecutando algo. Si la línea indica que no funciona o que sigue fallando, podrás seguir usando tu sesión y el equipo se enterará. Si ChatGPT cierra tu sesión, **Te necesita** te lo indicará.

En una Machine alojada, la sesión de Claude dura aproximadamente un año. Con `claude auth login`, caduca aproximadamente cuatro semanas después de iniciar sesión. **Te necesita** te avisará con tres días de antelación y recibirás un correo. Cuando caduque, recibirás una notificación y, si aún no te había llegado, también ese correo. El trabajo en segundo plano se detendrá hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda al momento.

Es posible que los planes personales de ChatGPT o Claude usen tus chats para entrenar sus modelos de forma predeterminada. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente y **Hecho** oculta la línea.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo verás los modelos y niveles disponibles con tu cuenta.

Un nivel de razonamiento más alto responde mejor a preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a modelos auxiliares para las preguntas más difíciles y es el que más consume. Las Machine nuevas empiezan con **Razonamiento bajo**, que ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para que se aplique lo que hayas configurado en Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan con antelación usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, aquí verás cuánto has consumido y cuándo se restablece cada límite. Consultar no consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando llegas aproximadamente al 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal; el resto del trabajo consume aproximadamente una séptima parte del límite semanal cada día. Las sesiones sin límites, como las que usan una clave de API, nunca se pausan.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si inicias sesión con ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol, incluso si tu modelo principal es GPT-6.2 Sol. En esa versión, GPT-6.2 no reutiliza las instrucciones almacenadas en caché, así que consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats mantienen el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren atención, para que las comprobaciones consuman menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Los mensajes escritos por personas, las facturas, las alertas de seguridad y los códigos para iniciar sesión siempre se comprueban.

## Antes de llegar a un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra una línea breve cuando el trabajo en segundo plano empieza a ralentizarse: al llegar aproximadamente al 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto has consumido y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta la línea hasta que se restablezca el límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando hayas iniciado sesión en Codex desde tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esto abre el paso de Codex de la página de configuración, donde puedes iniciar sesión con un código, igual que con tu cuenta de ChatGPT.

## Al llegar a un límite

En la parte superior del panel se indica qué límite has alcanzado y cuándo se restablece. El trabajo espera y luego continúa donde lo dejó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** restablece los límites. Si tienes una Machine alojada sin haber iniciado sesión en Codex, **Activar reinicios** abre la página de configuración. Si no, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de consultar tus tareas por primera vez, Tareas te lo indica y esa primera consulta se inicia automáticamente cuando se restablece el límite. Si la cuenta de una clave de API se queda sin crédito, añade crédito en el servicio correspondiente. La primera consulta se iniciará automáticamente en unos minutos.

Mientras configuras la Machine, antes de que aparezcan tus primeras tareas, si se alcanza el límite, una Machine alojada que ofrece IA incluida te pregunta una vez: «Has alcanzado el límite de ChatGPT. ¿Quieres seguir con la IA incluida hasta que se restablezca?». **Usar la IA incluida** te permite continuar la configuración al momento. También verás el mismo mensaje en el paso de IA de la página de configuración.

Tu propio modelo sigue siendo el principal. La IA incluida solo lo sustituye mientras se aplica el límite, y el panel indica: «Usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Cuando se restablezca el límite, tu propio modelo volverá a usarse automáticamente. Si se agota el uso incluido del mes, el límite volverá a detener el trabajo como antes.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, este se hace cargo cuando se alcanza un límite y el trabajo no se detiene. En la parte superior del panel se indica: «Se ha alcanzado el límite de ChatGPT. Se está usando tu modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo volverá a pausarse.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión**, en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

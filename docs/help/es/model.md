---
title: Modelo
area: settings
summary: Qué modelo de IA te responde, cuánto razona y cuánto ha consumido de los límites de tu plan.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: e5c778af4a0f6674
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. En cada modelo se indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un solo modelo se encarga de todo.

## IA incluida o tuya

Si tu cuenta alojada lo permite, **IA** te deja elegir entre **Incluida** y **Tuya**, y cambiar de opción cuando quieras. La opción incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el día a día: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción tuya usa los modelos más potentes de tu plan. La barra muestra cuánto has consumido de la cuota de uso incluida de este mes y cuándo se restablece.

**Tuya** usa tu sesión de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La opción incluida seguirá funcionando mientras no conectes un modelo propio. Cuando se agote el uso incluido del mes, también aparecerá **Conecta tu propio modelo**. Si cambias a la opción incluida después de alcanzar el límite de tu plan, puedes seguir trabajando enseguida: los límites de tu plan no afectan a la opción incluida.

En una Machine alojada con una sesión de ChatGPT iniciada, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Cuando The Machine renueva automáticamente tu sesión de ChatGPT, la línea muestra **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento de poca actividad y nunca mientras haya algo en marcha. Si la línea indica que no está en marcha o sigue dando error, tu sesión continúa funcionando y el equipo recibe un aviso. Si ChatGPT cierra tu sesión, **Te necesita** te lo indica.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, termina unas cuatro semanas después de que hayas iniciado sesión. **Te necesita** te avisa con tres días de antelación y te enviamos un correo. Cuando termine, recibirás una notificación y también un correo si aún no te lo habíamos enviado. Hasta que vuelvas a iniciar sesión, el trabajo en segundo plano queda en espera. **Volver a iniciar sesión** lo soluciona en un solo paso y el trabajo se reanuda enseguida.

Es posible que los planes personales de ChatGPT o Claude usen tus chats para entrenar sus modelos de forma predeterminada. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente y **Hecho** oculta la línea.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y la sección Ayuda. Solo verás los modelos y niveles disponibles con tu sesión.

Un mayor nivel de razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes para las preguntas más difíciles y consume más que ningún otro nivel. Las nuevas Machine empiezan con **Razonamiento bajo**, que ofrece buenos resultados y consume mucho menos de tu plan. El cambio se aplica a partir del siguiente mensaje.

Para cambiarlo solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores preparados con antelación usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, verás cuánto has usado y cuándo se restablece cada límite. Leer nunca consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando llegas aproximadamente al 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta que llegas aproximadamente al 90 % del límite semanal. El resto del trabajo consume alrededor de una séptima parte del límite semanal al día. Las sesiones sin límites, como las que usan una clave de API, nunca se pausan.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si has iniciado sesión con ChatGPT y usas una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol, incluso si GPT-6.2 Sol es tu modelo principal: en ese caso, 6.2 no reutiliza las instrucciones almacenadas en caché, así que consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats mantienen el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de aplicaciones que claramente no requieren atención. Así, las comprobaciones consumen menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra un breve aviso cuando el trabajo en segundo plano se ralentiza: al llegar aproximadamente al 65 % del límite de 5 horas o al 90 % del límite semanal. El aviso indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites cuando lo confirmes. × oculta el aviso hasta que se restablezca ese límite. Si no te quedan reinicios, no aparecerá nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando hayas iniciado sesión en Codex desde tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex en tu página de configuración, donde puedes iniciar sesión con un código, igual que con tu sesión de ChatGPT.

## Cuando se alcanza un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo queda en espera y luego continúa donde se quedó. No se pierde nada. Si a tu plan de ChatGPT le quedan reinicios, **Usar un reinicio** restablece los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre tu página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de la primera revisión, Tareas te lo indica y la revisión empieza automáticamente cuando se restablece el límite. Si se agotan los créditos de una cuenta con clave de API, añade créditos con tu proveedor. La primera revisión empezará automáticamente en unos minutos.

Cuando se alcanza un límite en una Machine alojada que ofrece IA incluida, aparece esta pregunta: «Has alcanzado el límite de ChatGPT. ¿Quieres seguir con la IA incluida hasta que se restablezca?». **Usar la IA incluida** te permite seguir trabajando enseguida. El mismo aviso aparece en el paso de IA de tu página de configuración.

Tu modelo sigue siendo el principal. La IA incluida solo lo sustituye mientras se mantenga el límite, y el panel indica «Usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Cuando se restablezca, tu modelo volverá a usarse automáticamente. Cuando se agote el uso incluido del mes, el límite volverá a dejar el trabajo en espera.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, lo usa cuando se alcanza un límite y el trabajo no queda en espera. En la parte superior del panel aparece «Se ha alcanzado el límite de ChatGPT. Usando tu modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo volverá a pausarse.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, puedes cambiarlo en tu página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

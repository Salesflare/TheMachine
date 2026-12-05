---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha consumido.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6e7088e0ae28dd37
---
**Ajustes**, **Modelo** muestra qué modelos de IA hacen el trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. La línea de cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un mismo modelo se encarga de todo.

## IA incluida o tu propio modelo

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya** y cambiar de opción cuando quieras. La IA incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. Tu propia IA usa los modelos más potentes de tu plan. La barra muestra cuánto has consumido este mes y cuándo se restablece el límite.

Con la IA incluida se preparan menos tareas por adelantado, a un ritmo que evita agotar el límite mensual.

**Tuya** usa tu cuenta de ChatGPT, Claude u otro servicio de IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. La IA incluida seguirá funcionando hasta que conectes un modelo propio. Cuando se agote el límite mensual de la IA incluida, también aparecerá **Conecta tu propio modelo**. Si cambias a la IA incluida después de alcanzar el límite de tu propio plan, el trabajo puede continuar de inmediato: los límites de tu plan no afectan a la IA incluida.

En una Machine alojada con una cuenta de ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol por el mismo precio.

Si The Machine renueva tu sesión de ChatGPT automáticamente, la línea lo indica con **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras hay algo en marcha. Si la línea indica que no funciona o que sigue dando errores, podrás seguir usando tu cuenta y el equipo recibirá un aviso. Si ChatGPT cierra tu sesión, aparecerá **Te necesita**.

En una Machine alojada, la sesión de Claude dura alrededor de un año. Con `claude auth login`, termina unas cuatro semanas después de iniciar sesión. Tres días antes, aparecerá **Te necesita** y recibirás un correo. Cuando termine la sesión, recibirás una notificación y un correo si aún no te lo habíamos enviado. Hasta que vuelvas a iniciar sesión, el trabajo en segundo plano se detendrá. **Volver a iniciar sesión** lo soluciona en un solo paso y el trabajo se reanuda de inmediato.

Es posible que, de forma predeterminada, un plan personal de ChatGPT o Claude use tus chats para entrenar modelos: **Desactivar el entrenamiento con tus datos** abre ese ajuste en el servicio correspondiente y **Hecho** oculta la línea.

## Modelo y razonamiento en los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats sobre tareas y para Ayuda. Solo verás los modelos y niveles disponibles con tu cuenta.

Un mayor nivel de razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento ultra** recurre a asistentes adicionales para las preguntas más difíciles y consume más que las demás opciones. Una Machine nueva empieza con **Razonamiento bajo**, que ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiar el modelo o el nivel de razonamiento solo en un chat, toca el modelo o el nivel de razonamiento debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar la configuración de Ajustes.

Las comprobaciones, tu perfil y los borradores que se preparan por adelantado mantienen su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de los planes de ChatGPT o Claude, verás cuánto has consumido y cuándo se restablece cada límite. Leer nunca consume tu plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se consume alrededor del 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta que se consume alrededor del 90 % del límite semanal. El resto del trabajo consume alrededor de una séptima parte del límite semanal al día. Las cuentas sin límites, como las que usan una clave de API, nunca se pausan.

El trabajo en segundo plano nunca se ejecuta con GPT-6 Astra. Si inicias sesión con ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, usa GPT-6.1 Sol aunque tu modelo principal sea GPT-6.2 Sol. En esa versión, GPT-6.2 no reutiliza las instrucciones almacenadas en caché, así que consume más de tu plan. A partir de OpenClaw 2026.11.10, el trabajo en segundo plano vuelve a usar tu modelo principal. Tus chats mantienen el modelo que elegiste.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT y Haiku con Claude) aparta los boletines, las promociones y los avisos de apps que claramente no requieren atención. Así, las comprobaciones consumen menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes de personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si a tu plan de ChatGPT le quedan reinicios, Tareas muestra una línea breve cuando el trabajo en segundo plano empieza a ralentizarse: al consumir alrededor del 65 % del límite de 5 horas o el 90 % del límite semanal. La línea indica cuánto has consumido y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta la línea hasta que se restablezca ese límite. Si no te quedan reinicios, no aparecerá nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando Codex tiene iniciada la sesión con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Se abre el paso de Codex en la página de configuración, donde puedes iniciar sesión con un código, igual que con tu cuenta de ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo queda en espera y luego continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. Si tienes una Machine alojada y no has iniciado sesión en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si alcanzas el límite antes de la primera revisión, Tareas te lo indica y la primera revisión empieza automáticamente cuando se restablece el límite. Si la cuenta asociada a una clave de API se queda sin créditos, añade créditos en el servicio correspondiente. La primera revisión empezará automáticamente en unos minutos.

Si una Machine alojada ofrece IA incluida, al alcanzar el límite te preguntará una vez: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se restablezca?». **Usar la IA incluida** permite que el trabajo continúe de inmediato. También verás el mismo mensaje en el paso de IA de la página de configuración.

Tu propio modelo sigue siendo el principal. La IA incluida solo lo sustituye mientras dura el límite y el panel indica «Usando la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Cuando se restablezca el límite, tu propio modelo volverá a usarse automáticamente. Cuando se agote el límite mensual de la IA incluida, el trabajo quedará en espera como antes.

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, este se activa al alcanzar un límite y el trabajo no se detiene. En la parte superior del panel se indica «Se ha alcanzado el límite de ChatGPT. Se está usando el modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo volverá a pausarse.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión**, debajo de **IA**. Si usas tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

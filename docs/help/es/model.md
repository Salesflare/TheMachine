---
title: Modelo
area: settings
summary: Qué modelo de IA responde por ti, cuánto razona y qué parte de los límites de tu plan ha usado.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 7bedea13f4bd5d01
---
En **Ajustes**, **Modelo** muestra qué modelos de IA hacen tu trabajo y cómo has iniciado sesión, por ejemplo, con ChatGPT. La línea de cada modelo indica para qué se usa: **Lectura y tareas**, **Borradores** o **Lectura, tareas y borradores** si un modelo se encarga de todo.

Las IA con las que chateas, como Claude o ChatGPT conectados a tu Machine, son independientes. Añadirlas, cambiar de una a otra o quitarlas no afecta a nada de esta sección. Consulta [Cambiar o añadir una IA](ai-connections.md#switch-or-add-an-ai).

## IA incluida o tu propia IA

Si tu cuenta alojada lo permite, **IA** te deja elegir **Incluida** o **Tuya** y cambiar de opción cuando quieras. La opción incluida no requiere iniciar sesión y usa modelos más pequeños, adecuados para el uso diario: los borradores usan GPT-6.1 Terra y todo lo demás, GPT-6 Luna. La opción propia usa los modelos más potentes de tu plan. Mientras se usa la IA incluida, una barra muestra cuánto has consumido este mes y cuándo se restablece el límite.

La barra se muestra completa cuando lo que queda del mes no alcanza para la próxima solicitud.

Con la IA incluida se preparan menos tareas por adelantado, a un ritmo que evita agotar el uso mensual.

La opción **Tuya** usa tu cuenta de ChatGPT, Claude u otra IA. **Conecta tu propio modelo** abre la sección Tu IA de tu cuenta, donde puedes iniciar sesión. Hasta que conectes una IA propia, **IA** te lo indica y la opción incluida sigue funcionando. Cuando se agota el uso mensual incluido y aún no tienes una IA propia, también aparece **Conecta tu propio modelo**.

Si cambias a la opción incluida después de alcanzar el límite de tu propio plan, el trabajo puede continuar de inmediato: los límites de tu plan no afectan a la IA incluida.

Tu modelo empieza a usarse solo cuando responde a un mensaje de prueba. Si no responde, la IA incluida sigue funcionando y **IA** indica el motivo, por ejemplo: «Tu IA no respondió a tiempo» o «Has alcanzado el límite de uso de tu IA». **Reintentar** vuelve a probar con tu modelo.

Si una Machine alojada no tiene una IA disponible, por ejemplo, porque no se completó el inicio de sesión en ChatGPT o Claude, aparece un aviso en la parte superior de **Tareas**: **Volver a iniciar sesión** abre la sección Tu IA y **Usar la IA incluida** reanuda el trabajo con una sola pulsación.

En una Machine alojada con una sesión iniciada en ChatGPT, el modelo principal es GPT-6.2 Sol: responde más rápido que GPT-6.1 Sol al mismo precio.

Si finaliza tu sesión de ChatGPT, **Te necesita** te avisa. Durante el horario laboral, tu Machine también te envía un único aviso por notificación del móvil, Telegram y correo, según tus ajustes. Si tres días después sigues sin haber iniciado sesión, recibirás otro correo con el número de mensajes pendientes. **Volver a iniciar sesión** reanuda el trabajo en segundo plano. El mismo aviso se aplica a las sesiones de otros modelos.

Si The Machine renueva tu sesión de ChatGPT automáticamente, la línea indica **The Machine mantiene la sesión iniciada**. La renueva con antelación, en un momento tranquilo y nunca mientras haya algo en marcha. Si la línea indica que la renovación no está funcionando o sigue fallando, tu sesión continúa activa y el equipo recibe un aviso.

En una Machine alojada, una sesión de Claude dura aproximadamente un año. Con `claude auth login`, caduca unas cuatro semanas después de iniciar sesión. Tres días antes, **Te necesita** te avisa y recibes un correo. Cuando caduque, recibirás una notificación y, si aún no se había enviado, también ese correo. El trabajo en segundo plano se pausa hasta que vuelvas a iniciar sesión. **Volver a iniciar sesión** lo soluciona en un paso y el trabajo se reanuda de inmediato.

Es posible que un plan personal de ChatGPT o Claude use tus chats para entrenar modelos de forma predeterminada. **Desactivar el entrenamiento con tus datos** abre ese ajuste en el proveedor y **Hecho** oculta la línea.

## Ir directamente a ChatGPT

En un ordenador propio, tu Machine puede mostrar **Continuar con ChatGPT** en **Ajustes**, **Modelo** (desactivado por ahora, `chatgpt_own_sign_in` en config.json). Lo que escribas se enviará directamente a ChatGPT para que recibas respuestas antes: respuestas, preguntas en Buscar y Ayuda, y cambios en un borrador. Se descontará de tu plan de ChatGPT, como siempre.

Tu pregunta y los mensajes necesarios para responderla se envían a OpenAI. Las preguntas de alguien de tu familia nunca usan esta sesión.

El inicio de sesión se hace en la página de ChatGPT. En la app de The Machine, en tu móvil u ordenador, y en el ordenador donde se ejecuta tu Machine, la sesión se inicia automáticamente cuando vuelves. En otro navegador, tendrás que copiar una dirección al final: después de confirmar, aparecerá una página que no se abre. Copia su dirección y pégala en **Ajustes**, **Modelo**.

Tu Machine guarda la sesión únicamente en su propio ordenador. Cuando hayas iniciado sesión, podrás verla y cerrarla desde cualquier dispositivo.

Para usar un plan ChatGPT Business, primero hay que cambiar un ajuste: un administrador global debe abrir [esta página](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) y establecer **Use ChatGPT plan** en **Allowed**. Hasta entonces, ChatGPT indicará que tu organización restringe el acceso. ¿No eres administrador? **Copia una nota para ellos** contiene el texto que puedes enviar. Después, vuelve a pulsar **Continuar con ChatGPT**.

Cuando hayas iniciado sesión, **También para el trabajo que hace por su cuenta** es una segunda opción, desactivada hasta que la actives. Se aplica a las revisiones, los informes y los borradores que prepara. Esos mensajes también se envían a OpenAI.

**Gestionar uso** abre los ajustes de ChatGPT, donde puedes ver qué han usado tus apps y establecer un límite para cada una. Si aparece **Límite de uso alcanzado**, las respuestas esperarán hasta que ChatGPT vuelva a tener disponibilidad.

**Cerrar sesión** la cierra también en tu ordenador. Tu otra sesión de ChatGPT no cambia.

## Modelo y razonamiento para los chats

En **Chats**, elige el modelo y el nivel de razonamiento para tus chats de tareas y Ayuda. Solo verás los modelos y niveles disponibles con tu sesión.

Cuando sale una versión nueva de un modelo que ya está en tu lista, tu Machine puede añadirla al selector. Lo comprueba a diario y después de una actualización o de iniciar sesión. Tu modelo actual sigue seleccionado y los modelos que quites no volverán a aparecer. La IA incluida tiene sus propios modelos.

Un mayor razonamiento ayuda a responder mejor las preguntas difíciles, pero es más lento y consume más de tu plan. **Razonamiento Ultra** recurre a modelos auxiliares para las preguntas más difíciles y consume más que ninguna otra opción. Las nuevas Machine empiezan con **Razonamiento bajo**, que ofrece buenos resultados y consume mucho menos de tu plan. Los cambios se aplican a partir del siguiente mensaje.

Para cambiarlo solo en un chat, pulsa el modelo o el nivel de razonamiento que aparece debajo del cuadro de mensaje. Vuelve a elegir la opción de Ajustes para usar el ajuste general.

Las comprobaciones, tu perfil y los borradores preparados por adelantado usan su propio modelo.

## Límites

Si tu plan tiene límites de uso, como los límites de 5 horas y semanales de un plan de ChatGPT o Claude, se muestra cuánto has usado y cuándo se restablece cada límite. Consultar esta información no consume el plan.

## Espacio para tus propios chats

El trabajo en segundo plano deja espacio para tus propios chats. Se pausa cuando se alcanza aproximadamente el 65 % del límite de 5 horas. Las comprobaciones de mensajes nuevos continúan hasta aproximadamente el 90 % del límite semanal; el resto del trabajo consume alrededor de una séptima parte del límite semanal al día. Las sesiones sin límites, como las que usan una clave de API, nunca se pausan.

Si GPT Astra es tu modelo principal, el trabajo en segundo plano usa el modelo Sol más reciente de tu lista que cumpla los requisitos y sea del mismo proveedor. Si no hay ningún Sol en la lista, tu Machine añade uno cuando encuentra un modelo que cumple los requisitos. Hasta entonces, o si quitas el único Sol, el trabajo en segundo plano sigue usando tu modelo principal. Astra no se usa como alternativa para el trabajo en segundo plano. Tus chats siguen usando el modelo que hayas elegido.

Si has iniciado sesión en ChatGPT y tienes una versión de OpenClaw anterior a 2026.11.10, el trabajo en segundo plano usa GPT-6.1 Sol en lugar de GPT-6.2 Sol cuando está permitido. En esa versión, GPT-6.2 Sol no reutiliza las instrucciones guardadas en la caché, por lo que consume más de tu plan.

Antes de una comprobación, un modelo pequeño (GPT-6 Luna con ChatGPT, Haiku con Claude) aparta los boletines, las promociones y los avisos de apps que claramente no requieren ninguna acción, para que las comprobaciones consuman menos de tu plan. Estos mensajes siguen apareciendo en las búsquedas. Siempre se comprueban los mensajes escritos por personas, las facturas, las alertas de seguridad y los códigos de inicio de sesión.

## Antes de alcanzar un límite

Si aún te quedan reinicios en tu plan de ChatGPT, Tareas muestra un breve aviso cuando se ralentiza el trabajo en segundo plano: aproximadamente al llegar al 65 % del límite de 5 horas o al 90 % del límite semanal. Indica cuánto has usado y cuántos reinicios te quedan. **Usar un reinicio** restablece los límites después de que lo confirmes. × oculta el aviso hasta que se restablezca ese límite. Si no te quedan reinicios, no aparece nada nuevo.

En una Machine alojada, tu Machine detecta y usa los reinicios cuando has iniciado sesión en Codex en tu Machine con la misma cuenta de ChatGPT. Hasta entonces, Tareas y Ajustes muestran **Activar reinicios**. Esto abre el paso de Codex en la página de configuración, donde inicias sesión con un código, igual que con ChatGPT.

## Al alcanzar un límite

En la parte superior del panel se indica qué límite se ha alcanzado y cuándo se restablece. El trabajo queda en espera y después continúa donde se quedó. No se pierde nada. Si tu plan de ChatGPT tiene reinicios, **Usar un reinicio** restablece los límites. En una Machine alojada sin una sesión iniciada en Codex, **Activar reinicios** abre la página de configuración. En los demás casos, **Ver reinicios en ChatGPT** abre la página de ChatGPT.

Si se alcanza el límite antes de tu primera revisión, Tareas te lo indica y la primera revisión empieza automáticamente cuando se restablece el límite. Si la cuenta de una clave de API se queda sin saldo, añade saldo con el proveedor. La primera revisión empezará automáticamente en unos minutos. Una clave de API sin límites de uso que se puedan consultar, como una clave gratuita de Gemini, se considera limitada si el proveedor sigue rechazándola. En ese caso, el trabajo espera media hora entre cada intento.

Los límites de las claves gratuitas son demasiado bajos para tu Machine y esperar no lo soluciona. Si una clave gratuita, o una clave de Gemini que no puede completar una prueba breve, alcanza su límite, **Te necesita** muestra: «Tu clave de IA alcanza sus límites continuamente, como suele ocurrir con las claves gratuitas». Usa una clave con la facturación activada. En una Machine alojada, **Elige tu IA** abre la sección Tu IA y **Usar la IA incluida** cambia de opción con una sola pulsación.

Si tu IA no responde a la prueba breve a tiempo o todavía se está iniciando, Tareas indica: «Tu IA aún no ha respondido. Volverá a intentarlo en unos minutos». No tienes que hacer nada: la prueba se repite automáticamente.

Si el proveedor de tu IA rechaza tu clave de API o la facturación antes de tu primera revisión, por ejemplo, porque han eliminado la clave, la revisión queda en espera. **Te necesita** muestra: «Tu clave de API ha dejado de funcionar. Comprueba el saldo, añade una clave nueva o usa otra IA».

En una Machine alojada, **Elige tu IA** abre la sección Tu IA, donde puedes pegar una clave nueva, y **Usar la IA incluida** cambia de opción con una sola pulsación. Cuando la nueva clave responda a una prueba breve, la primera revisión empezará automáticamente.

Para otros límites, una Machine alojada que ofrece la IA incluida te pregunta cuando se alcanza el límite: «Has alcanzado el límite de ChatGPT. ¿Quieres continuar con la IA incluida hasta que se restablezca?». **Usar la IA incluida** permite que el trabajo continúe de inmediato. El mismo mensaje aparece en el paso de IA de la página de configuración.

Tu modelo sigue siendo el principal: la IA incluida solo lo sustituye mientras dure el límite y el panel indica: «Se usa la IA incluida hasta que se restablezca tu límite de ChatGPT a las 18:30». Cuando se restablece el límite, tu modelo vuelve a usarse automáticamente. Si se agota el uso mensual incluido, el trabajo queda en espera como antes.

Cuando se agota el uso mensual de la IA incluida y también tienes una sesión iniciada en ChatGPT o Claude, esa IA se encarga del trabajo hasta el mes siguiente. En la parte superior del panel aparece un aviso, por ejemplo: «Se ha agotado el uso de la IA incluida hasta el 1 de enero. ChatGPT se encarga del trabajo hasta entonces». Después, la IA incluida vuelve a estar disponible automáticamente. Una clave de API solo toma el relevo si ya se usaba para el modelo principal.

**Dejar de usar ChatGPT** detiene ese uso y mantiene el cambio en los meses siguientes. Puedes volver a activarlo en Ajustes, **Modelo**.

Si no tienes una IA propia o la tuya también ha alcanzado su límite, el trabajo queda en espera. En la parte superior del panel aparece un aviso, por ejemplo: «Se ha alcanzado el límite de uso de la IA incluida. Se restablece el 1 de enero».

## Con un modelo alternativo

Si tu Machine tiene un modelo alternativo de otro plan o proveedor, lo usa cuando se alcanza un límite y el trabajo no queda en espera. En la parte superior del panel aparece: «Se ha alcanzado el límite de ChatGPT. Se está usando tu modelo alternativo». Si el modelo alternativo deja de funcionar, el trabajo vuelve a pausarse.

Si el servicio de IA de una tarea está saturado o deja de responder durante un breve periodo, la tarea continúa con un modelo alternativo que hayas configurado, aunque ya haya empezado a usar herramientas. Si no hay ningún modelo alternativo disponible, espera y vuelve a intentarlo durante un máximo de seis horas. Las tareas nuevas siguen usando el modelo habitual.

## Cambiar el modelo principal

El modelo principal es el que usa el resto de The Machine. En una Machine alojada, cámbialo en la página de configuración, en Tu IA, o con **Cambiar inicio de sesión** en **IA**. En tu propio ordenador, consulta [ChatGPT](chatgpt.md), [Mistral](mistral.md) y la [guía de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

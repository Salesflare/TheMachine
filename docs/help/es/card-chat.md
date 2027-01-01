---
title: Chat de tareas
area: cards
summary: Pregunta sobre una tarea o cambia su borrador en un chat asociado a esa tarea.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: 2f93b2d5ac14559e
---
## Ábrelo

Pulsa **Chat** en la tarea o selecciónala en la lista de la barra lateral. Si pulsas o haces clic en el título, podrás editarlo.

Si una tarea tiene opciones para cada elemento, como **Mantener** o **Dar de baja** en cada suscripción, también aparecerán en su chat.

## Correos en el chat

Cada correo muestra solo lo nuevo. Los mensajes anteriores que cita se pliegan bajo **Mensajes anteriores**. **Leer el hilo** abre los correos completos.

## Qué ha hecho

Mientras trabaja, aparecen puntos animados en el chat y **Detener** junto a **Enviar**, o en su lugar hasta que escribas. Si tarda en responder, junto a los puntos aparece cuánto tiempo lleva y por qué está esperando cuando la IA está ocupada. Si usa el navegador, también aparece una pequeña imagen de la página.

Lo que hace en cada ejecución se muestra en una sola línea discreta que va sumando acciones, como «Ha comprobado 12 elementos». Ábrela para ver cada tipo de paso una vez y cuántas veces se ha realizado: «Ha usado el navegador en example.com · 7». Indica el sitio, nunca la dirección, un comando o un archivo.

Con Claude Code, los pasos no aparecen en el chat mientras trabaja. En su lugar, el último paso aparece junto a los puntos animados, por ejemplo, «Está leyendo el correo».

Cuando se detiene para preguntarte algo, la pregunta también aparece en una línea discreta, como «Ha preguntado: ¿Lo envío hoy o el lunes?». Debajo, tu mensaje solo muestra la respuesta.

Las posposiciones consecutivas de Todoist, TickTick, Microsoft To Do o Google Tasks aparecen en una sola línea del chat. Ábrela para ver la hora y el origen de cada una.

## Qué puedes preguntar

Antes de escribir, el chat puede ofrecer hasta tres sugerencias basadas en esta tarea, como «Propón el martes a las 10:00». Al tocar una, se añade al cuadro de mensaje para que la envíes o la cambies. Si no hay ninguna sugerencia concreta que encaje, no aparecerá ninguna.

- Sobre el hilo, las personas o el contexto: «¿Qué pidieron la última vez?»
- Para cambiar el borrador: «Hazlo más corto» o «Menciona la nueva fecha».

Una pregunta recibe una respuesta y no modifica el borrador. La respuesta se muestra en el idioma en que escribes, aunque el panel esté en otro idioma. Si solo escribes unas pocas palabras, puede responder en el idioma del panel.

Posponer o cambiar el nombre de la tarea, o convertirla en una rutina, tampoco modifica el borrador. Se conserva hasta que lo envíes, digas que no lo quieres o se complete la tarea. Si hay dos borradores listos, cambiar uno conserva el otro, a menos que pidas omitirlo.

Para enviar, usa los botones de la tarea: el chat nunca envía un borrador en la misma respuesta en que lo redacta. Si pides un cambio que no afecta a nadie más, como limpiar un documento, se aplica de inmediato, sin pedirte un visto bueno adicional. Cualquier cosa que exceda lo que pediste espera tu visto bueno. Una tarea con más de un paso sigue abierta hasta que se completen todos.

Si tu Machine ya respondió al mismo correo desde la misma cuenta y a las mismas personas, incluidos Cc y Bcc, **Ya has respondido** indica cuándo. Abre el enlace para consultar la tarea anterior. Aún puedes enviar un seguimiento. Que solo coincida el asunto nunca hará que aparezca el aviso.

Elige **Cancelar** junto a **Esperando para enviar** para detener un mensaje aprobado. Se conserva como borrador en la tarea. Elige **Editar** para volver a abrirlo. Cuando el mensaje muestre **Enviando…**, ya no podrás cancelarlo desde aquí.

Al responder a un hilo de Outlook y posponerlo, la tarea muestra **Enviando…** y **Comprobando que se envió…** mientras Outlook confirma la respuesta. No puedes editarla durante la comprobación. Si Outlook no puede confirmarla, el hilo no se pospone. Comprueba Outlook antes de volver a enviar.

En un ordenador, pulsa Intro o Ctrl+Intro (Cmd+Intro en un Mac) para enviar y Mayús+Intro para empezar una línea nueva. En un móvil, usa el botón de enviar.

## Si algo no está bien

Dilo en el chat, por ejemplo: «No es el director ejecutivo» o «Ya no trabaja en la empresa». The Machine lo corrige en el origen: un cargo, una empresa, un título, la etapa de un proyecto, el proyecto de la tarea o una regla que haya aprendido. El chat muestra qué ha cambiado, como «Corregido: el cargo de Sam es director de ventas, según su firma de correo», junto con **Deshacer**. Al deshacer, se restaura el valor anterior, a menos que haya cambiado desde entonces.

Los demás borradores basados en el valor incorrecto se vuelven a redactar, de uno en uno. En sus chats aparece **Rehaciendo el borrador tras una corrección**. Los borradores que hayas editado o aprobado, y los que estén a punto de enviarse, no cambian. La respuesta indica cuántos hay de cada tipo.

En una página de GBrain, solo cambia la sección de The Machine. Lo que hayas escrito ahí se conserva. Si no puede determinar de dónde procede algo, lo aprende de tu nota en su lugar.

## Modelo y razonamiento

Debajo del cuadro de mensaje, el chat muestra el modelo y el nivel de razonamiento, por ejemplo, «GPT-6.2 Sol» y «Razonamiento bajo». Toca cualquiera de los dos para elegir otro solo para este chat. Los chats nuevos usan lo que hayas configurado en **Ajustes**, **Modelo** (consulta [Modelo](model.md)).

**Rápido**, al final del menú de modelos, hace que los chats de tareas respondan más deprisa, con un coste aproximado del doble (o el doble de consumo de tu plan). Se aplica a los mensajes que envías y a **Hazlo**, en todos tus chats de tareas, pero nunca al trabajo en segundo plano. Está desactivado de forma predeterminada y aparece atenuado en los modelos que no lo admiten.

## Detener una respuesta

Mientras se escribe una respuesta, **Detener** aparece junto al botón de enviar o en su lugar hasta que escribas. Al detenerla, se para al instante y se conserva lo que había escrito, marcado como **Detenida**. Los mensajes que aún no había leído se conservan y se procesan junto con el siguiente. Escribe un mensaje nuevo para continuar o toca **Reintentar**.

Si el servicio de IA está saturado o deja de responder por un momento, el chat te explica por qué y continúa por su cuenta. Puedes pulsar **Detener** si ya no quieres que siga.

## Añadir algo mientras trabaja

¿Se te ha ocurrido algo mientras tu Machine trabaja en una tarea? Escríbelo en el chat y envíalo, por ejemplo: «Solo personas que puedan empezar antes de marzo». Con GPT-6.1 Terra y GPT-6.2 Sol, no vuelve a empezar: lee tu mensaje antes del siguiente paso y continúa con lo que ya tiene.

Hasta entonces, tu mensaje queda al final del chat con **Aún sin leer** debajo. Puedes enviar varios mensajes: los lee en orden. Si justo estaba terminando, continúa por su cuenta e incluye tu mensaje.

Con cualquier otra IA, como Claude o GPT-6 Luna, o mientras OpenClaw realiza el trabajo, tu mensaje detiene el proceso y este vuelve a empezar de inmediato con tu mensaje y lo que ya había encontrado.

Un mensaje nunca significa que das el visto bueno para enviar. Si el borrador cambia a raíz del mensaje, vuelve a esperar tu visto bueno. Si ya se había enviado algo, el chat te lo indica.

## Añadir archivos

En un ordenador, haz clic en el clip, pega una captura de pantalla o arrastra archivos al chat. En un móvil o una tablet, toca **+** junto al cuadro de mensaje:

- **Cámara** abre la cámara dentro de la app. Haz una o varias fotos y toca la marca de verificación. Si no se puede abrir ahí, se abrirá la cámara del móvil.
- **Fotos** abre tus fotos.
- **Archivos** abre cualquier archivo.

Cada archivo aparece encima del cuadro de mensaje. Toca × para quitarlo. No se envía nada hasta que lo envíes. Puedes enviar un mensaje solo con archivos.

- Las imágenes (PNG, JPEG, GIF, WebP) de hasta 5 MB se envían al modelo como imágenes.
- Los PDF, archivos de texto, hojas de cálculo (CSV) y archivos de Office de hasta 10 MB: The Machine los lee y puede adjuntarlos a un borrador.
- Hasta 5 archivos por mensaje.

Los archivos se quedan en tu Machine, cifrados igual que tus mensajes. Los archivos que añadas pero nunca envíes se eliminan al cabo de un día. También puedes adjuntar archivos a una tarea nueva desde **Nueva tarea** (consulta [Créala tú](cards.md#make-one-yourself)).

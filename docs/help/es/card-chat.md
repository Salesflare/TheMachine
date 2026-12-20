---
title: Chat de tareas
area: cards
summary: Pregunta sobre una tarea o modifica su borrador en un chat propio de esa tarea.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2aee521cba03c5e8
---
## Abrir el chat

Pulsa **Chat** en la tarea o selecciónala en la lista de la barra lateral. Al pulsar o hacer clic en el título, puedes editarlo.

Las tareas que ofrecen varias opciones por elemento, como **Mantener** o **Cancelar** en cada suscripción, también muestran esas opciones en el chat.

## Correos en el chat

Cada correo muestra solo lo nuevo. Los mensajes anteriores que incluye aparecen plegados en **Mensajes anteriores**. **Leer el hilo** abre los correos completos.

## Qué ha hecho

Mientras trabaja, aparecen puntos de escritura en el chat y **Detener** sustituye a Enviar. Si la respuesta tarda, junto a los puntos se indica cuánto tiempo lleva y por qué está esperando cuando la IA está ocupada. Cuando usa el navegador, también aparece una pequeña imagen de la página.

Lo que hace en cada ejecución aparece en una sola línea discreta que va contando, como «Ha comprobado 12 cosas». Ábrela para ver cada tipo de paso una sola vez, junto con el número de veces que se ha repetido: «Ha usado el navegador en example.com · 7». Indica el nombre del sitio, nunca la dirección, un comando o un archivo.

Con Claude Code, los pasos no aparecen en el chat mientras trabaja. En su lugar, el último paso aparece junto a los puntos de escritura, por ejemplo, «Está leyendo el correo».

Si se detiene para preguntarte algo, la pregunta también aparece en una línea discreta, como «Ha preguntado: ¿Lo envío hoy o el lunes?». Debajo, tu mensaje muestra solo la respuesta.

Las posposiciones consecutivas de Todoist, TickTick, Microsoft To Do o Google Tasks aparecen en una sola línea del chat. Ábrela para ver la hora y el origen de cada una.

## Qué puedes preguntar

Antes de escribir, el chat puede sugerirte hasta tres opciones basadas en esta tarea, como «Propón el martes a las 10:00». Al pulsar una, se añade al cuadro de mensaje para que la envíes o la modifiques. Si no hay ninguna opción concreta que encaje, no aparece ninguna.

- Sobre el hilo, las personas o el contexto: «¿Qué pidieron la última vez?»
- Para modificar el borrador: «Hazlo más breve» o «Menciona la nueva fecha».

Una pregunta recibe respuesta y no modifica el borrador. Para enviar, usa los botones de la tarea: el chat nunca envía un borrador en la misma respuesta en la que lo redacta. Los cambios que pidas y que no afecten a nadie más, como corregir un documento, se hacen de inmediato, sin pedir otra confirmación. Todo lo que vaya más allá de lo que pediste espera tu visto bueno. Si una tarea tiene más de un paso, permanece abierta hasta que se completen todos.

Si tu Machine ya ha respondido al mismo correo desde la misma cuenta y a las mismas personas, incluidos Cc y Bcc, aparece **Ya se ha respondido** con la fecha. Abre el enlace para consultar la tarea anterior. Aun así, puedes enviar otro mensaje. Que el asunto coincida no basta para que aparezca el aviso.

Pulsa **Cancelar** junto a **Esperando para enviar** para detener un mensaje aprobado. Se queda como borrador en la tarea. Pulsa **Editar** para volver a abrirlo. Cuando aparezca **Enviando…**, ya no podrás cancelarlo desde aquí.

Al responder a un hilo de Outlook y posponerlo, la tarea muestra **Enviando…** y **Comprobando que se envió…** mientras Outlook confirma la respuesta. No puedes editarla durante la comprobación. Si Outlook no puede confirmarla, el hilo no se pospone. Compruébalo en Outlook antes de volver a enviar.

En un ordenador, Enter o Ctrl+Enter (Cmd+Enter en un Mac) envía el mensaje, y Shift+Enter crea una línea nueva. En un móvil, usa el botón de enviar.

## Si algo no está bien

Díselo en el chat, por ejemplo: «No es el director general» o «Ya no trabaja en la empresa». The Machine lo corrige desde el origen: un cargo, una empresa, un título, la fase de un proyecto, el proyecto de la tarea o una regla que haya aprendido. El chat muestra qué ha cambiado, como «Corregido: el cargo de Sam es director de ventas, según su firma de correo», junto con **Deshacer**. Al deshacer, se restaura el valor anterior, salvo que haya cambiado desde entonces.

Se vuelven a redactar, una por una, tus otras respuestas basadas en el valor incorrecto. En sus chats aparece **Volviendo a redactar tras una corrección**. Los borradores que hayas editado o aprobado, y los que estén a punto de enviarse, se mantienen tal como están. La respuesta indica cuántos hay de cada tipo.

En una página de GBrain, solo cambia la sección propia de The Machine. Lo que hayas escrito ahí se mantiene. Si no puede saber de dónde procede algo, aprende de tu nota en su lugar.

## Modelo y razonamiento

Debajo del cuadro de mensaje, el chat muestra el modelo y el nivel de razonamiento, como «GPT-6.2 Sol» y «Razonamiento bajo». Pulsa cualquiera de los dos para elegir otro solo para este chat. Los chats nuevos usan lo que hayas elegido en **Ajustes**, **Modelo** (consulta [Modelo](model.md)).

**Rápido**, al final del menú de modelos, hace que los chats de tareas respondan más rápido, con un coste aproximado del doble (o el doble de tu plan). Se aplica a los mensajes que envías y a **Hazlo**, en todos tus chats de tareas, pero nunca al trabajo en segundo plano. Está desactivado de forma predeterminada y aparece en gris en los modelos que no lo admiten.

## Detener una respuesta

Mientras se escribe una respuesta, el botón de enviar se convierte en **Detener**. Al pulsarlo, se detiene de inmediato y se conserva lo que haya escrito hasta ese momento, marcado como **Detenida**. Escribe un mensaje nuevo para continuar o pulsa **Reintentar**.

Si el servicio de IA está sobrecargado o deja de responder brevemente, el chat indica el motivo y continúa por su cuenta. Aun así, puedes pulsar **Detener** si ya no quieres que continúe.

## Añadir archivos

Pulsa el clip, pega una captura de pantalla o arrastra archivos al chat. Cada archivo aparece sobre el cuadro de mensaje y × lo quita. El mensaje puede incluir solo archivos.

- Las imágenes (PNG, JPEG, GIF, WebP) de hasta 5 MB se envían al modelo como imágenes.
- Los PDF, archivos de texto, hojas de cálculo (CSV) y archivos de Office de hasta 10 MB: The Machine los lee y puede adjuntarlos a un borrador.
- Hasta 5 archivos por mensaje.

Los archivos se quedan en tu Machine, cifrados como tus mensajes. Los archivos que añadas pero nunca envíes se eliminan al cabo de un día. También puedes adjuntar archivos a una tarea nueva desde **Nueva tarea** (consulta [Crear una tarea](cards.md#make-one-yourself)).

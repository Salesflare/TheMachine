---
title: Chat de una tarea
area: cards
summary: Pregunta sobre una tarea o modifica su borrador desde un chat asociado a esa tarea.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, machine/learning/corrections.py
order: 4
translated: c108c2e81deb587d
---
## Abrir el chat

Pulsa **Chat** en la tarea o selecciónala en la lista de la barra lateral. Al pulsar o hacer clic en el título, puedes editarlo.

Si una tarea ofrece una opción para cada elemento, como **Mantener** o **Cancelar** para cada suscripción, también muestra esas opciones en el chat.

## Correos en el chat

Cada correo muestra solo lo nuevo. Los mensajes anteriores que cita aparecen plegados bajo **Mensajes anteriores**. **Leer el hilo** abre los correos completos.

## Qué ha hecho

Mientras trabaja, aparecen puntos que indican que está escribiendo en el chat, y **Detener** sustituye a Enviar. Si la respuesta tarda, junto a los puntos aparece cuánto tiempo lleva y por qué está esperando cuando la IA está ocupada. Si usa el navegador, también aparece una imagen pequeña de la página.

Lo que hace en cada ejecución aparece en una sola línea discreta con un contador, como «Comprobó 12 cosas». Ábrela para ver cada tipo de paso una vez, junto con el número de veces: «Usó el navegador en example.com · 7». Indica el sitio, nunca la dirección, un comando ni un archivo.

Con Claude Code, los pasos no aparecen en el chat mientras trabaja. En su lugar, junto a los puntos que indican que está escribiendo aparece el último paso, como «Leyendo el correo».

Cuando se detiene para preguntarte algo, la pregunta también aparece en una línea discreta, como «Preguntó: ¿Lo envío hoy o el lunes?». Debajo, tu mensaje solo muestra tu respuesta.

Las veces que pospones algo seguidas desde Todoist, TickTick, Microsoft To Do o Google Tasks aparecen en una sola línea del chat. Ábrela para ver la hora y el origen de cada una.

## Qué puedes preguntar

Antes de escribir, el chat puede ofrecerte hasta tres sugerencias basadas en esta tarea, como «Propón el martes a las 10:00». Al pulsar una, se añade al cuadro de mensaje, donde puedes enviarla o cambiarla. Si no hay ninguna sugerencia concreta que encaje, no aparecerá ninguna.

- Sobre el hilo, las personas o el contexto: «¿Qué pidieron la última vez?»
- Para cambiar el borrador: «Hazlo más breve» o «Menciona la nueva fecha».

Una pregunta recibe una respuesta y no modifica el borrador. El envío sigue estando en los botones de la tarea: el chat nunca envía un borrador en la misma respuesta en la que lo escribe. Los cambios que pidas y que no lleguen a nadie más, como corregir un documento, se hacen al momento, sin pedirte confirmación. Para cualquier otra cosa, espera a que des tu visto bueno. Si una tarea tiene más de un paso, permanece abierta hasta que estén todos completados.

Si tu Machine ya ha enviado una respuesta al mismo correo desde la misma cuenta y a las mismas personas, incluidos Cc y Bcc, **Ya has respondido** muestra cuándo. Abre el enlace para consultar la tarea anterior. Aun así, puedes enviar un seguimiento. Que solo coincida el asunto nunca hará que aparezca el aviso.

Pulsa **Cancelar** junto a **Esperando para enviar** para detener un mensaje aprobado. Seguirá en la tarea como borrador. Pulsa **Editar** para volver a abrirlo. Cuando el mensaje muestre **Enviando…**, ya no podrás cancelarlo desde aquí.

Cuando respondas a un hilo de Outlook y lo pospongas, la tarea mostrará **Enviando…** y **Comprobando que se envió…** mientras Outlook confirma la respuesta. No podrás editarla durante la comprobación. Si Outlook no puede confirmarla, el hilo no se pospone. Comprueba Outlook antes de volver a enviarla.

En un ordenador, pulsa Enter o Ctrl+Enter (Cmd+Enter en un Mac) para enviar y Shift+Enter para empezar una línea nueva. En un móvil, usa el botón de envío.

## Si algo está mal

Dilo en el chat, por ejemplo: «No es el CEO» o «Dejó la empresa». The Machine lo corrige en su origen: un cargo, una empresa, un título, la fase de un proyecto, el proyecto de la tarea o una regla que haya aprendido. El chat muestra qué ha cambiado, como «Corregido: el cargo de Sam es director de ventas, según su firma de correo», junto con **Deshacer**. Al deshacer, se restaura el valor anterior, salvo que haya cambiado desde entonces.

Los demás borradores basados en el valor incorrecto se vuelven a redactar, uno por uno. En su chat aparece **Volviendo a redactar el borrador tras una corrección**. Los borradores que hayas editado o aprobado, y los que estén a punto de enviarse, no cambian. La respuesta indica cuántos hay de cada tipo.

En una página de GBrain, solo cambia la sección propia de The Machine. Lo que hayas escrito ahí se mantiene. Si no puede saber de dónde viene algo, lo aprende de tu nota.

## Modelo y razonamiento

Debajo del cuadro de mensaje, el chat muestra el modelo y el nivel de razonamiento, como «GPT-6.2 Sol» y «Razonamiento bajo». Pulsa cualquiera de los dos para elegir otro solo para este chat. Los chats nuevos usan lo que hayas configurado en **Ajustes**, **Modelo** (consulta [Modelo](model.md)).

**Rápido**, al final del menú de modelos, hace que los chats de tareas respondan más deprisa, con un coste aproximado del doble (o consumiendo el doble de tu plan). Se aplica a los mensajes que envíes y a Hazlo, en todos tus chats de tareas, pero nunca al trabajo en segundo plano. Está desactivado de forma predeterminada y aparece atenuado en los modelos que no lo admiten.

## Detener una respuesta

Mientras se escribe una respuesta, el botón de envío cambia a **Detener**. Al pulsarlo, se detiene al instante y se conserva lo que se haya escrito hasta ese momento, marcado como **Detenida**. Escribe un mensaje nuevo para continuar o pulsa **Reintentar**.

Si el servicio de IA está sobrecargado o deja de responder por un momento, el chat te explica el motivo y continúa por su cuenta. Aun así, puedes pulsar **Detener** si ya no quieres que siga.

## Añadir archivos

Pulsa el clip, pega una captura de pantalla o arrastra archivos al chat. Cada archivo aparece encima del cuadro de mensaje y, al pulsar ×, se quita. El mensaje puede contener solo archivos.

- Las imágenes (PNG, JPEG, GIF, WebP) de hasta 5 MB se envían al modelo como imágenes.
- Los PDF, archivos de texto, hojas de cálculo (CSV) y archivos de Office de hasta 10 MB: The Machine los lee y puede adjuntarlos a un borrador.
- Hasta 5 archivos por mensaje.

Los archivos se quedan en tu Machine, cifrados como tus mensajes. Los archivos que añadas pero no envíes se eliminan al cabo de un día. También puedes adjuntar archivos a una tarea nueva desde **Nueva tarea** (consulta [Crear una tarea tú mismo](cards.md#make-one-yourself)).

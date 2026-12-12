---
title: Chat de tareas
area: cards
summary: Pregunta sobre una tarea o cambia su borrador en un chat asociado a esa tarea.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: da64992ae7aec8b6
---
## Abrir el chat

Pulsa **Chat** en la tarea o selecciónala en la lista de la barra lateral. Al tocar o hacer clic en el título, puedes editarlo.

Las tareas con una opción por elemento, como **Mantener** o **Cancelar** para cada suscripción, también muestran esas opciones en el chat.

## Correos en el chat

Cada correo muestra solo lo nuevo. Los mensajes anteriores que cita aparecen plegados bajo **Mensajes anteriores**. **Leer el hilo** abre los correos completos.

## Qué ha hecho

Mientras trabaja, aparece **Trabajando en ello…** sobre el cuadro de mensaje y se ven puntos de escritura en el chat. Cuando usa el navegador, también aparece una pequeña imagen de la página.

Lo que hace en cada ejecución aparece en una sola línea discreta que va contando, como «He comprobado 12 elementos». Ábrela para ver cada tipo de paso una sola vez, junto al número de veces que se ha repetido: «He usado el navegador en example.com · 7». Indica el sitio, nunca la dirección, un comando ni un archivo.

Con Claude Code, los pasos no aparecen en el chat mientras trabaja. En su lugar, el último paso aparece sobre los puntos de escritura, como «Leyendo el correo», y no aparece nada sobre el cuadro de mensaje.

Cuando se detiene para preguntarte algo, la pregunta también aparece en una línea discreta, como «Ha preguntado: ¿Lo envío hoy o el lunes?». Debajo, tu mensaje muestra solo tu respuesta.

## Qué puedes pedir

Antes de escribir, el chat puede ofrecer hasta tres sugerencias para tocar basadas en la tarea, como «Propón el martes a las 10:00». Al tocar una, se añade al cuadro de mensaje para que la envíes o la cambies. Si no hay ninguna sugerencia concreta que encaje, no aparece ninguna.

- Sobre el hilo, las personas o el contexto: «¿Qué pidieron la última vez?»
- Para cambiar el borrador: «Hazlo más corto» o «Menciona la nueva fecha».

Si haces una pregunta, recibirás una respuesta y el borrador no cambiará. Para enviar, usa los botones de la tarea. El chat nunca envía un borrador en la misma respuesta en la que lo redacta. Los cambios que pidas y que no lleguen a nadie más, como corregir un documento, se hacen de inmediato, sin pedirte confirmación. Cualquier cosa que vaya más allá de lo que has pedido queda pendiente de tu visto bueno. Una tarea con varios pasos permanece abierta hasta que se completen todos.

Pulsa **Cancelar** junto a **Esperando para enviar** para detener un mensaje aprobado. Se queda en la tarea como borrador. Pulsa **Editar** para volver a abrirlo. Cuando el mensaje muestra **Enviando…**, ya no puedes cancelarlo desde aquí.

Cuando respondes a un hilo de Outlook y lo pospones, la tarea muestra **Enviando…** y **Comprobando que se envió…** mientras Outlook confirma la respuesta. No puedes editarla mientras se comprueba. Si Outlook no puede confirmarla, el hilo no se pospone. Comprueba Outlook antes de volver a enviarla.

En un ordenador, pulsa Intro o Ctrl+Intro (Cmd+Enter en un Mac) para enviar, y Mayús+Intro para empezar una línea nueva. En un móvil, usa el botón de envío.

## Si algo no está bien

Dilo en el chat, por ejemplo: «No es el director general» o «Ya no trabaja en la empresa». The Machine lo corrige desde el origen: un cargo, una empresa, un título, la fase de un proyecto, el proyecto de la tarea o una regla que haya aprendido. El chat muestra qué ha cambiado, como «Corregido: el cargo de Sam es Head of Sales, según su firma de correo», junto a **Deshacer**. Deshacer restaura el valor anterior, salvo que haya cambiado desde entonces.

Los otros borradores basados en el valor incorrecto se vuelven a redactar, uno a uno. En sus chats aparece **Rehaciendo el borrador tras una corrección**. Los borradores que hayas editado o aprobado, y los que se estén enviando, no cambian. La respuesta indica cuántos hay de cada tipo.

En una página de GBrain, solo cambia la sección de The Machine. Lo que hayas escrito ahí se mantiene. Si no puede determinar de dónde procede algo, aprende de tu nota.

## Modelo y razonamiento

Debajo del cuadro de mensaje, el chat muestra el modelo y el nivel de razonamiento, como «GPT-6.2 Sol» y «Razonamiento bajo». Toca cualquiera de los dos para elegir otro solo para este chat. Los chats nuevos usan lo que hayas configurado en **Ajustes**, **Modelo** (consulta [Modelo](model.md)).

**Rápido**, al final del menú de modelos, permite que los chats de tareas respondan más deprisa, por un coste aproximado del doble (o el doble de tu plan). Se aplica a los mensajes que envías y a Hazlo en todos tus chats de tareas, nunca al trabajo en segundo plano. Está desactivado de forma predeterminada y aparece en gris si el modelo no lo admite.

## Detener una respuesta

Mientras se escribe una respuesta, el botón de envío se convierte en **Detener**. Al detenerla, se termina de inmediato y se conserva lo que se haya escrito hasta ese momento, marcado como **Detenida**. Escribe un mensaje nuevo para continuar o pulsa **Reintentar**.

## Añadir archivos

Pulsa el clip, pega una captura de pantalla o arrastra archivos al chat. Cada archivo aparece sobre el cuadro de mensaje y, al pulsar ×, se quita. Puedes enviar un mensaje que solo contenga archivos.

- Las imágenes (PNG, JPEG, GIF, WebP) de hasta 5 MB se envían al modelo como imágenes.
- The Machine lee los PDF, archivos de texto, hojas de cálculo (CSV) y archivos de Office de hasta 10 MB, y puede adjuntarlos a un borrador.
- Hasta 5 archivos por mensaje.

Los archivos se quedan en tu Machine, cifrados igual que tus mensajes. Los archivos que añadas pero no envíes se eliminan al cabo de un día. También puedes adjuntar archivos a una tarea nueva desde **Nueva tarea** (consulta [Crea una tarea tú](cards.md#make-one-yourself)).

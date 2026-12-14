---
title: Chat de tareas
area: cards
summary: Pregunta sobre una tarea o modifica su borrador en un chat asociado a esa tarea.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2999742c9ce20389
---
## Abrir el chat

Pulsa **Chat** en la tarea o selecciónala en la lista de la barra lateral. Si tocas o haces clic en el título, podrás editarlo.

Si una tarea incluye opciones para cada elemento, como **Mantener** o **Cancelar** para cada suscripción, también aparecerán en su chat.

## Correos en el chat

Cada correo muestra solo lo nuevo. Los mensajes anteriores que cita se pliegan bajo **Mensajes anteriores**. **Leer el hilo** abre los correos completos.

## Qué ha hecho

Mientras trabaja, aparece **Trabajando en ello…** sobre el cuadro de mensaje y unos puntos de escritura en el chat. Cuando usa el navegador, también aparece una pequeña imagen de la página.

Cada ejecución se muestra en una sola línea discreta con un recuento, como «Ha comprobado 12 elementos». Ábrela para ver cada tipo de paso una vez, con el número de veces que se ha realizado: «Ha usado el navegador en example.com · 7». Indica el sitio, nunca la dirección, un comando ni un archivo.

Con Claude Code, los pasos no aparecen en el chat mientras trabaja. En su lugar, el último paso aparece sobre los puntos de escritura, por ejemplo, «Leyendo el correo», y no aparece nada sobre el cuadro de mensaje.

Si se ha detenido para preguntarte algo, la pregunta también aparece en una línea discreta, como «Ha preguntado: ¿Lo envío hoy o el lunes?». Debajo, tu mensaje muestra solo tu respuesta.

Los aplazamientos seguidos de Todoist, Microsoft To Do o Google Tasks comparten una sola línea en el chat. Ábrela para ver la hora y el origen de cada uno.

## Qué preguntar

Antes de escribir, el chat puede sugerirte hasta tres opciones para tocar basadas en esta tarea, como «Propón el martes a las 10:00». Si tocas una, aparece en el cuadro de mensaje para que la envíes o la modifiques. Si no hay ninguna sugerencia adecuada, no aparecerá ninguna.

- Sobre el hilo, las personas o el contexto: «¿Qué preguntaron la última vez?»
- Para modificar el borrador: «Hazlo más corto» o «Menciona la nueva fecha».

Una pregunta recibe una respuesta y no cambia el borrador. Para enviar, usa los botones de la tarea: el chat nunca envía un borrador en la misma respuesta en la que lo ha redactado. Los cambios que pidas y que no afecten a nadie más, como limpiar un documento, se hacen al momento, sin pedirte que confirmes de nuevo. Todo lo que vaya más allá de lo que has pedido espera tu visto bueno. Una tarea con más de un paso sigue abierta hasta que se completen todos.

Pulsa **Cancelar** junto a **Esperando para enviar** para detener un mensaje aprobado. Se queda como borrador en la tarea. Pulsa **Editar** para volver a abrirlo. Cuando el mensaje muestra **Enviando…**, ya no puedes cancelarlo desde aquí.

Cuando respondas a un hilo de Outlook y lo pospongas, la tarea muestra **Enviando…** y **Comprobando que se envió…** mientras Outlook confirma la respuesta. No puedes editarla mientras se comprueba. Si Outlook no puede confirmarla, el hilo no se pospone. Comprueba Outlook antes de volver a enviarla.

En un ordenador, Enter o Ctrl+Enter (Cmd+Enter en un Mac) envía el mensaje y Shift+Enter inicia una línea nueva. En un móvil, usa el botón de envío.

## Si algo está mal

Dilo en el chat, por ejemplo: «No es el director general» o «Dejó la empresa». The Machine lo corrige desde el origen: un cargo, una empresa, un título, la fase de un proyecto, el proyecto de la tarea o una regla que haya aprendido. El chat muestra qué ha cambiado, por ejemplo: «Corregido: el cargo de Sam es director de ventas, según su firma de correo», junto a **Deshacer**. Al deshacer, se restaura el valor anterior, salvo que haya cambiado desde entonces.

Los demás borradores basados en el valor incorrecto se vuelven a preparar de uno en uno. En su chat aparece **Volviendo a preparar el borrador tras una corrección**. Los borradores que hayas editado o aprobado, y los que estén enviándose, no cambian. La respuesta indica cuántos hay de cada tipo.

En una página de GBrain, solo cambia la sección propia de The Machine. Lo que hayas escrito ahí se mantiene. Si no puede determinar de dónde viene algo, aprende de tu nota.

## Modelo y razonamiento

Debajo del cuadro de mensaje, el chat muestra el modelo y el nivel de razonamiento, por ejemplo, «GPT-6.2 Sol» y «Razonamiento bajo». Toca cualquiera de los dos para elegir otro solo para este chat. Los chats nuevos usan lo que hayas configurado en **Ajustes**, **Modelo** (consulta [Modelo](model.md)).

**Rápido**, al final del menú de modelos, hace que los chats de tareas respondan más deprisa, por aproximadamente el doble de coste (o el doble de tu plan). Se aplica a los mensajes que envías y a Hazlo, en todos tus chats de tareas, nunca al trabajo en segundo plano. Está desactivado por defecto y aparece atenuado si el modelo no lo admite.

## Detener una respuesta

Mientras se redacta una respuesta, el botón de envío cambia a **Detener**. Al detenerla, se para al momento y se conserva lo que haya escrito hasta entonces, marcado como **Detenida**. Escribe otro mensaje para continuar o pulsa **Reintentar**.

## Añadir archivos

Pulsa el clip, pega una captura de pantalla o arrastra archivos al chat. Cada archivo aparece sobre el cuadro de mensaje. Pulsa × para quitarlo. Puedes enviar un mensaje que solo tenga archivos.

- Las imágenes (PNG, JPEG, GIF, WebP) de hasta 5 MB se envían al modelo como imágenes.
- Los PDF, archivos de texto, hojas de cálculo (CSV) y archivos de Office de hasta 10 MB: The Machine los lee y puede adjuntarlos a un borrador.
- Hasta 5 archivos por mensaje.

Los archivos se quedan en tu Machine, cifrados igual que tus mensajes. Los archivos que añadas pero no envíes se eliminan al cabo de un día. También puedes incluir archivos en una tarea nueva desde **Nueva tarea** (consulta [Crea una tarea tú mismo](cards.md#make-one-yourself)).

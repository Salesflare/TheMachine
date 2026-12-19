---
title: Chat de una tarea
area: cards
summary: Pregunta sobre una tarea o cambia su borrador en un chat asociado a esa tarea.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: b11640313619593c
---
## Abrirlo

Pulsa **Chat** en la tarea o selecciónala en la lista de la barra lateral. Toca o haz clic en el título para editarlo.

Si una tarea permite elegir una opción para cada elemento, como **Mantener** o **Cancelar** en cada suscripción, esas opciones también aparecen en su chat.

## Correos en el chat

Cada correo muestra solo lo nuevo. Los mensajes anteriores que cita se pliegan bajo **Mensajes anteriores**. **Leer el hilo** abre los correos completos.

## Qué ha hecho

Mientras trabaja, aparece **Trabajando en ello…** encima del cuadro de mensaje y unos puntos animados en el chat. Cuando usa el navegador, también aparece una pequeña imagen de la página.

Lo que hace en cada ejecución aparece en una sola línea discreta que va contando, como «Ha comprobado 12 elementos». Ábrela para ver cada tipo de paso una vez y cuántas veces lo ha realizado: «Ha usado el navegador en example.com · 7». Indica el nombre del sitio, nunca la dirección, un comando ni un archivo.

Con Claude Code, los pasos no aparecen en el chat mientras trabaja. En su lugar, el paso más reciente aparece encima de los puntos animados, por ejemplo, «Leyendo el correo», y no aparece nada encima del cuadro de mensaje.

Cuando se detiene para preguntarte algo, la pregunta también aparece en una línea discreta, como «Ha preguntado: ¿Lo envío hoy o el lunes?». Debajo, tu mensaje muestra solo tu respuesta.

Si hay varias posposiciones seguidas de Todoist, TickTick, Microsoft To Do o Google Tasks, se muestran en una sola línea del chat. Ábrela para ver la hora y el origen de cada una.

## Qué puedes preguntar

Antes de escribir, el chat puede ofrecerte hasta tres sugerencias para tocar, basadas en esta tarea, como «Propón el martes a las 10:00». Al tocar una, aparece en el cuadro de mensaje para que la envíes o la cambies. Si ninguna encaja, no aparece ninguna.

- Sobre el hilo, las personas o el contexto: «¿Qué pidieron la última vez?»
- Para cambiar el borrador: «Hazlo más breve» o «Menciona la nueva fecha».

Una pregunta recibe respuesta y deja el borrador tal como está. Para enviar, usa los botones de la tarea: el chat nunca envía un borrador en la misma respuesta en la que lo redacta. Si pides un cambio que no afecta a nadie más, como limpiar un documento, se hace enseguida, sin pedirte una confirmación más. Cualquier cosa que vaya más allá de lo que has pedido queda pendiente de tu visto bueno. Si una tarea tiene más de un paso, sigue abierta hasta que se completen todos.

Si tu Machine ya ha respondido al mismo correo desde la misma cuenta y a las mismas personas, incluidas las direcciones en Cc y Cco, aparece **Ya se respondió** junto con la fecha. Abre el enlace para consultar la tarea anterior. Aun así, puedes enviar un seguimiento. Que solo coincida el asunto nunca activa este aviso.

Elige **Cancelar** junto a **Esperando para enviar** para detener un mensaje aprobado. Seguirá como borrador en la tarea. Elige **Editar** para volver a abrirlo. Cuando el mensaje muestre **Enviando…**, ya es demasiado tarde para cancelarlo desde aquí.

Cuando respondas a un hilo de Outlook y lo pospongas, la tarea mostrará **Enviando…** y **Comprobando que se envió…** mientras Outlook confirma la respuesta. No podrás editarla durante la comprobación. Si Outlook no puede confirmarla, el hilo no se pospone. Comprueba Outlook antes de volver a enviar.

En un ordenador, pulsa Enter o Ctrl+Enter (Cmd+Enter en un Mac) para enviar, y Shift+Enter para empezar una línea nueva. En un móvil, usa el botón de envío.

## Si algo no está bien

Díselo en el chat, por ejemplo: «No es el director general» o «Ya no trabaja en la empresa». The Machine lo corrige en el origen: un cargo, una empresa, un título, la fase de un proyecto, el proyecto de la tarea o una regla que haya aprendido. El chat muestra qué ha cambiado, como «Corregido: el cargo de Sam es director de ventas, según su firma de correo», junto con **Deshacer**. Deshacer restaura el valor anterior, salvo que haya cambiado desde entonces.

Los demás borradores basados en el valor incorrecto se vuelven a redactar, de uno en uno. En su chat aparece **Volviendo a redactar el borrador tras una corrección**. Los borradores que hayas editado o aprobado, y los que estén a punto de enviarse, se mantienen tal como están. La respuesta indica cuántos hay de cada tipo.

En una página de GBrain, solo cambia la sección de The Machine. Lo que hayas escrito allí se conserva. Si no puede saber de dónde procede algo, aprende de tu nota en su lugar.

## Modelo y razonamiento

Debajo del cuadro de mensaje, el chat muestra el modelo y el nivel de razonamiento, por ejemplo, «GPT-6.2 Sol» y «Razonamiento bajo». Toca uno de los dos para elegir otro, solo para este chat. Los chats nuevos usan lo que hayas configurado en **Ajustes**, **Modelo** (consulta [Modelo](model.md)).

**Rápido**, al final del menú de modelos, hace que los chats de tareas respondan más deprisa, con un coste aproximado del doble (o el doble de tu plan). Se aplica a los mensajes que envías y a Hazlo, en todos tus chats de tareas, pero nunca al trabajo en segundo plano. Está desactivado de forma predeterminada y aparece atenuado en los modelos que no lo admiten.

## Detener una respuesta

Mientras se redacta una respuesta, el botón de envío se convierte en **Detener**. Al detenerla, se interrumpe de inmediato y se conserva lo que haya escrito hasta ese momento, marcado como **Detenida**. Escribe un mensaje nuevo para continuar o toca **Reintentar**.

Si el servicio de IA está sobrecargado o deja de responder durante un momento, el chat explica el motivo y continúa por su cuenta. Aun así, puedes pulsar **Detener** si ya no quieres que continúe.

## Añadir archivos

Toca el clip, pega una captura de pantalla o arrastra archivos al chat. Cada archivo aparece encima del cuadro de mensaje; toca × para quitarlo. También puedes enviar un mensaje que solo incluya archivos.

- Las imágenes (PNG, JPEG, GIF, WebP) de hasta 5 MB se envían al modelo como imágenes.
- Los PDF, archivos de texto, hojas de cálculo (CSV) y archivos de Office de hasta 10 MB: The Machine los lee y puede adjuntarlos a un borrador.
- Hasta 5 archivos por mensaje.

Los archivos se quedan en tu Machine, cifrados igual que tus mensajes. Los archivos que añadas pero no envíes se eliminan al cabo de un día. También puedes adjuntar archivos a una tarea nueva desde **Nueva tarea** (consulta [Crear una tarea tú](cards.md#make-one-yourself)).

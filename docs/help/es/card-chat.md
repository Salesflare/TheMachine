---
title: Chat de la tarea
area: cards
summary: Pregunta sobre una tarea o modifica su borrador en un chat que pertenece a esa tarea.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 8114d7232ea6409c
---
## Abrir el chat

Pulsa **Chat** en la tarea o selecciónala en la lista de la barra lateral. Al tocar o hacer clic en el título, puedes editarlo.

Si una tarea permite elegir una opción para cada elemento, como **Mantener** o **Cancelar** para cada suscripción, esas opciones también aparecen en el chat.

## Correos en el chat

Cada correo muestra solo lo nuevo. Los mensajes anteriores que cita se agrupan bajo **Mensajes anteriores**. **Leer el hilo** abre los correos completos.

## Qué ha hecho

Mientras trabaja, aparece **Trabajando en ello…** sobre el cuadro de mensaje y unos puntos de escritura en el chat. Cuando usa el navegador, también aparece una pequeña imagen de la página.

Lo que hace en cada ejecución aparece en una sola línea discreta que lleva la cuenta, como «Comprobó 12 elementos». Ábrela para ver cada tipo de paso una vez, junto con el número de veces que lo ha hecho: «Usó el navegador en example.com · 7». Indica el sitio, nunca la dirección, un comando ni un archivo.

Con Claude Code, los pasos no aparecen en el chat mientras trabaja. En su lugar, el último paso aparece sobre los puntos de escritura, por ejemplo, «Leyendo el correo». Sobre el cuadro de mensaje no aparece nada.

Cuando se detiene para preguntarte algo, la pregunta también aparece en una línea discreta, como «Preguntó: ¿Lo envío hoy o el lunes?». Debajo, tu mensaje muestra solo tu respuesta.

Las acciones de posponer consecutivas de Todoist, TickTick, Microsoft To Do o Google Tasks comparten una línea en el chat. Ábrela para ver la hora y el origen de cada una.

## Qué puedes preguntar

Antes de escribir, el chat puede ofrecerte hasta tres sugerencias basadas en esta tarea, como «Propón el martes a las 10:00». Al tocar una, se añade al cuadro de mensaje para que la envíes o la modifiques. Si no hay ninguna sugerencia concreta, no aparece ninguna.

- Sobre el hilo, las personas o el contexto: «¿Qué pidieron la última vez?»
- Para modificar el borrador: «Hazlo más corto» o «Menciona la nueva fecha».

Una pregunta recibe una respuesta y deja el borrador tal como está. Para enviar, usa los botones de la tarea. El chat nunca envía un borrador en la misma respuesta en que lo ha escrito. Si pides un cambio que no afecta a nadie más, como corregir un documento, se hace enseguida, sin pedirte más confirmación. Cualquier cosa que vaya más allá de lo que has pedido espera a que des tu visto bueno. Una tarea con más de un paso permanece abierta hasta que se completen todos.

Elige **Cancelar** junto a **Esperando para enviar** para detener un mensaje aprobado. El borrador seguirá en la tarea. Elige **Editar** para volver a abrirlo. Cuando el mensaje muestre **Enviando…**, ya no podrás cancelarlo desde aquí.

Cuando respondes a un hilo de Outlook y lo pospones, la tarea muestra **Enviando…** y **Comprobando que se envió…** mientras Outlook confirma la respuesta. No podrás editarla durante la comprobación. Si Outlook no puede confirmarla, el hilo no se pospone. Comprueba Outlook antes de volver a enviarla.

En un ordenador, pulsa Intro o Ctrl+Intro (Cmd+Intro en un Mac) para enviar y Mayús+Intro para empezar una línea nueva. En un móvil, usa el botón de envío.

## Si algo no está bien

Dilo en el chat, por ejemplo: «No es el director ejecutivo» o «Dejó la empresa». The Machine lo corrige desde el origen: un cargo, una empresa, un título, la fase de un proyecto, el proyecto de la tarea o una regla que haya aprendido. El chat muestra qué ha cambiado, como «Corregido: el cargo de Sam es director de ventas, según su firma de correo», junto con **Deshacer**. Al deshacer, se restaura el valor anterior, salvo que haya cambiado desde entonces.

Los demás borradores basados en el valor incorrecto se vuelven a redactar, de uno en uno. En su chat aparece **Volviendo a redactar el borrador tras una corrección**. Los borradores que hayas editado o aprobado, y los que estén en proceso de envío, se mantienen tal como están. La respuesta indica cuántos hay de cada tipo.

En una página de GBrain, solo cambia la sección propia de The Machine. Lo que hayas escrito ahí se mantiene. Si no puede determinar de dónde procede algo, aprende de tu nota.

## Modelo y razonamiento

Debajo del cuadro de mensaje, el chat muestra el modelo y el nivel de razonamiento, por ejemplo, «GPT-6.2 Sol» y «Razonamiento bajo». Toca cualquiera de los dos para elegir otro solo para este chat. Los chats nuevos usan lo que hayas configurado en **Ajustes**, **Modelo** (consulta [Modelo](model.md)).

**Rápido**, al final del menú de modelos, hace que los chats de tareas respondan antes, a cambio de aproximadamente el doble de coste (o el doble de tu plan). Se aplica a los mensajes que envíes y a Hazlo en todos tus chats de tareas, nunca al trabajo en segundo plano. Está desactivado de forma predeterminada y aparece en gris para los modelos que no lo admiten.

## Detener una respuesta

Mientras se escribe una respuesta, el botón de envío cambia a **Detener**. Al detenerla, termina al instante y conserva lo que haya escrito hasta ese momento, marcado como **Detenida**. Escribe un mensaje nuevo para continuar o toca **Reintentar**.

## Añadir archivos

Toca el clip, pega una captura de pantalla o arrastra archivos al chat. Cada archivo aparece sobre el cuadro de mensaje. Pulsa × para quitarlo. También puedes enviar un mensaje que solo contenga archivos.

- Las imágenes (PNG, JPEG, GIF, WebP) de hasta 5 MB se envían al modelo como imágenes.
- The Machine lee los PDF, archivos de texto, hojas de cálculo (CSV) y archivos de Office de hasta 10 MB, y puede adjuntarlos a un borrador.
- Hasta 5 archivos por mensaje.

Los archivos se quedan en tu Machine, cifrados como tus mensajes. Los archivos que añadas pero no envíes se eliminan al cabo de un día. También puedes adjuntar archivos al crear una tarea, desde **Nueva tarea** (consulta [Crear una tarea tú](cards.md#make-one-yourself)).

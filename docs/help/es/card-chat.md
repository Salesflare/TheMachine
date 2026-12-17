---
title: Chat de una tarea
area: cards
summary: Pregunta sobre una tarea o modifica su borrador en un chat asociado a esa tarea.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: e4ef3ed5d4f91f78
---
## Abrir el chat

Pulsa **Chat** en la tarea o selecciónala en la lista de la barra lateral. Toca o haz clic en el título para editarlo.

Si una tarea ofrece una opción para cada elemento, como **Mantener** o **Cancelar** en cada suscripción, también verás esas opciones en su chat.

## Correos en el chat

Cada correo muestra solo lo nuevo. Los mensajes anteriores que cita aparecen plegados bajo **Mensajes anteriores**. **Leer el hilo** abre los correos completos.

## Qué ha hecho

Mientras trabaja, aparece **Trabajando en ello…** sobre el cuadro de mensaje y unos puntos animados en el chat. Cuando usa el navegador, también aparece una pequeña imagen de la página.

Lo que hace en cada ejecución aparece en una sola línea discreta con un contador, como «12 elementos comprobados». Ábrela para ver cada tipo de paso una vez, junto con el número de veces que lo ha hecho: «Usó el navegador en example.com · 7». Indica el sitio, nunca la dirección, un comando ni un archivo.

Con Claude Code, los pasos no aparecen en el chat mientras trabaja. En su lugar, el último paso aparece sobre los puntos animados, por ejemplo, «Leyendo el correo», y no aparece nada sobre el cuadro de mensaje.

Si se detiene para preguntarte algo, la pregunta también aparece en una línea discreta, como «Preguntó: ¿Lo envío hoy o el lunes?». Debajo, tu mensaje solo muestra tu respuesta.

Las posposiciones seguidas de Todoist, TickTick, Microsoft To Do o Google Tasks aparecen en una sola línea del chat. Ábrela para ver la hora y el origen de cada una.

## Qué puedes pedir

Antes de escribir, el chat puede ofrecer hasta tres sugerencias basadas en la tarea, como «Propón el martes a las 10:00». Al tocar una, aparece en el cuadro de mensaje para que la envíes o la cambies. Si no hay ninguna sugerencia concreta que encaje, no aparecerá ninguna.

- Sobre el hilo, las personas o el contexto: «¿Qué pidieron la última vez?»
- Para cambiar el borrador: «Hazlo más corto» o «Menciona la nueva fecha».

Una pregunta recibe respuesta y no modifica el borrador. Para enviar, usa los botones de la tarea. El chat nunca envía un borrador en la misma respuesta en la que lo redacta. Si pides un cambio que no afecta a nadie más, como corregir un documento, se aplica al momento, sin pedirte confirmación. Cualquier cosa que vaya más allá de lo que has pedido espera a que des tu visto bueno. Si una tarea tiene más de un paso, sigue abierta hasta que se completen todos.

Elige **Cancelar** junto a **Esperando para enviar** para detener un mensaje aprobado. El mensaje se queda como borrador en la tarea. Elige **Editar** para volver a abrirlo. Cuando el mensaje muestra **Enviando…**, ya es demasiado tarde para cancelarlo desde aquí.

Cuando respondes a un hilo de Outlook y lo pospones, la tarea muestra **Enviando…** y **Comprobando que se envió…** mientras Outlook confirma la respuesta. No puedes editarla durante la comprobación. Si Outlook no puede confirmarla, el hilo no se pospone. Comprueba Outlook antes de volver a enviarla.

En un ordenador, pulsa Enter o Ctrl+Enter (Cmd+Enter en Mac) para enviar, y Shift+Enter para empezar una línea nueva. En el móvil, usa el botón de envío.

## Si algo no está bien

Dilo en el chat, por ejemplo: «No es el director general» o «Dejó la empresa». The Machine lo corrige en el origen: un cargo, una empresa, un título, la fase de un proyecto, el proyecto de la tarea o una regla que haya aprendido. El chat muestra qué ha cambiado, por ejemplo: «Corregido: el cargo de Sam es responsable de ventas, según su firma de correo», junto con **Deshacer**. Al deshacer, se recupera el valor anterior, salvo que haya cambiado desde entonces.

Los demás borradores basados en el valor incorrecto se vuelven a redactar, de uno en uno. En su chat aparece **Volviendo a redactar el borrador tras una corrección**. Los borradores que hayas editado o aprobado y los que se estén enviando no cambian. La respuesta indica cuántos hay de cada tipo.

En una página de GBrain, solo cambia la sección propia de The Machine. Lo que escribas ahí se mantiene. Si no puede saber de dónde viene algo, lo aprende de tu nota.

## Modelo y razonamiento

Debajo del cuadro de mensaje, el chat muestra el modelo y el nivel de razonamiento, como «GPT-6.2 Sol» y «Razonamiento bajo». Toca cualquiera de los dos para elegir otro solo para este chat. Los chats nuevos usan lo que hayas configurado en **Ajustes**, **Modelo** (consulta [Modelo](model.md)).

**Rápido**, al final del menú de modelos, hace que los chats de tareas respondan antes, a un coste aproximado del doble (o consume aproximadamente el doble de tu plan). Se aplica a los mensajes que envías y a Hazlo, en todos tus chats de tareas, nunca al trabajo en segundo plano. Está desactivado de forma predeterminada y aparece en gris si el modelo no lo admite.

## Detener una respuesta

Mientras se escribe una respuesta, el botón de envío cambia a **Detener**. Al detenerla, se para al momento y se conserva lo que haya escrito hasta entonces, marcado como **Detenida**. Escribe un mensaje nuevo para continuar o toca **Reintentar**.

Si el servicio de IA está sobrecargado o deja de responder brevemente, el chat indica el motivo y continúa por su cuenta. Aun así, puedes pulsar **Detener** si ya no quieres que siga.

## Añadir archivos

Toca el clip, pega una captura de pantalla o arrastra archivos al chat. Cada archivo aparece sobre el cuadro de mensaje. Pulsa × para quitarlo. Puedes enviar un mensaje que solo tenga archivos.

- Las imágenes (PNG, JPEG, GIF, WebP) de hasta 5 MB se envían al modelo como imágenes.
- Los PDF, archivos de texto, hojas de cálculo (CSV) y archivos de Office de hasta 10 MB: The Machine los lee y puede adjuntarlos a un borrador.
- Hasta 5 archivos por mensaje.

Los archivos se guardan en tu Machine, cifrados como tus mensajes. Los archivos que añadas pero no envíes se eliminan al cabo de un día. También puedes adjuntar archivos a una tarea nueva desde **Nueva tarea** (consulta [Crea una tarea tú](cards.md#make-one-yourself)).

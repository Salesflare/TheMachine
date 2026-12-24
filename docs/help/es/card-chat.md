---
title: Chat de tareas
area: cards
summary: Pregunta sobre una tarea o cambia su borrador en un chat vinculado a esa tarea.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: af7818c7086bc219
---
## Abrir

Pulsa **Chat** en la tarea o selecciónala en la lista de la barra lateral. Pulsa o haz clic en el título para editarlo.

Las tareas que permiten elegir una opción para cada elemento, como **Mantener** o **Cancelar** para cada suscripción, también muestran esas opciones en el chat.

## Correos en el chat

Cada correo muestra solo lo nuevo. Los mensajes anteriores que cita se agrupan bajo **Mensajes anteriores**. **Leer el hilo** abre los correos completos.

## Qué ha hecho

Mientras trabaja, aparecen puntos suspensivos en el chat y el botón Enviar se sustituye por **Detener**. Si la respuesta tarda, junto a los puntos se muestra cuánto tiempo lleva esperando y el motivo de la espera cuando la IA está ocupada. Si usa el navegador, también aparece una pequeña imagen de la página.

Lo que hace en cada ejecución aparece en una sola línea discreta con un recuento, como «Ha comprobado 12 cosas». Ábrela para ver cada tipo de paso una sola vez, con el número de veces que se ha repetido: «Ha usado el navegador en example.com · 7». Indica el sitio, nunca la dirección, un comando o un archivo.

Con Claude Code, los pasos no aparecen en el chat mientras trabaja. En su lugar, junto a los puntos suspensivos aparece el paso más reciente, como «Está leyendo el correo».

Cuando se detiene para preguntarte algo, la pregunta también aparece en una línea discreta, como «Ha preguntado: ¿Lo envío hoy o el lunes?». Debajo, tu mensaje solo muestra tu respuesta.

Los aplazamientos seguidos de Todoist, TickTick, Microsoft To Do o Google Tasks aparecen en una sola línea del chat. Ábrela para ver la hora y el origen de cada uno.

## Qué puedes preguntar

Antes de escribir, el chat puede ofrecerte hasta tres sugerencias basadas en esta tarea, como «Propón el martes a las 10:00». Al pulsar una, aparece en el cuadro de mensaje para que la envíes o la cambies. Si no hay ninguna sugerencia concreta que encaje, no aparece ninguna.

- Sobre el hilo, las personas o el contexto: «¿Qué pidieron la última vez?»
- Para cambiar el borrador: «Hazlo más corto» o «Menciona la nueva fecha».

Una pregunta recibe respuesta y no modifica el borrador. Para enviar, usa los botones de la tarea: el chat nunca envía un borrador en la misma respuesta en que lo ha redactado. Los cambios que pidas y que no lleguen a nadie más, como corregir un documento, se hacen al momento, sin pedirte una confirmación adicional. Cualquier cosa que vaya más allá de lo que has pedido espera tu visto bueno. Una tarea con más de un paso sigue abierta hasta que se completen todos.

Si tu Machine ya ha enviado una respuesta al mismo correo desde la misma cuenta y a las mismas personas, incluidas las de Cc y Cco, se muestra **Ya se respondió** y cuándo. Abre el enlace para consultar la tarea anterior. Aún puedes enviar un seguimiento. Que el asunto coincida, por sí solo, nunca muestra este aviso.

Pulsa **Cancelar** junto a **Esperando para enviar** para detener un mensaje aprobado. Se queda como borrador en la tarea. Pulsa **Editar** para volver a abrirlo. Cuando el mensaje muestra **Enviando…**, ya no puedes cancelarlo desde aquí.

Al responder y posponer un hilo de Outlook, la tarea muestra **Enviando…** y **Comprobando que se envió…** mientras Outlook confirma la respuesta. No puedes editarla durante la comprobación. Si Outlook no la confirma, el hilo no se pospone. Comprueba Outlook antes de volver a enviar.

En un ordenador, pulsa Intro o Ctrl+Intro (Cmd+Enter en un Mac) para enviar y Mayús+Intro para empezar una línea nueva. En el móvil, usa el botón de enviar.

## Si algo no está bien

Dilo en el chat, por ejemplo: «No es el director general» o «Dejó la empresa». La Machine lo corrige en el origen: un cargo, una empresa, un título, la fase de un proyecto, el proyecto de la tarea o una regla que ha aprendido. El chat muestra qué ha cambiado, como «Corregido: el cargo de Sam es director de ventas, según su firma de correo», junto a **Deshacer**. Deshacer restaura el valor anterior, salvo que haya cambiado desde entonces.

Los otros borradores basados en el valor incorrecto se vuelven a redactar, de uno en uno. En su chat aparece **Rehaciendo el borrador tras una corrección**. Los borradores que hayas editado o aprobado, y los que estén enviándose, no cambian. La respuesta indica cuántos hay de cada tipo.

En una página de GBrain, solo cambia la sección propia de The Machine. Lo que escribiste ahí se mantiene. Si no puede saber de dónde procede algo, lo aprende de tu nota.

## Modelo y razonamiento

Debajo del cuadro de mensaje, el chat muestra el modelo y el nivel de razonamiento, como «GPT-6.2 Sol» y «Razonamiento bajo». Pulsa cualquiera para elegir otro solo para este chat. Los chats nuevos usan lo que hayas elegido en **Ajustes**, **Modelo** (consulta [Modelo](model.md)).

**Rápido**, al final del menú de modelos, hace que los chats de tareas respondan más deprisa, por el doble de coste (o consumiendo el doble de tu plan). Se aplica a los mensajes que envías y a Hazlo, en todos tus chats de tareas, nunca al trabajo en segundo plano. Está desactivado de forma predeterminada y aparece atenuado en los modelos que no lo admiten.

## Detener una respuesta

Mientras se redacta una respuesta, el botón de enviar se convierte en **Detener**. Al pulsarlo, se detiene de inmediato y se conserva lo que haya escrito hasta ese momento, marcado como **Detenida**. Escribe un mensaje nuevo para continuar o pulsa **Reintentar**.

Si el servicio de IA está saturado o deja de responder durante un momento, el chat te explica el motivo y continúa por su cuenta. Puedes pulsar **Detener** si ya no quieres que siga.

## Añadir archivos

Pulsa el clip, pega una captura de pantalla o arrastra archivos al chat. Cada archivo aparece sobre el cuadro de mensaje y, al pulsar ×, lo quitas. Puedes enviar un mensaje que solo incluya archivos.

- Las imágenes (PNG, JPEG, GIF, WebP) de hasta 5 MB se envían al modelo como imágenes.
- The Machine lee los PDF, archivos de texto, hojas de cálculo (CSV) y archivos de Office de hasta 10 MB, y puede adjuntarlos a un borrador.
- Hasta 5 archivos por mensaje.

Los archivos se quedan en tu Machine, cifrados igual que tus mensajes. Los archivos que añadas pero no envíes se eliminan al cabo de un día. También puedes adjuntar archivos a una tarea nueva desde **Nueva tarea** (consulta [Crear una tarea](cards.md#make-one-yourself)).

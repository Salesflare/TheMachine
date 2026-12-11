---
title: Chat de una tarea
area: cards
summary: Pregunta sobre una tarea o modifica su borrador en un chat asociado a esa tarea.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 9a467eebc7f4d2ec
---
## Abrir el chat

Pulsa **Chat** en la tarea o selecciónala en la lista de la barra lateral. Tocar o hacer clic en el título te permite editarlo.

Si una tarea tiene una opción para cada elemento, como **Mantener** o **Cancelar** en cada suscripción, esas opciones también aparecen en su chat.

## Correos en el chat

Cada correo muestra solo lo nuevo. Los mensajes anteriores que incluye se pliegan bajo **Mensajes anteriores**. **Leer el hilo** abre los correos completos.

## Qué ha hecho

Mientras trabaja, aparece **Trabajando en ello…** encima del cuadro de mensaje y unos puntos de escritura en el chat. Cuando usa el navegador, también aparece una pequeña imagen de la página.

Lo que hace en cada ejecución se muestra en una sola línea discreta con el recuento, como «Ha comprobado 12 cosas». Ábrela para ver cada tipo de paso una sola vez, con el número de veces que lo ha hecho: «Ha usado el navegador en example.com · 7». Indica el sitio, nunca la dirección, un comando ni un archivo.

Con Claude Code, los pasos no aparecen en el chat mientras trabaja. En su lugar, el paso más reciente aparece encima de los puntos de escritura, como «Leyendo el correo», y no aparece nada encima del cuadro de mensaje.

Si se detiene para preguntarte algo, la pregunta también aparece en una línea discreta, como «Ha preguntado: ¿Lo envío hoy o el lunes?». Debajo, tu mensaje solo muestra tu respuesta.

## Qué puedes preguntar

Antes de escribir, el chat puede ofrecerte hasta tres sugerencias basadas en la tarea, como «Propón el martes a las 10:00». Al tocar una, aparece en el cuadro de mensaje para que la envíes o la cambies. Si no hay ninguna sugerencia concreta que encaje, no aparece ninguna.

- Sobre el hilo, las personas o el contexto: «¿Qué pidieron la última vez?»
- Para cambiar el borrador: «Hazlo más corto» o «Menciona la nueva fecha».

Una pregunta recibe una respuesta y no modifica el borrador. Para enviar, usa los botones de la tarea: el chat nunca envía un borrador en la misma respuesta en que lo redacta. Los cambios que pidas y que no afecten a nadie más, como limpiar un documento, se hacen de inmediato, sin pedirte confirmación. Cualquier cosa que vaya más allá de lo que has pedido espera a que des tu visto bueno. Una tarea con más de un paso permanece abierta hasta que estén todos hechos.

Pulsa **Cancelar** junto a **Esperando para enviar** para detener un mensaje aprobado. El mensaje se queda como borrador en la tarea. Pulsa **Editar** para volver a abrirlo. Cuando el mensaje muestra **Enviando…**, ya es demasiado tarde para cancelarlo desde aquí.

En un ordenador, pulsa Enter o Ctrl+Enter (Cmd+Enter en un Mac) para enviar y Shift+Enter para empezar una línea nueva. En un móvil, usa el botón de envío.

## Si algo no está bien

Dilo en el chat, por ejemplo: «No es el CEO» o «Dejó la empresa». The Machine lo corrige desde el origen: un cargo, una empresa, un título, la fase de un proyecto, el proyecto de la tarea o una regla que haya aprendido. El chat muestra qué ha cambiado, como «Corregido: el cargo de Sam es Head of Sales, según su firma de correo», junto con **Deshacer**. Al deshacer, se restaura el valor anterior, a menos que haya cambiado desde entonces.

Los otros borradores basados en el valor incorrecto se vuelven a redactar, de uno en uno. En su chat aparece **Volviendo a redactar el borrador tras una corrección**. Los borradores que hayas editado o aprobado, y los que ya se estén enviando, no cambian. La respuesta indica cuántos hay de cada tipo.

En una página de GBrain, solo cambia la sección propia de The Machine. Lo que hayas escrito ahí se mantiene. Si no puede saber de dónde viene algo, lo aprende de tu nota.

## Modelo y razonamiento

Debajo del cuadro de mensaje, el chat muestra su modelo y nivel de razonamiento, como «GPT-6.2 Sol» y «Razonamiento bajo». Toca cualquiera de los dos para elegir otro para este chat. Los chats nuevos usan lo que hayas elegido en **Ajustes**, **Modelo** (consulta [Modelo](model.md)).

**Rápido**, al final del menú de modelos, hace que los chats de tareas respondan más rápido, por aproximadamente el doble de coste (o consumiendo el doble de tu plan). Se aplica a los mensajes que envías y a **Hazlo**, en todos tus chats de tareas, pero nunca al trabajo en segundo plano. Está desactivado de forma predeterminada y aparece atenuado en los modelos que no lo admiten.

## Detener una respuesta

Mientras se escribe una respuesta, el botón de envío cambia a **Detener**. Al detenerla, se corta de inmediato y se conserva lo que haya escrito hasta ese momento, marcado como **Detenida**. Escribe un mensaje nuevo para continuar o pulsa **Reintentar**.

## Añadir archivos

Toca el clip, pega una captura de pantalla o arrastra archivos al chat. Cada archivo aparece encima del cuadro de mensaje y puedes quitarlo con ×. El mensaje puede contener solo archivos.

- Las imágenes (PNG, JPEG, GIF, WebP) de hasta 5 MB se envían al modelo como imágenes.
- The Machine lee los PDF, los archivos de texto, las hojas de cálculo (CSV) y los archivos de Office de hasta 10 MB, y puede adjuntarlos a un borrador.
- Hasta 5 archivos por mensaje.

Los archivos se quedan en tu Machine, cifrados igual que tus mensajes. Los archivos que añadas pero no envíes se eliminan al cabo de un día. Las tareas nuevas también pueden incluir archivos desde **Nueva tarea** (consulta [Crear una tarea por tu cuenta](cards.md#make-one-yourself)).

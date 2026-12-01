---
title: Chat de tareas
area: cards
summary: Pregunta sobre una tarea o cambia su borrador en un chat asociado a esa tarea.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 6bd2543e277db31e
---
## Abrir el chat

Pulsa **Chat** en la tarea o selecciónala en la lista de la barra lateral. Tocar o hacer clic en el título te permite editarlo.

Las tareas que ofrecen una opción para cada elemento, como **Mantener** o **Cancelar** en cada suscripción, también muestran esas opciones en el chat.

## Correos en el chat

Cada correo muestra solo lo nuevo. Los mensajes anteriores que incluye como cita aparecen plegados en **Mensajes anteriores**. **Leer el hilo** abre los correos completos.

## Qué ha hecho

Mientras trabaja, aparece **Trabajando en ello…** encima del cuadro de mensaje, y se ven los puntos de escritura en el chat. Si usa el navegador, también aparece una pequeña imagen de la página.

Cada ejecución muestra lo que hace en una sola línea discreta que va contando, como «Comprobados 12 elementos». Ábrela para ver cada tipo de paso una vez, junto al número de veces que se ha realizado: «Usó el navegador en example.com · 7». Indica el nombre del sitio, nunca la dirección, un comando ni un archivo.

Con Claude Code, los pasos no aparecen en el chat mientras trabaja. En su lugar, el paso más reciente aparece encima de los puntos de escritura, por ejemplo, «Leyendo el correo», y no aparece nada encima del cuadro de mensaje.

Si se detiene para preguntarte algo, la pregunta también aparece en una línea discreta, como «Preguntó: ¿Lo envío hoy o el lunes?». Debajo, tu mensaje muestra solo tu respuesta.

## Qué preguntar

Antes de escribir, el chat puede ofrecerte hasta tres sugerencias para tocar basadas en esta tarea, como «Proponer el martes a las 10:00 en su lugar». Al tocar una, se añade al cuadro de mensaje para que la envíes o la cambies. Si no hay ninguna sugerencia que encaje, no se muestra ninguna.

- Sobre el hilo, las personas o el contexto: «¿Qué pidieron la última vez?»
- Para cambiar el borrador: «Hazlo más corto» o «Menciona la nueva fecha».

Una pregunta recibe respuesta y no modifica el borrador. Para enviar, usa los botones de la tarea: el chat nunca envía un borrador en la misma respuesta en la que lo redacta. Los cambios que pidas y que no afecten a nadie más, como limpiar un documento, se hacen enseguida, sin pedirte confirmación. Cualquier cosa que vaya más allá de lo que has pedido espera tu visto bueno. Una tarea con más de un paso permanece abierta hasta que todos estén hechos.

En un ordenador, Enter o Ctrl+Enter (Cmd+Enter en un Mac) envía el mensaje, y Shift+Enter empieza una línea nueva. En un móvil, usa el botón de envío.

## Si algo está mal

Dilo en el chat, por ejemplo: «No es el director ejecutivo» o «Dejó la empresa». The Machine lo corrige en el origen: un cargo, una empresa, un título, la fase de un proyecto, el proyecto de la tarea o una regla que haya aprendido. El chat muestra qué ha cambiado, por ejemplo: «Corregido: el cargo de Sam es director de ventas, según su firma de correo», junto con **Deshacer**. Al deshacer, se recupera el valor anterior, salvo que haya cambiado desde entonces.

Los demás borradores basados en el valor incorrecto se vuelven a redactar, de uno en uno. En su chat aparece **Volviendo a redactar el borrador tras una corrección**. Los borradores que hayas editado o aprobado, y los que estén a punto de enviarse, no cambian. La respuesta indica cuántos hay de cada tipo.

En una página de GBrain, solo cambia la sección propia de The Machine. Lo que hayas escrito allí se conserva. Si no puede saber de dónde procede algo, lo aprende de tu nota.

## Modelo y razonamiento

Debajo del cuadro de mensaje, el chat muestra el modelo y el nivel de razonamiento, por ejemplo, «GPT-6.2 Sol» y «Razonamiento bajo». Toca cualquiera de los dos para elegir otro solo para este chat. Los chats nuevos usan lo que hayas elegido en **Ajustes**, **Modelo** (consulta [Modelo](model.md)).

**Rápido**, al final del menú de modelos, hace que los chats de tareas respondan más deprisa, con un coste aproximado del doble (o consume el doble de tu plan). Se aplica a los mensajes que envías y a Hazlo, en todos tus chats de tareas, pero nunca al trabajo en segundo plano. Está desactivado de forma predeterminada y aparece atenuado si el modelo no lo admite.

## Detener una respuesta

Mientras se redacta una respuesta, el botón de envío se convierte en **Detener**. Al detenerla, se interrumpe de inmediato y se conserva lo que haya escrito hasta ese momento, marcado como **Detenida**. Escribe un mensaje nuevo para continuar o toca **Reintentar**.

## Añadir archivos

Toca el clip, pega una captura de pantalla o arrastra archivos al chat. Cada archivo aparece encima del cuadro de mensaje; toca × para quitarlo. Un mensaje puede contener solo archivos.

- Las imágenes (PNG, JPEG, GIF, WebP) de hasta 5 MB se envían al modelo como imágenes.
- Los PDF, archivos de texto, hojas de cálculo (CSV) y archivos de Office de hasta 10 MB: The Machine los lee y puede adjuntarlos a un borrador.
- Hasta 5 archivos por mensaje.

Los archivos se quedan en tu Machine, cifrados como tus mensajes. Los archivos que añadas pero no envíes se eliminan al cabo de un día. También puedes adjuntar archivos al crear una tarea, desde **Nueva tarea** (consulta [Crea una tú](cards.md#make-one-yourself)).

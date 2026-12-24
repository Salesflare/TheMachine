---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios registrados en tus archivos de Word de OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 77eac7638ae7410b
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word de OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta la sección más abajo. Lee lo siguiente:

- Los comentarios y las respuestas de tus archivos de Word, incluidos los comentarios que te mencionan.
- Los cambios registrados en tus archivos de Word.
- El texto de los archivos de Word de tu OneDrive, que conserva como información (más abajo).

La primera sincronización cubre los 7 días anteriores. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Si un comentario requiere tu atención, se convierte en una tarea.

## Qué conserva

Tu Machine conserva el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word, los PDF y los archivos de texto, Markdown y CSV de tu propio OneDrive.
- De Google Docs: los documentos que eliges para tu Machine y los que crea. No ve el resto de tu Drive. Si tiene acceso a todo tu Drive, también puede acceder a tus Sheets (la primera pestaña) y Slides.

Los mantiene al día: incorpora un cambio cuando el documento lleva unos 15 minutos sin modificarse. Después de la primera sincronización, también incorpora documentos antiguos, poco a poco.

Conserva los documentos largos completos, divididos en partes, y sabe dónde está cada parte: el encabezado, la página de un PDF o las celdas de una hoja de cálculo. En una pregunta, al trabajar en una tarea o con una IA conectada que tenga **Mensajes** activado, obtiene la parte que responde, no solo el principio.

La búsqueda los encuentra. Al trabajar en una tarea, solo usa documentos de su propia área, Trabajo o Personal. Un documento nunca se convierte en una tarea por sí solo.

Si se elimina un documento, se mueve a la papelera, deja de compartirse contigo o sale de tu OneDrive, el texto y los comentarios desaparecen de tu Machine. Si falla una comprobación de inicio de sesión de Google, no se elimina una copia guardada.

No conserva los archivos que otras personas comparten contigo en OneDrive, los archivos de unidades compartidas, los PDF escaneados ni otros tipos de archivo. Tu Machine solo los lee cuando los necesita para una tarea.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrar estos archivos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine mediante los correos de Microsoft. Conecta también [Outlook](microsoft.md) y mantén activados esos correos. Una tarea creada a partir de uno abre el correo y su botón abre el archivo. Si no se envía un correo sobre un archivo compartido o una mención, no aparecerá.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee ese documento solo mientras trabaja en la tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos compartidos contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tendrás que copiar el borrador en Word.

Nunca acepta sugerencias, resuelve comentarios, comparte archivos ni modifica documentos sin tu visto bueno.

Para usarla solo para hacer cosas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Entonces solo buscará y leerá los archivos que necesiten tus tareas, y creará archivos nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento o modificar uno relacionado con una tarea:

- Puede crear un documento nuevo al momento si la tarea o una habilidad lo pide. Será privado y estará en tu propio OneDrive o Google Drive. La tarea mostrará **Abrir el documento**. Compartirlo o enviar su enlace tendrá que esperar a tu visto bueno.
- Para modificar un documento existente, primero prepara los cambios. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Si pides un cambio en el chat de la tarea, lo hará al momento.
- Solo escribe en el documento tal como lo vio. Si alguien lo ha cambiado mientras tanto, no escribirá nada y la tarea te lo indicará. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera un sí claro.
- Si Microsoft o Google no permiten crear un documento, la tarea te explica el motivo y muestra **Revisar y crear** para volver a intentarlo.

Puede sustituir texto y añadir texto, párrafos y encabezados. En Google Docs también puede aplicar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs incluyen ese espacio automáticamente. **Revisar cambios** muestra cada cambio.

Cuando escribe en la página de otra persona, por ejemplo, en una entrada de su lista o artículo, primero lee las entradas que ya hay y adapta sus encabezados, secciones, extensión y tono. No puede crear tablas, y las imágenes, los cambios registrados y los campos no se modifican.

El documento de una tarea de Trabajo se guarda en la cuenta de esa empresa, nunca en una cuenta personal. En tu propio ordenador, también puede crear documentos nuevos de Google Docs con una cuenta de Google conectada para Gmail que tenga acceso a Drive. Si no hay ninguna cuenta adecuada, la tarea te dirá qué conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si hay que responder con su enlace, la tarea permanece abierta y prepara ese paso para que des tu visto bueno.

La edición se incluye al conectar la cuenta. Una conexión antigua que solo permite leer muestra **Permitir cambios** en **Conexiones**. Pulsa el botón una vez y acepta.

## Qué permisos solicita

Microsoft te pide un solo visto bueno para leer y modificar tus archivos, incluidos los que se han compartido contigo. Cada cambio sigue esperando tu visto bueno en la tarea correspondiente. Esto no modifica el acceso al correo ni al calendario.

Si más adelante retiras ese permiso, Microsoft OneDrive mostrará **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectar Microsoft OneDrive

En una Machine alojada o en tu propio ordenador vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos** y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y edite tus archivos.

Si Microsoft no permite la lectura, no se añadirá la conexión. Si pulsas **Permitir cambios** y Microsoft no permite editar, te lo indicará.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos** y elige **Google Docs**. Google te pedirá permiso para ver y editar los documentos que le indiques y crear otros nuevos. No hace falta conectar Gmail y esto no cambia el acceso a Gmail.

Después, tu Machine:

- Lee un documento de Google Docs enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada cambio espera tu visto bueno, como se explica más arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, lee y modifica un archivo mediante una conexión que pueda abrirlo y modificarlo.

Conserva el texto de los documentos que eliges para ella y de los que crea, como se explica más arriba. No busca en el resto de tu Drive. Solo ve comentarios, archivos compartidos y sugerencias en los documentos que ha creado. Para acceder a más, necesitaría acceso a todo tu Drive, pero no lo solicita.

## Google Sheets y Slides

Si en **Conexiones**, Google Docs muestra **Permitir el acceso a Sheets y Slides**, púlsalo y permite el acceso a ambos. Google te pedirá permiso para que tu Machine vea tus archivos de Sheets y Slides. No puede modificarlos.

Después, tu Machine también lee un archivo de Google Sheets o Slides enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- De una hoja de cálculo, primero la pestaña o las celdas enlazadas y luego las demás pestañas, hasta un máximo de 2.000 celdas. Las fórmulas aparecen como sus valores. Solo lee las pestañas ocultas si se enlazan o se piden.
- De las presentaciones, lee el texto y las notas del orador, en orden. No lee imágenes ni gráficos.

### Editar Sheets y Slides

Una vez que tu Machine los haya leído, también puede modificar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat, igual que modifica un documento: solo prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo permite modificar los archivos que eliges. La primera vez, la tarea muestra **Dar acceso**. Púlsalo, elige el archivo en la ventana de Google, vuelve y pulsa **Guardar**. Hay que hacerlo una vez por archivo.

- En una hoja de cálculo: puede añadir valores a celdas de una pestaña, filas debajo de la última fila o una pestaña nueva. Verás cada celda antes y después. Los valores se añaden como texto. Solo se añade una fórmula como tal si la tarea lo indica.
- En una presentación: puede sustituir texto en una diapositiva, que verás antes y después, o crear una diapositiva con título y texto.
- Solo escribe en el archivo tal como lo vio. Si alguien ha modificado esas celdas o diapositivas mientras tanto, no escribirá nada y la tarea te lo indicará.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint no se modifican.

Si el archivo es grande, indica en el chat a qué pestaña, celdas o diapositivas te refieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo indicará. Un enlace de Google Drive funciona igual si lleva a un documento de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento nuevo de Google Docs en una cuenta de Gmail que tenga iniciada sesión ahí y acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. En **Documentos y archivos**, aparece como Google Docs en esa cuenta. También puede modificar allí un documento que haya creado para una tarea.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat, si esa cuenta de Google ya tiene acceso a Drive, Sheets o Slides. Nunca pide más permisos a Google ni los modifica ahí. Si Google no lo permite, activa la API de Google Sheets o Slides en el proyecto de Google de esa cuenta.

## Personas y proyectos

Cada documento que conserva también indica dónde corresponde:

- En la página de la persona propietaria o que lo editó por última vez, y en la página de su organización. Tu Machine lee esos nombres del propio archivo, nunca de las personas con quienes se comparte.
- En la página de un proyecto, si sus mensajes enlazan el documento de Google Docs o si el título del documento es el nombre del proyecto. Los archivos de Word solo se añaden a un proyecto por el título.
- En la preparación de una tarea, si trata sobre esas personas o ese proyecto.

La página de un registro los muestra en **Documentos**, ordenados desde la última edición. Cada uno se abre en Google Docs o Word.

Los documentos personales nunca aparecen en una página de Trabajo ni llegan a una tarea de Trabajo. Del mismo modo, los documentos de Trabajo nunca aparecen en páginas personales. Los documentos no se incluyen en el Graph de tu equipo.

## Trabajo o personal

La conexión sigue la etiqueta Trabajo o Personal, igual que el correo. Los documentos de Trabajo pueden llegar al Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los personales nunca llegan.

## Desconectarla

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya incorporado se conservará. En una Machine alojada, **Desconectar ↗** abre la página de configuración, donde se guarda el inicio de sesión.

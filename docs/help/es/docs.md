---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios controlados en tus archivos de Word de OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 5f45b6d995af478e
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word en OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta más abajo. Incluye:

- Comentarios y respuestas en tus archivos de Word, además de los comentarios en los que te mencionan.
- Cambios controlados en tus archivos de Word.
- El texto de los archivos de Word de tu OneDrive personal, que guarda como conocimiento (más abajo).

La primera sincronización incluye los últimos 7 días. Cada elemento se vincula con las personas y los proyectos de tu [Graph](graph.md). Si un comentario requiere tu atención, se convierte en una tarea.

## Qué guarda

Tu Machine guarda el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word, PDF, texto, Markdown y CSV de tu OneDrive personal.
- De Google Docs: los documentos que has elegido para tu Machine y los que ha creado. No ve el resto de tu Drive. Si tiene acceso a todo tu Drive, también puede acceder a tus Sheets (la primera pestaña) y Slides.

Los mantiene al día: los cambios se sincronizan cuando el documento lleva unos 15 minutos sin modificarse. Después de la primera sincronización, también se incorporan documentos más antiguos, de uno en uno.

Guarda los documentos largos completos y por partes, y sabe dónde está cada parte: en qué encabezado, página de un PDF o celdas de una hoja. Las preguntas, el trabajo de una tarea y una IA conectada con **Mensajes** activado reciben la parte que responde, no solo el principio.

Los encontrarás con la búsqueda. El trabajo de una tarea solo usa documentos de su propia área, Trabajo o Personal. Un documento nunca se convierte en una tarea por sí solo.

Si se elimina un documento, se mueve a la papelera, deja de compartirse contigo o sale de tu OneDrive, el texto y los comentarios desaparecen de tu Machine. Si falla una comprobación de inicio de sesión de Google, no se elimina una copia guardada.

No guarda los archivos que otras personas comparten contigo en OneDrive, los archivos de unidades compartidas, los PDF escaneados ni otros tipos de archivos. Tu Machine solo los lee cuando los necesita para una tarea.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrarlos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine en los correos de Microsoft. Conecta también [Outlook](microsoft.md) y mantén activados esos correos. Una tarea creada a partir de uno abrirá el correo, y el botón del correo abrirá el archivo. Si un archivo se comparte contigo o te menciona sin que recibas un correo, no lo verá.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine solo lee ese documento mientras trabaja en la tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu OneDrive personal y te da el enlace. No busca en sitios de SharePoint ni en archivos compartidos contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tendrás que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni modifica un documento sin tu visto bueno.

Para usarla solo para hacer cosas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Así, solo encuentra y lee los archivos que necesitan tus tareas, y crea otros nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento o modificar uno del que trate una tarea:

- Crea directamente un documento cuando la tarea o una habilidad lo pide. Es privado y se guarda en tu OneDrive o Google Drive personal. La tarea muestra **Abrir el documento**. Compartirlo o enviar su enlace espera tu visto bueno.
- Solo prepara los cambios en un documento existente. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Si pides un cambio en el chat de la tarea, lo hace directamente.
- Solo escribe en el documento tal como lo has visto. Si alguien lo ha cambiado mientras tanto, no escribe nada y la tarea te lo indica. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera una confirmación clara.
- Si Microsoft o Google no permiten crear un documento, la tarea explica el motivo y muestra **Revisar y crear** para volver a intentarlo.

Puede sustituir y añadir texto, párrafos y encabezados. En Google Docs también puede aplicar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs llevan ese espacio automáticamente. **Revisar cambios** muestra cada cambio.

Cuando escribe en la página de otra persona, por ejemplo, en una entrada de su lista o artículo, primero lee las entradas que ya hay y adapta los encabezados, las secciones, la longitud y el tono. No puede crear tablas, y las imágenes, los cambios controlados y los campos no se modifican.

El documento de una tarea de Trabajo se guarda en la cuenta de esa empresa, nunca en una cuenta personal. En tu propio ordenador, una cuenta de Google conectada para Gmail con acceso a Drive también puede crear documentos de Google. Si no hay ninguna cuenta adecuada, la tarea te indica qué conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, una respuesta con su enlace, la tarea sigue abierta y prepara ese paso para que des tu visto bueno.

La edición se incluye al conectar. Si una conexión antigua solo permite leer, verás **Permitir cambios** en **Conexiones**. Púlsalo una vez y acepta.

## Qué permisos solicita

Microsoft te pide un solo visto bueno: leer y modificar tus archivos, incluidos los que se comparten contigo. Cada cambio sigue esperando tu visto bueno en su tarea. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese permiso, Microsoft OneDrive mostrará **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador, vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos**, y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite leer y modificar tus archivos.

Si Microsoft no permite la lectura, no se añadirá. Si pulsas **Permitir cambios** y Microsoft no los permite, te lo indicará.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos**, y elige **Google Docs**. Google te pide permiso para ver y editar los documentos que le indiques, y crear otros. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee un documento de Google Docs enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada cambio espera tu visto bueno, como se explica más arriba.
- Crea documentos privados en tu Google Drive.

Si una tarea tiene más de una conexión de Google Docs en su área, lee y modifica un archivo mediante una conexión que pueda abrirlo y modificarlo.

Guarda el texto de los documentos que has elegido para ella y los que ha creado, como se explica más arriba. No busca en el resto de tu Drive. Solo ve los comentarios, los archivos compartidos y las sugerencias de los documentos que ha creado. Para acceder a más, necesitaría permiso para todo tu Drive, y no lo solicita.

## Google Sheets y Slides

Si Google Docs muestra **Permitir el acceso a Sheets y Slides** en **Conexiones**, púlsalo y permite el acceso a ambos. Google te pide permiso para que tu Machine vea tus archivos de Sheets y Slides. No puede modificarlos.

Después, tu Machine también lee un archivo de Google Sheets o Slides enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- De una hoja, primero lee la pestaña o las celdas enlazadas y después las demás pestañas, hasta 2.000 celdas. Las fórmulas aparecen como valores. Las pestañas ocultas solo se leen si se enlazan o se piden.
- De las diapositivas, lee el texto y las notas del orador, en orden. No lee las imágenes ni los gráficos.

### Editar Sheets y Slides

Una vez que tu Machine los haya leído, también puede modificar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat, igual que modifica un documento: solo prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo le permite modificar los archivos que elijas. La primera vez, la tarea muestra **Dar acceso**. Púlsalo, elige el archivo en la ventana de Google, vuelve y pulsa **Guardar**. Tienes que hacerlo una vez por archivo.

- En una hoja: puede añadir valores en celdas de una pestaña, filas al final o una pestaña nueva. Cada celda muestra el antes y el después. Los valores se añaden como texto; una fórmula solo se añade como fórmula si la tarea lo indica.
- En las diapositivas: puede sustituir el texto de una diapositiva, mostrando el antes y el después, o crear una diapositiva con título y texto.
- Solo escribe en el archivo tal como lo has visto. Si alguien ha cambiado esas celdas o diapositivas mientras tanto, no escribe nada y la tarea te lo indica.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint no se modifican.

Si el archivo es grande, indica en el chat qué pestaña, celdas o diapositivas quieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo indica. Un enlace de Google Drive funciona igual si lleva a un documento de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento de Google Docs en una cuenta de Gmail con la sesión iniciada y que ya tenga acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. En esa cuenta, **Documentos y archivos** muestra Google Docs. También puede modificar allí un documento que haya creado para una tarea.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat, si esa sesión de Google ya tiene acceso a Drive, Sheets o Slides. Nunca pide más permisos a Google ni los modifica. Si Google no lo permite, activa la API de Google Sheets o Slides en el propio proyecto de Google de esa sesión.

## Personas y proyectos

Cada documento que guarda también muestra a quién pertenece:

- En la página de la persona propietaria o que lo modificó por última vez, y en la página de su organización. Tu Machine obtiene esos nombres del propio archivo, nunca de las personas con quienes se comparte.
- En la página de un proyecto, si sus mensajes enlazan el documento de Google Docs o si el título del documento coincide con el nombre del proyecto. Los archivos de Word solo se vinculan a un proyecto por el título.
- En la preparación de una tarea, si trata de esas personas o de ese proyecto.

La página de cada registro los muestra en **Documentos**, empezando por la modificación más reciente. Al abrirlos, se muestran en Google Docs o Word.

Un documento Personal nunca aparece en una página de Trabajo ni llega a una tarea de Trabajo. Lo mismo ocurre con un documento de Trabajo en una página o tarea Personal. Los documentos no aparecen en el Graph de tu equipo.

## Trabajo o Personal

Sigue la etiqueta Trabajo o Personal de su conexión, igual que el correo. Los documentos de Trabajo pueden aparecer en el Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los documentos personales nunca aparecen.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya importado se conserva. En una Machine alojada, **Desconectar ↗** abre la página de configuración, donde se guarda la sesión iniciada.

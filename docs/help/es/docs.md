---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios registrados en tus archivos de Word de OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05fd7d06f821e9b9
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word en OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta más abajo. Incluye:

- Comentarios y respuestas en tus archivos de Word, incluidos los comentarios que te mencionan.
- Cambios registrados en tus archivos de Word.
- El texto de los archivos de Word de tu OneDrive, que conserva como conocimiento (más abajo).

La primera sincronización abarca los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Si un comentario requiere tu atención, se convierte en una tarea.

## Qué conserva

Tu Machine conserva el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word, PDF, texto, Markdown y CSV de tu OneDrive.
- De Google Docs: los documentos que eliges para tu Machine y los que crea. No ve el resto de tu Drive. Si tiene acceso a todo tu Drive, también puede acceder a tus hojas de cálculo (la primera pestaña) y presentaciones.

Los mantiene al día: incorpora los cambios cuando el documento lleva unos 15 minutos sin modificarse. También incorpora documentos antiguos poco a poco, después de la primera sincronización.

Conserva los documentos largos completos, divididos en partes, y sabe dónde está cada parte: el encabezado, la página de un PDF o las celdas de una hoja de cálculo. Al hacer una pregunta, trabajar en una tarea o usar una IA conectada con **Mensajes** activado, obtiene la parte que responde a la pregunta, no solo el principio.

Puedes encontrarlos con Buscar. Al trabajar en una tarea, solo se usan documentos de su misma área, Trabajo o Personal. Un documento nunca se convierte por sí solo en una tarea.

Si se elimina un documento, se mueve a la papelera, deja de compartirse contigo o sale de tu OneDrive, el texto y los comentarios se eliminan de tu Machine. Si falla una comprobación de inicio de sesión de Google, no se elimina una copia guardada.

No conserva los archivos que otras personas comparten contigo en OneDrive, los archivos de unidades compartidas, los PDF escaneados ni otros tipos de archivos. Tu Machine solo los lee cuando los necesita para una tarea.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrar estos archivos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine en los correos de Microsoft. Conecta también [Outlook](microsoft.md) y no desactives esos correos. Una tarea creada a partir de uno de ellos abre el correo, y el botón del correo abre el archivo. Si no hay un correo sobre un archivo compartido o una mención, no se detectan.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee ese documento mientras trabaja en la tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos que se han compartido contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tienes que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni modifica un documento sin tu visto bueno.

Para usarla solo para hacer cosas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Así, solo encuentra y lee los archivos que necesitan tus tareas y crea archivos nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento o modificar uno relacionado con una tarea:

- Puede crear un documento nuevo en el momento si la tarea o una habilidad lo pide. Es privado y se guarda en tu OneDrive o Google Drive. La tarea muestra **Abrir el documento**. Compartirlo o enviar el enlace espera tu visto bueno.
- Si modifica un documento existente, primero prepara los cambios. Pulsa **Revisar cambios** para ver cada párrafo antes y después y, luego, **Guardar**. Si pides un cambio en el chat de la tarea, lo aplica directamente.
- Solo escribe en el documento tal como lo vio. Si alguien lo modifica mientras tanto, no escribe nada y la tarea te lo indica. Pide un borrador nuevo.
- En Talk, lee en voz alta todos los cambios y espera un sí claro.
- Si Microsoft o Google no permite crear un documento, la tarea explica el motivo y muestra **Revisar y crear** para volver a intentarlo.

Puede sustituir texto y añadir texto, párrafos y encabezados. En Google Docs también puede aplicar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs incluyen ese espacio automáticamente. **Revisar cambios** muestra cada cambio.

Cuando escribe en la página de otra persona, por ejemplo, en una entrada de su lista o artículo, primero lee las entradas existentes y adapta sus encabezados, contenido, extensión y tono. No puede crear tablas. Las imágenes, los cambios registrados y los campos no se modifican.

Los documentos de las tareas de Trabajo se guardan en la cuenta de la empresa, nunca en una cuenta personal. En tu propio ordenador, una cuenta de Google conectada para Gmail con acceso a Drive también puede recibir documentos nuevos de Google Docs. Si no hay ninguna cuenta adecuada, la tarea te indica qué tienes que conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si hay que enviar una respuesta con el enlace, la tarea sigue abierta y prepara ese paso para que des tu visto bueno.

La edición se incluye al conectar el servicio. Si una conexión antigua solo permite leer, aparece **Permitir cambios** en **Conexiones**. Pulsa el botón una vez y acepta.

## Qué permisos solicita

Microsoft te pide un único visto bueno para leer y modificar tus archivos, incluidos los que se han compartido contigo. Cada cambio sigue esperando tu visto bueno en la tarea correspondiente. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese permiso, Microsoft OneDrive mostrará **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos** y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y modifique tus archivos.

Si Microsoft no permite la lectura, no se añade. Si pulsas **Permitir cambios** y Microsoft no permite modificar archivos, te lo indicará.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos** y elige **Google Docs**. Google te pide permiso para ver y modificar los documentos que le indiques y crear otros nuevos. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee un documento de Google Docs enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada cambio espera tu visto bueno, como se explica más arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, lee y modifica un archivo mediante una conexión que pueda abrirlo y modificarlo.

Conserva el texto de los documentos que eliges y de los que crea, como se explica más arriba. No busca en el resto de tu Drive. Solo ve comentarios, archivos compartidos y sugerencias en los documentos que ha creado. Para acceder a más, necesitaría acceso a todo tu Drive, pero no lo solicita.

## Google Sheets y Slides

Si en **Conexiones** aparece **Permitir el acceso a Sheets y Slides** debajo de Google Docs, púlsalo y da permiso para ambos. Google te pide permiso para que tu Machine pueda ver tus archivos de Sheets y Slides. No puede modificarlos.

Después, tu Machine también lee los archivos de Google Sheets o Slides enlazados en los mensajes de una tarea o pegados en su chat, solo mientras trabaja en esa tarea:

- En una hoja de cálculo, lee primero la pestaña o las celdas enlazadas y, luego, las demás pestañas, hasta un máximo de 2.000 celdas. Las fórmulas aparecen como sus valores. Solo lee las pestañas ocultas si se enlazan o se solicitan.
- En las presentaciones, lee el texto y las notas del orador en orden. No lee las imágenes ni los gráficos.

### Editar Sheets y Slides

Cuando tu Machine ya puede leerlos, también puede modificar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat. Lo hace igual que con un documento: prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo le permite modificar los archivos que eliges. La primera vez, la tarea muestra **Dar acceso**. Pulsa el botón, elige el archivo en la ventana de Google y vuelve a la tarea para pulsar **Guardar**. Hay que hacerlo una vez por archivo.

- En una hoja de cálculo: añade valores nuevos a celdas de una pestaña, filas debajo de la última fila o una pestaña nueva. Cada celda muestra el antes y el después. Los valores se añaden como texto; solo se añade una fórmula como fórmula si la tarea lo indica.
- En una presentación: sustituye el texto de una diapositiva y muestra el antes y el después, o añade una diapositiva con título y texto.
- Solo escribe en el archivo tal como lo vio. Si alguien modifica esas celdas o diapositivas mientras tanto, no escribe nada y la tarea te lo indica.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint no se modifican.

Si el archivo es grande, indica en el chat qué pestaña, celdas o diapositivas quieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo indica. Un enlace de Google Drive funciona igual si lleva a un documento de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento de Google Docs en una cuenta de Gmail que tenga la sesión iniciada y ya tenga acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. **Documentos y archivos** muestra Google Docs en esa cuenta. También puede modificar allí un documento que haya creado para una tarea.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat, si esa sesión de Google ya tiene acceso a Drive, Sheets o Slides. Nunca pide más permisos a Google ni los modifica allí. Si Google lo rechaza, activa la API de Google Sheets o Slides en el proyecto de Google de esa cuenta.

## Personas y proyectos

La página de una persona, organización o proyecto muestra sus **Documentos**, empezando por los más recientes. Cada documento se abre en su propia aplicación. Un archivo adjunto abre el mensaje en el que llegó; una nota sin enlace se abre aquí mismo.

Documentos de tus mensajes, sin permisos adicionales:

- Enlaces a documentos de Google Docs, Sheets, Slides y Drive, archivos de OneDrive y SharePoint y páginas de Notion, Figma y Dropbox, incluidos en correos, chats e invitaciones a reuniones.
- Archivos adjuntos a un mensaje: PDF, Word, Excel, PowerPoint y similares. No se muestran imágenes ni logotipos.
- Archivos que se han compartido contigo por correo electrónico desde Google o Microsoft, en la página de la persona que los compartió.

Un documento se considera suyo si te lo envió o si tú se lo enviaste a esa persona y, como máximo, a otras cuatro. Estar en copia no cuenta, como tampoco cuentan los boletines, los correos automáticos ni los mensajes enviados a más de 20 personas. Los archivos de una reunión se asignan a quien la organiza y a sus asistentes si son cinco o menos.

Cada documento aparece una sola vez, con la última persona que lo compartió y la fecha. Si tus mensajes no indican cómo se llama, verás dónde se envió, como **En: renovación del primer trimestre**. Si tampoco tiene asunto, no aparece en la lista.

Documentos que tu Machine conserva, como tus archivos de Word, los documentos de Google Docs que has elegido, las páginas de [Notion](notion.md) y las notas de [Obsidian](obsidian.md):

- Aparecen en la página de la persona propietaria del documento o que lo modificó por última vez, y en la página de su organización.
- Aparecen en la página de la persona de la que trata el documento si su título o las carpetas la nombran, o si el texto la menciona repetidamente. El nombre de pila por sí solo no basta. Si dos personas tienen el mismo nombre y el documento no indica de cuál se trata, no aparece en la página de ninguna.
- Aparecen en la página de un proyecto si sus mensajes enlazan con el documento de Google Docs, o si el documento lleva el nombre del proyecto o trata sobre él.

Esto no requiere IA y no tiene ningún coste adicional. Después de una actualización, se leen poco a poco los mensajes y las notas antiguos, por lo que una página puede tardar unas horas en completarse.

Al preparar una tarea, se usan los documentos conservados que pertenecen a las personas relacionadas con ella o que estas han modificado, y los que pertenecen a su proyecto.

Solo aparecen los documentos que puedes abrir. Los documentos o notas personales nunca aparecen en una página de Trabajo, y los de Trabajo nunca aparecen en una página Personal. Los documentos no se incluyen en el Graph de tu equipo y una IA conectada no recibe esta lista.

## Trabajo o personal

Sigue la etiqueta Trabajo o Personal de la conexión, igual que el correo. Los documentos de Trabajo pueden aparecer en el Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los personales nunca aparecen allí.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya incorporado se conserva. En una Machine alojada, **Quitar ↗** abre su fila en la página de configuración: pulsa **Quitar** allí.

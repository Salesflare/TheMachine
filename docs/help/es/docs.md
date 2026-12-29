---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios controlados en tus archivos de Word de OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05cce4ed8faa4c7f
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word de OneDrive, tanto en una Machine alojada como en tu ordenador. No hace falta conectar Outlook. Para Google Docs, consulta la sección de abajo. Incluye:

- Comentarios y respuestas en tus archivos de Word, y comentarios que te mencionan.
- Cambios controlados en tus archivos de Word.
- El texto de los archivos de Word de tu propio OneDrive, que guarda como conocimiento (más abajo).

La primera sincronización abarca los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Un comentario que necesita tu atención se convierte en una tarea.

## Qué guarda

Tu Machine guarda el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word, PDF, texto, Markdown y CSV de tu propio OneDrive.
- De Google Docs: los documentos que eliges para tu Machine y los que crea. No ve el resto de tu Drive. Si le das acceso a todo tu Drive, puede acceder a todos tus Google Docs, además de tus Sheets (la primera pestaña) y Slides. En tu ordenador, consulta [Google Docs en tu propio ordenador](docs.md#google-docs-on-your-own-computer).

Los mantiene al día: incorpora los cambios cuando el documento lleva unos 15 minutos sin modificarse. Después de la primera sincronización, también incorpora documentos antiguos, poco a poco.

Guarda los documentos largos enteros, divididos en partes, y sabe dónde está cada parte: en qué encabezado, página de un PDF o celdas de una hoja. Preguntar, el trabajo en una tarea y las IA conectadas con **Mensajes** activado reciben la parte que responde a la pregunta, no solo el principio.

La Búsqueda los encuentra. Al trabajar en una tarea, solo usa documentos de su propia área, Trabajo o Personal. Un documento nunca se convierte en una tarea por sí solo.

Si se elimina un documento, se mueve a la papelera, deja de compartirse contigo o sale de tu OneDrive, su texto y sus comentarios desaparecen de tu Machine. Si falla una comprobación de inicio de sesión de Google, no se elimina una copia guardada.

No guarda los archivos que otras personas comparten contigo en OneDrive, los archivos de unidades compartidas, los PDF escaneados ni otros tipos de archivo. Tu Machine solo los lee cuando una tarea los necesita.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrarlos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine en los correos de Microsoft. Conecta también [Outlook](microsoft.md) y deja esos correos activados. Una tarea creada a partir de uno abre el correo y su botón abre el archivo. No verá los archivos compartidos ni las menciones que no vengan acompañados de un correo.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee solo ese documento y únicamente mientras trabaja en la tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos que se hayan compartido contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tienes que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni modifica un documento sin tu visto bueno.

Para que solo realice tareas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Así, solo encuentra y lee los archivos que necesitan tus tareas, y crea otros nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento nuevo o modificar uno relacionado con una tarea:

- Un documento nuevo que crea en el momento si una tarea o una habilidad se lo pide. Es privado y se guarda en tu propio OneDrive o Google Drive. La tarea muestra **Abrir el documento**. Compartirlo o enviar su enlace espera tu visto bueno. Si queda algo pendiente, como responder con el enlace, la tarea sigue abierta hasta que eso también esté listo.
- Los cambios en un documento existente se preparan primero. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Los cambios que pidas en el chat de la tarea se hacen en el momento.
- Solo escribe en el documento tal como lo has visto. Si alguien lo ha modificado mientras tanto, no escribe nada y la tarea te lo indica. Pide un borrador nuevo.
- En Hablar, lee en voz alta todos los cambios y espera un sí claro.
- Si Microsoft o Google no permite crear un documento, la tarea explica el motivo y muestra **Revisar y crear** para volver a intentarlo.

Puede reemplazar y añadir texto, párrafos y encabezados. En Google Docs también puede aplicar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs incluyen ese espacio automáticamente. **Revisar cambios** muestra cada cambio.

Cuando escribe en la página de otra persona, por ejemplo, una entrada en su lista o artículo, primero lee las entradas que ya hay y adapta los encabezados, las secciones, la extensión y el tono. No puede crear tablas. Las imágenes, los cambios controlados y los campos se mantienen tal como están.

El documento de una tarea de Trabajo se guarda en la cuenta de esa empresa, nunca en una cuenta personal. En tu ordenador, una cuenta de Google conectada para Gmail con acceso a Drive también puede crear documentos de Google Docs. Si ninguna cuenta es adecuada, la tarea te indica qué conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si hay que responder con su enlace, la tarea sigue abierta y prepara ese paso para que des tu visto bueno.

La edición se incluye al conectar el servicio. Una conexión antigua que solo puede leer muestra **Permitir cambios** en **Conexiones**. Pulsa esa opción una vez y acepta.

## Qué permisos solicita

Microsoft te pide un único visto bueno para leer y modificar tus archivos, incluidos los que se han compartido contigo. Cada cambio sigue esperando tu visto bueno en la tarea correspondiente. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese visto bueno, Microsoft OneDrive muestra **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu ordenador vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos**, y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y edite tus archivos.

Si Microsoft no permite la lectura, no se añade la conexión. Si pulsas **Permitir cambios** y Microsoft no permite editar, te lo indicará.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos**, y elige **Google Docs**. Google te pide permiso para ver y editar los documentos que le indiques y crear otros nuevos. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee un documento de Google Docs enlazado en los mensajes de una tarea o pegado en su chat, únicamente mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada cambio espera tu visto bueno, como se indica más arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, lee y modifica un archivo mediante una conexión que pueda abrirlo y modificarlo.

Guarda el texto de los documentos que eliges para ella y de los que crea, como se explica más arriba. No busca en el resto de tu Drive. Solo ve comentarios, archivos compartidos y sugerencias en los documentos que crea. Para acceder a más documentos tendría que tener acceso a todo tu Drive, algo que no solicita.

## Google Sheets y Slides

Si Google Docs muestra **Permitir el acceso a Sheets y Slides** en **Conexiones**, pulsa esa opción y permite el acceso a ambos. Google te pide permiso para que tu Machine vea tus archivos de Sheets y Slides. No puede modificarlos.

Después, tu Machine también puede leer un archivo de Google Sheets o Slides enlazado en los mensajes de una tarea o pegado en su chat, únicamente mientras trabaja en esa tarea:

- De una hoja de cálculo, primero lee la pestaña o las celdas enlazadas y luego las demás pestañas, hasta 2.000 celdas. Las fórmulas aparecen como sus valores. Solo lee las pestañas ocultas si se enlazan o se le pide que las lea.
- De una presentación, lee el texto y las notas del orador en orden. No lee las imágenes ni los gráficos.

### Editar Sheets y Slides

Cuando tu Machine ya puede leerlos, también puede modificar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat, igual que modifica un documento: solo prepara los cambios, **Revisar cambios** los muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo le permite modificar los archivos que eliges. La primera vez, la tarea muestra **Dar acceso**. Pulsa esa opción, elige el archivo en la ventana de Google, vuelve y pulsa **Guardar**. Hay que hacerlo una vez por archivo.

- En una hoja de cálculo: valores nuevos para celdas de una pestaña, filas añadidas debajo de la última fila o una pestaña nueva. Cada celda muestra el antes y el después. Los valores se añaden como texto. Las fórmulas solo se añaden como fórmulas si la tarea lo indica.
- En una presentación: texto reemplazado en una diapositiva, con el antes y el después, o una diapositiva nueva con título y texto.
- Solo escribe en el archivo tal como lo has visto. Si alguien ha modificado esas celdas o diapositivas mientras tanto, no escribe nada y la tarea te lo indica.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint se mantienen tal como están.

Si el archivo es grande, indica en el chat a qué pestaña, celdas o diapositivas te refieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo indica. Un enlace de Google Drive funciona igual si lleva a un archivo de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu ordenador, tu Machine puede crear un documento de Google Docs en una cuenta de Gmail con la sesión iniciada y que ya tenga acceso a Drive. **Documentos y archivos** muestra Google Docs en esa cuenta. También puede modificar un documento que haya creado allí para una tarea.

Si esa cuenta ya puede leer tu Drive, tu Machine también puede leer tus Google Docs:

1. Abre **Conexiones** y luego **Documentos y archivos**.
2. En Google Docs, pulsa **Leer mis Google Docs** en la cuenta que quieras.

No hace falta volver a iniciar sesión y no se solicita ningún permiso nuevo a Google. Si no aparece el botón, esa cuenta no puede leer tu Drive.

- Guarda el texto de tus Docs, Sheets (la primera pestaña) y Slides, incluidos los que se han compartido contigo, empezando por los más recientes. No incluye los de unidades compartidas.
- Solo los lee. No incorpora comentarios, menciones ni archivos compartidos, así que ninguno se convierte en una tarea.
- Es de Trabajo o Personal, igual que la cuenta de Gmail de la que procede. Si cambias una, también cambia la otra.
- Para dejar de usarlo, abre Google Docs en esa cuenta y luego **Detalles** y **Desconectar**. Gmail sigue conectado y lo que ya se haya incorporado se conserva.
- Si desconectas esa cuenta de Gmail, también se desconectan sus Google Docs. Se te avisa antes de confirmar.
- Si Google no puede exportar un archivo porque es demasiado grande, no se incluye hasta que cambie.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat si esa cuenta de Google ya tiene acceso a Drive, Sheets o Slides. Nunca solicita más permisos a Google ni modifica esos archivos. Si Google no lo permite, activa la API de Google Sheets o Slides en el proyecto de Google de esa cuenta.

## Personas y proyectos

La página de una persona, organización o proyecto muestra sus **Documentos**, empezando por los más recientes. Cada documento se abre en su propia app. Un archivo adjunto abre el mensaje en el que llegó y una nota sin enlace se abre aquí mismo.

Documentos de tus mensajes, sin permisos adicionales:

- Enlaces a archivos de Google Docs, Sheets, Slides y Drive, archivos de OneDrive y SharePoint y páginas de Notion, Figma y Dropbox, en correos, chats e invitaciones a reuniones.
- Archivos adjuntos a un mensaje: PDF, Word, Excel, PowerPoint y similares. No se muestran imágenes ni logotipos.
- Archivos compartidos contigo mediante los propios correos de Google o Microsoft, en la página de la persona que los compartió.

Un documento aparece en la página de una persona si te lo envió o si se lo enviaste tú a ella y a un máximo de otras cuatro personas. Estar en Cc no cuenta, como tampoco los boletines, los correos automáticos ni los mensajes enviados a más de 20 personas. Los archivos de una reunión aparecen en la página de quien la organiza y en la de sus asistentes si hay cinco o menos.

Cada documento aparece una sola vez, con quién lo compartió por última vez y cuándo. Si tus mensajes no indican cómo se llama, verás dónde se envió, por ejemplo, **En: Q1 renewal**. Si tampoco tiene asunto, no aparece en la lista.

Documentos que guarda tu Machine, como tus archivos de Word, los Google Docs que eliges, las páginas de [Notion](notion.md) y las notas de [Obsidian](obsidian.md):

- Aparecen en la página de la persona propietaria del documento o que lo modificó por última vez, y en la página de su organización.
- Aparecen en la página de la persona a la que se refiere el documento: su título o las carpetas la identifican, o el texto vuelve a mencionarla. El nombre de pila por sí solo no basta. Si dos personas tienen el mismo nombre y el documento no indica a cuál se refiere, no aparece en ninguna de las dos páginas.
- Aparecen en la página de un proyecto si sus mensajes enlazan el Google Doc, o si el documento lleva el nombre del proyecto o trata sobre él.
- También pueden aparecer en la página de un proyecto sin nombrarlo, si activas esta opción para tu Machine: incluye documentos relacionados con los mensajes del proyecto que mencionan a alguien que participa en él, o que están relacionados con otro documento que ya aparece allí, como uno de la misma carpeta. Indica por qué aparece y **Quitar** lo elimina definitivamente. No encuentra todos los documentos: muchos no aparecen, sobre todo los que no nombran a nadie del proyecto.

Esto no usa IA ni tiene ningún coste adicional. Después de una actualización, los mensajes y las notas antiguos se leen poco a poco, así que una página puede tardar unas horas en completarse.

Al preparar una tarea, se usan los documentos guardados que pertenecen a las personas de la tarea o que ellas han editado, y los que aparecen en su proyecto.

Solo aparecen los documentos que puedes abrir. Un documento o una nota Personal nunca aparece en una página de Trabajo, y uno de Trabajo nunca aparece en una página Personal. Los documentos no aparecen en el Graph de tu equipo y una IA conectada no recibe esta lista.

## Trabajo o personal

Sigue la etiqueta de Trabajo o Personal de su conexión, igual que el correo. Los documentos de Trabajo pueden llegar al Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los documentos personales nunca llegan.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya incorporado se conservará. En una Machine alojada, **Quitar ↗** abre su fila en la página de configuración: allí, pulsa **Quitar**.

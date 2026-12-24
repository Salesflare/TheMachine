---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios controlados en tus archivos de Word de OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 040927963beb9a14
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word de OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta la sección siguiente. Incluye:

- Comentarios y respuestas en tus archivos de Word, además de los comentarios que te mencionan.
- Cambios controlados en tus archivos de Word.
- El texto de los archivos de Word de tu propio OneDrive, que conserva como información (más abajo).

La primera sincronización incluye los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Los comentarios que requieren tu atención se convierten en tareas.

## Qué conserva

Tu Machine conserva el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word, PDF y texto, Markdown y CSV de tu propio OneDrive.
- De Google Docs: los documentos que eliges para tu Machine y los que crea. No ve el resto de tu Drive. Si tiene acceso a todo tu Drive, también puede acceder a tus Sheets (la primera pestaña) y Slides.

Mantiene los documentos actualizados: los cambios se incorporan cuando el documento lleva unos 15 minutos sin cambios. Después de la primera sincronización, también incorpora documentos antiguos, unos pocos cada vez.

Conserva los documentos largos completos, divididos en partes, y sabe dónde está cada parte: en qué encabezado, página de un PDF o celdas de una hoja. Las preguntas, el trabajo de una tarea y una IA conectada con **Mensajes** activado reciben la parte que responde, no solo el principio.

La búsqueda los encuentra. El trabajo de una tarea solo usa documentos de su propia área, Trabajo o Personal. Un documento nunca se convierte en una tarea por sí solo.

Si se elimina un documento, se envía a la papelera, deja de compartirse contigo o se mueve fuera de tu OneDrive, el texto y los comentarios se eliminan de tu Machine. Si falla una comprobación de inicio de sesión de Google, no se elimina la copia guardada.

No conserva los archivos que otras personas comparten contigo en OneDrive, los archivos de unidades compartidas, los PDF escaneados ni otros tipos de archivos. Tu Machine solo los lee cuando una tarea los necesita.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrar estos archivos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine mediante los correos de Microsoft. Conecta también [Outlook](microsoft.md) y mantén esos correos activados. Una tarea creada a partir de uno de esos correos lo abre, y su botón abre el archivo. Si un archivo se comparte o te menciona sin que llegue un correo, no lo verás.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee ese documento y solo mientras trabaja en la tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos que hayan compartido contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tendrás que copiar el borrador en Word.

Nunca acepta sugerencias, resuelve comentarios, comparte archivos ni modifica documentos sin tu visto bueno.

Para que solo haga tareas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Así, solo encuentra y lee los archivos que necesitan tus tareas, y crea otros nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento o modificar uno del que trata una tarea:

- Crea un documento nuevo al momento si la tarea o una habilidad lo pide. Es privado y se guarda en tu propio OneDrive o Google Drive. La tarea muestra **Abrir el documento**. Compartirlo o enviar su enlace espera tu visto bueno.
- Los cambios en un documento existente solo se preparan. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Si pides un cambio en el chat de la tarea, lo hace al momento.
- Solo escribe en el documento tal como lo viste. Si alguien lo ha cambiado mientras tanto, no escribe nada y la tarea te lo indica. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera un sí claro.
- Si Microsoft o Google no permite crear un documento, la tarea explica el motivo y muestra **Revisar y crear** para volver a intentarlo.

Puede reemplazar y añadir texto, párrafos y encabezados. En Google Docs también puede aplicar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs incluyen ese espacio automáticamente. **Revisar cambios** muestra cada cambio.

Cuando escribe en la página de otra persona, como una entrada de su lista o artículo, primero lee las entradas que ya hay y se adapta a sus encabezados, secciones, extensión y tono. No puede crear tablas, y las imágenes, los cambios controlados y los campos se mantienen tal como están.

Los documentos de las tareas de Trabajo se guardan en la cuenta de esa empresa, nunca en una cuenta personal. En tu propio ordenador, también puede crear documentos de Google en una cuenta de Google conectada para Gmail que ya tenga acceso a Drive. Si no hay ninguna cuenta adecuada, la tarea te indica qué debes conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si hay que enviar una respuesta con su enlace, la tarea sigue abierta y prepara ese paso para que des tu visto bueno.

La edición se incluye al conectar. Una conexión antigua que solo puede leer muestra **Permitir cambios** en **Conexiones**. Pulsa esta opción una vez y acepta.

## Qué permisos solicita

Microsoft te pide un único visto bueno para leer y modificar tus archivos, incluidos los que se han compartido contigo. Cada cambio sigue esperando tu visto bueno en su tarea. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese permiso, Microsoft OneDrive muestra **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos**, y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y edite tus archivos.

Si Microsoft no permite la lectura, no se añade. Si pulsas **Permitir cambios** y Microsoft no permite editar, te lo indica.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos**, y elige **Google Docs**. Google te pide permiso para ver y editar los documentos que le indiques y crear otros. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee un documento de Google Docs enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios para ese documento. Cada cambio espera tu visto bueno, como se explica más arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, lee y modifica el archivo mediante una conexión que pueda abrirlo y cambiarlo.

Conserva el texto de los documentos que eliges y de los que crea, como se explica más arriba. No busca en el resto de tu Drive. Solo ve los comentarios, archivos compartidos y sugerencias de los documentos que ha creado. Para acceder a más documentos, necesitaría acceso a todo tu Drive, pero no lo solicita.

## Google Sheets y Slides

Si Google Docs muestra **Permitir el acceso a Sheets y Slides** en **Conexiones**, pulsa esa opción y permite el acceso a ambos. Google te pide permiso para que tu Machine vea tus archivos de Sheets y Slides. No puede modificarlos.

Después, tu Machine también lee una hoja de Google Sheets o un archivo de Slides enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- En una hoja, lee primero la pestaña o las celdas enlazadas y luego las otras pestañas, hasta un máximo de 2,000 celdas. Las fórmulas aparecen como sus valores. Solo lee las pestañas ocultas si se enlazan o se piden.
- En las presentaciones, lee el texto y las notas del orador en orden. No lee imágenes ni gráficos.

### Editar Sheets y Slides

Cuando tu Machine ya puede leerlos, también puede modificar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat. Lo hace igual que con un documento: solo prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo le permite modificar los archivos que eliges. La primera vez, la tarea muestra **Dar acceso**. Pulsa esa opción, elige el archivo en la ventana de Google, vuelve y pulsa **Guardar**. Hay que hacerlo una vez por archivo.

- En una hoja: añade valores a celdas de una pestaña, filas debajo de la última fila o una pestaña nueva. Cada celda muestra el antes y el después. Los valores se añaden como texto. Solo se añade una fórmula como fórmula si la tarea lo indica.
- En una presentación: reemplaza texto en una diapositiva y muestra el antes y el después, o crea una diapositiva nueva con título y texto.
- Solo escribe en el archivo tal como lo viste. Si alguien ha cambiado esas celdas o diapositivas mientras tanto, no escribe nada y la tarea te lo indica.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint se mantienen tal como están.

Si el archivo es grande, indica en el chat qué pestaña, celdas o diapositivas quieres. Si el archivo es privado de otra persona, se ha eliminado o es de Excel o PowerPoint, la tarea te lo indica. Un enlace de Google Drive funciona igual si lleva a un archivo de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento de Google Docs en una cuenta de Gmail que tenga la sesión iniciada y ya tenga acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. **Documentos y archivos** lo muestra como Google Docs en esa cuenta. También puede modificar allí un documento que haya creado para una tarea.

También lee una hoja de Google Sheets o un archivo de Slides enlazado en una tarea o pegado en su chat, si esa cuenta de Google ya tiene acceso a Drive, Sheets o Slides. Nunca solicita más permisos a Google ni los modifica allí. Si Google no lo permite, activa la API de Google Sheets o Slides en el propio proyecto de Google de esa cuenta.

## Personas y proyectos

La página de una persona, organización o proyecto muestra sus **Documentos**, empezando por los más recientes. Cada uno se abre en su propia aplicación. Los archivos adjuntos abren el mensaje en el que llegaron, y las notas sin enlace se abren aquí mismo.

Documentos de tus mensajes, sin permisos adicionales:

- Enlaces a documentos de Google Docs, Sheets, Slides y Drive, archivos de OneDrive y SharePoint, y páginas de Notion, Figma y Dropbox que aparezcan en correos, chats e invitaciones a reuniones.
- Archivos adjuntos a un mensaje: PDF, Word, Excel, PowerPoint y similares. No se muestran imágenes ni logotipos.
- Archivos que se han compartido contigo mediante los propios correos de Google o Microsoft, en la página de la persona que los compartió.

Un documento se considera de una persona si te lo envió o si se lo enviaste tú a ella y a cuatro personas como máximo. Estar en Cc no cuenta, como tampoco cuentan los boletines, los correos automáticos ni los correos dirigidos a más de 20 personas. Los archivos de una reunión se atribuyen a quien la organiza y a sus asistentes, si hay cinco como máximo.

Cada documento aparece una sola vez, con quién lo compartió por última vez y cuándo. Si tus mensajes no indican cómo se llama, verás dónde se envió, por ejemplo, **En: renovación del T1**. Si tampoco hay asunto, no se muestra.

Documentos que tu Machine conserva, como tus archivos de Word, los documentos de Google Docs que elegiste, las páginas de [Notion](notion.md) y las notas de [Obsidian](obsidian.md):

- En la página de la persona propietaria del documento o que lo editó por última vez, y en la página de su organización.
- En la página de la persona de la que trata un documento: aparece en el título o en los nombres de las carpetas, o el texto vuelve a mencionarla. Un nombre de pila por sí solo no basta. Si dos personas tienen el mismo nombre y el documento no indica de quién se trata, no aparece en ninguna de las dos páginas.
- En la página de un proyecto si sus mensajes enlazan el documento de Google Docs, o si el documento lleva el nombre del proyecto o trata sobre él.

Esto no requiere IA y no tiene ningún coste adicional. Después de una actualización, tus mensajes y notas anteriores se leen poco a poco, por lo que una página puede tardar unas horas en completarse.

Al preparar una tarea, se usan los documentos conservados que pertenecen a las personas de la tarea o que estas editaron, además de los del proyecto.

Solo se muestran los documentos que puedes abrir tú. Los documentos o notas personales nunca aparecen en una página de Trabajo, y los de Trabajo nunca aparecen en una página Personal. Los documentos no aparecen en el Graph de tu equipo y una IA conectada no recibe esta lista.

## Trabajo o Personal

Sigue la etiqueta Trabajo o Personal de su conexión, igual que el correo. Los documentos de Trabajo pueden aparecer en el Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los personales nunca aparecen allí.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Se conserva lo que ya había importado. En una Machine alojada, **Desconectar ↗** abre tu página de configuración, donde se guarda la sesión.

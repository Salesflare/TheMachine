---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios controlados en tus archivos de Word de OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 1ea856aa8e3cc6af
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word de OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta la sección de abajo. Incluye:

- Comentarios y respuestas en tus archivos de Word, además de los comentarios que te mencionan.
- Cambios controlados en tus archivos de Word.
- El texto de los archivos de Word de tu propio OneDrive, que se conserva como conocimiento (más abajo).

La primera sincronización cubre los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Los comentarios que requieren tu atención se convierten en tareas.

## Qué conserva

Tu Machine conserva el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word, PDF y texto, Markdown y CSV de tu propio OneDrive.
- De Google Docs: los documentos que hayas elegido para tu Machine y los que haya creado. No ve el resto de tu Drive. Si le das acceso a todo tu Drive, podrá ver todos tus Google Docs, además de tus Sheets (la primera pestaña) y Slides. En tu propio ordenador, consulta [Google Docs en tu propio ordenador](docs.md#google-docs-on-your-own-computer).

Los mantiene actualizados: incorpora un cambio cuando el documento lleva unos 15 minutos sin modificarse. También incorpora documentos más antiguos, poco a poco, después de la primera sincronización.

Conserva los documentos largos completos y divididos en partes, y sabe dónde está cada parte: el título de la sección, la página de un PDF o las celdas de una hoja de cálculo. Las preguntas, el trabajo de una tarea y una IA conectada con **Mensajes** activado reciben la parte que responde, no solo el principio.

Puedes encontrarlos con Buscar. El trabajo de una tarea solo usa documentos de su propia área, Trabajo o Personal. Un documento nunca se convierte por sí solo en una tarea.

Si se elimina un documento, se envía a la papelera, deja de compartirse contigo o se mueve fuera de tu OneDrive, su texto y sus comentarios desaparecen de tu Machine. Si falla una comprobación de inicio de sesión de Google, no se elimina una copia guardada.

No conserva los archivos que otras personas comparten contigo en OneDrive, los archivos de unidades compartidas, los PDF escaneados ni otros tipos de archivo. Tu Machine solo los lee cuando una tarea los necesita.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrarlos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine mediante los correos de Microsoft. Conecta también [Outlook](microsoft.md) y mantén esos correos activados. Una tarea creada a partir de uno de esos correos lo abre y su botón abre el archivo. No se detectan los archivos compartidos ni las menciones que no vengan en un correo.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee ese documento mientras trabaja en esa tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos que hayan compartido contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tendrás que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni modifica un documento sin tu visto bueno.

Para que solo se use para hacer cosas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Así, solo encontrará y leerá los archivos que necesiten tus tareas y creará archivos nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento o modificar uno del que trate una tarea:

- Puede crear un documento nuevo al instante si la tarea o una habilidad lo pide. Será privado y se guardará en tu propio OneDrive o Google Drive. La tarea mostrará **Abrir el documento**. Compartirlo o enviar su enlace esperará tu visto bueno.
- Los cambios en un documento existente solo se preparan. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Si pides un cambio en el chat de la tarea, lo hará al instante.
- Solo escribe en el documento tal como lo viste. Si alguien lo ha modificado mientras tanto, no escribe nada y la tarea te lo indica. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera un sí claro.
- Si Microsoft o Google no permiten crear un documento, la tarea explica por qué y muestra **Revisar y crear** para volver a intentarlo.

Puede reemplazar y añadir texto, párrafos y títulos. En Google Docs también puede aplicar formato: negrita, cursiva, subrayado, enlaces, títulos, listas con viñetas o numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs incluyen ese espacio automáticamente. **Revisar cambios** muestra cada cambio.

Cuando escribe en la página de otra persona, por ejemplo, una entrada de su lista o artículo, primero lee las entradas existentes y adapta los títulos, las secciones, la extensión y el tono. No puede crear tablas, y las imágenes, los cambios controlados y los campos se mantienen tal como están.

El documento de una tarea de Trabajo se guarda en la cuenta de esa empresa, nunca en una cuenta personal. En tu propio ordenador, una cuenta de Google conectada para Gmail con acceso a Drive también puede recibir documentos nuevos de Google Docs. Si no hay una cuenta adecuada, la tarea indica qué tienes que conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si hay que enviar una respuesta con su enlace, la tarea sigue abierta y prepara ese paso para que des tu visto bueno.

La edición se incluye al conectar el servicio. Una conexión antigua que solo permite leer muestra **Permitir cambios** en **Conexiones**. Pulsa esa opción una vez y acepta.

## Qué permisos solicita

Microsoft te pide un solo visto bueno: permiso para leer y modificar tus archivos, incluidos los que hayan compartido contigo. Cada cambio sigue esperando tu visto bueno en su tarea. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese permiso, Microsoft OneDrive muestra **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos**, y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y modifique tus archivos.

Si Microsoft no permite la lectura, no se añade la conexión. Si pulsas **Permitir cambios** y Microsoft no los permite, te lo indicará.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos**, y elige **Google Docs**. Google te pedirá permiso para ver y editar los documentos que le indiques y crear otros nuevos. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee un Google Doc enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada cambio espera tu visto bueno, como se indica arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, lee y modifica un archivo a través de la conexión que pueda abrirlo y modificarlo.

Conserva el texto de los documentos que hayas elegido y de los que haya creado, como se indica arriba. No busca en el resto de tu Drive. Solo ve los comentarios, archivos compartidos y sugerencias de los documentos que haya creado. Para acceder a más documentos tendría que tener acceso a todo tu Drive, pero no lo solicita.

## Google Sheets y Slides

Si Google Docs muestra **Permitir el acceso a Sheets y Slides** en **Conexiones**, pulsa esa opción y permite el acceso a ambos. Google te pedirá que permitas a tu Machine ver tus archivos de Sheets y Slides. No puede modificarlos.

Después, tu Machine también lee un archivo de Google Sheets o Slides enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- De una hoja de cálculo, primero lee la pestaña o las celdas enlazadas y luego las demás pestañas, hasta un máximo de 2.000 celdas. Las fórmulas se muestran como sus valores. Solo lee las pestañas ocultas si están enlazadas o se lo pides.
- De una presentación, lee el texto y las notas del orador en orden. No lee imágenes ni gráficos.

### Editar Sheets y Slides

Cuando tu Machine ya puede leer estos archivos, también puede modificar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat, igual que modifica un documento: solo prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo permite modificar los archivos que elijas. La primera vez, la tarea muestra **Dar acceso**. Pulsa la opción, elige el archivo en la ventana de Google y vuelve para pulsar **Guardar**. Hay que hacerlo una vez por archivo.

- En una hoja de cálculo: nuevos valores para celdas de una pestaña, filas añadidas debajo de la última fila o una pestaña nueva. Se muestra el antes y el después de cada celda. Los valores se añaden como texto; solo se añade una fórmula como fórmula si la tarea lo indica.
- En una presentación: texto reemplazado en una diapositiva, con el antes y el después, o una diapositiva nueva con título y texto.
- Solo escribe en el archivo tal como lo viste. Si alguien ha modificado esas celdas o diapositivas mientras tanto, no escribe nada y la tarea te lo indica.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint se mantienen tal como están.

Si el archivo es grande, pide en el chat la pestaña, las celdas o las diapositivas que quieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo indicará. Un enlace de Google Drive funciona igual si lleva a un archivo de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento de Google Docs en una cuenta de Gmail que tenga la sesión iniciada y ya disponga de acceso a Drive. **Documentos y archivos** lo muestra como Google Docs en esa cuenta. También puede modificar un documento que haya creado allí para una tarea.

Si esa cuenta ya puede leer tu Drive, tu Machine también puede leer tus Google Docs:

1. Abre **Conexiones** y luego **Documentos y archivos**.
2. En Google Docs, pulsa **Lee mis Google Docs** en la cuenta que quieras.

No hace falta iniciar sesión de nuevo y Google no solicita ningún permiso adicional. Si no aparece el botón, esa cuenta no puede leer tu Drive.

- Conserva el texto de tus Docs, Sheets (la primera pestaña) y Slides, incluidos los documentos que hayan compartido contigo. Muestra primero los más recientes. No incluye los de unidades compartidas.
- Solo lee esos documentos. No incorpora comentarios, menciones ni archivos compartidos, así que ninguno se convierte en tarea.
- Se clasifica como Trabajo o Personal, igual que la cuenta de Gmail de la que procede. Si cambias uno, también cambia el otro.
- Para dejar de usarlo, abre Google Docs allí y luego **Detalles** y **Desconectar**. Gmail seguirá conectado y se conservará lo que ya se haya incorporado.
- Si desconectas esa cuenta de Gmail, también se detendrá Google Docs. Se te avisará antes de confirmar.
- Si Google no puede exportar un archivo porque es demasiado grande, no se incluirá hasta que cambie.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat, si esa cuenta de Google ya tiene acceso a Drive, Sheets o Slides. Nunca solicita más permisos a Google ni modifica esos archivos. Si Google no da permiso, activa la API de Google Sheets o Slides en el proyecto de Google de esa cuenta.

## Personas y proyectos

La página de una persona, organización o proyecto muestra sus **Documentos**, empezando por los más recientes. Cada uno se abre en su propia aplicación. Los archivos adjuntos abren el mensaje en el que llegaron, y las notas sin enlace se abren aquí mismo.

Documentos de tus mensajes, sin permisos adicionales:

- Enlaces a archivos de Google Docs, Sheets, Slides y Drive, archivos de OneDrive y SharePoint, y páginas de Notion, Figma y Dropbox, en correos, chats e invitaciones a reuniones.
- Archivos adjuntos a un mensaje: PDF, Word, Excel, PowerPoint y similares. No se muestran imágenes ni logotipos.
- Archivos compartidos contigo mediante los correos de Google o Microsoft, en la página de la persona que los compartió.

Un documento se atribuye a una persona si te lo envió o si se lo enviaste tú a esa persona y, como máximo, a cuatro más. Estar en copia no cuenta, ni tampoco los boletines, los correos automáticos o los mensajes enviados a más de 20 personas. Los archivos de una reunión se atribuyen a quien la organiza y a sus asistentes si son cinco o menos.

Cada documento aparece una sola vez, con la persona que lo compartió más recientemente y la fecha. Si tus mensajes no indican cómo se llama, verás dónde se envió, por ejemplo, **En: Q1 renewal**. Si tampoco hay asunto, no se muestra.

Documentos que conserva tu Machine, como tus archivos de Word, los Google Docs que hayas elegido, las páginas de [Notion](notion.md) y las notas de [Obsidian](obsidian.md):

- Aparecen en la página de la persona propietaria del documento o que lo modificó por última vez, y en la página de su organización.
- Aparecen en la página de la persona de la que trata el documento: la mencionan el título o los nombres de las carpetas, o el texto vuelve a referirse a ella. Un nombre de pila por sí solo no basta. Si dos personas tienen el mismo nombre y el documento no especifica de cuál se trata, no aparece en ninguna de sus páginas.
- Aparecen en la página de un proyecto si sus mensajes enlazan al Google Doc, o si el documento lleva el nombre del proyecto o trata sobre él.

Esto no requiere IA ni tiene ningún coste adicional. Después de una actualización, tus mensajes y notas antiguos se leen poco a poco, por lo que una página puede tardar unas horas en completarse.

Al preparar una tarea, se usan los documentos conservados que pertenecen a las personas de la tarea o que estas hayan editado, además de los documentos de su proyecto.

Solo se muestran documentos que puedes abrir. Un documento o una nota Personal nunca aparece en una página de Trabajo, y uno de Trabajo nunca aparece en una página Personal. Los documentos no se añaden al Graph de tu equipo y una IA conectada no recibe esta lista.

## Trabajo o Personal

Sigue la etiqueta Trabajo o Personal de la conexión, igual que el correo. Los documentos de Trabajo pueden aparecer en el Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los documentos Personales nunca aparecen ahí.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Se conservará lo que ya haya incorporado. En una Machine alojada, **Quitar ↗** abre la fila correspondiente en la página de configuración. Pulsa **Quitar** allí.

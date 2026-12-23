---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios registrados en tus archivos de Word en OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, machine/sources/google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 3294287640404a79
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word en OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta más abajo. Incluye:

- Comentarios y respuestas en tus archivos de Word, además de los comentarios que te mencionan.
- Cambios registrados en tus archivos de Word.
- El texto de los archivos de Word de tu propio OneDrive, que guarda como conocimiento (más abajo).

La primera sincronización abarca los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Los comentarios que requieren que actúes se convierten en tareas.

## Qué guarda

Tu Machine guarda el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word, PDF y texto, Markdown y CSV de tu propio OneDrive.
- De Google Docs: los documentos que eliges para tu Machine y los que crea. No ve el resto de tu Drive. Si le das acceso a todo tu Drive, también puede acceder a tus Sheets (la primera pestaña) y Slides.

Mantiene los documentos al día: incorpora los cambios cuando el documento lleva unos 15 minutos sin modificarse. Después de la primera sincronización, también incorpora documentos más antiguos, de pocos en pocos.

Guarda los documentos largos completos, divididos en partes, y sabe dónde está cada una: su encabezado, la página de un PDF o las celdas de una hoja. En una pregunta, al trabajar en una tarea o cuando una IA conectada tiene **Mensajes** activado, busca la parte que contiene la respuesta, no solo el principio.

Puedes encontrarlos con Buscar. Al trabajar en una tarea, solo se usan documentos de su área, Trabajo o Personal. Un documento nunca se convierte en una tarea por sí solo.

Si se elimina un documento, se envía a la papelera, deja de compartirse contigo o sale de tu OneDrive, su texto y sus comentarios desaparecen de tu Machine. Si falla una comprobación de inicio de sesión de Google, la copia guardada no se elimina.

No guarda los archivos que otras personas comparten contigo en OneDrive, los archivos de unidades compartidas, los PDF escaneados ni otros tipos de archivos. Tu Machine solo los lee cuando una tarea los necesita.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrar estos archivos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine mediante los correos de Microsoft. Conecta también [Outlook](microsoft.md) y no desactives esos correos. Una tarea creada a partir de uno abre el correo, y su botón abre el archivo. No se detectan los archivos compartidos ni las menciones que no generan un correo.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee ese documento solo mientras trabaja en la tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos que otras personas comparten contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tienes que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni modifica un documento sin tu visto bueno.

Para usarla solo para hacer cosas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Así solo encuentra y lee los archivos que necesitan tus tareas y crea archivos nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento nuevo o modificar uno relacionado con una tarea:

- Puede crear un documento nuevo al momento si la tarea o una habilidad lo pide. Es privado y se guarda en tu propio OneDrive o Google Drive. La tarea muestra **Abrir el documento**. Compartirlo o enviar su enlace espera tu visto bueno.
- Los cambios en un documento existente solo se preparan. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Los cambios que pidas en el chat de la tarea se aplican al momento.
- Solo escribe en el documento tal como lo has visto. Si alguien lo ha modificado entretanto, no escribe nada y la tarea te lo indica. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera un sí claro.
- Si Microsoft o Google no permite crear un documento, la tarea explica por qué y muestra **Revisar y crear** para volver a intentarlo.

Puede sustituir y añadir texto, párrafos y encabezados. En Google Docs también puede dar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs llevan ese espacio de forma predeterminada. **Revisar cambios** muestra cada cambio.

Cuando escribe en una página de otra persona, como una entrada de su lista o un artículo, primero lee las entradas existentes y se ajusta a sus encabezados, secciones, longitud y tono. No puede crear tablas, y las imágenes, los cambios registrados y los campos se mantienen tal como están.

Los documentos de una tarea de Trabajo se guardan en la cuenta de esa empresa, nunca en una cuenta personal. En tu propio ordenador, una cuenta de Google conectada para Gmail con acceso a Drive también puede guardar los documentos nuevos de Google Docs. Si no hay ninguna cuenta adecuada, la tarea indica qué tienes que conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si hay que responder con su enlace, la tarea sigue abierta y prepara ese paso para que des tu visto bueno.

La edición se incluye al conectar. Si una conexión antigua solo permite leer, aparece **Permitir cambios** en **Conexiones**. Púlsalo una vez y acepta.

## Qué permisos pide

Microsoft te pide un solo visto bueno para leer y modificar tus archivos, incluidos los que se han compartido contigo. Cada cambio sigue esperando tu visto bueno en su tarea. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese permiso, Microsoft OneDrive muestra **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos**, y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y modifique tus archivos.

Si Microsoft no permite la lectura, no se añade. Si pulsas **Permitir cambios** y Microsoft no permite hacer cambios, te lo indica.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos**, y elige **Google Docs**. Google te pide permiso para ver y editar los documentos que le indiques, y crear otros nuevos. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee un documento de Google Docs enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada cambio espera tu visto bueno, como se explica más arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, lee y modifica un archivo con una conexión que pueda abrirlo y modificarlo.

Guarda el texto de los documentos que eliges para ella y de los que crea, como se explica más arriba. No busca en el resto de tu Drive. Solo ve los comentarios, archivos compartidos y sugerencias de los documentos que ha creado. Para acceder a más documentos necesitaría acceso a todo tu Drive, pero no lo pide.

## Google Sheets y Slides

Si en **Conexiones** aparece **Permitir el acceso a Sheets y Slides** bajo Google Docs, púlsalo y permite el acceso a ambos. Google te pide permiso para que tu Machine vea tus archivos de Sheets y Slides. No puede modificarlos.

A partir de entonces, tu Machine también lee un archivo de Google Sheets o Slides enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- De una hoja de cálculo, primero la pestaña o las celdas enlazadas y después las demás pestañas, hasta 2,000 celdas. Las fórmulas se muestran como sus valores. Solo lee las pestañas ocultas si se enlazan o se piden.
- De las diapositivas, el texto y las notas del orador, en orden. No lee las imágenes ni los gráficos.

### Editar Sheets y Slides

Cuando tu Machine puede leerlos, también puede modificar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat, igual que modifica un documento: solo prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo le permite modificar los archivos que elijas. La primera vez, la tarea muestra **Dar acceso**. Púlsalo, elige el archivo en la ventana de Google, vuelve a la tarea y pulsa **Guardar**. Hay que hacerlo una vez por archivo.

- En una hoja de cálculo: puede añadir valores a celdas de una pestaña, añadir filas debajo de la última o crear una pestaña. Muestra cada celda antes y después. Los valores se añaden como texto; las fórmulas se añaden como fórmulas solo si la tarea lo indica.
- En las diapositivas: puede sustituir el texto de una diapositiva, que se muestra antes y después, o crear una diapositiva con título y texto.
- Solo escribe en el archivo tal como lo has visto. Si alguien ha modificado entretanto esas celdas o diapositivas, no escribe nada y la tarea te lo indica.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint se mantienen tal como están.

Si el archivo es grande, indica en el chat a qué pestaña, celdas o diapositivas te refieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo indica. Un enlace de Google Drive funciona igual si lleva a un archivo de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento nuevo de Google Docs en una cuenta de Gmail que ya tenga la sesión iniciada y acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. En esa cuenta, **Documentos y archivos** muestra Google Docs. También puede modificar un documento que haya creado allí para una tarea.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat, si esa sesión de Google ya tiene acceso a Drive, Sheets o Slides. Nunca pide más permisos a Google ni modifica esos archivos. Si Google no lo permite, activa la API de Google Sheets o Slides en el proyecto de Google de esa sesión.

## Personas y proyectos

Cada documento que guarda también muestra a quién pertenece:

- En la página de la persona que lo creó o modificó por última vez, y en la página de su organización. Tu Machine lee esos nombres del propio archivo, nunca de la lista de personas con las que se comparte.
- En la página de un proyecto si sus mensajes enlazan el documento de Google Docs o si el título del documento coincide con el nombre del proyecto. Los archivos de Word solo se añaden a un proyecto si coincide el título.
- En la preparación de una tarea si trata de esas personas o de ese proyecto.

La página de cada registro los muestra en **Documentos**, por orden de edición, empezando por el más reciente. Cada uno se abre en Google Docs o Word.

Un documento Personal nunca aparece en una página de Trabajo ni llega a una tarea de Trabajo. Lo mismo ocurre con un documento de Trabajo en las páginas y tareas de Personal. Los documentos no aparecen en el Graph de tu equipo.

## Trabajo o personal

La categoría sigue la etiqueta Trabajo o Personal de su conexión, igual que el correo. Los documentos de Trabajo pueden aparecer en el Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los documentos personales nunca aparecen.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya importado se conserva. En una Machine alojada, **Desconectar ↗** abre la página de configuración, donde se guarda la sesión.

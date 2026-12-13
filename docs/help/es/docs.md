---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios registrados en tus archivos de Word de OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 21ac52a617660d7b
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word de OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta más abajo. Incluye:

- Comentarios y respuestas en tus archivos de Word, además de los comentarios que te mencionan.
- Cambios registrados en tus archivos de Word.
- El texto de los archivos de Word de tu propio OneDrive, que guarda como conocimiento (más abajo).

La primera sincronización abarca los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Un comentario que requiere tu atención se convierte en una tarea.

## Qué guarda

Tu Machine guarda el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word de tu propio OneDrive.
- De Google Docs: los documentos que has elegido para tu Machine y los que ha creado. No ve el resto de tu Drive.

Los mantiene actualizados: incorpora los cambios cuando el documento lleva unos 15 minutos sin modificarse. También incorpora documentos más antiguos, poco a poco, después de la primera sincronización.

Los encontrarás con la búsqueda. El trabajo de una tarea usa solo documentos de su propio espacio, Trabajo o Personal. Un documento nunca se convierte por sí solo en una tarea.

Si se elimina un documento, se mueve a la papelera, deja de compartirse contigo o se saca de tu OneDrive, tu Machine elimina su texto y sus comentarios.

No guarda los archivos de Word que otras personas comparten contigo, los documentos de unidades compartidas, las hojas de cálculo, las presentaciones ni los PDF. Tu Machine solo los lee cuando una tarea los necesita.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrarlos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine como correos de Microsoft. Conecta también [Outlook](microsoft.md) y mantén activados esos correos. Una tarea creada a partir de uno abre el correo, y el botón del correo abre el archivo. No verá los archivos compartidos ni las menciones que no vengan en un correo.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee solo ese documento y solo mientras trabaja en la tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos compartidos contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tienes que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni modifica un documento sin tu visto bueno.

Para que solo se use para hacer cosas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Así solo encuentra y lee los archivos que necesitan tus tareas, y crea otros nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento o modificar uno relacionado con una tarea:

- Crea un documento nuevo al momento si la tarea o una habilidad lo pide. Es privado y se guarda en tu propio OneDrive o Google Drive. La tarea muestra **Abrir el documento**. Compartirlo o enviar su enlace espera tu visto bueno.
- Prepara los cambios en un documento existente. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Si pides un cambio en el chat de la tarea, lo hace al momento.
- Solo escribe en el documento tal como lo has visto. Si alguien lo ha modificado entretanto, no escribe nada y la tarea te lo indica. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera un sí claro.
- Si Microsoft o Google rechazan la creación de un documento, la tarea explica el motivo y muestra **Revisar y crear** para intentarlo de nuevo.

Puede reemplazar y añadir texto, párrafos y encabezados. En Google Docs también puede dar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. En un Google Doc nuevo, añade ese espacio automáticamente. **Revisar cambios** muestra cada cambio.

Cuando escribe para la página de otra persona, como una entrada de su lista o artículo, primero lee las entradas que ya hay y adapta los encabezados, las secciones, la longitud y el tono. No puede crear tablas, y las imágenes, los cambios registrados y los campos se quedan como están.

El documento de una tarea de Trabajo se guarda en la cuenta de esa empresa, nunca en una cuenta personal. En tu propio ordenador, una cuenta de Google conectada para Gmail con acceso a Drive también puede recibir nuevos documentos de Google Docs. Si no hay ninguna cuenta adecuada, la tarea te indica qué conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, como en una respuesta con su enlace, la tarea sigue abierta y prepara ese paso para que des tu visto bueno.

La edición se incluye al conectar el servicio. Si una conexión antigua solo permite leer, muestra **Permitir cambios** en **Conexiones**. Pulsa el botón una vez y acepta.

## Qué permisos solicita

Microsoft te pide un solo visto bueno para leer y modificar tus archivos, incluidos los que se comparten contigo. Cada cambio sigue esperando tu visto bueno en la tarea correspondiente. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese visto bueno, Microsoft OneDrive muestra **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador, emparejado con tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos**, y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y modifique tus archivos.

Si Microsoft no permite la lectura, no se añade. Si pulsas **Permitir cambios** y Microsoft no los permite, te lo indica.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos**, y elige **Google Docs**. Google te pide permiso para ver y editar los documentos que le indiques y crear otros nuevos. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee un Google Doc enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada uno espera tu visto bueno, como se explica más arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el espacio de una tarea, lee y modifica un archivo a través de la conexión que pueda abrirlo y modificarlo.

Guarda el texto de los documentos que has elegido y de los que ha creado, como se explica más arriba. No busca en el resto de tu Drive. Solo ve los comentarios, los archivos compartidos y las sugerencias de los documentos que ha creado. Para ver más, necesitaría acceso a todo tu Drive, y no lo solicita.

## Google Sheets y Slides

Si Google Docs muestra **Permitir el acceso a Sheets y Slides** en **Conexiones**, púlsalo y permite el acceso a ambos. Google pide permiso para que tu Machine vea tus archivos de Sheets y Slides. No puede modificarlos.

Después, tu Machine también lee un archivo de Google Sheets o Slides enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- De una hoja de cálculo, primero la pestaña o las celdas enlazadas y después las demás pestañas, hasta 2.000 celdas. Las fórmulas aparecen como sus resultados. Solo lee las pestañas ocultas si se enlazan o se solicitan.
- De las presentaciones, el texto y las notas del orador, en orden. No lee imágenes ni gráficos.

### Editar Sheets y Slides

Una vez que tu Machine los ha leído, también puede modificar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat, igual que modifica un documento: solo prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo le permite modificar los archivos que elijas. La primera vez, la tarea muestra **Dar acceso**. Púlsalo, elige el archivo en la ventana de Google y vuelve para pulsar **Guardar**. Hay que hacerlo una vez por cada archivo.

- En una hoja de cálculo: valores nuevos para celdas de una pestaña, filas añadidas debajo de la última fila o una pestaña nueva. Cada celda muestra el antes y el después. Los valores se añaden como texto; una fórmula solo se añade como fórmula si la tarea lo indica.
- En una presentación: texto reemplazado en una diapositiva, con el antes y el después, o una diapositiva nueva con título y texto.
- Solo escribe en el archivo tal como lo has visto. Si alguien ha modificado entretanto esas celdas o diapositivas, no escribe nada y la tarea te lo indica.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint se quedan como están.

Si el archivo es grande, indica en el chat a qué pestaña, celdas o diapositivas te refieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo indica. Un enlace de Google Drive funciona igual si lleva a un archivo de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un Google Doc en una cuenta de Gmail que tenga la sesión iniciada y acceso a Drive. No lee tus otros documentos de Google ni sus comentarios. **Documentos y archivos** lo muestra como Google Docs en esa cuenta. También puede modificar un documento que haya creado allí para una tarea.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat si esa sesión de Google ya tiene acceso a Drive, Sheets o Slides. Nunca pide más permisos a Google ni los modifica allí. Si Google lo rechaza, activa la API de Google Sheets o Slides en el proyecto de Google de esa cuenta.

## Trabajo o personal

Sigue la etiqueta Trabajo o Personal de la conexión, igual que con el correo. Los documentos de Trabajo pueden llegar al Graph del equipo según tus [reglas para compartir](sharing-rules.md). Los personales nunca llegan.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya incorporado se queda. En una Machine alojada, **Desconectar ↗** abre la página de configuración, donde se conserva la sesión.

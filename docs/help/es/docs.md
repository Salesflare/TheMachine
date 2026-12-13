---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios controlados en tus archivos de Word de OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 295f031ff9bbe8dd
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word en OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta la sección de abajo. Incluye:

- Comentarios y respuestas en tus archivos de Word, y comentarios que te mencionan.
- Cambios controlados en tus archivos de Word.
- El texto de los archivos de Word de tu propio OneDrive, que guarda como información (más abajo).

La primera sincronización abarca los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Un comentario que requiere tu atención se convierte en una tarea.

## Qué guarda

Tu Machine guarda el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word, PDF y los archivos de texto, Markdown y CSV de tu propio OneDrive.
- De Google Docs: los documentos que eliges para tu Machine y los que crea. No ve el resto de tu Drive. Si tiene acceso a todo tu Drive, también puede acceder a tus Sheets (la primera pestaña) y Slides.

Los mantiene actualizados: incorpora los cambios cuando el documento lleva unos 15 minutos sin modificarse. Después de la primera sincronización, también incorpora documentos antiguos, de unos pocos en pocos.

Puedes encontrarlos con la búsqueda. Para trabajar en una tarea, solo se usan documentos de su área, Trabajo o Personal. Un documento nunca se convierte en una tarea por sí solo.

Si eliminas un documento, lo mueves a la papelera, dejas de compartirlo o lo sacas de tu OneDrive, el texto y los comentarios desaparecen de tu Machine.

No guarda archivos que otras personas comparten contigo en OneDrive, archivos de unidades compartidas, PDF escaneados ni otros tipos de archivos. Tu Machine solo los lee cuando los necesita para una tarea.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrar estos archivos en noviembre de 2026. A partir de entonces, las comparticiones y las menciones en archivos de otras personas solo llegarán a tu Machine por medio de los correos de Microsoft. Conecta también [Outlook](microsoft.md) y mantén esos correos. La tarea que se cree a partir de uno abrirá el correo y su botón abrirá el archivo. No se detectan las comparticiones ni las menciones que no vienen acompañadas de un correo.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lo lee, solo mientras trabaja en esa tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos que otras personas comparten contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tienes que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni modifica un documento sin tu visto bueno.

Para usarla solo para hacer cosas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Entonces solo encontrará y leerá los archivos que necesiten tus tareas, y creará otros nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento nuevo o modificar uno relacionado con una tarea:

- Crea un documento nuevo enseguida si la tarea o una habilidad lo pide. Es privado y se guarda en tu propio OneDrive o Google Drive. La tarea muestra **Abrir el documento**. Compartirlo o enviar su enlace espera a tu visto bueno.
- Los cambios en un documento existente solo se preparan. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Si pides un cambio en el chat de la tarea, lo hace enseguida.
- Solo escribe en el documento tal como lo viste. Si alguien lo ha modificado entretanto, no escribe nada y la tarea te lo indica. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera a que digas que sí claramente.
- Si Microsoft o Google no permite crear un documento, la tarea explica por qué y muestra **Revisar y crear** para volver a intentarlo.

Puede reemplazar y añadir texto, párrafos y encabezados. En Google Docs también puede dar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs ya incluyen ese espacio. **Revisar cambios** muestra cada cambio.

Cuando escribe en la página de otra persona, por ejemplo, una entrada en su lista o artículo, primero lee las entradas que ya hay y sigue sus encabezados, secciones, extensión y tono. No puede crear tablas, y las imágenes, los cambios controlados y los campos se mantienen tal como están.

Los documentos de las tareas de Trabajo se guardan en la cuenta de esa empresa, nunca en una cuenta personal. En tu propio ordenador, también puede crear documentos nuevos de Google Docs con una cuenta de Google conectada para Gmail que tenga acceso a Drive. Si ninguna cuenta sirve, la tarea te indica qué conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si hay que responder con su enlace, la tarea permanece abierta y prepara ese paso para que des tu visto bueno.

La edición está disponible al conectar la cuenta. Una conexión antigua que solo permite leer muestra **Permitir cambios** en **Conexiones**. Pulsa esa opción una vez y acepta.

## Qué permisos pide

Microsoft te pide un solo visto bueno: permiso para leer y modificar tus archivos, incluidos los que comparten contigo. Cada cambio sigue esperando tu visto bueno en la tarea correspondiente. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese permiso, Microsoft OneDrive mostrará **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador, si está vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos**, y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y modifique tus archivos.

Si Microsoft no permite la lectura, no se añadirá. Si pulsas **Permitir cambios** y Microsoft no permite las modificaciones, te lo indicará.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos**, y elige **Google Docs**. Google te pide permiso para ver y modificar los documentos que le indiques y crear otros nuevos. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Entonces, tu Machine:

- Lee un documento de Google Docs enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara los cambios en ese documento. Cada cambio espera tu visto bueno, como se explica arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, lee y modifica un archivo mediante una conexión que pueda abrirlo y modificarlo.

Guarda el texto de los documentos que eliges para ella y de los que crea, como se explica arriba. No busca en el resto de tu Drive. Solo ve los comentarios, las comparticiones y las sugerencias de los documentos que ha creado. Para acceder a más, necesitaría acceso a todo tu Drive, algo que no pide.

## Google Sheets y Slides

Si Google Docs muestra **Permitir el acceso a Sheets y Slides** en **Conexiones**, pulsa esa opción y permite el acceso a ambos. Google te pide permiso para que tu Machine vea tus archivos de Sheets y Slides. No puede modificarlos.

Entonces, tu Machine también lee un archivo de Google Sheets o Slides enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- De una hoja de cálculo, primero la pestaña o las celdas enlazadas y luego las demás pestañas, hasta un máximo de 2.000 celdas. Las fórmulas aparecen como sus valores. Las pestañas ocultas solo se leen si se enlazan o se solicitan.
- De las diapositivas, el texto y las notas del orador, en orden. No lee imágenes ni gráficos.

### Editar Sheets y Slides

Una vez que tu Machine los ha leído, también puede modificar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat, igual que modifica un documento: solo prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo permite modificar los archivos que eliges. La primera vez, la tarea muestra **Dar acceso**. Pulsa esa opción, elige el archivo en la ventana de Google, vuelve y pulsa **Guardar**. Hay que hacerlo una vez por archivo.

- En una hoja de cálculo: valores nuevos en las celdas de una pestaña, filas añadidas debajo de la última fila o una pestaña nueva. Cada celda muestra el antes y el después. Los valores se añaden como texto; las fórmulas se añaden como fórmulas solo si la tarea lo indica.
- En las diapositivas: texto reemplazado en una diapositiva, con el antes y el después, o una diapositiva nueva con título y texto.
- Solo escribe en el archivo tal como lo viste. Si alguien ha modificado entretanto esas celdas o diapositivas, no escribe nada y la tarea te lo indica.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint se mantienen tal como están.

Si el archivo es grande, indica en el chat a qué pestaña, celdas o diapositivas te refieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo indica. Un enlace de Google Drive funciona igual si lleva a un archivo de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento nuevo de Google Docs en una cuenta de Gmail que tenga la sesión iniciada y acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. **Documentos y archivos** lo muestra como Google Docs, con esa cuenta. También puede modificar allí un documento que haya creado para una tarea.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat, si esa sesión de Google ya tiene acceso a Drive, Sheets o Slides. Nunca pide más permisos a Google ni los modifica allí. Si Google no lo permite, activa la API de Google Sheets o Slides en el proyecto de Google de esa misma sesión.

## Personas y proyectos

Cada documento que guarda también muestra a quién pertenece:

- En la página de la persona propietaria del documento o que lo editó por última vez, y en la página de su organización. Tu Machine lee esos nombres del propio archivo, nunca de quién lo comparte contigo.
- En la página de un proyecto, si sus mensajes enlazan el documento de Google Docs o si el título del documento coincide con el nombre del proyecto. Los archivos de Word solo se añaden a un proyecto si el título coincide.
- En la preparación de una tarea, si trata de esas personas o de ese proyecto.

La página de cada ficha los muestra en **Documentos**, con la edición más reciente primero. Cada documento se abre en Google Docs o Word.

Un documento Personal nunca aparece en una página de Trabajo ni llega a una tarea de Trabajo. Lo mismo ocurre con un documento de Trabajo en una página o tarea Personal. Los documentos no aparecen en el Graph de tu equipo.

## Trabajo o personal

Sigue la etiqueta Trabajo o Personal de su conexión, como el correo. Los documentos de Trabajo pueden llegar al Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los personales nunca aparecen allí.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya incorporado se conserva. En una Machine alojada, **Desconectar ↗** abre la página de configuración, donde se guarda la sesión.

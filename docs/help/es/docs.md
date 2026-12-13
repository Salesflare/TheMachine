---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios registrados en tus archivos de Word en OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: f737759347b1c7d6
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word en OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta la sección de abajo. Importa lo siguiente:

- Comentarios y respuestas en tus archivos de Word, y comentarios que te mencionan.
- Cambios registrados en tus archivos de Word.
- El texto de los archivos de Word de tu propio OneDrive, que guarda como información de referencia (más abajo).

La primera sincronización abarca los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Los comentarios que requieren tu atención se convierten en tareas.

## Qué guarda

Tu Machine guarda el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word de tu propio OneDrive.
- De Google Docs: los documentos que elegiste para tu Machine y los que creó. No ve el resto de tu Drive.

Los mantiene actualizados: importa un cambio cuando el documento lleva unos 15 minutos sin cambios. Después de la primera sincronización, también importa documentos más antiguos, de unos pocos en unos pocos.

Puedes encontrarlos en Búsqueda. Al trabajar en una tarea, solo usa documentos de su propia área, Trabajo o Personal. Un documento nunca se convierte en una tarea por sí solo.

Si se elimina un documento, se mueve a la papelera, deja de compartirse contigo o sale de tu OneDrive, tu Machine elimina su texto y sus comentarios.

No guarda los archivos de Word que otras personas comparten contigo, los documentos de unidades compartidas, Sheets, Slides ni los archivos PDF. Tu Machine solo los lee cuando los necesita para una tarea.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrarlos en noviembre de 2026. A partir de entonces, los archivos compartidos contigo y las menciones en archivos de otras personas solo llegarán a tu Machine en los correos de Microsoft. Conecta también [Outlook](microsoft.md) y no desactives esos correos. Las tareas que se creen a partir de esos mensajes abrirán el correo y tendrán un botón para abrir el archivo. No verá los archivos compartidos ni las menciones si no generan un correo.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee ese documento, solo mientras trabaja en esa tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos compartidos contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tendrás que copiar el borrador en Word.

Nunca acepta sugerencias, resuelve comentarios, comparte archivos ni modifica documentos sin tu visto bueno.

Para usarla solo para hacer tareas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Entonces solo buscará y leerá los archivos que necesiten tus tareas y creará otros nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento o modificar uno relacionado con una tarea:

- Puede crear un documento en el momento si la tarea o una habilidad lo pide. Será privado y estará en tu propio OneDrive o Google Drive. La tarea mostrará **Abrir el documento**. Compartirlo o enviar su enlace esperará tu visto bueno.
- Solo prepara los cambios en los documentos existentes. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Si pides un cambio en el chat de la tarea, lo hará en el momento.
- Solo escribe en el documento tal como lo vio. Si alguien lo ha modificado entretanto, no escribirá nada y la tarea te lo dirá. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera un sí claro.
- Si Microsoft o Google no permiten crear un documento, la tarea te explica el motivo y muestra **Revisar y crear** para intentarlo de nuevo.

Puede reemplazar texto y añadir texto, párrafos y encabezados. En Google Docs también puede dar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs llevan ese espacio de forma automática. **Revisar cambios** muestra cada cambio.

Cuando escribe en la página de otra persona, por ejemplo, en una entrada de su lista o artículo, primero lee las entradas que ya hay y adapta sus encabezados, secciones, extensión y tono. No puede crear tablas, y deja las imágenes, los cambios registrados y los campos tal como están.

Los documentos de las tareas de Trabajo van a la cuenta de esa empresa, nunca a una cuenta personal. En tu propio ordenador, también puede crear documentos de Google Docs en una cuenta de Google conectada para Gmail que ya tenga acceso a Drive. Si no hay ninguna cuenta adecuada, la tarea te dirá qué conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si hay que enviar una respuesta con su enlace, la tarea seguirá abierta y preparará ese paso para que des tu visto bueno.

La edición se incluye al conectar la cuenta. Si una conexión anterior solo permite leer, verás **Permitir cambios** en **Conexiones**. Pulsa esa opción una vez y acepta.

## Qué permisos solicita

Microsoft te pide un único visto bueno para leer y modificar tus archivos, incluidos los que se comparten contigo. Cada cambio sigue esperando tu visto bueno en la tarea correspondiente. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese visto bueno, Microsoft OneDrive mostrará **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos**, y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y modifique tus archivos.

Si Microsoft no permite la lectura, no se añadirá. Si pulsas **Permitir cambios** y Microsoft no permite modificarlos, te lo indicará.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos**, y elige **Google Docs**. Google te pedirá permiso para ver y modificar los documentos que indiques y crear otros. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee un documento de Google Docs enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada uno espera tu visto bueno, como se explica más arriba.
- Crea documentos privados nuevos en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, lee y modifica un archivo mediante una conexión que pueda abrirlo y modificarlo.

Guarda el texto de los documentos que elegiste para ella y de los que creó, como se explica más arriba. No busca en el resto de tu Drive. Solo ve los comentarios, archivos compartidos y sugerencias de los documentos que creó. Para acceder a más contenido necesitaría acceso a todo tu Drive, pero no lo solicita.

## Google Sheets y Slides

Si Google Docs muestra **Permitir el acceso a Sheets y Slides** en **Conexiones**, pulsa esa opción y permite el acceso a ambos. Google te pedirá permiso para que tu Machine vea tus archivos de Sheets y Slides. No puede modificarlos.

Después, tu Machine también lee un archivo de Google Sheets o Slides enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- De una hoja de cálculo, primero la pestaña o las celdas enlazadas y luego las demás pestañas, hasta 2.000 celdas. Las fórmulas aparecen como sus valores. Solo lee las pestañas ocultas si se enlazan o se solicitan.
- De las presentaciones, el texto y las notas del orador, en orden. No lee imágenes ni gráficos.

### Editar Sheets y Slides

Cuando tu Machine ya los ha leído, también puede modificar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat, igual que modifica un documento: solo prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo permite modificar los archivos que elijas. La primera vez, la tarea muestra **Dar acceso**. Pulsa esa opción, elige el archivo en la ventana de Google y vuelve para pulsar **Guardar**. Hay que hacerlo una vez por archivo.

- En una hoja de cálculo: añade valores a celdas de una pestaña, filas debajo de la última fila o una pestaña nueva. Cada celda muestra el antes y el después. Los valores se añaden como texto; solo se añade una fórmula como tal si la tarea lo indica.
- En una presentación: reemplaza texto en una diapositiva, que muestra el antes y el después, o crea una diapositiva nueva con título y texto.
- Solo escribe en el archivo tal como lo vio. Si alguien ha modificado esas celdas o diapositivas entretanto, no escribirá nada y la tarea te lo dirá.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint se quedan tal como están.

Si el archivo es grande, indica en el chat a qué pestaña, celdas o diapositivas te refieres. Si el archivo es privado de otra persona, se ha eliminado o es de Excel o PowerPoint, la tarea te lo dirá. Un enlace de Google Drive funciona igual si lleva a un documento de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento de Google Docs en una cuenta de Gmail que tenga la sesión iniciada y acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. En esa cuenta, **Documentos y archivos** lo muestra como Google Docs. También puede modificar allí un documento que haya creado para una tarea.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat, si esa cuenta de Google ya tiene acceso a Drive, Sheets o Slides. Nunca solicita más permisos a Google ni modifica esos archivos. Si Google lo rechaza, activa la API de Google Sheets o Slides en el propio proyecto de Google de esa cuenta.

## Personas y proyectos

Cada documento que guarda también muestra a quién pertenece:

- En la página de la persona que lo posee o lo modificó por última vez, y en la página de su organización. Tu Machine obtiene esos nombres del propio archivo, nunca de las personas con quienes se comparte.
- En la página de un proyecto, si sus mensajes enlazan el documento de Google Docs o si el título del documento es el nombre del proyecto. Los archivos de Word solo se añaden a un proyecto por el título.
- En la preparación de una tarea, si trata sobre esas personas o ese proyecto.

La página de cada registro los muestra en **Documentos**, con la edición más reciente primero. Cada uno se abre en Google Docs o Word.

Un documento Personal nunca aparece en una página de Trabajo ni llega a una tarea de Trabajo. Lo mismo ocurre con los documentos de Trabajo en las páginas o tareas Personales. Los documentos no aparecen en el Graph de tu equipo.

## Trabajo o personal

Sigue la etiqueta Trabajo o Personal de su conexión, como el correo. Los documentos de Trabajo pueden llegar al Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los documentos Personales nunca llegan.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya importado se conservará. En una Machine alojada, **Desconectar ↗** abre la página de configuración, donde se guarda la sesión.

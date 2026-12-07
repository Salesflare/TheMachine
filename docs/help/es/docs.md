---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios registrados en tus archivos de Word en OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: cf10ef848664125c
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word en OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta más abajo. Incluye:

- Comentarios y respuestas en tus archivos de Word, y comentarios en los que te mencionan.
- Cambios registrados en tus archivos de Word.

La primera sincronización incluye los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Un comentario que requiere tu atención se convierte en una tarea.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrarlos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine en los correos de Microsoft. Conecta también [Outlook](microsoft.md) y mantén esos correos activados. Una tarea creada a partir de uno de esos correos lo abre, y su botón abre el archivo. No detecta los archivos compartidos ni las menciones que no vengan acompañados de un correo.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee ese documento mientras trabaja en esa tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos que hayan compartido contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tendrás que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni cambia un documento sin tu visto bueno.

Para que solo se use para hacer cosas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Entonces solo encontrará y leerá los archivos que necesiten tus tareas, y creará archivos nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento nuevo o cambiar un documento relacionado con una tarea:

- Puede crear un documento nuevo al momento si la tarea o una habilidad lo pide. Será privado y estará en tu propio OneDrive o Google Drive. La tarea mostrará **Abrir el documento**. Compartirlo o enviar su enlace esperará a que des tu visto bueno.
- Los cambios en un documento existente solo los prepara. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Si pides un cambio en el chat de la tarea, lo hará al momento.
- Solo escribe en el documento tal como lo viste. Si alguien lo ha cambiado mientras tanto, no escribirá nada y la tarea te lo dirá. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera a que respondas claramente que sí.
- Si Microsoft o Google no permite crear un documento nuevo, la tarea te dirá por qué y mostrará **Revisar y crear** para que lo intentes de nuevo.

Puede reemplazar y añadir texto, párrafos y encabezados. En Google Docs también puede aplicar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Un documento nuevo de Google Docs incluye ese espacio automáticamente. **Revisar cambios** muestra cada cambio.

Cuando escribe texto en una página de otra persona, como una entrada en su lista o artículo, primero lee las entradas que ya hay y adapta los encabezados, las secciones, la extensión y el tono. No puede crear tablas, y las imágenes, los cambios registrados y los campos se quedan como están.

El documento de una tarea de Trabajo se guarda en la cuenta de esa empresa, nunca en una cuenta personal. En tu propio ordenador, una cuenta de Google conectada para Gmail con acceso a Drive también puede recibir documentos nuevos de Google Docs. Si no hay ninguna cuenta adecuada, la tarea te dirá qué conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, una respuesta con su enlace, la tarea seguirá abierta y preparará ese paso para que des tu visto bueno.

La edición se incluye al conectar. Si una conexión anterior solo permite leer, en **Conexiones** aparecerá **Permitir cambios**. Púlsalo una vez y acepta.

## Qué permisos solicita

Microsoft te pide un único visto bueno para leer y cambiar tus archivos, incluidos los que se han compartido contigo. Cada cambio sigue esperando tu visto bueno en la tarea correspondiente. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese visto bueno, Microsoft OneDrive mostrará **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador, vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos** y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y edite tus archivos.

Si Microsoft no permite la lectura, no se añadirá. Si pulsas **Permitir cambios** y Microsoft no permite editar, te lo indicará.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos** y elige **Google Docs**. Google te pedirá permiso para ver y editar los documentos que le indiques, y para crear otros nuevos. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee un documento de Google Docs enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada uno espera tu visto bueno, como se indica más arriba.
- Crea documentos privados nuevos en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, lee y cambia un archivo mediante una conexión que pueda abrirlo y modificarlo.

No busca en tu Drive. Solo ve los comentarios, archivos compartidos y sugerencias de los documentos que ha creado. Para ver más, necesitaría acceso a todo tu Drive, algo que no solicita.

## Google Sheets y Slides

Si en **Conexiones**, Google Docs muestra **Permitir el acceso a Sheets y Slides**, pulsa esa opción y permite el acceso a ambos. Google te pedirá permiso para que tu Machine vea tus archivos de Sheets y Slides. No puede cambiarlos.

Después, tu Machine también lee un archivo de Google Sheets o Slides enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- De una hoja de cálculo, lee primero la pestaña o las celdas enlazadas y luego las demás pestañas, hasta un máximo de 2.000 celdas. Las fórmulas aparecen como su valor. Solo lee las pestañas ocultas si se enlazan o se solicitan.
- De las presentaciones, lee el texto y las notas del orador en orden. No lee las imágenes ni los gráficos.

### Editar Sheets y Slides

Una vez que tu Machine los lee, también puede cambiar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat, igual que cambia un documento: solo prepara los cambios, **Revisar cambios** los muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo le permite cambiar los archivos que selecciones. La primera vez, la tarea mostrará **Dar acceso**. Púlsalo, elige el archivo en la ventana de Google y vuelve para pulsar **Guardar**. Hay que hacerlo una vez por archivo.

- En una hoja de cálculo: añade valores nuevos a celdas de una pestaña, añade filas al final o crea una pestaña nueva. Cada celda muestra el antes y el después. Los valores se añaden como texto; las fórmulas solo se añaden como fórmulas si la tarea lo indica.
- En una presentación: reemplaza texto en una diapositiva, mostrando el antes y el después, o crea una diapositiva nueva con un título y texto.
- Solo escribe en el archivo tal como lo viste. Si alguien ha cambiado esas celdas o las diapositivas mientras tanto, no escribirá nada y la tarea te lo dirá.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint se quedan como están.

Si el archivo es grande, indica en el chat qué pestaña, celdas o diapositivas quieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo dirá. Un enlace de Google Drive funciona igual si lleva a un archivo de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento nuevo de Google Docs en una cuenta de Gmail que tenga la sesión iniciada y ya disponga de acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. En **Documentos y archivos** aparecerá como Google Docs, en esa cuenta. También puede cambiar allí un documento que haya creado para una tarea.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat, si esa sesión de Google ya tiene acceso a Drive, Sheets o Slides. Nunca solicita más permisos a Google ni los cambia allí. Si Google lo deniega, activa la API de Google Sheets o Slides en el proyecto de Google de esa sesión.

## Trabajo o personal

Sigue la etiqueta Trabajo o Personal de su conexión, igual que con el correo. Los documentos de Trabajo pueden llegar al Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los personales nunca llegan.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya importado se conservará. En una Machine alojada, **Desconectar ↗** abre la página de configuración, donde se guarda la sesión.

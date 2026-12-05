---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios registrados en tus archivos de Word en OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 2b9015c35aff0818
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word en OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta más abajo. Incluye:

- Comentarios y respuestas en tus archivos de Word, además de los comentarios que te mencionan.
- Cambios registrados en tus archivos de Word.

La primera sincronización abarca los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Si un comentario requiere tu atención, se convierte en una tarea.

## Archivos que comparten contigo

Microsoft dejará de mostrarlos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine en los correos de Microsoft. Conecta también [Outlook](microsoft.md) y mantén esos correos activados. Una tarea creada a partir de uno de ellos abre el correo y su botón abre el archivo. No se detectan los archivos compartidos ni las menciones que no lleguen por correo.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee ese documento, solo mientras trabaja en esa tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos que hayan compartido contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tendrás que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni modifica un documento sin tu visto bueno.

Para usarla solo para hacer cosas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Así solo encuentra y lee los archivos que necesitan tus tareas, y crea otros nuevos.

## Crear y editar documentos

Tu Machine puede escribir un documento nuevo o modificar uno relacionado con una tarea:

- Crea un documento nuevo al momento si la tarea o una habilidad lo pide. Es privado y se guarda en tu OneDrive o Google Drive. La tarea muestra **Abrir el documento**. Compartirlo o enviar su enlace espera tu visto bueno.
- Los cambios en un documento existente solo se preparan. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Si pides un cambio en el chat de la tarea, lo hace al momento.
- Solo escribe en el documento tal como lo viste. Si alguien lo ha cambiado mientras tanto, no se escribe nada y la tarea te lo indica. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera un sí claro.
- Si Microsoft o Google no permiten crear un documento, la tarea te explica por qué y muestra **Revisar y crear** para volver a intentarlo.

Puede reemplazar y añadir texto, párrafos y encabezados. En Google Docs también puede aplicar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas o numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs ya incluyen ese espacio. **Revisar cambios** muestra cada cambio.

Cuando escribe texto para la página de otra persona, por ejemplo, una entrada en su lista o artículo, primero lee las entradas que ya hay y sigue sus encabezados, secciones, extensión y tono. No puede crear tablas, y las imágenes, los cambios registrados y los campos se mantienen tal como están.

El documento de una tarea de trabajo se guarda en la cuenta de esa empresa, nunca en una cuenta personal. En tu propio ordenador, una cuenta de Google conectada para Gmail con acceso a Drive también puede guardar documentos nuevos de Google Docs. Si no hay ninguna cuenta adecuada, la tarea te indica qué conectar para las tareas de trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si hay que responder con su enlace, la tarea sigue abierta y prepara ese paso para que des tu visto bueno.

La edición se incluye al conectar el servicio. Si una conexión anterior solo permite leer, verás **Permitir cambios** en **Conexiones**. Púlsalo una vez y acepta.

## Qué permisos solicita

Microsoft te pide un único visto bueno para leer y modificar tus archivos, incluidos los que han compartido contigo. Cada cambio sigue esperando tu visto bueno en su tarea. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese permiso, Microsoft OneDrive mostrará **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos** y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y edite tus archivos.

Si Microsoft no permite la lectura, no se añade el servicio. Si pulsas **Permitir cambios** y Microsoft no permite editar, te lo indicará.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos** y elige **Google Docs**. Google te pide permiso para ver y editar los documentos que le indiques y crear otros nuevos. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee un documento de Google Docs enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada cambio espera tu visto bueno, como se explica arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, lee y modifica un archivo con una conexión que pueda abrirlo y modificarlo.

No busca en tu Drive. Solo ve los comentarios, archivos compartidos y sugerencias de los documentos que ha creado. Para acceder a más contenido necesitaría acceso a todo tu Drive, algo que no solicita.

## Google Sheets y Slides

Si Google Docs muestra **Permitir el acceso a Sheets y Slides** en **Conexiones**, púlsalo y permite el acceso a ambos servicios. Google te pide permiso para que tu Machine vea tus archivos de Sheets y Slides. No puede modificarlos.

Después, tu Machine también lee un archivo de Google Sheets o Slides enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- En una hoja de cálculo, primero lee la pestaña o las celdas enlazadas y luego las demás pestañas, hasta 2,000 celdas. Las fórmulas aparecen como sus valores. Solo lee las pestañas ocultas si se enlazan o se le pide que lo haga.
- En Presentaciones, lee el texto y las notas del orador en orden. No lee imágenes ni gráficos.

### Editar Sheets y Slides

Cuando tu Machine pueda leerlos, Google Docs también puede mostrar **Permitir editar Sheets y Slides**. Púlsalo y permite el acceso a ambos. Así tu Machine puede modificar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat, igual que modifica un documento: solo prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

- En una hoja de cálculo: añade valores a celdas de una pestaña, agrega filas debajo de la última fila o crea una pestaña nueva. Verás cada celda antes y después. Los valores se añaden como texto; solo se añade una fórmula como fórmula si la tarea lo indica.
- En Presentaciones: reemplaza el texto de una diapositiva y muestra el antes y el después, o crea una diapositiva nueva con título y texto.
- Solo escribe en el archivo tal como lo viste. Si alguien ha cambiado esas celdas o diapositivas mientras tanto, no se escribe nada y la tarea te lo indica.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint se mantienen tal como están.

Si el archivo es grande, indica en el chat qué pestaña, celdas o diapositivas quieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo indica. Un enlace de Google Drive funciona igual si lleva a un archivo de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento de Google Docs en una cuenta de Gmail que tenga la sesión iniciada y ya tenga acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. **Documentos y archivos** muestra Google Docs con esa cuenta. También puede modificar allí un documento que haya creado para una tarea.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat, si esa cuenta de Google ya tiene acceso a Drive, Sheets o Slides. Nunca pide más permisos a Google ni modifica esos archivos. Si Google no lo permite, activa la API de Google Sheets o Slides en el proyecto de Google de esa cuenta.

## Trabajo o personal

Sigue la etiqueta Trabajo o Personal de su conexión, igual que el correo. Los documentos de trabajo pueden aparecer en el Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los personales nunca aparecen allí.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya incorporado se queda. En una Machine alojada, **Desconectar ↗** abre la página de configuración donde se guarda la sesión iniciada.

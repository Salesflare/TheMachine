---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios registrados en tus archivos de Word en OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 0ecdab9852476639
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word en OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta más abajo. Trae:

- Comentarios y respuestas en tus archivos de Word, y comentarios que te mencionan.
- Cambios registrados en tus archivos de Word.

La primera sincronización incluye los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Un comentario que requiere tu atención se convierte en una tarea.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrarlos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine en los correos de Microsoft. Conecta también [Outlook](microsoft.md) y mantén esos correos activados. Una tarea creada a partir de uno de ellos abre el correo y su botón abre el archivo. No se detectan los archivos compartidos ni las menciones que no vayan acompañados de un correo.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee ese documento mientras trabaja en la tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos compartidos contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tienes que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni cambia un documento sin tu visto bueno.

Para usarla solo para hacer cosas, desactiva **Trae señales** en **Detalles**. Entonces solo encuentra y lee los archivos que necesitan tus tareas, y crea archivos nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento o cambiar uno relacionado con una tarea:

- Crea un documento nuevo de inmediato cuando la tarea o una habilidad lo pide. Es privado y se guarda en tu propio OneDrive o Google Drive. La tarea muestra **Abrir el documento**. Compartirlo o enviar su enlace espera tu visto bueno.
- Prepara los cambios en un documento existente. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Si pides un cambio en el chat de la tarea, lo hace de inmediato.
- Solo escribe en el documento tal como lo viste. Si alguien lo ha cambiado mientras tanto, no escribe nada y la tarea te lo indica. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera un sí claro.
- Si Microsoft o Google rechaza un documento nuevo, la tarea explica el motivo y muestra **Revisar y crear** para volver a intentarlo.

Puede reemplazar y añadir texto, párrafos y encabezados. En Google Docs también puede aplicar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs incluyen ese espacio automáticamente. **Revisar cambios** muestra cada cambio.

Cuando escribe en la página de otra persona, por ejemplo, una entrada en su lista o artículo, primero lee las entradas existentes y respeta sus encabezados, secciones, extensión y tono. No puede crear tablas, y las imágenes, los cambios registrados y los campos se quedan como están.

El documento de una tarea de trabajo se guarda en la cuenta de esa empresa, nunca en una cuenta personal. En tu propio ordenador, una cuenta de Google conectada para Gmail que ya tenga acceso a Drive también puede recibir documentos nuevos de Google Docs. Si no hay ninguna cuenta adecuada, la tarea te indica qué conectar para el trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si tienes que enviar una respuesta con su enlace, la tarea sigue abierta y prepara ese paso para que des tu visto bueno.

La edición se incluye al conectar la cuenta. Si una conexión antigua solo permite leer, aparece **Permitir cambios** en **Conexiones**. Púlsalo una vez y acepta.

## Qué permisos solicita

Microsoft te pide un solo visto bueno: leer y cambiar tus archivos, incluidos los que se comparten contigo. Cada cambio sigue esperando tu visto bueno en la tarea. Tus permisos de correo y calendario no cambian.

Si más adelante retiras ese visto bueno, Microsoft OneDrive muestra **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos** y selecciona **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y edite tus archivos.

Si Microsoft no permite la lectura, no se añade la conexión. Si pulsas **Permitir cambios** y Microsoft no permite editar, te lo indica.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos** y selecciona **Google Docs**. Google te pide permiso para ver y editar los documentos que indiques y crear otros. No hace falta conectar Gmail y tus permisos de Gmail no cambian.

Entonces tu Machine:

- Lee un documento de Google Docs enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada cambio espera tu visto bueno, como se explica más arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el ámbito de una tarea, lee y modifica un archivo mediante una conexión que pueda abrirlo y modificarlo.

No busca en tu Drive. Solo ve los comentarios, los archivos compartidos y las sugerencias de los documentos que ha creado. Para ver más, necesitaría acceso a todo tu Drive, y no lo solicita.

## Google Sheets y Slides

Si en **Conexiones**, Google Docs muestra **Permitir el acceso a Sheets y Slides**, púlsalo y permite ambos. Google te pide permiso para que tu Machine pueda ver tus archivos de Sheets y Slides. No puede modificarlos.

Entonces tu Machine también lee un archivo de Google Sheets o Slides enlazado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- De una hoja de cálculo, primero lee la pestaña o las celdas enlazadas y luego las demás pestañas, hasta un máximo de 2,000 celdas. Las fórmulas aparecen como sus valores. Solo lee las pestañas ocultas si se enlazan o se piden.
- De las presentaciones, lee el texto y las notas del orador en orden. No lee imágenes ni gráficos.

### Editar Sheets y Slides

Cuando tu Machine ya puede leerlos, Google Docs también puede mostrar **Permitir editar Sheets y Slides**. Púlsalo y permite ambos permisos. Entonces tu Machine puede cambiar un archivo de Sheets o Slides enlazado en una tarea o pegado en su chat, igual que cambia un documento: solo prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

- En una hoja de cálculo: añade valores para celdas de una pestaña, filas al final de la tabla o una pestaña nueva. Cada celda muestra el antes y el después. Los valores se añaden como texto; solo añade una fórmula como fórmula si la tarea lo indica.
- En una presentación: reemplaza texto en una diapositiva, mostrando el antes y el después, o crea una diapositiva con título y texto.
- Solo escribe en el archivo tal como lo viste. Si alguien ha cambiado esas celdas o diapositivas mientras tanto, no escribe nada y la tarea te lo indica.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint se quedan como están.

Si el archivo es grande, indica en el chat a qué pestaña, celdas o diapositivas te refieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo indica. Un enlace de Google Drive funciona igual si lleva a un archivo de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento nuevo de Google Docs en una cuenta de Gmail que tenga la sesión iniciada y ya tenga acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. **Documentos y archivos** muestra esa conexión como Google Docs, en esa cuenta. También puede cambiar un documento que haya creado allí para una tarea.

También lee un archivo de Google Sheets o Slides enlazado en una tarea o pegado en su chat si esa sesión de Google ya tiene acceso a Drive, Sheets o Slides. Nunca pide más permisos a Google ni los modifica desde allí. Si Google no lo permite, activa la API de Google Sheets o Slides en el proyecto de Google de esa cuenta.

## Trabajo o uso personal

Sigue la etiqueta Trabajo o Personal de su conexión, igual que con el correo. Los documentos de trabajo pueden llegar al Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los personales nunca llegan.

## Desconectarlo

Abre **Conexiones**, selecciona Microsoft OneDrive o Google Docs y pulsa **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya añadido se queda. En una Machine alojada, **Desconectar ↗** abre tu página de configuración, donde se guarda la sesión.

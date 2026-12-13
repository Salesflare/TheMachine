---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios registrados en tus archivos de Word en OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 4d804b8bc6d22791
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word en OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta la sección de abajo. Importa:

- Comentarios y respuestas en tus archivos de Word, y los comentarios en los que te mencionan.
- Los cambios registrados en tus archivos de Word.
- El texto de los archivos de Word de tu propio OneDrive, que guarda como información de referencia (más abajo).

La primera sincronización incluye los últimos 7 días. Cada elemento se vincula con las personas y los proyectos de tu [Graph](graph.md). Un comentario que requiere tu atención se convierte en una tarea.

## Qué guarda

Tu Machine guarda el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word, PDF y texto, Markdown y CSV de tu propio OneDrive.
- De Google Docs: los documentos que has elegido para tu Machine y los que ha creado. No ve el resto de tu Drive. Si tiene acceso a todo tu Drive, también puede acceder a tus Sheets (la primera pestaña) y Slides.

Los mantiene al día: los cambios se importan cuando el documento lleva unos 15 minutos sin cambios. También importa documentos anteriores, poco a poco, después de la primera sincronización.

Guarda los documentos largos completos, divididos en partes, y sabe dónde está cada parte: en qué encabezado, página de un PDF o celdas de una hoja. Las consultas, el trabajo de una tarea y las IA conectadas con **Mensajes** activado reciben la parte que responde, no solo el principio.

Puedes encontrarlos con la búsqueda. El trabajo de una tarea solo usa documentos de su propia área, Trabajo o Personal. Un documento nunca se convierte en una tarea por sí solo.

Si se elimina un documento, se mueve a la papelera, deja de compartirse contigo o se saca de tu OneDrive, el texto y los comentarios desaparecen de tu Machine.

No guarda los archivos que otras personas comparten contigo en OneDrive, los archivos de unidades compartidas, los PDF escaneados ni otros tipos de archivos. Tu Machine solo los lee cuando una tarea los necesita.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrarlos en noviembre de 2026. A partir de entonces, los archivos compartidos y las menciones en archivos de otras personas solo llegarán a tu Machine como correos de Microsoft. Conecta también [Outlook](microsoft.md) y mantén esos correos activados. Una tarea creada a partir de uno abrirá el correo y su botón abrirá el archivo. No verá los archivos compartidos ni las menciones que no vengan acompañados de un correo.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lee ese documento, solo mientras trabaja en la tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos que hayan compartido contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tendrás que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni modifica un documento sin tu visto bueno.

Para usarlo solo para hacer cosas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Así solo encontrará y leerá los archivos que necesiten tus tareas y creará otros nuevos.

## Crear y editar documentos

Tu Machine puede escribir un documento nuevo o modificar uno relacionado con una tarea:

- Puede crear un documento nuevo al momento si la tarea o una habilidad lo pide. Será privado y estará en tu propio OneDrive o Google Drive. La tarea mostrará **Abrir el documento**. Compartirlo o enviar su enlace esperará a que des tu visto bueno.
- Los cambios en un documento existente se preparan primero. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Si pides un cambio en el chat de la tarea, lo hará al momento.
- Solo escribe en el documento tal como lo has visto. Si alguien lo ha cambiado entretanto, no escribirá nada y la tarea te lo indicará. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera un sí claro.
- Si Microsoft o Google no permite crear un documento, la tarea te explica por qué y muestra **Revisar y crear** para que puedas volver a intentarlo.

Puede reemplazar y añadir texto, párrafos y encabezados. En Google Docs también puede aplicar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs incluyen ese espacio automáticamente. **Revisar cambios** muestra cada cambio.

Cuando escribe en la página de otra persona, por ejemplo, en una entrada de su lista o artículo, primero lee las entradas que ya hay y se adapta a sus encabezados, secciones, extensión y tono. No puede crear tablas, y las imágenes, los cambios registrados y los campos no se modifican.

Los documentos de las tareas de Trabajo se guardan en la cuenta de esa empresa, nunca en una cuenta personal. En tu propio ordenador, una cuenta de Google conectada para Gmail con acceso a Drive también puede crear documentos de Google. Si no hay ninguna cuenta adecuada, la tarea te dirá qué tienes que conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si hay que responder con su enlace, la tarea sigue abierta y prepara ese paso para que des tu visto bueno.

La edición se activa al conectar el servicio. Si una conexión antigua solo permite leer, **Conexiones** muestra **Permitir cambios**. Pulsa la opción una vez y acepta.

## Qué permisos solicita

Microsoft te pide un solo visto bueno: leer y modificar tus archivos, incluidos los que se han compartido contigo. Cada cambio seguirá esperando tu visto bueno en la tarea correspondiente. El acceso al correo y al calendario no cambia.

Si más adelante retiras ese permiso, Microsoft OneDrive mostrará **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos**, y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y edite tus archivos.

Si Microsoft no permite la lectura, no se añadirá. Si pulsas **Permitir cambios** y Microsoft no permite editar, te lo indicará.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos**, y elige **Google Docs**. Google te pide permiso para ver y editar los documentos que le indiques y crear otros nuevos. No hace falta conectar Gmail y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee un documento de Google vinculado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios en ese documento. Cada uno espera tu visto bueno, como se explica más arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, leerá y modificará el archivo con una conexión que pueda abrirlo y cambiarlo.

Guarda el texto de los documentos que has elegido y de los que ha creado, como se explica más arriba. No busca en el resto de tu Drive. Solo ve los comentarios, archivos compartidos y sugerencias de los documentos que ha creado. Para acceder a más contenido tendría que tener acceso a todo tu Drive, algo que no solicita.

## Google Sheets y Slides

Si Google Docs muestra **Permitir el acceso a Sheets y Slides** en **Conexiones**, púlsalo y permite el acceso a ambos. Google te pide permiso para que tu Machine pueda ver tus archivos de Sheets y Slides. No puede modificarlos.

Después, tu Machine también lee una hoja de Google Sheets o un archivo de Slides vinculado en los mensajes de una tarea o pegado en su chat, solo mientras trabaja en esa tarea:

- De una hoja, primero lee la pestaña o las celdas vinculadas y luego las demás pestañas, hasta un máximo de 2.000 celdas. Las fórmulas se muestran como sus valores. Solo lee las pestañas ocultas si se han vinculado o se lo han pedido.
- De las diapositivas, lee el texto y las notas del orador, en orden. No lee imágenes ni gráficos.

### Editar Sheets y Slides

Una vez que tu Machine los haya leído, también puede modificar una hoja de Sheets o un archivo de Slides vinculado a una tarea o pegado en su chat. Funciona igual que al modificar un documento: primero prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo le permite modificar los archivos que elijas. La primera vez, la tarea muestra **Dar acceso**. Púlsalo, elige el archivo en la ventana de Google y vuelve a la tarea para pulsar **Guardar**. Hay que hacerlo una vez por archivo.

- En una hoja: añade valores nuevos a celdas de una pestaña, filas debajo de la última fila o una pestaña nueva. Cada celda muestra el antes y el después. Los valores se añaden como texto. Solo se añade una fórmula como fórmula si la tarea lo indica.
- En las diapositivas: reemplaza texto en una diapositiva y muestra el antes y el después, o crea una diapositiva nueva con un título y texto.
- Solo escribe en el archivo tal como lo has visto. Si alguien ha cambiado esas celdas o las diapositivas entretanto, no escribirá nada y la tarea te lo indicará.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint no se modifican.

Si el archivo es grande, indica en el chat a qué pestaña, celdas o diapositivas te refieres. Si el archivo es privado de otra persona, se ha eliminado o es de Excel o PowerPoint, la tarea te lo indicará. Un enlace de Google Drive funciona igual si lleva a un documento de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento nuevo de Google Docs en una cuenta de Gmail que tenga la sesión iniciada y ya tenga acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. **Documentos y archivos** lo muestra como Google Docs, en esa cuenta. También puede modificar un documento que haya creado allí para una tarea.

También lee un archivo de Sheets o Slides vinculado a una tarea o pegado en su chat, si esa cuenta de Google ya tiene acceso a Drive, Sheets o Slides. Nunca pide más permisos a Google ni los modifica. Si Google no da permiso, activa la API de Google Sheets o Slides en el proyecto de Google de esa cuenta.

## Personas y proyectos

Cada documento que guarda también muestra a quién pertenece:

- En la página de la persona que es su propietaria o lo modificó por última vez, y en la página de su organización. Tu Machine lee esos nombres del propio archivo, nunca de la lista de personas con quienes se comparte.
- En la página de un proyecto, si sus mensajes incluyen un enlace al documento de Google o si el título del documento coincide con el nombre del proyecto. Los archivos de Word solo se vinculan a un proyecto por el título.
- En la preparación de una tarea, si trata de esas personas o de ese proyecto.

La página de un registro los muestra en **Documentos**, empezando por la edición más reciente. Cada uno se abre en Google Docs o Word.

Un documento Personal nunca aparece en una página de Trabajo ni llega a una tarea de Trabajo. Lo mismo ocurre con un documento de Trabajo: nunca aparece en una página Personal. Los documentos no se incluyen en el Graph de tu equipo.

## Trabajo o Personal

Sigue la etiqueta Trabajo o Personal de su conexión, igual que el correo. Los documentos de Trabajo pueden aparecer en el Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los documentos Personales nunca aparecen.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya importado se conservará. En una Machine alojada, **Desconectar ↗** abre la página de configuración, donde se guarda la sesión.

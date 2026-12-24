---
title: Microsoft OneDrive
area: connections
summary: Comentarios, menciones y cambios registrados en tus archivos de Word de OneDrive. Los documentos nuevos y los cambios esperan tu visto bueno.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, doc_pages.py, machine/sources/google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: a6b672b8138cbc52
---
## Qué lee

**Microsoft OneDrive** lee tus archivos de Word en OneDrive, tanto en una Machine alojada como en tu propio ordenador. No hace falta conectar Outlook. Para Google Docs, consulta más abajo. Importa:

- Comentarios y respuestas en tus archivos de Word, incluidos los comentarios que te mencionan.
- Cambios registrados en tus archivos de Word.
- El texto de los archivos de Word de tu propio OneDrive, que guarda como conocimiento (más abajo).

La primera sincronización abarca los últimos 7 días. Cada elemento enlaza con las personas y los proyectos de tu [Graph](graph.md). Los comentarios que requieren tu atención se convierten en tareas.

## Qué conserva

Tu Machine conserva el texto de tus documentos para saber qué contienen cuando trabaja en una tarea. No tienes que activar nada.

- De Microsoft OneDrive: los archivos de Word, PDF y texto, Markdown y CSV de tu propio OneDrive.
- De Google Docs: los documentos que eliges para tu Machine y los que crea. No ve el resto de tu Drive. Si tiene acceso a todo tu Drive, también puede acceder a tus Sheets (la primera pestaña) y Slides.

Los mantiene actualizados: incorpora una edición cuando el documento lleva unos 15 minutos sin cambios. Después de la primera sincronización, también incorpora documentos antiguos, de pocos en pocos.

Conserva los documentos largos completos, divididos en partes, y sabe dónde está cada parte: su encabezado, la página de un PDF o las celdas de una hoja. Las consultas, el trabajo de una tarea y una IA conectada con **Mensajes** activado reciben la parte que responde a la consulta, no solo el principio.

Puedes encontrarlos en la Búsqueda. El trabajo de una tarea solo usa documentos de su propia área, Trabajo o Personal. Un documento nunca se convierte en una tarea por sí solo.

Si eliminas un documento, lo envías a la papelera, dejas de tener acceso a él o lo mueves fuera de OneDrive, su texto y sus comentarios desaparecen de tu Machine. Si falla una comprobación de inicio de sesión de Google, no se elimina una copia guardada.

No conserva los archivos que otras personas comparten contigo en OneDrive, los archivos de unidades compartidas, los PDF escaneados ni otros tipos de archivos. Tu Machine solo los lee cuando una tarea los necesita.

## Archivos que otras personas comparten contigo

Microsoft dejará de mostrar estos archivos en noviembre de 2026. A partir de entonces, las invitaciones para compartir y las menciones en archivos de otras personas solo llegarán a tu Machine mediante los correos de Microsoft. Conecta también [Outlook](microsoft.md) y no desactives esos correos. Una tarea creada a partir de uno de ellos abre el correo y su botón abre el archivo. No se detectan las invitaciones para compartir ni las menciones que no incluyen un correo.

## Qué puede hacer

Cuando una tarea necesita el texto de un documento, tu Machine lo lee solo mientras trabaja en esa tarea. Puede leer archivos de Word, PDF y texto.

También busca archivos de cualquier tipo en tu propio OneDrive y te da el enlace. No busca en sitios de SharePoint ni en archivos que hayan compartido contigo. No puede leer el texto de un PDF escaneado.

Puede redactar una respuesta a un comentario. Word no permite publicar respuestas desde fuera, así que tendrás que copiar el borrador en Word.

Nunca acepta una sugerencia, resuelve un comentario, comparte un archivo ni modifica un documento sin tu visto bueno.

Para usarla solo para hacer cosas, desactiva **Leer comentarios y publicaciones compartidas** en **Detalles**. Entonces solo buscará y leerá los archivos que necesiten tus tareas, y creará otros nuevos.

## Crear y editar documentos

Tu Machine puede crear un documento o modificar uno relacionado con una tarea:

- Crea un documento nuevo al instante cuando la tarea o una habilidad lo pide. Es privado y se guarda en tu propio OneDrive o Google Drive. La tarea muestra **Abrir el documento**. Para compartirlo o enviar su enlace, espera a que des tu visto bueno.
- Los cambios en documentos existentes solo se preparan. Pulsa **Revisar cambios** para ver cada párrafo antes y después, y luego **Guardar**. Los cambios que pidas en el chat de la tarea se aplican al instante.
- Solo escribe en el documento tal como lo viste. Si alguien lo modifica mientras tanto, no escribe nada y la tarea te lo indica. Pide un borrador nuevo.
- En Talk, lee en voz alta todo el cambio y espera una respuesta afirmativa clara.
- Si Microsoft o Google rechaza la creación de un documento, la tarea explica por qué y muestra **Revisar y crear** para volver a intentarlo.

Puede reemplazar y añadir texto, párrafos y encabezados. En Google Docs también puede aplicar formato: negrita, cursiva, subrayado, enlaces, encabezados, listas con viñetas y numeradas, saltos de página y espacio después de los párrafos. Los documentos nuevos de Google Docs incluyen ese espacio automáticamente. **Revisar cambios** muestra cada cambio.

Cuando escribe en una página de otra persona, como una entrada de su lista o un artículo, primero lee las entradas que ya hay y sigue sus encabezados, secciones, extensión y tono. No puede crear tablas, y las imágenes, los cambios registrados y los campos no se modifican.

Los documentos de las tareas de Trabajo se guardan en la cuenta de la empresa correspondiente, nunca en una cuenta personal. En tu propio ordenador, una cuenta de Google conectada para Gmail con acceso a Drive también puede recibir documentos nuevos de Google Docs. Si no hay ninguna cuenta adecuada, la tarea te indica qué tienes que conectar para Trabajo: Microsoft OneDrive o Google Docs, si tu Machine puede usarlo.

Si el documento no es el último paso, por ejemplo, si hay que responder con su enlace, la tarea sigue abierta y prepara ese paso para que des tu visto bueno.

La edición se incluye al conectar el servicio. Si una conexión antigua solo permite leer, verás **Permitir cambios** en **Conexiones**. Pulsa esa opción una vez y acepta.

## Qué permisos solicita

Microsoft te pide un solo visto bueno para leer y modificar tus archivos, incluidos los que han compartido contigo. Cada cambio sigue esperando tu visto bueno en su tarea. El acceso al correo y al calendario no cambia.

Si después retiras ese permiso, Microsoft OneDrive muestra **Esperando tu visto bueno para leer documentos** en **Conexiones**.

## Conectarlo

En una Machine alojada o en tu propio ordenador vinculado a tu cuenta:

- Abre **Conexiones**, luego **Documentos y archivos** y elige **Microsoft OneDrive**.
- Pulsa **Iniciar sesión con Microsoft** y permite que lea y modifique tus archivos.

Si Microsoft no permite la lectura, no se añade. Si pulsas **Permitir cambios** y Microsoft no permite hacer cambios, te lo indica.

## Google Docs

En una Machine alojada, abre **Conexiones**, luego **Documentos y archivos** y elige **Google Docs**. Google te pide permiso para ver y editar los documentos que indiques y crear otros nuevos. No hace falta conectar Gmail, y el acceso a Gmail no cambia.

Después, tu Machine:

- Lee los documentos de Google Docs enlazados en los mensajes de una tarea o pegados en su chat, solo mientras trabaja en esa tarea.
- Prepara cambios para esos documentos. Cada cambio espera tu visto bueno, como se explica más arriba.
- Crea documentos privados en tu Google Drive.

Si hay más de una conexión de Google Docs en el área de una tarea, lee y modifica un archivo mediante una conexión que pueda abrirlo y modificarlo.

Conserva el texto de los documentos que eliges y de los que crea, como se explica más arriba. No busca en el resto de tu Drive. Solo ve los comentarios, las invitaciones para compartir y las sugerencias de los documentos que ha creado. Para acceder a más documentos tendría que tener acceso a todo tu Drive, pero no lo solicita.

## Google Sheets y Slides

Si Google Docs muestra **Permitir el acceso a Sheets y Slides** en **Conexiones**, pulsa la opción y permite el acceso a ambos. Google te pide permiso para que tu Machine vea tus archivos de Sheets y Slides. No puede modificarlos.

Después, tu Machine también lee las hojas de cálculo o presentaciones de Google enlazadas en los mensajes de una tarea o pegadas en su chat, solo mientras trabaja en esa tarea:

- De una hoja de cálculo, primero lee la pestaña o las celdas enlazadas y después las demás pestañas, hasta un máximo de 2.000 celdas. Las fórmulas aparecen como sus valores. Solo lee las pestañas ocultas si están enlazadas o se lo pides.
- De las presentaciones, lee el texto y las notas del orador en orden. No lee las imágenes ni los gráficos.

### Editar Sheets y Slides

Una vez que tu Machine los haya leído, también puede modificar una hoja de cálculo o presentación de Google enlazada en una tarea o pegada en su chat, de la misma forma que modifica un documento: solo prepara el cambio, **Revisar cambios** lo muestra y no se escribe nada hasta que pulses **Guardar**.

Google solo permite modificar los archivos que eliges. La primera vez, la tarea muestra **Dar acceso**. Pulsa la opción, elige el archivo en la ventana de Google, vuelve y pulsa **Guardar**. Hay que hacerlo una vez por archivo.

- En una hoja de cálculo: añade valores en celdas de una pestaña, filas debajo de la última fila o una pestaña nueva. Cada celda muestra el antes y el después. Los valores se añaden como texto. Solo añade una fórmula como fórmula si la tarea lo indica.
- En una presentación: reemplaza texto en una diapositiva y muestra el antes y el después, o crea una diapositiva nueva con título y texto.
- Solo escribe en el archivo tal como lo viste. Si alguien modifica esas celdas o las diapositivas mientras tanto, no escribe nada y la tarea te lo indica.

El formato, los gráficos, las imágenes y los archivos de Excel o PowerPoint no se modifican.

Si el archivo es grande, indica en el chat qué pestaña, celdas o diapositivas quieres. Si el archivo es privado de otra persona, se ha eliminado o es un archivo de Excel o PowerPoint, la tarea te lo indica. Un enlace de Google Drive funciona igual si lleva a un documento de Google Docs, Sheets o Slides.

## Google Docs en tu propio ordenador

En tu propio ordenador, tu Machine puede crear un documento de Google Docs en una cuenta de Gmail con la sesión iniciada y que ya tenga acceso a Drive. No lee tus otros documentos de Google Docs ni sus comentarios. **Documentos y archivos** muestra Google Docs en esa cuenta. También puede modificar allí un documento que haya creado para una tarea.

También lee una hoja de cálculo o presentación de Google enlazada en una tarea o pegada en su chat si esa sesión de Google ya tiene acceso a Drive, Sheets o Slides. Nunca pide más permisos a Google ni los modifica allí. Si Google no lo permite, activa la API de Google Sheets o Slides en el proyecto de Google de esa sesión.

## Personas y proyectos

Cada documento que conserva también muestra a quién pertenece:

- En la página de la persona que lo posee o fue la última en editarlo, y en la página de su organización. Tu Machine obtiene esos nombres del propio archivo, nunca de las personas con quienes se comparte.
- En la página de un proyecto, si sus mensajes enlazan el documento de Google Docs o si el título del documento coincide con el nombre del proyecto. Los archivos de Word solo se añaden a un proyecto si el título coincide.
- En la preparación de una tarea, si está relacionada con esas personas o ese proyecto.

La página de cada registro los muestra en **Documentos**, con la edición más reciente primero. Cada documento se abre en Google Docs o Word.

Un documento Personal nunca aparece en una página de Trabajo ni llega a una tarea de Trabajo. Lo mismo ocurre con los documentos de Trabajo en las páginas y tareas Personales. Los documentos no aparecen en el Graph de tu equipo.

## Trabajo o personal

Sigue la etiqueta Trabajo o Personal de su conexión, igual que el correo. Los documentos de Trabajo pueden aparecer en el Graph de tu equipo según tus [reglas para compartir](sharing-rules.md). Los documentos Personales nunca aparecen.

## Desconectarlo

Abre **Conexiones**, luego Microsoft OneDrive o Google Docs, **Detalles** y **Desconectar**. Dejará de leer. Lo que ya haya importado se conserva. En una Machine alojada, **Desconectar ↗** abre la página de configuración, donde se guarda la sesión iniciada.

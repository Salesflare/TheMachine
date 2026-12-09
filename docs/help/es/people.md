---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 8e72a089933355cf
---
Todas las personas con las que estás en contacto, por orden de cercanía, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, etiquetas e importaciones funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Un buzón compartido (info@, atención al cliente, el nombre de una tienda) cuenta como su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo estáis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días"; los contactos anteriores aparecen como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, con el origen (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tenéis, si es un contacto de Trabajo o Personal y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengas con esa persona.
- **Personas** y **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas de ambas partes, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si una dirección de trabajo aparece en copia con su dirección personal. También se unen si alguien con quien chateas reserva una llamada desde el enlace que le enviaste por ese chat, y coincide su empresa o apellido.

Si una página muestra **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas líneas breves en la parte superior de la página de una persona: qué se decidió, pidió, planeó o prometió, con todos los nombres. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y comprueba cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no hay resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten fecha e indican cuántos hay, y se abren juntos.

**Editar** permite expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a darle el resumen.

La preparación de reuniones lo usa, pero solo las líneas de la parte correspondiente a esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y movimientos de proyectos. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga los elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, por orden de fecha, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión se indica quién asistió, una sola vez por persona. Si hay notas o una transcripción, aparece **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son tuyas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros y cada elemento indica de quién procede. **Míos** muestra solo los tuyos.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Si puedes responder a un chat, se abre el chat, tanto desde la cronología como desde Buscar o la bandeja de entrada, con el cuadro para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones. Si puedes responder a un correo, se abre el hilo, con **Responder**, **Responder a todos** y **Reenviar** debajo del mensaje más reciente. La respuesta se añade al hilo, con los campos **Para** y **Asunto** ya rellenados.

Los hilos largos se abren con el mensaje más reciente arriba y muestran el primero y el último. Haz clic en **mensajes anteriores**, entre ambos, para ver el resto.

Toca en cualquier parte de la zona superior de un chat o un correo, como en WhatsApp, para ver **Información de la conversación**: primero sus tareas y, después, sus personas, organizaciones y proyectos. Cada elemento abre su propia página y el botón Atrás te devuelve a la conversación. Si tocas el nombre de un remitente en un hilo de correo, también se abre su página. Las personas que Graph aún no conoce aparecen sin enlace.

En los grupos, canales y correos dirigidos a varias personas, arriba aparece el grupo, no la foto de uno de sus miembros. En la información del grupo aparecen todas las personas que han escrito. Cada mensaje muestra la foto o las iniciales de quien lo ha enviado.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla ancha, la lista se queda a la izquierda y la conversación se abre a su lado. Con las flechas arriba y abajo puedes cambiar de conversación.

Los chats se muestran como en una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación. La conversación ocupa la pantalla, con los mensajes más recientes abajo; desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de enviar para enviar el mensaje, o Mayús+Intro para saltar de línea. En el móvil, Intro añade una línea y el teclado solo se abre al tocar el campo.

En el móvil, cada mensaje se abre en una pantalla propia. Toca la flecha atrás de arriba a la izquierda o usa el botón Atrás del móvil para volver a la lista, en el punto donde la dejaste.

Las respuestas de correo se muestran como en una aplicación de correo. El asunto aparece arriba y el hilo, debajo, para que puedas leerlo. Pulsa **Responder**, **Responder a todos** o **Reenviar** debajo para escribir. Usa la flecha junto a **Para** para añadir Cc y Cco. Quita a alguien con la × que aparece junto a su nombre o escribe una dirección para añadirlo. Tu firma aparece debajo del texto y el correo al que respondes se cita debajo, como en las aplicaciones de correo. Pulsa **•••** para verlo.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la barra de herramientas de un correo. En el móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp y correo; en los demás chats solo se envía texto. Cada archivo aparece encima del cuadro, con una × para quitarlo. WhatsApp admite un archivo por mensaje, y el texto que escribas se envía debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, con el mensaje y sus archivos adjuntos debajo de tu texto. Para quitar un archivo adjunto, pulsa la × que aparece junto a él.

Pulsa la estrella (**Crea un borrador por mí**) para crear un borrador que puedes modificar. No se envía nada hasta que pulses enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, ahí también aparecen **Información de la conversación** y **Abrir en**.

Si cierras la ventana sin enviar el mensaje, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier otro mensaje que envíes. Si no se puede enviar, se guarda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. No aparece en reuniones, notificaciones ni mensajes compartidos por compañeros.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Si eliges uno (**Editar**), prevalece tu elección. Si no, tu familia y tus amigos, y quienes son familia o amigos tuyos (tu mujer o tu padre, por ejemplo), se consideran Personal, independientemente de la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Usa **Nueva persona**, arriba en Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario te lo muestra primero para que puedas abrir esa página. **Añadir** abre la nueva página.

La persona que añadas se queda en tu Graph, aunque todavía no haya mensajes. Su primer mensaje se vincula a ella.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, vuestra relación y si es de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** guarda los cambios y **Cancelar** los descarta.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las fotos encontradas para esa persona o **Quitar imagen**. La foto se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, su página pregunta si son la misma persona y arriba, en Personas, aparece cuántas posibles duplicadas hay. **Revisar** las abre en **¿Misma persona?**. **Fusionar** las une, junto con todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas de forma permanente. Tu respuesta aparece un momento en el par y después este desaparece de la lista. La lista desaparece cuando ya no queda nada que preguntar.

Nunca se sugiere que alguien con una dirección que solo se parece a la de una persona que conoces, como acme-corp.example y acmecorp.example, sea la misma persona. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se sugiere unir dos direcciones de dominios diferentes si hay algún otro vínculo, como las mismas personas o un proyecto pequeño. Para unir un nombre de pila solo ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo teléfono o el mismo perfil de LinkedIn.

Nunca se sugiere unir a alguien que use tu nombre con una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila entre distintos dominios, como "Sam" y "Sam Lee", solo se sugiere unirlos si tienen el mismo teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de alguien de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre no se unen automáticamente: aparecen como una pregunta.

**Fusionar todo** une todos los pares de la lista de una vez, excepto los que marcaste como **No es la misma**. **Deshacer** justo después los vuelve a separar a todos.

Para unir a dos personas, abre una de ellas y selecciona **⋯**, **Misma persona que…** y la otra persona. En la página de la persona fusionada se indican los motivos en **Fusionada a partir de**, con **Deshacer** para separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…** y después **Eliminar**. Se elimina a esa persona y todo lo que tu Machine sabe de ella: su ficha, direcciones, datos consultados, mensajes que solo compartisteis vosotros y tus notas sobre ella.

Las tareas en las que participa se conservan, pero se elimina su nombre. No se volverá a añadir, tampoco mediante una importación ni una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correos rechazados

Si un correo que envías a alguien se rechaza, su dirección aparece como **Rechazada**, con la fecha, y otra de sus direcciones aparece primero. Si se conoce otra dirección, los nuevos borradores no se envían a la rechazada. Si es la única, el aviso de envío te lo indica, pero puedes enviar el correo igualmente.

Se considera que un correo se ha rechazado cuando el servidor de correo indica que la dirección no existe o después de tres errores temporales en una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se consigue enviar un correo a ella.

## Cargo y foto

A las personas con una dirección de empresa se les puede consultar el cargo, la foto, LinkedIn y la ciudad, igual que los [datos de una organización](organization-data.md). En una Machine alojada, solo se consultan su nombre y el dominio de la empresa. Para obtener una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivar esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparada para tus reuniones](calendar.md#ready-for-your-meetings)).

Si se encuentran datos, la página también muestra el texto «Acerca de», desde cuándo ocupa su puesto actual y sus dos puestos anteriores. La preparación de reuniones también los lee; solo usa el texto «Acerca de» si la persona no tiene una biografía propia.

Tus conexiones se completan con la información que ya han consultado: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si la aplicación la conserva. Pasa el cursor por encima de la línea debajo de su nombre para ver de dónde procede.

Outlook añade las fotos de tus compañeros de organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión de tus chats de Telegram: hasta 50 al día de cada aplicación, solo de personas que ya estén en tu Graph. No se les envía nada. Al importar cumpleaños de Facebook, se añade la foto de perfil de alguien que no tenga foto cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en el registro compartido de una persona. Nunca se incluyen las fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**; las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y su origen. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviarle tus datos de contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

En la página de una persona aparecen, en **Para ti**, los roles que tu Machine identifica en tus mensajes, junto con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o cliente no basta: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No espera a que se lo confirmes. ¿Algo no está bien? **Editar** en su página lo corrige. También puedes usar **⋯** en su línea de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe de alguien

Los datos sobre esa persona aparecen en su página, en **Datos conocidos**; en Aprendizaje se guardan los datos generales. **Añadir** permite guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo directamente.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, desplegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa persona, organización o proyecto: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y el origen; toca el origen para leer el mensaje.

Si una línea es incorrecta, puedes corregirla directamente con **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; **Mostrar más** muestra las demás.

Si tu Machine ha actualizado a alguien hoy, aparece un punto pequeño junto a su nombre en la lista de Personas y, arriba de la lista, **4 personas actualizadas hoy** muestra sus nombres. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

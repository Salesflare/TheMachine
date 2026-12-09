---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f8fedb30a059c70b
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, etiquetas e importaciones funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) se cuenta para su organización, no como persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre vuestra relación ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días"; el contacto más antiguo aparece como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo encontrarás:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. Aquí también aparece su **Cumpleaños**, junto con el origen del dato (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde hablas con esa persona. **Slack** la abre en Slack o muestra el hilo más reciente que tienes con ella.
- Las **Personas** y los **Proyectos** de los que forma parte, los asuntos **Pendiente entre ambos** (promesas en ambas direcciones, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que se trata de la misma persona, por ejemplo, si hay un correo de trabajo y su dirección personal está en copia. También cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste por ahí y coincide su empresa o apellido.

Si aparece el mensaje **No se ha podido cargar esta página**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** en la parte inferior de la página.

## Resumen

Unas líneas breves al principio de la página de una persona: qué se decidió, pidió, planeó o prometió, con los nombres de todos los implicados. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y comprueba cada línea primero. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no se muestra ningún resumen. Cada línea enlaza a su origen: los mensajes de un mismo día comparten una fecha con el número de mensajes y se abren juntos.

**Editar** para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a dejarlo en sus manos.

La preparación de reuniones usa este resumen, solo las líneas del ámbito de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Las etiquetas de arriba muestran una fuente cada vez. **Mostrar más** carga las anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, ordenadas de la más cercana a la más lejana. **Mostrar todos los próximos** muestra el resto. En una reunión aparecen sus participantes, una vez cada persona. Si tiene notas o transcripción, indica **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son tuyas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la Cronología, añade lo que han compartido tus compañeros e indica quién compartió cada elemento; **Míos** muestra solo los tuyos.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como tal desde la cronología, la búsqueda o la bandeja de entrada, con el cuadro para escribir en la parte inferior. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otros servicios. Un correo al que puedes responder se abre en su hilo, con **Responder**, **Responder a todos** y **Reenviar** debajo del mensaje más reciente. La respuesta se envía en ese hilo, con **Para** y **Asunto** ya rellenados.

Un hilo de correo largo se abre con el mensaje más reciente arriba y muestra el primero y el último. Haz clic en **mensajes anteriores**, entre ambos, para ver el resto.

Haz clic en la foto o el nombre de alguien en un chat para abrir su página en Graph. Haz clic en la línea debajo del nombre o debajo del asunto de un correo para ver **Información de la conversación**: las personas, organizaciones, proyectos y tareas relacionados. Cada elemento abre su propia página y, al volver, regresas a la conversación. El nombre del remitente en un hilo de correo también abre su página. Las personas que Graph aún no reconoce aparecen sin enlace.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla ancha, la lista se queda a la izquierda y la conversación se abre al lado; las flechas arriba y abajo te permiten moverte entre conversaciones.

Un chat tiene el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona con el icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla y el mensaje más reciente aparece abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de la parte inferior. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para crear una línea nueva. En el móvil, Intro añade una línea nueva y el teclado solo se abre cuando tocas el campo.

En el móvil, un mensaje se abre en su propia pantalla. Toca la flecha para volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista donde estabas.

Una respuesta por correo tiene el aspecto de una aplicación de correo. El asunto aparece arriba y el hilo primero, para que puedas leerlo. Pulsa **Responder**, **Responder a todos** o **Reenviar** debajo para escribir. Usa la flecha junto a **Para** para añadir Cc y Cco. Elimina a alguien con su × o escribe una dirección para añadirlo. Tu firma aparece debajo del texto y el correo al que respondes se cita debajo, como en otras aplicaciones de correo. Pulsa **•••** para verlo.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la barra de herramientas del correo. En el móvil, la cámara que aparece al lado hace una foto; se aparta mientras escribes. Cada archivo aparece encima del cuadro, con una × para quitarlo. WhatsApp permite un archivo por mensaje, y el texto que escribas aparece debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no dentro del hilo, con el correo y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con su ×.

Pulsa la chispa (**Crea un borrador por mí**) para obtener un borrador que puedes editar. No se envía nada hasta que pulses enviar. El menú **⋮** de arriba a la derecha tiene la opción **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, también aparece **Abrir en**.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, queda pendiente en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, notificaciones y mensajes compartidos por tus compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su Tipo, que aparece en su página. Si eliges una opción (**Editar**), prevalece sobre las demás. Si no, tu familia y tus amigos, así como las personas para quienes eres familia o amistad (una esposa, un padre), se consideran Personal, escriban desde la dirección que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

**Nueva persona**, en la parte superior de Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si alguien parecido ya está en tu Graph, el formulario lo muestra primero para que puedas abrir esa ficha. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje la vincula.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, la relación que tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar; las notas se conservan al fusionar fichas. **Guardar** conserva los cambios y **Cancelar** los descarta.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Vacía un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella y elige **Subir una imagen**, una de las fotos encontradas o **Quitar imagen**. La foto se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, su página te pregunta si son la misma persona y, en la parte superior de Personas, aparece el número de posibles duplicados. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las combina, con todos sus mensajes, notas, relaciones y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en el par y después desaparece de la lista. La lista desaparece cuando ya no queda nada que consultar.

Una persona con una dirección que solo se parece a una que conoces, como acme-corp.example y acmecorp.example, nunca se propone como la misma persona. Solo tú puedes asignarle una relación.

Un nombre por sí solo nunca basta para identificar a alguien en dos dominios, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos si hay otro vínculo, como las mismas personas o un proyecto pequeño. Para un nombre de pila sin más ("Sam" y "Sam Lee") hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre en una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se propone unirlos si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de alguien de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se vincula a las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparte un nombre no se unen automáticamente: aparecen como una pregunta.

**Fusionar todo** combina de una vez todos los pares de la lista, salvo los que marcaste como **No es la misma**. Si pulsas **Deshacer** justo después, se vuelven a separar todos.

Para unir dos personas por tu cuenta, abre una de sus páginas y elige **⋯**, **Misma persona que…** y la otra persona. En la página de la persona unida aparece el motivo en **Unida desde**, con **Deshacer** para volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**; después, **Eliminar**. Se eliminan la persona y lo que tu Machine sabe de ella: su ficha, direcciones, datos consultados, mensajes que solo intercambiasteis vosotros y notas sobre ella.

Las tareas en las que participa se conservan, pero se elimina su nombre. No se volverá a añadir, tampoco mediante una importación ni mediante una tarea de cumpleaños de Facebook que incluya su nombre o dirección. Esta acción no se puede deshacer.

## Correos devueltos

Cuando se devuelve un correo enviado a alguien, su dirección aparece como **Devuelto**, junto con la fecha, y se muestra antes otra dirección suya, si la hay. Los borradores nuevos nunca se envían a esa dirección si se conoce otra. Si es la única, la hoja de envío te avisa, pero aún puedes enviarlo.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 errores temporales en una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se envía un correo correctamente a ella.

## Cargo y foto

A las personas con una dirección de empresa se les buscan el cargo, la foto, el perfil de LinkedIn y la ciudad, igual que los [datos de la organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparativos para tus reuniones](calendar.md#ready-for-your-meetings)).

Si la búsqueda encuentra información, la página también muestra su presentación, desde cuándo ocupa su cargo actual y sus dos cargos anteriores. La preparación también la consulta, pero solo muestra la presentación si la persona no tiene una propia.

Tus contactos se completan con información que ya habían consultado: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si Salesflare la tiene. Pasa el cursor por la línea debajo del nombre para ver de dónde viene la información.

Outlook añade las fotos de tus compañeros de empresa y de tus contactos de Outlook, además de los cargos y empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se añaden mediante la sincronización de WhatsApp y la conexión de chats de Telegram: hasta 50 al día de cada servicio, solo para personas que ya estén en tu Graph. No se les envía nada. Una importación de cumpleaños de Facebook añade la foto del perfil de alguien que no tenga foto cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con la ficha de la persona. Nunca se comparten fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, también los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**, y una importación omite tu propia fila.

Sobre ti muestra tus direcciones y su origen. Cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las relaciones que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican la relación, como un cargo. Que alguien diga que es tu contable o cliente no basta: también hace falta información de tu parte, como tus mensajes o reuniones con esa persona. No hace falta esperar a que lo confirmes. ¿Es incorrecto? **Editar** en su página lo corrige, o puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre alguien aparecen en su página, en **Datos conocidos**; Aprendizaje guarda los datos generales. **Añadir** guarda otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia directamente.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, desplegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa persona, organización o proyecto: una relación, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y el origen; toca el origen para leer el mensaje.

Si una línea es incorrecta, puedes corregirla directamente con **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; **Mostrar más** muestra el resto.

Alguien a quien tu Machine haya actualizado hoy aparece con un punto en la lista de Personas y el aviso **4 personas actualizadas hoy** en la parte superior de la lista indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona.

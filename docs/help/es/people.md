---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2622d9fafc928b59
---
Todas las personas con las que estás en contacto, primero las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: Mostrar como persona añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta para su organización, no como una persona, incluso después de que le escribas.

## La página de alguien

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo estáis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días"; los contactos anteriores aparecen como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con su origen (Google contacts, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: los otros lugares donde habláis. **Slack** lo abre en Slack o en el hilo más reciente que tengáis allí.
- **Personas** y **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas de ambas partes, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de alguien se vinculan automáticamente cuando está claro que pertenecen a la misma persona, como un correo de trabajo con su dirección personal en copia. También se vinculan cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste allí y coincide su empresa o apellido.

Si aparece **No se pudo cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, toca **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas breves en la parte superior de la página de una persona: qué se decidió, pidió, planeó o prometió, con todos los nombres. The Machine lo vuelve a escribir cuando hay novedades, solo para las personas con las que realmente estás en contacto, y comprueba cada línea primero. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición que se retira.

Si una línea es imprecisa, se omite; si no hay nada concreto que decir, no hay resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten fecha e indican cuántos hay, y se abren juntos.

**Editar** te permite expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** le devuelve el control.

La preparación de reuniones usa este resumen, solo las líneas relacionadas con el ámbito de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, con lo más reciente primero: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga los elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, de la más cercana a la más lejana; **Mostrar todos los próximos** muestra el resto. En cada reunión aparece quién asistió, cada persona una sola vez. Las reuniones con notas o transcripción muestran **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son tuyas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la Cronología, añade lo que han compartido tus compañeros, con el nombre de quien compartió cada elemento; **Míos** muestra solo los tuyos.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el propio chat, desde la cronología, la búsqueda o la bandeja de entrada, con el cuadro para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones. Un correo al que puedes responder se abre como hilo, con **Responder**, **Responder a todos** y **Reenviar** debajo del mensaje más reciente. La respuesta se envía en ese hilo, con **Para** y **Asunto** rellenados.

Un hilo largo de correo se abre con el mensaje más reciente arriba y muestra el primero y el último. Haz clic en **mensajes anteriores**, entre ambos, para ver el resto.

Toca la parte superior de un chat o un correo, como en WhatsApp, para ver **Información de la conversación**: con quién es, su número o dirección y el canal, **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar completadas** para ver las terminadas), las fotos, archivos y enlaces que contienen sus mensajes, las personas y todas las organizaciones que Graph tiene asociadas, con sus dominios.

Cada elemento abre su propia página. Atrás vuelve a Información de la conversación en el punto donde la dejaste y, después, a la conversación. El nombre del remitente en un hilo de correo también abre su página. Las personas que Graph aún no reconoce aparecen sin enlace.

Un grupo, un canal o un correo dirigido a varias personas muestra el grupo arriba, con su propio nombre (un canal de Slack aparece como #name), no el nombre ni la foto de quien escribió el último mensaje. Un grupo de Telegram muestra ahí su propia foto. En la información aparecen primero, de más recientes a más antiguas, todas las personas que han escrito en el grupo, seguidas del resto de sus miembros de WhatsApp, Telegram o Slack, por nombre. Cada mensaje muestra la foto de quien lo envió o sus iniciales.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro, para abrirla de la misma manera. En una pantalla ancha, la lista se queda a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para pasar de una conversación a otra.

Un chat tiene el aspecto de una aplicación de mensajería. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla, con los mensajes más recientes abajo; desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para saltar de línea. En el móvil, Intro añade una línea y el teclado solo se abre al tocar el campo.

En el móvil, cada mensaje se abre en una pantalla propia. Toca la flecha atrás de la esquina superior izquierda o usa el botón Atrás del móvil para volver a la lista donde estabas.

Una respuesta de correo tiene el aspecto de una aplicación de correo. El asunto aparece arriba y el hilo, debajo, para que puedas leerlo. Pulsa **Responder**, **Responder a todos** o **Reenviar** debajo del hilo para escribir. Usa la flecha junto a **Para** para añadir Cc y Cco. Quita a alguien con su × o escribe una dirección para añadirlo. Tu firma aparece debajo del texto y el correo al que respondes se cita debajo, como en otras aplicaciones de correo. Pulsa **•••** para verlo.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la barra de herramientas de un correo. En el móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp y correo; en los demás chats solo se envía texto. Cada archivo aparece encima del cuadro, con una × para quitarlo. WhatsApp permite un archivo por mensaje, y el texto que escribas se envía debajo. En un correo puedes adjuntar hasta cinco.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, con el correo original y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con su ×.

Pulsa la estrella (**Crea un borrador por mí**) para crear un borrador que puedes modificar. No se envía nada hasta que pulses enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Los mensajes a los que no puedes responder también tienen **Información de la conversación** y **Abrir en** en ese menú.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, se guarda en una tarea para que puedas enviarlo desde ahí.

**Responder** solo aparece cuando The Machine puede enviar una respuesta. Las reuniones, las notificaciones y los mensajes compartidos por compañeros no tienen esa opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su Tipo, que aparece en su página. Si eliges una opción (**Editar**), tiene prioridad. Si no, tu familia y amigos, y los familiares o amigos para quienes tú lo eres (una esposa, un padre), se consideran contactos personales, sea cual sea la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario te lo muestra primero para que puedas abrir esa página. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque aún no haya mensajes. Su primer mensaje se vincula a su página.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, su relación contigo y si es de Trabajo o Personal. El campo **Notas** sirve para anotar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** guarda los cambios; **Cancelar** los descarta.

Los cambios que hagas se conservan, aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor obtenido en la consulta. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las fotos que se hayan encontrado o **Quitar imagen**. La foto se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, su página te pregunta si lo son, y en la parte superior de Personas aparece cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en la pareja y, después, esta desaparece de la lista. La lista desaparece cuando ya no queda nada que revisar.

Nunca se propone como la misma persona a alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para unir a alguien de dos dominios distintos, porque cualquiera puede escribirlo: solo se propone unir dos direcciones de dominios distintos cuando hay otro vínculo, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone unir a alguien que usa tu nombre con una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se propone unirlos si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de alguien de una reunión organizada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une de una vez todas las parejas de la lista, excepto las que marcaste como **No es la misma**. **Deshacer** las separa todas de nuevo si lo haces enseguida.

Para unir a dos personas por tu cuenta, abre una de sus páginas y selecciona **⋯**, **Misma persona que…** y la otra persona. En la página de la persona resultante aparece el motivo, en **Fusionada desde**, y la opción **Deshacer** para separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y selecciona **Eliminar para siempre…** y, después, **Eliminar**. Se eliminarán la persona y todo lo que tu Machine sabe de ella: su ficha, direcciones, datos consultados, los mensajes que solo intercambiasteis entre vosotros y las notas sobre ella.

Las tareas en las que participe se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo que has enviado a alguien, su dirección muestra **Devuelto** y la fecha. Si tiene otra dirección, esta aparece primero. Los borradores nuevos nunca se envían a la dirección devuelta cuando se conoce otra. Si es la única dirección, la hoja de envío te avisa, pero puedes enviar el correo igualmente.

Un correo cuenta como devuelto cuando el servidor de correo indica que la dirección no existe o tras tres fallos temporales en una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se envía un correo a ella correctamente.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, LinkedIn y ciudad, que se consultan igual que los [datos de la organización](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para obtener una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivar esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también detiene la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también detiene la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparativos para tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando la consulta encuentra sus datos, en su página también aparecen su descripción, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación de reuniones también los usa; la descripción, solo si no tiene una biografía propia.

Tus contactos se completan con información que ya se ha consultado: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Google contacts y Salesflare; y la foto de un contacto de Salesflare, si la tiene guardada. Pasa el cursor por encima de la línea debajo de su nombre para ver de dónde procede.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram llegan a través de la sincronización de WhatsApp y la conexión de tus chats de Telegram: hasta 50 al día en cada aplicación, solo para personas que ya están en tu Graph. No se les envía nada. Una importación de cumpleaños de Facebook añade la foto de perfil de quien no tenga foto cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo con la ficha de esa persona. Nunca se comparten fotos de Google contacts, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**, y la importación omite tu propia fila.

Sobre ti muestra tus direcciones y el origen de cada una. Cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, selecciona **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las relaciones que tu Machine detecta en tus mensajes aparecen en la página de esa persona, bajo **Para ti**, junto con las palabras que indican la relación, como un cargo. Que alguien diga que es tu asesor fiscal o tu cliente no basta: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No hace falta que lo confirmes. ¿Hay algo mal? **Editar** en su página lo corrige, o puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Qué sabe de alguien

Los datos sobre esa persona aparecen en su página, en **Información conocida**; Aprendizaje guarda los datos generales. **Añadir** permite añadir otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo ahí mismo.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, desplegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido: una relación, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y el origen; toca el origen para leer el mensaje.

Si una línea no es correcta, usa **⋯** para corregirla ahí mismo: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; **Mostrar más** enseña el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto pequeño junto a su nombre en la lista de Personas, y el aviso **4 personas actualizadas hoy** en la parte superior indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

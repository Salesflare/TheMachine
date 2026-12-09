---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: da1345c41d6b01a7
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como parte de su organización, no como una persona, incluso después de que le escribas.

## La página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo estáis en contacto ("Habláis a diario · último contacto ayer · próxima reunión el mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días»; si es anterior, aparece la fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo encontrarás:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. Aquí también aparece su **Cumpleaños**, junto con su procedencia (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tenéis, si es un contacto de Trabajo o Personal, y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengas con esa persona en Slack.
- Las personas y los proyectos de los que forma parte, **Pendiente entre ambos** (promesas de ambas partes, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que corresponden a la misma persona, por ejemplo, si un correo de trabajo aparece con su dirección personal en copia. También se vinculan cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste allí y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: qué se decidió, pidió, planeó o prometió, con los nombres de todos. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y comprueba cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite; si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten fecha y muestran el número de mensajes; al abrirlos, se muestran juntos.

**Editar** el resumen te permite expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** devuelve el resumen a The Machine.

La preparación de reuniones también usa el resumen, pero solo las líneas correspondientes a esa tarea, de Trabajo o Personal. Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Los botones de filtro de arriba muestran una fuente cada vez. **Mostrar más** carga entradas anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana; **Mostrar todos los próximos** muestra el resto. En cada reunión aparece quién asistió, una vez por persona. Si hay notas o una transcripción, aparece **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son tuyas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la Cronología, añade lo que han compartido tus compañeros; cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat se abre en el mensaje más reciente; desplázate hacia arriba para ver los anteriores. **Responder**, abajo, abre una ventana de respuesta en ese mismo sitio. La respuesta a un correo se añade al hilo, con los campos **Para** y **Asunto** ya completados. La respuesta a un chat se envía al mismo chat, ya sea de LinkedIn, WhatsApp, Slack o similar. En tus propios mensajes aparece **Hacer seguimiento**.

La ventana de respuesta a un chat se parece a una app de chat: la persona o el grupo aparece arriba, la conversación ocupa la ventana, con el mensaje más reciente abajo, y puedes desplazarte hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón de envío para enviar, o Mayús+Intro para crear una línea. En el móvil, Intro añade una línea.

En el móvil, el mensaje se abre en una pantalla aparte. Toca la flecha hacia atrás de la esquina superior izquierda o usa el botón de volver del móvil para regresar a la lista donde estabas.

La respuesta a un correo se parece a la de una app de correo. El asunto aparece arriba y el hilo va primero para que puedas leerlo. Pulsa **Responder** o **Responder a todos**, debajo, para escribir. Usa la flecha junto a **Para** para añadir CC y CCO. Quita a alguien con su × o escribe una dirección para añadirlo. Tu firma aparece debajo del texto y el correo al que respondes se cita debajo, como en las apps de correo. Pulsa **•••** para verlo.

Pulsa la estrella (**Crea un borrador por mí**) para crear un borrador que puedes modificar. No se envía nada hasta que pulses el botón de envío. Para **Enviar más tarde**, pulsa la flecha junto al botón de envío. Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, queda pendiente en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece donde The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes compartidos por compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Si eliges uno (**Editar**), se usa ese. De lo contrario, tu familia y tus amigos, y quienes son familia o amigos tuyos (tu mujer, tu padre), se consideran Personal, independientemente de la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

**Nueva persona**, en la parte superior de Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo muestra primero para que puedas abrir su página. **Añadir** crea la página nueva.

La persona que añadas se quedará, aunque todavía no haya mensajes. Su primer mensaje se vinculará a su perfil.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tenéis y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar; las notas se conservan al fusionar perfiles. **Guardar** guarda los cambios y **Cancelar** los descarta.

Tus cambios se conservan aunque vuelvas a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las que se han encontrado para esa persona o **Quitar imagen**. La foto se queda en tu Machine.

## Fusionar dos personas

Cuando dos perfiles podrían corresponder a una misma persona, la página pregunta si son la misma. En la parte superior de Personas se indica cuántos posibles duplicados hay. **Revisar** los muestra en **¿Misma persona?**. **Fusionar** los une con todos sus mensajes, notas, roles y proyectos. **No es la misma** los mantiene separados definitivamente. Tu respuesta aparece un momento junto al par y después desaparece de la lista. La lista desaparece cuando ya no queda nada por revisar.

Nunca se propone fusionar a alguien por tener una dirección parecida a otra que conoces, como acme-corp.example y acmecorp.example. Solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se propone unir dos direcciones de dominios diferentes si hay algo más que las relacione, como las mismas personas o un proyecto pequeño. Para nombres que solo coinciden en el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre en una dirección que no es tuya. Añade tus otras direcciones en Ajustes, en [Tus direcciones](settings.md#your-addresses).

Si lo único que coincide en distintos dominios es el nombre de pila, como en "Sam" y "Sam Lee", solo se propone unirlos si tienen el mismo teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une de una vez todos los pares de la lista, salvo los que hayas marcado como **No es la misma**. **Deshacer** justo después los separa de nuevo.

Para unir dos personas por tu cuenta, abre una de ellas y selecciona **⋯**, **Misma persona que…** y la otra persona. En la página de la persona fusionada aparece el motivo en **Fusionada a partir de**, con la opción **Deshacer** para separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y selecciona **Eliminar para siempre…**; después, pulsa **Eliminar**. Se elimina a esa persona y la información que tu Machine tiene sobre ella: su perfil, direcciones, datos consultados, los mensajes que solo intercambiasteis entre los dos y las notas sobre ella.

Las tareas relacionadas con esa persona se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo que enviaste a alguien, su dirección aparece como **Devuelto**, con la fecha, y otra dirección suya aparece en primer lugar. Si se conoce otra dirección, los borradores nuevos nunca se envían a la que se devolvió. Si es la única, la pantalla de envío te avisa, pero puedes enviar el mensaje igualmente.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 errores temporales en una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, LinkedIn y una ciudad, consultados como los [datos de la organización](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para obtener una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, dentro de **Seguridad**: **Buscar contactos de trabajo**.

Esto también detiene la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también detiene la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación de tus reuniones](calendar.md#ready-for-your-meetings)).

Si la consulta encuentra a esa persona, su página también muestra su texto de presentación, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación también los consulta; el texto de presentación solo aparece si la persona no tiene una biografía propia.

Tus conexiones se completan con información que ya han consultado: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare si Salesflare tiene una. Pasa el cursor por encima de la línea bajo su nombre para ver de dónde procede la información.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión de tus chats de Telegram: hasta 50 al día de cada uno, solo para personas que ya estén en tu Graph. No se les envía nada. Una importación de cumpleaños de Facebook añade la foto de perfil de alguien que no tenga foto cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con el perfil de esa persona. Nunca se comparten las fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas a ti o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propia fila.

Sobre ti muestra tus direcciones y de dónde viene cada una. Puedes cambiarlas en **Ajustes**, dentro de Cuenta. Para enviar tus datos de contacto a un compañero o amigo, selecciona **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también tiene que haber indicios por tu parte, como tus propios mensajes o reuniones con esa persona. No hace falta que confirmes nada. ¿No es correcto? **Editar** en su página lo soluciona, o puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. The Machine aprende de tus cambios.

## Lo que sabe de alguien

La información sobre esa persona aparece en su página, en **Datos sobre esta persona**; Aprendizaje contiene los datos generales. **Añadir** incorpora otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite modificarlo en el momento.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, desplegable justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: un rol, dónde trabajan, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y la fuente; toca la fuente para leer el mensaje.

Si una línea no es correcta, puedes arreglarla ahí mismo desde **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas; **Mostrar más** muestra el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto junto a su nombre en la lista de Personas y, arriba, **4 personas actualizadas hoy** indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

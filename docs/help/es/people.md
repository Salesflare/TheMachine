---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 396d8f1f0ae73f3f
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, etiquetas e importaciones funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Un buzón compartido (info@, atención al cliente, el nombre de una tienda) cuenta para la organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo os mantenéis en contacto («Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct.»). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el contacto más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo aparece lo siguiente:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con su fuente (Google contacts, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si forma parte de tu familia o tu Fleet, con **Ver en Fleet**.
- **También en**: otros sitios donde habláis. **Slack** la abre en Slack o en el hilo más reciente que tengas con ella en Slack.
- Las **Personas** y los **Proyectos** de los que forma parte, los asuntos **Pendiente entre ambos** (promesas por ambas partes, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de alguien se vinculan automáticamente cuando está claro que son de la misma persona, por ejemplo, un correo de trabajo con su dirección personal en copia. También se vinculan cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste allí y coincide su empresa o apellido.

Si una página muestra **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: qué se decidió, pidió, planeó o prometió, con los nombres de todas las personas. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día comparten una fecha que indica cuántos hay, y se abren juntos.

**Editar** te permite expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a dejarlo en sus manos.

La preparación de reuniones usa este resumen, pero solo las líneas de la categoría de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de lo más reciente a lo más antiguo: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios en proyectos. Los chips de arriba muestran una fuente cada vez. **Mostrar más** carga los anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, ordenadas de la más cercana a la más lejana. **Mostrar todos los próximos** muestra las demás. En una reunión aparecen todas las personas que asistieron, una vez cada una. Si tiene notas o una transcripción, muestra **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son tuyas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de Cronología, añade lo que han compartido tus compañeros, e indica quién compartió cada elemento; **Míos** muestra solo los tuyos.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el chat en sí, desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el campo para escribir abajo. La respuesta se envía al mismo chat de LinkedIn, WhatsApp, Slack y otras aplicaciones.

Un correo al que puedes responder se abre como un hilo, con el mensaje más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** rellenados.

En un hilo de correo, el asunto aparece arriba en grande y cada mensaje, en una tarjeta. El más reciente aparece arriba de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. En un hilo largo aparecen el primer y el último mensaje. Haz clic en **mensajes anteriores** para ver el resto. Toca **para …** debajo del remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca la parte superior de un chat o un correo, como en WhatsApp, para abrir **Información de la conversación**: con quién es, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (usa **Mostrar tareas hechas** para ver las terminadas), las fotos, archivos y enlaces que incluyen sus mensajes, sus personas y todas las organizaciones que tiene el Graph para ellas, junto con sus dominios.

Cada persona u organización abre su propia página. Atrás vuelve a Información de la conversación, al punto donde lo dejaste, y después a la conversación. Si haces clic en el nombre de un remitente en un hilo de correo, también se abre su página. Las personas que el Graph aún no conoce aparecen sin enlace.

En un grupo, un canal o un correo dirigido a varias personas, el grupo aparece arriba con su propio nombre (un canal de Slack aparece como #nombre), no con el nombre o la foto de quien escribió por última vez. En un grupo de Telegram aparece su propia foto. En su información se muestra primero, por nombre y de más reciente a más antiguo, todo el mundo que ha escrito en él; después aparecen los demás miembros de WhatsApp, Telegram o Slack. Cada mensaje muestra la foto de quien lo envió o sus iniciales.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro, para abrirla de la misma manera. En una pantalla ancha, la lista permanece a la izquierda y la conversación se abre al lado. Usa las flechas arriba y abajo para cambiar de conversación. Las conversaciones a las que no puedes responder desde aquí también se abren para que puedas leerlas, con una línea abajo que explica por qué: por ejemplo, una publicación tuya en un canal de Slack, ya que desde aquí solo se puede responder a una persona.

Un chat tiene el aspecto de una app de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la app, su nombre y, debajo, la app. La conversación ocupa la pantalla y los mensajes más recientes aparecen abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para empezar una línea nueva. En un móvil, Intro añade una línea y el teclado solo se abre cuando tocas el campo.

En un móvil, un mensaje se abre en su propia pantalla. Toca la flecha hacia atrás, arriba a la izquierda, o usa el botón Atrás del móvil para volver a la lista donde estabas.

La respuesta a un correo tiene el aspecto de la de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir; el cursor aparecerá en el texto. El icono que aparece antes de los nombres cambia entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección, o su × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo de tu texto.

La flecha hacia atrás vuelve al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en el menú ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o arriba, en la respuesta a un correo. En un móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo; los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro con una × para quitarlo. WhatsApp admite un archivo por mensaje y lo que escribas aparece debajo. En un correo puedes adjuntar hasta cinco.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, e incluye el correo y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con la ×.

Pulsa la chispa (**Crea un borrador por mí**) para crear un borrador que puedes cambiar. No se envía nada hasta que pulses enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la app (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, ese menú también incluye **Información de la conversación** y **Abrir en**.

Si cierras la ventana sin enviar, tu texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, queda pendiente en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes que comparten tus compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran las personas según su Tipo, que aparece en su página. Se aplica la opción que elijas (**Editar**). Si no eliges ninguna, tu familia y amigos, y la familia o los amigos que tengas (tu mujer, tu padre), se consideran contactos personales, independientemente de la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

**Nueva persona**, arriba en Personas, o **+** en la barra superior desde un móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario te lo muestra primero para que puedas abrir esa ficha. **Añadir** abre la nueva página.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se vincula a su ficha.

## Editar a alguien

**Editar**, arriba en su página, te permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** conserva los cambios; **Cancelar** deja todo como estaba.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Vacía un campo para volver a usar el valor consultado. Si vacías el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: elige **Subir una imagen**, selecciona una de las fotos que se hayan encontrado o elige **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o el gesto de pinza para alejarla hasta que quepa entera. Las fotos grandes del móvil se reducen y se giran automáticamente para que queden derechas. **Guardar** muestra la nueva foto en todas partes al instante. Se queda en tu Machine.

## Fusionar dos personas

Cuando dos personas podrían ser la misma, en sus páginas aparece una pregunta para confirmarlo y, arriba en Personas, se muestra cuántos posibles duplicados hay. **Revisar** los abre en **¿Misma persona?**. **Fusionar** los une, con todos sus mensajes, notas, roles y proyectos. **No es la misma** los mantiene separados definitivamente. Tu respuesta aparece durante un momento en el par y luego desaparece de la lista. La lista desaparece cuando ya no queda nada por preguntar.

Nunca se sugiere que alguien con una dirección que solo se parece a la de una persona conocida, como acme-corp.example y acmecorp.example, sea la misma persona. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se sugiere unir dos direcciones de dominios distintos cuando hay algo más que las relaciona, como las mismas personas o un proyecto pequeño. Para un nombre de pila solo (como «Sam» y «Sam Lee»), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se sugiere unir a alguien que use tu nombre con una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila entre dominios distintos, como «Sam» y «Sam Lee», solo se sugiere unirlos si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une todos los pares de la lista a la vez, excepto los que hayas marcado como **No es la misma**. Si usas **Deshacer** justo después, los separa de nuevo.

Para unir dos personas por tu cuenta, abre una de ellas y elige **⋯**, **Misma persona que…** y la otra persona. En la página de la persona fusionada, **Fusionadas desde** indica por qué se unieron y ofrece **Deshacer** para separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se elimina a la persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, mensajes que solo intercambiasteis entre vosotros y notas sobre ella.

Las tareas en las que participa se conservan, pero se elimina su nombre. No se volverá a añadir, tampoco al importar datos o crear una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo que envías a alguien, su dirección aparece como **Devuelto**, junto con la fecha, y otra dirección suya pasa a ocupar el primer lugar. Los borradores nuevos nunca se envían a esa dirección si se conoce otra. Si es la única, la hoja de envío te avisa, pero puedes enviar el correo igualmente.

Un correo se considera devuelto cuando el servidor de correo indica que la dirección no existe o tras 3 fallos temporales en una semana. El aviso desaparece cuando la persona vuelve a escribir desde esa dirección o cuando se envía un correo a esa dirección sin problemas.

## Cargo y foto

A las personas que tienen una dirección de empresa se les busca el cargo, la foto, el perfil de LinkedIn y la ciudad, igual que se buscan los [datos de la organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también desactiva la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación de tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando la búsqueda encuentra información, la página también muestra su descripción, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación de reuniones también la consulta, pero solo muestra la descripción si la persona no tiene una biografía propia.

Tus contactos se completan con la información que ya tienen: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Google contacts y Salesflare; y la foto de un contacto de Salesflare cuando la propia Salesflare la guarda. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade fotos de tus compañeros de empresa y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión de chats de Telegram: hasta 50 al día por cada aplicación, solo de personas que ya estén en tu Graph. No se les envía nada. Una importación de cumpleaños de Facebook añade la foto de perfil de las personas que no tienen foto cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, una copia pequeña de la foto de trabajo acompaña al registro compartido de una persona. Nunca se comparten las fotos de Google contacts, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus direcciones y números, también tus alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Al importar datos, se omite tu propia fila.

Sobre ti muestra tus direcciones e indica de dónde procede cada una. Cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No hace falta que lo confirmes. ¿Es incorrecto? **Editar** en su página lo corrige, o usa **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

La información sobre una persona aparece en su página, en **Información conocida**. En Aprendizaje se muestran los datos generales. **Añadir** guarda otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia ahí mismo.
- **No es sobre esta persona** lo convierte otra vez en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde el menú **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su ubicación anterior. Se muestran tres líneas; **Mostrar más** muestra el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un pequeño punto junto a su nombre en la lista de Personas. Arriba, **4 personas actualizadas hoy** indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

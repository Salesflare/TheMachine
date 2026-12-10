---
title: Personas
area: graph
summary: Todas las personas con las que tienes contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 73bc8ee4eb32d589
---
Todas las personas con las que tienes contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos masivos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre vuestro contacto («Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct.»). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo aparecen:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con la fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: otros sitios donde habláis. **Slack** abre su perfil en Slack o vuestro hilo más reciente en Slack.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambas direcciones, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, como cuando un correo de trabajo incluye su dirección personal en copia. También se unen si alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: lo que se decidió, pidió, planeó o prometió, con los nombres de todos. The Machine lo reescribe cuando hay novedades, solo para las personas con las que tienes contacto de verdad, y revisa cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no hay resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día comparten fecha e indican cuántos son, y se abren juntos.

**Editar** para decirlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo devuelve.

La preparación de reuniones usa este resumen, pero solo las líneas de la parte correspondiente a esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo no la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga las más antiguas.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que asistieron, una sola vez cada una. Las que tienen notas o una transcripción muestran **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son tuyas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros, con el nombre de quien lo compartió en cada elemento. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Si puedes responder a un chat, se abre como chat desde la cronología, la búsqueda o la bandeja de entrada, con el cuadro para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones. Si puedes responder a un correo, se abre su hilo, con **Responder**, **Responder a todos** y **Reenviar** debajo del mensaje más reciente. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** rellenados.

Los hilos de correo largos se abren con el mensaje más reciente arriba y muestran el primero y el último. Haz clic en **mensajes anteriores**, entre ambos, para ver el resto.

Toca la parte superior de un chat o correo, como en WhatsApp, para ver **Información de la conversación**: con quién hablas, su número o dirección y el canal, **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (usa **Mostrar las hechas** para ver las completadas), las fotos, archivos y enlaces de sus mensajes, sus personas y todas las organizaciones que Graph tiene asociadas a ellas, con sus dominios.

Cada elemento abre su propia página. Al volver, regresas a **Información de la conversación** donde la dejaste y, desde ahí, a la conversación. El nombre del remitente en un hilo de correo también abre su página. Las personas que Graph aún no reconoce aparecen sin enlace.

En un grupo, un canal o un correo dirigido a varias personas, arriba aparece el grupo, no la foto de uno de sus miembros. Los grupos de Telegram muestran su propia foto. En la información aparecen primero, de más reciente a más antiguo, todos los que han escrito en el grupo; después, el resto de los miembros de WhatsApp, Telegram o Slack, por nombre. Cada mensaje muestra la foto de quien lo envió o sus iniciales.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro, para abrirla del mismo modo. En una pantalla ancha, la lista se queda a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para cambiar de conversación.

Los chats tienen el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona, el icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla, con el mensaje más reciente abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para saltar de línea. En el móvil, Intro añade una línea y el teclado solo se abre cuando tocas el campo.

En el móvil, cada mensaje se abre en una pantalla propia. Toca la flecha para volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista donde estabas.

Las respuestas a correos tienen el aspecto de una aplicación de correo. El asunto aparece arriba y el hilo, antes del cuadro de respuesta, para que puedas leerlo. Pulsa **Responder**, **Responder a todos** o **Reenviar** debajo para escribir. Usa la flecha junto a **Para** para añadir los campos Cc y Cco. Elimina a alguien con la × junto a su nombre o escribe una dirección para añadirlo. Tu firma aparece debajo del texto y el correo al que respondes se cita debajo, como en las aplicaciones de correo. Pulsa **•••** para verlo.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la barra de herramientas de un correo. En el móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo; en otros chats solo puedes enviar texto. Cada archivo aparece encima del cuadro, con una × para quitarlo. WhatsApp permite un archivo por mensaje, y el texto que escribas va debajo. En un correo puedes adjuntar hasta cinco.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no dentro del hilo, con el correo y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con la ×.

Pulsa la chispa (**Crea un borrador por mí**) para crear un borrador que puedes modificar. No se envía nada hasta que pulses el botón de enviar. El menú **⋮**, arriba a la derecha, incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, también encontrarás ahí **Información de la conversación** y **Abrir en**.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, se queda en una tarea para que puedas enviarlo desde ahí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes compartidos por tus compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Si eliges uno (**Editar**), prevalece tu elección. Si no, tu familia y tus amistades, así como los familiares o amigos para ti (una esposa, un padre), se consideran personales, sea cual sea la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Usa **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si alguien parecido ya aparece en Graph, el formulario lo muestra primero para que puedas abrir esa ficha en vez de crear otra. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque aún no haya mensajes. Su primer mensaje la vincula.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, su relación contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar. Las notas se conservan al fusionar personas. **Guardar** conserva los cambios; **Cancelar** los descarta.

Los cambios que hagas se conservan aunque se vuelvan a consultar sus datos, y también después de **Fusionar** y **Deshacer**. Borra el contenido de un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella y elige **Subir una imagen**, una de las fotos encontradas o **Quitar imagen**. Se queda en tu Machine.

## Fusionar a dos personas

Cuando dos personas podrían ser la misma, en sus páginas aparece una pregunta para confirmarlo y, en la parte superior de Personas, se indica cuántas posibles duplicadas hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, junto con todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento junto a la pareja y, después, esta desaparece de la lista. La lista desaparece cuando ya no queda nada que preguntar.

Nunca se sugiere que alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example frente a acmecorp.example, sea la misma persona. Solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a alguien de dos dominios, porque cualquiera puede escribirlo. Solo se sugieren dos direcciones de dominios distintos cuando hay otro vínculo, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila («Sam» y «Sam Lee»), hace falta algo más: la misma empresa, el mismo teléfono o el mismo perfil de LinkedIn.

Nunca se sugiere que alguien que use tu nombre con una dirección que no es tuya sea la misma persona. Añade tus otras direcciones en Ajustes, en [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como «Sam» y «Sam Lee», solo se sugieren como la misma persona si tienen el mismo teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo ajeno a tu empresa y un chat personal que solo comparten un nombre no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une de una vez todas las parejas de la lista, excepto las que marcaste como **No es la misma**. **Deshacer** las separa todas de nuevo si lo haces justo después.

Para unir a dos personas, abre una de sus páginas y selecciona **⋯**, **Misma persona que…** y la otra persona. En la página de la persona unida aparece el motivo en **Unida a partir de**, con **Deshacer** para separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y selecciona **Eliminar para siempre…** y, después, **Eliminar**. Se elimina a esa persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, los mensajes que solo intercambiasteis entre vosotros y tus notas sobre ella.

Las tareas relacionadas se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook con su nombre o dirección. No se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo que has enviado a alguien, su dirección aparece como **Devuelto**, con la fecha, y se muestra primero otra dirección suya. Si se conoce otra dirección, los borradores nuevos nunca se envían a la que se ha devuelto. Si es la única, la pantalla de envío te avisa, pero puedes enviar el correo de todas formas.

Un correo cuenta como devuelto si el servidor indica que la dirección no existe o tras 3 fallos temporales en una semana. Deja de aparecer como devuelto si esa persona vuelve a escribir desde esa dirección o si se consigue enviar un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, LinkedIn y una ciudad, consultados como se explica en [Datos de la organización](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta función en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también detiene la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también detiene la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparación de reuniones](calendar.md#ready-for-your-meetings)).

Cuando la consulta encuentra información, la página también muestra su descripción, desde cuándo ocupa su puesto actual y sus dos puestos anteriores. La preparación de reuniones también la consulta, pero solo muestra la descripción cuando la persona no tiene una biografía propia.

Tus contactos se completan con datos que ya han consultado otros servicios: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si el servicio tiene una. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se importan mediante la sincronización de WhatsApp y la conexión con tus chats de Telegram: hasta 50 al día en cada servicio, solo de personas que ya estén en Graph. No se les envía nada. Al importar cumpleaños de Facebook, se añade la foto de perfil de quien no tenga una cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo de cada persona. Nunca se comparten las fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propia fila.

Sobre ti muestra tus direcciones y de dónde viene cada una. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, selecciona **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta que conste por tu parte, por ejemplo, en tus mensajes o reuniones con esa persona. No hace falta que confirmes nada. ¿Hay un error? **Editar** en su página lo corrige, o puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Qué sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Información conocida**; los datos generales se guardan en Aprendizaje. **Añadir** agrega otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia ahí mismo.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, plegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa persona, organización o proyecto: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, usa **⋯** para corregirla ahí mismo: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; **Mostrar más** muestra el resto.

Las personas cuyos datos ha actualizado tu Machine hoy tienen un punto pequeño en la lista de Personas. En la parte superior de la lista aparece **4 personas actualizadas hoy**, con sus nombres. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

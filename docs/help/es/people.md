---
title: Personas
area: graph
summary: Todas las personas con las que tienes contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: a9643c6e67018300
---
Todas las personas con las que tienes contacto, de las más cercanas a las demás, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos no añaden a nadie hasta que respondes. Aparecen debajo de la lista, en Remitentes ocultos: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como parte de su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea que indica cómo os mantenéis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. También aparece su **Cumpleaños**, junto con la fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengas con esa persona.
- Las **Personas** y los **Proyectos** de los que forma parte, lo **Pendiente entre ambos** (promesas en ambas direcciones, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si un correo del trabajo lleva su dirección personal en copia. También se unen cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: qué se decidió, pidió, planeó o prometió, y quién participó. The Machine lo reescribe cuando hay novedades, solo para las personas con las que tienes contacto de verdad, y comprueba cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición retirada.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día comparten una fecha con el número de mensajes y se abren juntos.

**Editar** el resumen te permite expresarlo a tu manera. Si hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a darle el resumen.

La preparación de reuniones lo usa, pero solo las líneas de la categoría de esa tarea (Trabajo o Personal). El resumen permanece en tu Machine; tu equipo nunca lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y movimientos de proyectos. Las etiquetas de arriba muestran una fuente cada vez. **Mostrar más** carga las anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que asistieron, una sola vez cada una. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son privadas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros de equipo; cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. **Responder**, en la parte inferior, abre una ventana de respuesta en ese mismo lugar. La respuesta a un correo aparece en su hilo, con **Para** y **Asunto** completados. Las respuestas a chats van al mismo chat de LinkedIn, WhatsApp, Slack y otros servicios similares. En tus propios mensajes aparece **Hacer seguimiento**. La conversación ocupa la ventana encima del cuadro de texto, con los mensajes más recientes abajo. Desplázate hacia arriba para ver los anteriores.

Escribe la respuesta en el cuadro o pulsa **Crea un borrador por mí** para obtener un borrador que puedas cambiar. No se envía nada hasta que pulses **Enviar ahora** o **Enviar más tarde**. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, queda pendiente en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece donde The Machine puede enviar la respuesta. No está disponible para reuniones, notificaciones ni mensajes compartidos por compañeros de equipo.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según el tipo que aparece en su página. Se aplica la opción que elijas tú (**Editar**). Si no eliges ninguna, tu familia y tus amigos, así como quienes sean familiares o amigos tuyos (tu mujer, tu padre), se clasifican como Personal, sin importar desde qué dirección escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario te lo muestra primero para que puedas abrir esa ficha en su lugar. **Añadir** abre la nueva página.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se vincula a su ficha.

## Editar a alguien

**Editar**, en la parte superior de su página, te permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, la relación que tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** conserva los cambios y **Cancelar** los descarta.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también después de **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una que se haya encontrado para esa persona o **Quitar imagen**. La foto permanece en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, en su página se pregunta si son la misma persona, y en la parte superior de Personas se indica cuántas posibles duplicadas hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en el par y luego este desaparece de la lista. La lista desaparece cuando ya no queda nada por revisar.

Nunca se propone como la misma persona a alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para fusionar personas de dos dominios, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos cuando hay otro vínculo, como las mismas personas o un proyecto pequeño. Para un nombre de pila por sí solo («Sam» y «Sam Lee»), hace falta algo más: la misma empresa, el mismo teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre con una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si lo único que coincide en distintos dominios es el nombre de pila, como «Sam» y «Sam Lee», solo se proponen si tienen el mismo teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila en una reunión creada a partir de un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se vincula con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común no se unen automáticamente: aparecen como una pregunta.

**Fusionar todo** une de una vez todos los pares de la lista, excepto los que hayas marcado como **No es la misma**. Si pulsas **Deshacer** justo después, se separan todos de nuevo.

Para unir dos personas por tu cuenta, abre una de ellas y luego pulsa **⋯**, **Misma persona que…** y elige la otra. En la página de la persona unida, el apartado **Fusionada desde** explica el motivo, y **Deshacer** permite volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se elimina a la persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, mensajes que solo os conciernen a los dos y notas sobre ella.

Las tareas en las que participa se mantienen, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook con su nombre o dirección. No se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo enviado a alguien, su dirección aparece como **Devuelto**, con la fecha, y se muestra primero otra dirección suya. Si se conoce otra dirección, los nuevos borradores nunca se envían a la devuelta. Si es la única, la pantalla de envío te avisa, pero puedes enviarlo igualmente.

Se considera que un correo se ha devuelto cuando el servidor de correo indica que la dirección no existe o tras 3 fallos temporales durante una semana. El aviso se quita cuando esa persona vuelve a escribir desde esa dirección o cuando se consigue enviar un correo a ella.

## Cargo y foto

A las personas con una dirección de empresa se les consulta el cargo, la foto, LinkedIn y la ciudad, como se explica en [datos de la organización](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para obtener la foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparar tus reuniones](calendar.md#ready-for-your-meetings)).

Si la consulta encuentra información, la página también muestra su descripción, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación de reuniones también usa esta información, pero solo muestra la descripción si la persona no tiene una biografía propia.

Tus contactos se completan con la información que ya ofrecen: cargo, teléfono y zona horaria de Slack; biografía y ubicación de X; titular y foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare si el propio contacto tiene una. Pasa el cursor por encima de la línea bajo su nombre para ver de dónde procede la información.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se importan mediante la sincronización de WhatsApp y la conexión a los chats de Telegram: hasta 50 al día de cada servicio, solo de personas que ya están en tu Graph. No se les envía nada. Al importar los cumpleaños de Facebook, se añade la foto de perfil de una persona que no tenga foto cuando la guardas ([Rutinas](routines.md)). Todo permanece en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con la ficha de la persona. Nunca se comparten las fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a una persona con una de tus direcciones, se abre **Sobre ti** y se omite tu propia fila al importar.

Sobre ti muestra tus direcciones y de dónde procede cada una. Cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero de equipo o a un amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las relaciones que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican esa relación, como un cargo. No basta con que alguien diga que es tu contable o tu cliente: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No espera a que se lo confirmes. ¿Hay algún error? **Editar** en su página lo corrige, o puedes pulsar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Qué sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Datos conocidos**. En **Aprendizaje** se guardan los datos generales. **Añadir** permite guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia directamente.
- **No es sobre esta persona** vuelve a convertirlo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, en la sección contraída justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa persona, organización o proyecto: una relación, dónde trabaja alguien, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea muestra la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, el menú **⋯** permite corregirla directamente: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas; **Mostrar más** muestra las demás.

Si tu Machine ha actualizado hoy la información de alguien, aparece un punto pequeño junto a su nombre en la lista de Personas, y el encabezado **4 personas actualizadas hoy** las indica. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

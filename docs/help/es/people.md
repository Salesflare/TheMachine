---
title: Personas
area: graph
summary: Todas las personas con las que tienes contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1ee1b98bceea2f0b
---
Todas las personas con las que tienes contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos masivos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta para su organización, no como persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo estáis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar, 27 oct"). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días", y el contacto anterior, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo encontrarás:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. Aquí también aparece su **Cumpleaños**, junto con su origen (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si forma parte de tu familia o tu Fleet, con **Ver en Fleet**.
- **También en**: otros sitios donde hablas con esa persona. **Slack** la abre en Slack o abre el hilo más reciente que tienes con ella en Slack.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, un correo del trabajo con su dirección personal en copia. También se unen cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste allí y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas líneas breves al principio de la página de una persona: lo que se decidió, pidió, planeó o prometió, con los nombres de todos. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente tienes contacto, y comprueba cada línea primero. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como un nuevo plazo o una solicitud que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten una fecha con el número de mensajes y se abren juntos.

**Editar** para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a dejar que se encargue.

La preparación de reuniones usa este resumen, solo las líneas de la parte de esa tarea que corresponda a Trabajo o Personal. Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una cronología, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga los anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra el resto. En cada reunión aparecen sus asistentes, una vez cada persona. Si hay notas o una transcripción, aparece **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son tuyas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo** encima de la cronología añade lo que han compartido tus compañeros, con el nombre de quien compartió cada elemento. **Míos** muestra solo los tuyos.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Si puedes responder a un chat, se abre el chat desde la cronología, Buscar, la Bandeja de entrada o una tarea, con el cuadro para escribir abajo. La respuesta se envía al mismo chat de LinkedIn, WhatsApp, Slack y otros servicios.

Si puedes responder a un correo, se abre el hilo con el mensaje más reciente desplegado y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con **Para** y **Asunto** ya rellenados.

En un hilo de correo, el asunto aparece en grande arriba y cada mensaje, en una tarjeta, con el más reciente en la parte superior de la pantalla. Los mensajes anteriores se contraen en una línea. Toca uno para abrirlo. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …** debajo del remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío de la cabecera de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo el control que pulses se resalta brevemente.

En la Bandeja de entrada, en una pantalla grande, la información de la conversación se abre junto a la conversación. En un móvil, se abre en una pantalla propia. Desplázate hacia abajo para ver las secciones siguientes.

La información de la conversación muestra con quién es, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (usa **Mostrar hechas** para ver las completadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Cada elemento abre su propia página. Al volver, regresas a la información de la conversación en el punto donde la dejaste y, después, a la conversación. El nombre de un remitente en un hilo de correo también abre su página. Las personas que Graph aún no reconoce aparecen sin enlace.

Los grupos, canales y correos dirigidos a varias personas muestran su propio nombre arriba (un canal de Slack aparece como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto cuando está disponible. La información de la conversación muestra primero, de más recientes a más antiguos, a quienes han escrito; después, al resto de miembros que indica el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo envió.

En la Bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla grande, la lista se queda a la izquierda y la conversación se abre al lado. Las flechas arriba y abajo te permiten cambiar de conversación. Las conversaciones a las que no puedes responder desde aquí también se abren para que las leas, con una línea abajo que explica por qué. Por ejemplo, una publicación tuya en un canal de Slack, ya que desde aquí las respuestas se envían a una sola persona.

Si el único nombre procede de la parte de una dirección de correo anterior a la @, la Bandeja de entrada, la cabecera de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente proporciona un nombre visible o Graph conoce el nombre, se muestra el nombre.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto con Cargando… y **Reintentar** si no se puede acceder.

Los chats tienen el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona con el icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla y el mensaje más reciente aparece abajo. Desplázate hacia arriba para ver los mensajes anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para empezar una línea nueva. En un móvil, Intro añade una línea y el teclado solo se abre cuando tocas el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir abajo.

En un móvil, un mensaje se abre en una pantalla propia. Toca la flecha para volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista donde la dejaste.

Las respuestas por correo tienen el aspecto de las de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir. El cursor aparece en el texto. El icono delante de los nombres cambia entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección, o la × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje. El hilo sigue arriba y tu foto aparece junto a la respuesta. Los destinatarios aparecen en una sola línea. Haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta, y durante unos segundos puedes **Deshacer**.

En un móvil o después de **Abrir en ventana emergente**, la flecha para volver te lleva al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la parte superior de una respuesta por correo. En un móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo. Los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro con una × para quitarlo. WhatsApp permite un archivo por mensaje y el texto que escribas se envía debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, con el mensaje y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con la ×.

Pulsa el icono de destellos (**Crea un borrador por mí**) para obtener un borrador que puedes cambiar. No se envía nada hasta que pulses Enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, ese menú también incluye **Información de la conversación** y **Abrir en**.

Después de pulsar Enviar, la conversación permanece abierta y tu mensaje aparece enseguida abajo a la derecha, con el estado "Enviando…" hasta que se envía. Si no se envía, aparece **No enviado**. Pulsa **Reintentar** para volver a enviarlo. El mensaje permanece en la conversación cuando la abres más tarde, antes de que la aplicación se sincronice.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envías. Si no se puede configurar **Enviar más tarde** o reenviar un mensaje, queda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes compartidos por compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Si eliges una opción (**Editar**), prevalece sobre las demás. Si no, tu familia y amigos, y quienes son familia o amigos tuyos (tu mujer, tu padre), se consideran Personal, independientemente de la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

**Nueva persona**, en la parte superior de Personas, o **+** en la barra superior de un móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo muestra primero para que puedas abrir esa página en su lugar. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje la vincula.

## Editar a alguien

**Editar**, en la parte superior de su página, te permite cambiar el nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, la relación que tiene contigo y si es Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar. Las notas se conservan al fusionar personas. **Guardar** aplica los cambios y **Cancelar** los descarta.

Tus cambios se conservan aunque vuelvas a buscar sus datos, y también al usar **Fusionar** y **Deshacer**. Vacía un campo para volver a usar el valor encontrado. Si vacías el nombre, vuelve a aparecer el que figura en sus mensajes.

Para cambiar la foto, haz clic en ella. **Subir una imagen**, elegir una de las fotos encontradas o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y ajusta el zoom con el control deslizante, la rueda del ratón o pellizcando la pantalla, hasta que quepa toda la imagen. Las fotos grandes del móvil se reducen y se giran correctamente. **Guardar** muestra la nueva foto en todas partes de inmediato. Se queda en tu Machine.

## Fusionar a dos personas

Cuando dos personas podrían ser la misma, su página pregunta si lo son y, en la parte superior de Personas, se muestra cuántos posibles duplicados hay. **Revisar** las abre en **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece durante un momento en la pareja y, después, esta desaparece de la lista. La lista desaparece cuando ya no queda nada por revisar.

Nunca se propone como la misma persona a alguien cuya dirección solo se parece a una que conoces, como acme-corp.example y acmecorp.example. Solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para unir personas de dominios distintos, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos cuando hay otro vínculo, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre en una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Cuando solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se proponen si tienen el mismo teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se une una dirección compartida, como info@ o una lista de correo, con las personas que escriben desde ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre no se unen automáticamente. Se muestran como una pregunta.

**Fusionar todo** une de una vez todas las parejas de la lista, excepto las que marcaste con **No es la misma**. Si pulsas **Deshacer** justo después, se separan de nuevo.

Para unir dos personas por tu cuenta, abre una de ellas y selecciona **⋯**, **Misma persona que…** y la otra. En la página de una persona unida se indica el motivo en **Unida a partir de**, con la opción **Deshacer** para separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se eliminan la persona y todo lo que tu Machine sabe de ella: su ficha, direcciones, datos encontrados, los mensajes que solo intercambiasteis entre vosotros y las notas sobre ella.

Las tareas relacionadas con esa persona se conservan, pero se quita su nombre. No se volverá a añadir, ni siquiera mediante una importación o una tarea de cumpleaños de Facebook que incluya su nombre o dirección. No se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo que envías a alguien, su dirección aparece como **Devuelto**, junto con la fecha, y se muestra antes otra dirección suya. Los borradores nuevos nunca se envían a esa dirección si se conoce otra. Si es la única, la pantalla de envío te avisa, pero puedes enviarlo igualmente.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe o tras 3 errores temporales en una semana. Se quita el aviso cuando esa persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, su perfil de LinkedIn y ciudad, que se buscan como los [datos de una organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección del trabajo, nunca la dirección en sí. Desactívalo en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Así también se desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Prepárate para tus reuniones](calendar.md#ready-for-your-meetings)).

Si la búsqueda encuentra a esa persona, su página también muestra su descripción, desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación de reuniones también la consulta. Solo usa la descripción cuando la persona no tiene una biografía propia.

Tus contactos se completan con datos que ya han consultado otros servicios: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare, y la foto de un contacto de Salesflare si el servicio guarda una. Pasa el cursor por la línea debajo del nombre para ver de dónde procede.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram de las personas se obtienen mediante la sincronización de WhatsApp y la conexión con tus chats de Telegram: hasta 50 búsquedas al día en cada servicio, solo para personas que ya están en tu Graph. Los grupos de WhatsApp comparten ese límite diario. Al importar cumpleaños de Facebook, se añade la foto de perfil de alguien que no tenga foto cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, una copia pequeña de la foto del trabajo se incluye en el registro compartido de una persona. Nunca se incluyen fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propia fila.

Sobre ti muestra tus direcciones y de dónde procede cada una. Cámbialas en **Ajustes**, en Cuenta. Para compartir tu contacto con un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las relaciones que tu Machine detecta en tus mensajes aparecen en la página de esa persona, bajo **Para ti**, junto con las palabras que indican la relación, como un cargo. Decir que alguien es tu contable o cliente no basta: también hacen falta indicios por tu parte, como tus propios mensajes o reuniones con esa persona. No espera a que se lo confirmes. ¿No es correcto? **Editar** en su página lo corrige, o puedes usar **⋯** en su línea de **Cambios recientes**. Aprende de tus cambios.

## Qué sabe sobre alguien

Los datos sobre una persona aparecen en su página, en **Datos conocidos**. Aprendizaje guarda los datos generales. **Añadir** guarda otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia en el momento.
- **No es sobre** esa persona lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ella: una relación, dónde trabaja alguien, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y el origen. Toca el origen para leer el mensaje.

Si una línea no es correcta, usa **⋯** para corregirla en el momento: **Editar**, **Quitar**, **No es sobre** esa persona o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas; **Mostrar más** enseña el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto pequeño junto a su nombre en la lista de Personas, y **4 personas actualizadas hoy** las muestra en la parte superior de la lista. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: e85f06a458922f53
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) cuenta como su organización, no como una persona, incluso después de escribirle.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo estáis en contacto ("Habláis a diario · último contacto ayer · próxima reunión el mar., 27 oct."). El contacto reciente se muestra como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días"; si es anterior, aparece la fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo encontrarás:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con su origen (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde habláis. **Slack** abre su perfil en Slack o el último hilo que habéis tenido allí.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de alguien se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si un correo de trabajo incluye su dirección personal en copia. También ocurre cuando alguien con quien chateas reserva una llamada mediante el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: lo que se decidió, pidió, planeó o prometió, con los nombres de todos. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea antes. Normalmente, una vez al día; en unas horas si cambia algún asunto con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, no se incluye. Si no hay nada concreto que decir, no hay resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten una fecha con el número de mensajes y se abren juntos.

**Editar** te permite expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a dejarlo en sus manos.

La preparación de reuniones también usa el resumen, pero solo las líneas de la parte de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que asistieron, una sola vez cada una. Las reuniones con notas o transcripción indican **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son privadas: el Graph del equipo solo muestra lo que permiten tus reglas de uso compartido. En una página, **Equipo**, encima de la Cronología, añade lo que hayan compartido tus compañeros. Cada elemento indica quién lo compartió. **Míos** muestra solo los tuyos.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el chat, desde la cronología, la búsqueda o la bandeja de entrada, con el campo para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones. Un correo al que puedes responder se abre en su hilo, con el mensaje más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** ya rellenados.

En un hilo de correo, el asunto aparece en grande arriba y cada mensaje se muestra en una tarjeta, con el más reciente al principio de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje; haz clic en **mensajes anteriores** para ver el resto. Toca **para …** debajo del remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca la parte superior de un chat o un correo, como en WhatsApp, para ver **Información de la conversación**: con quién hablas, su número o dirección y el canal, **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (usa **Mostrar hechas** para ver las terminadas), las fotos, archivos y enlaces de sus mensajes, las personas relacionadas y todas las organizaciones que Graph tenga asociadas, con sus dominios.

Cada elemento abre su propia página. Al volver, regresas a Información de la conversación en el punto donde lo dejaste y, desde ahí, a la conversación. El nombre del remitente en un hilo de correo también abre su página. Las personas que Graph aún no reconoce aparecen sin enlace.

En un grupo, canal o correo dirigido a varias personas, el grupo aparece arriba con su propio nombre (un canal de Slack se muestra como #nombre), no con el nombre o la foto de quien escribió el último mensaje. Los grupos de Telegram muestran su propia foto. En la información del grupo aparecen primero, por nombre y de más recientes a más antiguos, todos los que hayan escrito. Después aparecen los demás miembros de WhatsApp, Telegram o Slack. Cada mensaje muestra la foto del remitente o sus iniciales.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla ancha, la lista permanece a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para cambiar de conversación.

Los chats se parecen a los de una aplicación de mensajería. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla, con los mensajes más recientes abajo; desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar el mensaje, o Mayús+Intro para saltar de línea. En un móvil, Intro añade una línea nueva y el teclado solo se abre al tocar el campo.

En un móvil, cada mensaje se abre en su propia pantalla. Toca la flecha para volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista donde estabas.

Las respuestas a correos tienen el aspecto de las de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir; el cursor aparecerá en el texto. El icono que aparece antes de los nombres permite alternar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o la × para quitarlo. Tu firma y el correo citado, ocultos tras **•••**, aparecen debajo del texto.

La flecha para volver regresa al hilo y guarda lo que hayas escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en el menú ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o arriba en una respuesta de correo. En un móvil, la cámara que aparece al lado sirve para hacer una foto; en un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp y correo; los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro, con una × para quitarlo. WhatsApp admite un archivo por mensaje y lo que escribas se envía debajo. En los correos puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no dentro del hilo, con el mensaje y sus archivos adjuntos debajo del texto. Quita un archivo adjunto con la ×.

Pulsa la chispa (**Crea un borrador por mí**) para generar un borrador que puedes modificar. No se envía nada hasta que pulses el botón de envío. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Los mensajes a los que no puedes responder también incluyen **Información de la conversación** y **Abrir en**.

Si cierras la ventana sin enviar el mensaje, se guardará para la próxima vez. Aparecerá en Actividad como cualquier mensaje que envíes. Si no se puede enviar, se guardará en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes compartidos por tus compañeros no tienen esa opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Si eliges una opción (**Editar**), esa elección prevalece. Si no, tu familia y tus amigos, y quienes sean familia o amigos tuyos (tu mujer, tu padre), se consideran Personal, escriban desde la dirección que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** en la parte superior de Personas o **+** en la barra superior de un móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo mostrará primero para que puedas abrir esa página en lugar de crear otra. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se asociará a su página.

## Editar a alguien

**Editar**, en la parte superior de su página, te permite cambiar su nombre, cargo, organización, ubicación, perfil de LinkedIn, teléfonos y correos, qué relación tiene contigo y si es Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** aplica los cambios y **Cancelar** los descarta.

Tus cambios se conservan, incluso cuando se vuelven a consultar sus datos y después de **Fusionar** y **Deshacer**. Vacía un campo para volver a usar el valor consultado. Si dejas el nombre vacío, se recuperará el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: elige **Subir una imagen**, selecciona una de las fotos encontradas o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y acércala o aléjala con el control deslizante, la rueda del ratón o un gesto de pellizco, hasta que quepa toda la imagen. Las fotos grandes del móvil se reducen automáticamente y se giran en la dirección correcta. **Guardar** actualiza la foto en todas partes. Se queda en tu Machine.

## Fusionar dos personas

Cuando dos personas podrían ser la misma, su página te pregunta si lo son, y en la parte superior de Personas aparece el número de posibles duplicados. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, incluidos todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en la pareja y, después, esta desaparece de la lista. La lista desaparece cuando ya no queda nada por revisar.

Nunca se propone como la misma persona a alguien con una dirección que solo se parece a una que ya conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para relacionar a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se propone unir dos direcciones de dominios distintos cuando hay otro vínculo, como personas en común o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre con una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, en [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se propone unirlos cuando tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te preguntará. The Machine nunca abre un enlace para averiguarlo.

Nunca se une una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre tampoco se unen automáticamente: aparecen como una pregunta.

**Fusionar todo** combina de una vez todas las parejas de la lista, excepto las que hayas marcado como **No es la misma**. Si pulsas **Deshacer** justo después, volverán a separarse.

Para unir dos personas por tu cuenta, abre una de ellas y luego elige **⋯**, **Misma persona que…** y la otra persona. La página de la persona fusionada indica el motivo en **Fusionada desde**, con la opción **Deshacer** para separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se borrarán la persona y lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, los mensajes que solo intercambiasteis entre vosotros y las notas sobre ella.

Las tareas en las que participa se conservan, pero se quita su nombre. No volverá a añadirse, tampoco mediante una importación ni una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo rebotado

Cuando rebota un correo que enviaste a alguien, su dirección aparece como **Rebotada**, con la fecha, y se muestra primero otra dirección suya. Si se conoce otra dirección, los borradores nuevos no se envían a la que ha rebotado. Si es la única, la pantalla de envío te avisa, pero puedes enviar el correo igualmente.

Un rebote se registra cuando el servidor de correo indica que la dirección no existe o después de tres errores temporales en una semana. Se elimina si la persona vuelve a escribir desde esa dirección o si se envía correctamente un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, un perfil de LinkedIn y una ciudad, que se consultan como los [datos de la organización](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, dentro de Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparación para tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando la consulta encuentra a alguien, su página también muestra su descripción, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación también los consulta; la descripción solo se usa si la persona no tiene una biografía propia.

Tus contactos se completan con información que ya han consultado: cargos, teléfonos y zonas horarias de Slack; biografías y ubicaciones de X; titulares y fotos de LinkedIn; cargos de Contactos de Google y Salesflare; y fotos de contactos de Salesflare, si el servicio guarda una. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de tus compañeros de empresa y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión de chats de Telegram: hasta 50 al día por cada aplicación, solo de personas que ya estén en tu Graph. No se les envía nada. Al importar los cumpleaños de Facebook, se añade la foto de perfil de las personas que no tengan foto cuando la guardes ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en el registro compartido de la persona. Nunca se incluyen fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a una persona con una de tus direcciones, se abre **Sobre ti**. En una importación, se omite tu propia fila.

Sobre ti muestra tus direcciones y de dónde procede cada una. Puedes cambiarlas en **Ajustes**, dentro de Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican el rol, como un cargo. No basta con que alguien diga que es tu contable o tu cliente: también hace falta que haya indicios por tu parte, como tus mensajes o reuniones con esa persona. No tienes que confirmar nada. ¿Es incorrecto? Corrígelo con **Editar** en su página o con **⋯** en la línea correspondiente de **Cambios recientes**. The Machine aprende de tus cambios.

## Qué sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Datos conocidos**; en Aprendizaje se guardan los datos generales. Pulsa **Añadir** para guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite modificarlo ahí mismo.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa persona, organización o proyecto: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea muestra la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde el menú **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas; **Mostrar más** muestra el resto.

Las personas cuyos datos haya actualizado tu Machine hoy aparecen con un punto pequeño en la lista Personas. En la parte superior de la lista también aparece **4 personas actualizadas hoy** con sus nombres. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

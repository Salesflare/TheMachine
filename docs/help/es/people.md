---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2421849026b1dece
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos masivos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, etiquetas y la importación funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) cuenta como su organización, no como una persona, aunque le escribas.

## La página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre vuestra relación ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días»; los contactos anteriores muestran una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo aparecen:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con su fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de trabajo o personal, y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde habláis. **Slack** lo abre en Slack o en el último hilo de Slack que compartisteis.
- Las **Personas** y los **Proyectos** de los que forma parte, los **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si se trata de un correo de trabajo y su dirección personal está en copia. También se unen cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas breves en la parte superior de la página de una persona: qué se decidió, pidió, planificó o prometió, con los nombres de todos. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea antes de mostrarla. Normalmente, una vez al día; en unas horas si cambia algún asunto relacionado con esa persona, como una nueva fecha límite o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten una fecha y el número de mensajes, y se abren juntos.

Usa **Editar** para escribirlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a dejarlo en sus manos.

La preparación de reuniones también usa este resumen, pero solo las líneas de la parte correspondiente a esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una cronología, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga los anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen los asistentes, una sola vez por persona. Si incluye notas o una transcripción, aparece **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son privadas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros; cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el chat, desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el campo para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones.

Un correo al que puedes responder se abre en su hilo, con el mensaje más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con **Para** y **Asunto** ya rellenados.

En un hilo de correo, el asunto aparece en grande arriba y cada mensaje, en una tarjeta. El más reciente aparece arriba de la pantalla. Los mensajes anteriores se pliegan en una línea: tócalos para abrirlos. Los que no has leído permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje; haz clic en **mensajes anteriores** para ver los demás. Toca **para…** debajo del remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca la parte superior de un chat o un correo, como en WhatsApp, para abrir **Información de la conversación**: con quién hablas, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (usa **Mostrar tareas hechas** para ver las terminadas), las fotos, archivos y enlaces de sus mensajes, sus personas y todas las organizaciones que Graph tiene asociadas, con sus dominios.

Cada elemento abre su propia página. Al volver, regresas a **Información de la conversación** en el punto donde la dejaste y, después, a la conversación. El nombre de un remitente en un hilo de correo también abre su página. Las personas que Graph aún no conoce aparecen sin enlace.

En un grupo, un canal o un correo dirigido a varias personas, arriba aparece el grupo con su propio nombre (un canal de Slack aparece como #nombre), no el nombre ni la foto de quien escribió el último mensaje. Los grupos de Telegram muestran su propia foto. En su información aparecen, primero, todos los que han escrito en él, empezando por el más reciente, y después los demás miembros de WhatsApp, Telegram o Slack, por nombre. Cada mensaje muestra la foto de quien lo envió o sus iniciales.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro cuando esté seleccionada, para abrirla de la misma manera. En una pantalla ancha, la lista permanece a la izquierda y la conversación se abre al lado. Usa las flechas arriba y abajo para moverte entre conversaciones.

Los chats se ven como en una aplicación de mensajería. Arriba aparecen la foto o las iniciales de la persona con el icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla, con los mensajes más recientes abajo; desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para empezar una línea nueva. En el móvil, Intro añade una línea y el teclado solo se abre cuando tocas el campo.

En el móvil, cada mensaje se abre en una pantalla propia. Toca la flecha para volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista donde la dejaste.

Las respuestas a correos tienen un aspecto similar al de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir; el cursor aparecerá en el texto. El icono que precede a los nombres alterna entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o toca la × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo de tu texto.

La flecha para volver te lleva al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en el menú ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o arriba, en una respuesta de correo. En el móvil, la cámara que aparece al lado permite hacer una foto; en un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp y correo; los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro con una × para quitarlo. WhatsApp permite enviar un archivo por mensaje y el texto que escribas va debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no como parte del hilo, y el correo original y sus archivos adjuntos aparecen debajo de tu texto. Toca la × para quitar un archivo adjunto.

Pulsa la estrella (**Crea un borrador por mí**) para crear un borrador que puedes modificar. No se envía nada hasta que pulses el botón de enviar. El menú **⋮**, arriba a la derecha, incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Un mensaje al que no puedes responder también tiene las opciones **Información de la conversación** y **Abrir en**.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, queda pendiente en una tarea para que puedas enviarlo desde ahí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, notificaciones y mensajes compartidos por compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Si has elegido una opción (**Editar**), esa es la que se usa. Si no, tu familia y tus amigos, y las personas que son familia o amigos tuyos (tu mujer, tu padre), son contactos personales, sea cual sea la dirección desde la que escriban. Tu equipo nunca recibe los contactos personales.

## Añadir a alguien

Usa **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Escribe un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, el formulario lo muestra primero para que puedas abrir esa ficha. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se asociará a ella.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, la relación que tiene contigo y si es un contacto de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** guarda los cambios; **Cancelar** los descarta.

Tus cambios se conservan aunque se vuelvan a consultar sus datos y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor encontrado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella y elige **Subir una imagen**, selecciona una de las fotos encontradas o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o el gesto de pellizcar para alejarla hasta que quepa entera. Las fotos grandes del móvil se reducen automáticamente y se orientan correctamente. **Guardar** muestra la nueva foto en todas partes al instante. Se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, en sus páginas se pregunta si son la misma persona y, en la parte superior de Personas, aparece cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en la pareja y, después, esta desaparece de la lista. La lista desaparece cuando ya no queda nada por revisar.

Nunca se propone como la misma persona a alguien cuya dirección solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a alguien de dos dominios distintos, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos cuando hay otro vínculo entre ellas, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el teléfono o el perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre con una dirección que no es tuya. En su lugar, añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se propone unirlos si tienen el mismo teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se une a las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparte un nombre no se unen automáticamente: aparecen como una pregunta.

**Fusionar todo** une todas las parejas de la lista a la vez, excepto las que marcaste como **No es la misma**. Si usas **Deshacer** justo después, las vuelve a separar.

Para unir a dos personas manualmente, abre una de ellas y elige **⋯**, **Misma persona que…** y la otra persona. En la página de la persona unificada se muestran los motivos, debajo de **Fusionada desde**, y la opción **Deshacer** para separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯, elige **Eliminar para siempre…** y, después, **Eliminar**. Se eliminarán la persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, los mensajes que solo intercambiasteis entre los dos y las notas sobre ella.

Las tareas en las que participa se conservan, pero se quita su nombre. No volverá a añadirse, tampoco mediante una importación ni una tarea de cumpleaños de Facebook que incluya su nombre o dirección. Esta acción no se puede deshacer.

## Correo rebotado

Cuando se devuelve un correo que has enviado a alguien, su dirección aparece como **Devuelto**, con la fecha, y se muestra primero otra dirección suya. Los borradores nuevos nunca se envían a esa dirección si se conoce otra. Si es la única, la pantalla de envío te avisa, pero puedes enviar el correo igualmente.

Un rebote se registra cuando el servidor de correo indica que la dirección no existe o después de 3 errores temporales durante una semana. Se borra cuando esa persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

A las personas que tienen una dirección de empresa se les puede consultar el cargo, la foto, el perfil de LinkedIn y la ciudad, igual que los [datos de la organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para la foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivar esta función en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también desactiva la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación de tus reuniones](calendar.md#ready-for-your-meetings)).

Si se encuentran datos, la página de la persona también muestra su descripción, desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación de reuniones también los consulta; la descripción solo se muestra si la persona no tiene una biografía propia.

Tus contactos se completan con la información que ya tienen: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si la tiene guardada. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede.

Outlook añade las fotos de tus compañeros de organización y de tus contactos de Outlook, además de los cargos y empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram llegan a través de la sincronización de WhatsApp y la conexión con tus chats de Telegram: hasta 50 al día por cada aplicación, solo de personas que ya estén en Graph. No se les envía nada. Al importar cumpleaños de Facebook, se añade la foto de perfil de quienes no tienen foto cuando guardas la importación ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, una copia pequeña de la foto de trabajo se comparte junto con la ficha de la persona. Nunca se comparten las fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y su origen. Cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en la página de la persona, debajo de **Para ti**, solo con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta que lo indiquen tus propios mensajes o reuniones con esa persona. No hace falta que lo confirmes. ¿No es correcto? **Editar** en su página lo corrige, o puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre una persona aparecen en su página, debajo de **Se sabe de esta persona**; Aprendizaje reúne los datos generales. Usa **Añadir** para incluir otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia ahí mismo.
- **No es sobre esta persona** vuelve a convertirlo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, plegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa persona, organización o proyecto: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y su origen. Toca el origen para leer el mensaje.

Si una línea no es correcta, usa **⋯** para corregirla ahí mismo: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; **Mostrar más** muestra las demás.

Una persona cuyos datos haya actualizado hoy tu Machine aparece con un punto pequeño en la lista de Personas, y arriba de la lista aparece **4 personas actualizadas hoy**, con sus nombres. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

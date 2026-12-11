---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadirlas, editarlas, fusionarlas o eliminarlas.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 11427303b56ad46a
---
Todas las personas con las que estás en contacto, ordenadas de más cercanas a menos, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como organización, no como persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea que indica cómo os mantenéis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días"; si es anterior, aparece una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo encontrarás:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. También aparece aquí su **Cumpleaños**, con la fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si pertenece a tu familia o Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde habláis. **Slack** abre su perfil en Slack o el último hilo de Slack que compartisteis.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que son de la misma persona, por ejemplo, si una dirección de trabajo aparece en copia junto a su dirección personal. También se vinculan cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste allí y coinciden su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas líneas breves en la parte superior de la página de una persona: qué se decidió, pidió, planeó o prometió, con todos los nombres. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea antes. Normalmente, una vez al día; en unas horas si cambia algún asunto relacionado con esa persona, como un nuevo plazo o una petición retirada.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día comparten fecha e indican su cantidad, y se abren juntos.

**Editar** te permite expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** le devuelve esa tarea.

La preparación de reuniones usa este resumen, pero solo las líneas relacionadas con ese tipo de tarea (Trabajo o Personal). El resumen se queda en tu Machine; tu equipo no lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga los elementos anteriores.

Las reuniones futuras aparecen arriba, en **Lo próximo**, de la más cercana a la más lejana. **Mostrar todos los próximos** muestra el resto. En cada reunión aparecen las personas que participaron, una vez cada una. Si hay notas o una transcripción, aparece **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son solo tuyas: Graph del equipo muestra únicamente lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la Cronología, añade lo que han compartido tus compañeros, indicando quién aportó cada elemento; **Míos** muestra solo los tuyos.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como chat desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el cuadro para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones.

Un correo al que puedes responder se abre en su hilo, con el mensaje más reciente desplegado y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con **Para** y **Asunto** ya rellenados.

En un hilo de correo, el asunto aparece destacado arriba y cada mensaje, en una tarjeta. El más reciente aparece en la parte superior de la pantalla. Los mensajes anteriores se pliegan en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. En un hilo largo se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …**, debajo del remitente, para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas para abrirlos o descargarlos.

Toca el nombre, la foto o el espacio vacío de la cabecera de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo se resalta brevemente el control que pulsas.

En la bandeja de entrada, si la pantalla es ancha, Información de la conversación se abre junto a la conversación. En un móvil, se abre en una pantalla propia. Desplázate hacia abajo para ver las secciones siguientes.

Información de la conversación muestra con quién hablas, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar las hechas** para ver las completadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Cada elemento abre su propia página. Al volver, regresas a Información de la conversación en el punto en que la dejaste y, después, a la conversación. Si tocas el nombre de un remitente en un hilo de correo, también se abre su página. Las personas que Graph aún no conoce aparecen sin enlace.

En un grupo, canal o correo dirigido a varias personas, arriba aparece su nombre (un canal de Slack se muestra como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto, si la hay. Información de la conversación enumera primero a las personas que han escrito, de más recientes a menos, y después al resto de miembros que indica el servicio, por nombre. Junto a cada mensaje aparece la foto o las iniciales de quien lo envió.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla de la misma forma. Si la pantalla es ancha, la lista se queda a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para cambiar de conversación. Si no puedes responder, una línea en la parte inferior explica por qué.

En un [canal de Slack o mensaje directo de grupo](slack.md#what-it-can-send), escribe en el cuadro para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta del hilo con **×** para volver al canal. Al pulsar **Enviar**, el mensaje aparece abajo.

Junto a la hora, los mensajes que envías por WhatsApp muestran [marcas de verificación de entrega y lectura](whatsapp.md#what-it-reads). Las demás aplicaciones no las muestran.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a la @, la bandeja de entrada, la cabecera de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente proporciona un nombre visible o Graph ya conoce el nombre, se muestra ese nombre.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto a «Cargando…» y, si no se puede acceder a ella, **Reintentar**.

Los chats tienen el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona con el icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla, con el mensaje más reciente abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de la parte inferior. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para empezar una línea nueva. En un móvil, Intro crea una línea nueva y el teclado solo se abre al tocar el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En un móvil, cada mensaje se abre en una pantalla propia. Toca la flecha atrás de arriba a la izquierda o usa el botón Atrás del móvil para volver a la lista, en el punto donde la dejaste.

Responder a un correo es parecido a hacerlo en Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir; el cursor se sitúa en el texto. El icono que aparece antes de los nombres alterna entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o toca la × para quitarlo. Tu firma y el correo citado, ocultos tras **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje, con el hilo aún visible encima y tu foto al lado. Los nombres aparecen en una sola línea: haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Enter o ⌘Enter para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta; durante unos segundos puedes **Deshacer** la acción.

En un móvil, o después de **Abrir en ventana emergente**, la flecha atrás vuelve al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la parte superior de una respuesta de correo. En un móvil, la cámara de al lado hace una foto; en un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp y correo. Los demás chats solo permiten enviar texto. Cada archivo aparece sobre el cuadro, con una × para quitarlo. WhatsApp permite un archivo por mensaje y el texto que escribas se envía debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo de un hilo de correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, con el correo y sus archivos adjuntos debajo de tu texto. Pulsa la × de un archivo adjunto para quitarlo.

Pulsa el icono de destellos (**Crea un borrador por mí**) para crear un borrador que puedes modificar. No se envía nada hasta que pulses Enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, ese menú también incluye **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con una i rodeada por un círculo. Fuera de la bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está allí. Se abre el mismo mensaje. El botón Atrás del navegador vuelve a la página desde la que abriste la conversación.

Al pulsar Enviar, la conversación permanece abierta y el mensaje aparece enseguida abajo a la derecha, con «Enviando…» hasta que se envía. Si no se envía, aparece **No enviado**: pulsa **Reintentar** para volver a intentarlo. El mensaje se mantiene en la conversación cuando vuelves a abrirla, antes de que la aplicación lo sincronice.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envías. Si no se puede programar **Enviar más tarde** o configurar un reenvío, se guarda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes compartidos por tus compañeros no incluyen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran las personas según el tipo indicado en su página. Se aplica la opción que hayas elegido (**Editar**). De lo contrario, tu familia y amigos, y quienes sean familia o amigos tuyos (tu mujer, tu padre), se consideran contactos personales, sea cual sea la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

**Nueva persona**, en la parte superior de Personas, o **+** en la barra superior de un móvil. Añade un nombre y, si los tienes, un correo y una organización. Si alguien parecido ya está en Graph, el formulario lo muestra primero para que puedas abrir esa página. **Añadir** abre la página nueva.

La persona que añadas se guarda aunque todavía no haya mensajes. Su primer mensaje se vincula a su página.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es un contacto de Trabajo o Personal. El campo **Notas** es para cualquier cosa que quieras recordar; las notas se mantienen al fusionar perfiles. **Guardar** conserva los cambios; **Cancelar** los descarta.

Los cambios que hagas se mantienen aunque se vuelvan a consultar sus datos y también después de **Fusionar** y **Deshacer**. Si vacías un campo, se vuelve a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella y elige **Subir una imagen**, selecciona una imagen encontrada para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o el gesto de pinza para alejarla hasta que quepa entera. Las fotos grandes de móviles se reducen automáticamente y se giran en la dirección correcta. **Guardar** muestra la nueva foto en todas partes al instante. Se queda en tu Machine.

## Fusionar dos personas

Si dos personas podrían ser la misma, su página pregunta si lo son, y en la parte superior de Personas se muestra cuántas posibles coincidencias hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las combina, incluidos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en el par y luego desaparece de la lista. La lista desaparece cuando ya no quedan preguntas.

Nunca se propone como la misma persona a alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para vincular personas de dominios distintos, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos si hay otro vínculo, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta más información: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre en una dirección que no sea tuya. En su lugar, añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se proponen si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** combina todos los pares de la lista a la vez, excepto los que marcaste como **No es la misma**. **Deshacer** los separa de nuevo justo después.

Para unir dos personas manualmente, abre una de ellas y selecciona **⋯**, **Misma persona que…** y la otra persona. En la página de la persona fusionada se indica el motivo en **Fusionada desde**, con **Deshacer** para volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…** y luego **Eliminar**. Se eliminan esa persona y lo que tu Machine sabe de ella: su ficha, direcciones, datos consultados, los mensajes que solo intercambiasteis entre vosotros y las notas sobre ella.

Las tareas en las que participa se mantienen, pero se elimina su nombre. No volverá a añadirse, tampoco mediante una importación ni con una tarea de cumpleaños de Facebook que incluya su nombre o dirección. Esta acción no se puede deshacer.

## Devuelto

Cuando se devuelve un correo enviado a alguien, su dirección aparece como **Devuelto**, con la fecha, y otra de sus direcciones pasa a ocupar el primer lugar. Los borradores nuevos nunca se envían a esa dirección si se conoce otra. Si es la única, la hoja de envío te avisa, pero aún puedes enviar el correo.

Se considera que un correo se ha devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 fallos temporales en una semana. El aviso desaparece cuando la persona vuelve a escribir desde esa dirección o se envía correctamente un correo a ella.

## Cargo y foto

A las personas con una dirección de empresa se les consulta el cargo, la foto, LinkedIn y la ciudad, como se explica en [los datos de la organización](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para encontrar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivar esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparación de las reuniones](calendar.md#ready-for-your-meetings)).

Si la consulta encuentra información sobre esa persona, su página también muestra su descripción, desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación también la consulta, pero solo usa la descripción si la persona no tiene una biografía propia.

Tus contactos se completan con la información que ya tienen: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si Salesflare tiene una. Pasa el cursor por encima de la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de tus compañeros de organización y de tus contactos de Outlook, además de los cargos y empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de perfil de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión de chats de Telegram: hasta 50 consultas al día por servicio, solo para personas que ya están en Graph. Los grupos de WhatsApp comparten ese límite diario. Al importar cumpleaños de Facebook, se añade la foto de perfil de las personas que no tienen una cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en la ficha compartida de la persona. Nunca se incluyen fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos y nunca pertenecen a alguien de Graph. Si te buscas a ti o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propia fila.

Sobre ti muestra tus direcciones y su procedencia. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, con solo las palabras que indican el rol, como un cargo. No basta con que alguien diga que es tu contable o cliente: también hace falta información de tu parte, como tus mensajes o reuniones con esa persona. No tienes que confirmarlo. ¿Está mal? **Editar** en su página lo corrige, o puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Qué sabe sobre alguien

Los datos sobre una persona aparecen en su página, en **Datos conocidos**. Aprendizaje conserva los datos generales. **Añadir** guarda otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo en el momento.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, plegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; **Mostrar más** muestra el resto.

Las personas que tu Machine ha actualizado hoy tienen un punto junto a su nombre en la lista de Personas. En la parte superior de la lista aparece **4 personas actualizadas hoy** con sus nombres. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona.

---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 9a7c78db11d04632
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, según tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) cuenta como su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo estáis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días"; si es anterior, aparece una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo encontrarás:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. También aparece su **Cumpleaños**, junto con la fuente (contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tenéis, si es un contacto de Trabajo o Personal, y tu familia o Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde habláis. **Slack** lo abre en Slack o en el hilo más reciente que tengas con esa persona en Slack.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambas direcciones, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si un correo del trabajo incluye su dirección personal en copia. También cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: qué se decidió, pidió, planeó o prometió, con los nombres de todos. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea primero. Normalmente, una vez al día; en unas horas si cambia algún asunto con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no hay resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día comparten fecha y muestran cuántos son, y se abren juntos.

**Editar** para expresarlo a tu manera. Cuando haya novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** le devuelve esa tarea.

La preparación de reuniones usa este resumen, solo las líneas del ámbito de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, con lo más reciente primero: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana; **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen sus asistentes, una vez cada persona. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son privadas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que hayan compartido tus compañeros. Cada elemento indica quién lo compartió. **Míos** muestra solo los tuyos.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como tal desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el campo para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones.

Un correo al que puedes responder se abre en su hilo, con el mensaje más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** rellenados.

El asunto de un hilo de correo aparece grande arriba y cada mensaje, en una tarjeta. El más reciente aparece en la parte superior de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje; haz clic en **más mensajes** para ver los demás. Toca **para …** debajo del remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca la parte superior de un chat o correo, como en WhatsApp, para ver **Información de la conversación**: con quién estás hablando, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar hechas** para las terminadas), las fotos, archivos y enlaces de sus mensajes, sus personas y todas las organizaciones que Graph tiene asociadas, con sus dominios.

Cada elemento abre su propia página. Al volver, regresas a Información de la conversación donde la dejaste y, después, a la conversación. El nombre de un remitente en un hilo de correo también abre su página. Las personas que Graph aún no conoce aparecen sin enlace.

En un grupo, canal o correo dirigido a varias personas, arriba aparece el grupo con su propio nombre (un canal de Slack aparece como #nombre), no el nombre o la foto de quien escribió el último mensaje. Un grupo de Telegram muestra ahí su propia foto. En la información aparecen primero, por orden de actividad reciente, todas las personas a las que se ha visto escribir en el grupo; después, los demás miembros de WhatsApp, Telegram o Slack, por nombre. Cada mensaje muestra la foto del remitente o sus iniciales.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla ancha, la lista se mantiene a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para cambiar de conversación. Las conversaciones a las que no puedes responder desde aquí también se abren para que las leas, con una línea abajo que indica el motivo: por ejemplo, una publicación tuya en un canal de Slack, ya que desde aquí solo se puede responder a una persona.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a @, la bandeja de entrada, el encabezado de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente incluye un nombre visible o Graph conoce el nombre, se muestra ese nombre.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto a Cargando… y, si no se puede acceder, aparece **Reintentar**.

Los chats tienen el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona con el icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla y el mensaje más reciente aparece abajo; desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para empezar una línea nueva. En el móvil, Intro añade una línea nueva y el teclado solo se abre cuando tocas el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En el móvil, cada mensaje se abre en una pantalla propia. Toca la flecha atrás de la esquina superior izquierda o usa el botón atrás del móvil para volver a la lista donde la dejaste.

Las respuestas a correos tienen el aspecto de las de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir; el cursor estará en el texto. El icono que aparece antes de los nombres permite cambiar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o la × para quitarlo. Tu firma y el correo citado, tras **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta bajo el último mensaje. El hilo permanece arriba y tu foto aparece junto a la respuesta. Los destinatarios aparecen en una sola línea: haz clic para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar, y contiene **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador; el icono de la papelera lo descarta y tienes unos segundos para **Deshacer**.

En el móvil o después de **Abrir en ventana emergente**, la flecha atrás vuelve al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o arriba, en la respuesta al correo. En el móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo; los demás chats solo envían texto. Cada archivo aparece sobre el cuadro, con una × para quitarlo. WhatsApp permite un archivo por mensaje y el texto que escribas se añade debajo. En un correo puedes adjuntar hasta cinco.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no dentro del hilo, con el correo y sus archivos adjuntos debajo del texto. Quita un archivo adjunto con la ×.

Pulsa la estrella (**Crea un borrador por mí**) para crear un borrador que puedes modificar. No se envía nada hasta que pulses el botón de enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, el menú también incluye **Información de la conversación** y **Abrir en**.

Cuando pulses enviar, la conversación permanecerá abierta y tu mensaje aparecerá enseguida abajo a la derecha, con el aviso "Enviando…" hasta que se envíe. Si no se envía, aparecerá **No enviado**: pulsa **Reintentar** para volver a enviarlo. El mensaje se mantiene en la conversación cuando vuelves a abrirla, antes de que la aplicación lo sincronice.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede configurar **Enviar más tarde** o un reenvío, se guarda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, notificaciones y mensajes compartidos por tus compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran las personas según el Tipo que aparece en su página. Se da prioridad a la opción que hayas elegido (**Editar**). Si no la has elegido, tu familia y amigos, y las personas que son familia o amigas tuyas (tu mujer, tu padre), aparecen como Personal, sea cual sea la dirección desde la que escriban. Tu equipo nunca verá tus contactos personales.

## Añadir a alguien

Usa **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, el formulario lo muestra primero para que puedas abrir esa ficha. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque aún no haya mensajes. Su primer mensaje se vinculará a ella.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, vuestra relación y si es Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** aplica los cambios y **Cancelar** deja todo como estaba.

Los cambios que hagas se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Vacía un campo para volver a usar el valor consultado. Si vacías el nombre, vuelve a aparecer el que figura en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las fotos encontradas para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y ajusta el zoom con el control deslizante, la rueda del ratón o un gesto de pinza, hasta que encaje toda la imagen. Las fotos grandes del móvil se reducen automáticamente y se muestran del derecho. **Guardar** actualiza la foto en todas partes al instante. Se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, su página te pregunta si son la misma persona y, en la parte superior de Personas, se indica cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en el par y, después, este desaparece de la lista. La lista desaparece cuando ya no queda nada que revisar.

Nunca se sugiere que alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example, sea la misma persona. Solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para vincular a alguien entre dos dominios, porque cualquiera puede escribirlo. Solo se sugiere fusionar dos direcciones de dominios distintos si hay algo más que las relacione, como las mismas personas o un proyecto pequeño. Para vincular un nombre de pila sin apellidos ("Sam" y "Sam Lee") hace falta algo más: la misma empresa, el mismo teléfono o el mismo perfil de LinkedIn.

Nunca se sugiere vincular a alguien que use tu nombre con una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila entre dominios distintos, como "Sam" y "Sam Lee", solo se sugiere vincular a esas personas si tienen el mismo teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, te preguntaremos. The Machine nunca abre un enlace para averiguarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común tampoco se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une de una vez todos los pares de la lista, excepto los que hayas marcado como **No es la misma**. Si pulsas **Deshacer** justo después, los vuelve a separar.

Para unir dos personas por tu cuenta, abre una de ellas y elige **⋯**, **Misma persona que…** y la otra persona. En la página de la persona fusionada se explica el motivo en **Fusionada a partir de**, con la opción **Deshacer** para separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se eliminarán la persona y todo lo que tu Machine sabe sobre ella: su ficha, sus direcciones, los datos consultados, los mensajes que solo intercambiasteis entre vosotros y tus notas sobre esa persona.

Las tareas que la incluyen se conservan, pero se elimina su nombre. No se volverá a añadir, tampoco mediante una importación ni una tarea de cumpleaños de Facebook que incluya su nombre o dirección. Esta acción no se puede deshacer.

## Correos devueltos

Cuando se devuelve un correo que envías a alguien, su dirección aparece como **Devuelto**, con la fecha, y cualquier otra dirección suya aparece primero. Los borradores nuevos nunca se envían a esa dirección si se conoce otra. Si es la única, la pantalla de envío te avisa, pero puedes enviarlo igualmente.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 errores temporales durante una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se envía un correo a esa dirección.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, LinkedIn y una ciudad, consultados igual que los [datos de organizaciones](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para las fotos, Gravatar recibe un hash de su dirección del trabajo, nunca la dirección en sí. Puedes desactivar esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

También se desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparación de reuniones](calendar.md#ready-for-your-meetings)).

Cuando la consulta encuentra información, su página también muestra su descripción, desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación también la usa, pero solo incluye la descripción si la persona no tiene biografía propia.

Tus contactos se completan con información que ya hayan leído: cargo, teléfono y zona horaria de Slack; biografía y ubicación de X; titular y foto de LinkedIn; cargos de los contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si Salesflare guarda una. Pasa el cursor por encima de la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se transfieren mediante tu sincronización de WhatsApp y la conexión de tus chats de Telegram: hasta 50 al día de cada aplicación, solo para personas que ya estén en Graph. No se les envía nada. Al importar cumpleaños de Facebook, se añade la foto del perfil de las personas que no tengan una cuando la guardes ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con la ficha de la persona. Nunca se comparten las fotos de contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y de dónde procede cada una. Cámbialas en **Ajustes**, en Cuenta. Para compartir tu contacto con un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las relaciones que tu Machine encuentra en tus mensajes aparecen en su página, en **Para ti**, con solo las palabras que indican la relación, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta información por tu parte, como mensajes o reuniones con esa persona. No hace falta que confirmes nada. ¿No es correcto? **Editar** en su página lo corrige, o puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Qué sabe sobre alguien

Los datos sobre una persona aparecen en su página, en **Información conocida**; **Aprendizaje** conserva los datos generales. **Añadir** permite guardar otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo en el momento.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ella: una relación, dónde trabaja alguien, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, usa **⋯** para corregirla ahí mismo: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; **Mostrar más** muestra las demás.

Si tu Machine actualizó a alguien hoy, aparece un punto pequeño junto a su nombre en la lista de Personas, y la parte superior de la lista indica **4 personas actualizadas hoy**. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1ca010870b5fd7a7
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos masivos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) cuenta como parte de su organización, no como una persona, aunque le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una frase sobre vuestra relación ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días"; si es anterior, aparece la fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo encontrarás:

- **Contacto**: sus teléfonos y correos. Pulsa uno para llamar o escribir, o **Copiar**. Aquí también aparece su **Cumpleaños**, con la fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si pertenece a tu familia o a tu Fleet, con **Ver en Fleet**.
- **También en**: otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tienes con esa persona.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas de ambas partes, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, un correo de trabajo con su dirección personal en copia. También se vinculan cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, pulsa **Reintentar**. Si sigue apareciendo, pulsa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas frases al principio de la página de una persona: qué se decidió, pidió, planeó o prometió, y quién participó. The Machine lo reescribe cuando hay novedades, solo para las personas con las que estás realmente en contacto, y comprueba cada frase primero. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición que se retira.

Si una frase es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada frase enlaza con su origen: los mensajes de un mismo día comparten fecha e indican cuántos son; se abren juntos.

Pulsa **Editar** para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a dejarlo en sus manos.

La preparación de reuniones también usa el resumen, pero solo las frases relacionadas con esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios en proyectos. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana; **Mostrar todos los próximos** muestra las demás. En una reunión aparecen sus participantes, una sola vez cada persona. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**; pulsa para leerlas.

Tus cronologías son privadas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros, indicando quién compartió cada elemento; **Míos** muestra solo los tuyos.

### Responder desde la cronología

Pulsa un mensaje para leerlo. Si puedes responder a un chat, se abre el chat, ya sea desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el campo para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones.

Si puedes responder a un correo, se abre el hilo, con el mensaje más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** rellenados.

En un hilo de correo, el asunto aparece destacado arriba y cada mensaje, en una tarjeta. El más reciente aparece al principio de la pantalla. Los mensajes anteriores se contraen en una línea: pulsa uno para abrirlo. Los mensajes sin leer permanecen abiertos. En un hilo largo se muestran el primer y el último mensaje; pulsa **más mensajes** para ver el resto. Pulsa **para …** debajo de un remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Pulsa el nombre, la foto o un espacio vacío de la cabecera de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo se resalta brevemente el control que pulses.

En la bandeja de entrada, si la pantalla es ancha, la información de la conversación se abre junto a la conversación. En un móvil, se abre en una pantalla propia. Desplázate hacia abajo para ver las secciones siguientes.

La información de la conversación muestra con quién hablas, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen las tareas (pulsa **Mostrar completadas** para ver las terminadas), las fotos, los archivos, los enlaces, las personas y las organizaciones con sus dominios.

Cada elemento abre su propia página. Al volver, regresas a la conversación y a la información que habías abierto. El nombre de un remitente en un hilo de correo también abre su página. Las personas que Graph aún no conoce aparecen sin enlace.

Los grupos, canales y correos dirigidos a varias personas muestran su propio nombre arriba (un canal de Slack aparece como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto, si está disponible. La información de la conversación incluye a las personas que han escrito, empezando por la más reciente, y después a los demás miembros que indica el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo envió.

En la bandeja de entrada, pulsa una fila o selecciónala y pulsa Intro para abrirla de la misma forma. Si la pantalla es ancha, la lista permanece a la izquierda y la conversación se abre al lado. Las flechas arriba y abajo permiten cambiar de conversación. Si no puedes responder, una frase al final explica por qué.

En un [canal de Slack o un mensaje directo grupal](slack.md#what-it-can-send), escribe en el campo para publicar en la conversación o selecciona **Responder en el hilo** en un mensaje. Cierra la respuesta del hilo con **×** para volver al canal. El mensaje aparece abajo al pulsar **Enviar**.

Junto a la hora, los mensajes de WhatsApp que envías muestran [marcas de verificación de entrega y lectura](whatsapp.md#what-it-reads). Las demás aplicaciones no las muestran.

En la bandeja de entrada en vista dividida, el hilo de correo y la respuesta quedan centrados en el panel de conversación. Si hay espacio para tres columnas, **Información de la conversación** permanece visible a la derecha y no aparece en el menú **⋮**. Si abres una conversación en una ventana propia, encontrarás **Información de la conversación** en su menú.

Si el único nombre disponible procede de la parte de la dirección de correo anterior a @, la bandeja de entrada, la cabecera de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente incluye un nombre visible o Graph conoce el nombre, se muestra ese nombre.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece de inmediato junto a Cargando… y, si no se puede acceder a ella, aparece **Reintentar**.

Los chats tienen el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y, debajo, la aplicación. La conversación ocupa la pantalla, con el mensaje más reciente abajo; desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para crear una línea nueva. En un móvil, Intro crea una línea nueva y el teclado solo se abre al pulsar el campo.

Los chats permanecen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir abajo.

En un móvil, cada mensaje se abre en una pantalla propia. Pulsa la flecha de volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista en la que estabas.

Las respuestas por correo tienen el aspecto de las de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir, con el cursor en el texto. El icono anterior a los nombres permite alternar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Pulsa un nombre para ver su dirección o su × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje, con el hilo encima y tu foto al lado. Los destinatarios aparecen en una línea: pulsa para cambiar Para, Cc y Cco.

El menú del principio permite alternar entre Responder, Responder a todos y Reenviar, y contiene **Editar asunto** y **Abrir en ventana emergente**, que muestra la respuesta en toda la ventana.

Pulsa Ctrl+Enter o ⌘Enter para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador; el icono de la papelera lo descarta y permite **Deshacer** durante unos segundos.

En un móvil, o después de pulsar **Abrir en ventana emergente**, la flecha de volver regresa al hilo y guarda lo que has escrito como borrador al final. Para descartarlo, selecciona **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la parte superior de una respuesta por correo. En un móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo; los demás chats solo permiten enviar texto. Cada archivo aparece sobre el campo, con una × para quitarlo. WhatsApp admite un archivo por mensaje, y el texto que escribas aparece debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, con el correo y sus archivos adjuntos debajo del texto. Pulsa la × para quitar un archivo adjunto.

Pulsa la estrella (**Crea un borrador por mí**) para generar un borrador que puedes cambiar. No se envía nada hasta que pulses Enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, el menú también incluye **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con el icono de una i dentro de un círculo. Fuera de la bandeja de entrada, el menú **⋮** también incluye **Abrir en la bandeja de entrada** si la conversación está allí. Se abre el mismo mensaje. El botón Atrás del navegador vuelve a la página desde la que abriste la conversación.

Después de pulsar Enviar, la conversación permanece abierta y el mensaje aparece enseguida abajo a la derecha, con "Enviando…" hasta que se envía. Si no se envía, aparece **No enviado**: pulsa **Reintentar** para volver a enviarlo. El mensaje permanece en la conversación cuando vuelves a abrirla, antes de que la aplicación lo sincronice.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad, como cualquier mensaje que envías. Si no se puede programar **Enviar más tarde** o un reenvío, se guarda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar una respuesta. Las reuniones, las notificaciones y los mensajes que comparten tus compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su Tipo, el que aparece en su página. Prevalece la opción que elijas tú (**Editar**). Si no la eliges, tu familia y tus amistades, así como las personas que sean familia o amistades tuyas (tu mujer, tu padre), se consideran contactos personales, sin importar desde qué dirección escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** en la parte superior de Personas o **+** en la barra superior de un móvil. Añade un nombre y, si los tienes, un correo y una organización. Si alguien parecido ya está en Graph, aparecerá primero en el formulario para que puedas abrir su página en lugar de crear otra. **Añadir** abre la nueva página.

La persona que añadas se queda, aunque aún no haya mensajes. Su primer mensaje se vincula a su página.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, vuestra relación y si es un contacto de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar; las notas se conservan al fusionar personas. Pulsa **Guardar** para conservar los cambios o **Cancelar** para dejarlo como estaba.

Los cambios se conservan aunque se vuelvan a buscar sus datos, y también después de **Fusionar** y **Deshacer**. Vacía un campo para volver a usar el valor encontrado. Si borras el nombre, vuelve a aparecer el de sus mensajes.

Para cambiar la foto, pulsa sobre ella: elige **Subir una imagen**, selecciona una de las fotos encontradas o pulsa **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o el gesto de pellizcar para ampliarla o reducirla hasta que quepa entera. Las fotos grandes del móvil se reducen y se giran automáticamente para que queden bien orientadas. Al pulsar **Guardar**, la nueva foto aparece en todas partes. Se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, su página pregunta si son la misma persona y, en la parte superior de Personas, aparece cuántas posibles duplicaciones hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas para siempre. Tu respuesta aparece un momento en la pareja y luego esta desaparece de la lista. La lista desaparece cuando no queda nada por revisar.

Nunca se propone como la misma persona a alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para vincular a personas de dos dominios, porque cualquiera puede escribirlo: solo se sugieren dos direcciones de dominios distintos si hay algo más que las relacione, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre con una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se sugieren si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada a partir de un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se vincula a las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une a la vez todas las parejas de la lista, excepto las que hayas marcado como **No es la misma**. **Deshacer** las separa de nuevo si lo haces justo después.

Para unir a dos personas por tu cuenta, abre la página de una, pulsa **⋯**, selecciona **Misma persona que…** y elige a la otra. En la página de la persona fusionada, **Fusionado desde** indica el motivo y **Deshacer** permite separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y selecciona **Eliminar para siempre…**; después, pulsa **Eliminar**. Se eliminarán la persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos encontrados, los mensajes que solo intercambiasteis vosotros y las notas sobre ella.

Las tareas en las que participa se conservan, pero se elimina su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo rebotado

Si rebota un correo que envías a alguien, su dirección aparece como **Rebotado** con la fecha, y otra dirección suya pasa a ocupar el primer lugar. Si se conoce otra dirección, los borradores nuevos no se envían a la que rebotó. Si es la única, el panel de envío te avisa, pero puedes enviarlo igualmente.

Se considera que un correo ha rebotado cuando el servidor indica que la dirección no existe o después de 3 errores temporales en una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, LinkedIn y una ciudad, que se buscan como los [datos de una organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación de reuniones](calendar.md#ready-for-your-meetings)).

Si la búsqueda encuentra información, su página también muestra su descripción, desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación de reuniones también usa estos datos, pero solo su descripción si no tiene una biografía propia.

Tus contactos se completan con información que ya consultan: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si la tiene guardada. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram llegan a través de la sincronización de WhatsApp y la conexión de tus chats de Telegram: se permiten hasta 50 búsquedas al día en cada servicio, solo para personas que ya estén en Graph. Los grupos de WhatsApp comparten ese límite diario. Al importar cumpleaños de Facebook, se añade la foto de perfil de quien no tenga una cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en la ficha compartida de la persona. Nunca se incluyen fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, también los alias, siempre son tuyos y nunca corresponden a otra persona de Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**; al importar, se omite tu propia fila.

Sobre ti muestra tus direcciones y el origen de cada una. Cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, selecciona **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las relaciones que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican la relación, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta información de tu parte, como tus mensajes o reuniones con esa persona. No hace falta que des tu consentimiento. ¿Hay algo incorrecto? Pulsa **Editar** en su página o **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Qué sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Datos conocidos**; Aprendizaje guarda los datos generales. Pulsa **Añadir** para guardar otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo ahí mismo.
- **No es sobre** esa persona lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido: una relación, dónde trabaja alguien, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y la fuente; pulsa la fuente para leer el mensaje.

Si una línea es incorrecta, pulsa **⋯** para corregirla ahí mismo: **Editar**, **Quitar**, **No es sobre** esa persona o **Deshacer** para devolver un proyecto a su ubicación anterior. Se muestran tres líneas; **Mostrar más** permite ver el resto.

Las personas cuya información haya actualizado tu Machine hoy tienen un punto en la lista de Personas, y el aviso **4 personas actualizadas hoy** en la parte superior de la lista indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre ella.

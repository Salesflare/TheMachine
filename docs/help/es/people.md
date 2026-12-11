---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadirlas, editarlas, fusionarlas o eliminarlas.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f8da60a83ad4a3ee
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta para su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre vuestra relación ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días", y el más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. Aquí también aparece su **Cumpleaños**, junto con su origen (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de trabajo o personal, y si pertenece a tu familia o a tu Fleet, con **Ver en Fleet**.
- **También en**: otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tienes con esa persona.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambas direcciones, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, cuando un correo de trabajo aparece con su propia dirección en copia. También cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas en la parte superior de la página de una persona: qué se decidió, pidió, planeó o prometió, con todos los nombres. The Machine lo reescribe cuando hay novedades, solo para las personas con las que tienes contacto de verdad, y comprueba cada línea primero. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no hay resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten fecha e indican cuántos son, y se abren juntos.

**Editar** para decirlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo devuelve.

La preparación de reuniones usa este resumen, solo las líneas del ámbito de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga los elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra el resto. En cada reunión aparecen las personas que asistieron, una sola vez cada una. Las reuniones con notas o transcripción muestran **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son tuyas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros, y cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el chat en sí, desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el cuadro para escribir abajo. La respuesta se envía al mismo chat de LinkedIn, WhatsApp, Slack y demás.

Un correo al que puedes responder se abre en su hilo, con el último mensaje abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con **Para** y **Asunto** ya rellenados.

En un hilo de correo, el asunto aparece en grande arriba y cada mensaje se muestra en una tarjeta, con el más reciente en la parte superior de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los que no has leído permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …** debajo de un remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío en el encabezado de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En pantallas táctiles, solo el control que pulses se resalta brevemente.

En la bandeja de entrada, en una pantalla ancha, la información de la conversación se abre junto a la conversación. En un móvil, se abre en una pantalla propia. Desplázate hacia abajo para ver las secciones siguientes.

La información de la conversación muestra con quién es, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar hechas** para las terminadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Las entradas con un perfil de Graph abren su propia página. Al volver, regresas a la conversación y a la información que hayas abierto.

Los grupos, canales o correos dirigidos a varias personas muestran su propio nombre arriba (un canal de Slack aparece como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto si está disponible. La información de la conversación muestra primero a las personas a las que se ha visto escribir, empezando por la más reciente, y después al resto de miembros que indica el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo envió.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla ancha, la lista se queda a la izquierda y la conversación se abre al lado. Usa las flechas arriba y abajo para cambiar de conversación. Si no puedes responder, aparece el motivo en una línea al final.

En un [canal de Slack o mensaje directo grupal](slack.md#what-it-can-send), escribe en el cuadro para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta en el hilo con **×** para volver al canal. Tu mensaje aparece abajo cuando pulsas **Enviar**.

Los mensajes de WhatsApp que envías muestran [marcas de verificación de entrega y lectura](whatsapp.md#what-it-reads) junto a la hora. Las demás aplicaciones no muestran estas marcas.

En la bandeja de entrada con paneles en paralelo, el hilo de correo y la respuesta aparecen centrados en el panel de conversación. Si hay espacio para tres columnas, **Información de la conversación** permanece visible a la derecha, así que no la verás en el menú **⋮**. Si abres una conversación en una ventana propia, encontrarás **Información de la conversación** en su menú.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a @, la bandeja de entrada, el encabezado de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente incluye un nombre visible o hay un nombre conocido en Graph, se muestra ese nombre.

Haz clic en el nombre o la foto del remitente encima de un mensaje de chat, en un nombre del encabezado de un correo o de **Información de la conversación**, o en una mención con @ que reconozca The Machine. Si existe un perfil, se abre en Graph. Vuelve atrás para seguir leyendo donde lo dejaste.

Si no hay perfil, el nombre abre un menú con su dirección o número, si están disponibles. **Mensaje** abre una conversación individual existente de la misma cuenta, aunque no aparezca en la lista actual de la bandeja de entrada. **Nueva tarea** crea una tarea con su nombre. Al pulsar Intro o Espacio sobre el nombre, se selecciona la primera acción. Pulsa Escape para cerrar el menú.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece de inmediato junto a Cargando… y, si no se puede conectar, aparece **Reintentar**.

Los chats tienen el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y, debajo, la aplicación. La conversación ocupa la pantalla, con los mensajes más recientes abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para añadir una línea. En un móvil, Intro añade una línea y el teclado solo se abre al tocar el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir abajo.

En un móvil, los mensajes se abren en una pantalla propia. Toca la flecha atrás de la esquina superior izquierda o usa el botón de volver del móvil para regresar a la lista donde la dejaste.

Las respuestas de correo tienen el aspecto de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir, con el cursor en el texto. El icono que aparece antes de los nombres permite cambiar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o su × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje, con el hilo todavía encima y tu foto al lado. Los nombres aparecen en una sola línea: haz clic en ella para cambiar Para, Cc y Cco.

El menú del inicio permite cambiar entre Responder, Responder a todos y Reenviar, y contiene **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que escribiste como borrador. El icono de la papelera lo descarta y permite **Deshacer** durante unos segundos.

En un móvil, o después de **Abrir en ventana emergente**, la flecha atrás vuelve al hilo y guarda lo que escribiste como borrador al final. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la parte superior de una respuesta de correo. En un móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo. Los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro con una × para quitarlo. WhatsApp admite un archivo por mensaje y el texto que escribas aparece debajo. En un correo puedes adjuntar hasta cinco.

Pulsa **Reenviar** debajo del hilo de un correo para enviarlo a otra persona. Se envía como un correo nuevo, no en el hilo, con el correo y sus archivos adjuntos debajo del texto. Quita un archivo adjunto con su ×.

Pulsa la estrella (**Crea un borrador por mí**) para crear un borrador que puedes cambiar. No se envía nada hasta que pulses enviar. El menú **⋮** de la esquina superior derecha contiene **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y demás) y **Enviar más tarde**. Si no puedes responder a un mensaje, también encontrarás ahí **Información de la conversación** y **Abrir en**.

En la bandeja de entrada y en una ventana de conversación, **Información de la conversación** aparece con el icono de una i dentro de un círculo. Fuera de la bandeja de entrada, el menú **⋮** también ofrece **Abrir en la bandeja de entrada** si la conversación está allí. Abre el mismo mensaje. El botón Atrás del navegador te lleva a la página desde la que abriste la conversación.

Después de pulsar enviar, la conversación permanece abierta y tu mensaje aparece enseguida abajo a la derecha, con "Enviando…" hasta que se envíe. Si no se envía, aparece **No enviado**. Pulsa **Reintentar** para volver a enviarlo. El mensaje permanece en la conversación cuando la abres más tarde, antes de que la aplicación se sincronice.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede programar **Enviar más tarde** o un reenvío, se queda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes compartidos por compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, el que aparece en su página. Si eliges uno (**Editar**), prevalece tu elección. Si no, tu familia y amigos, y quienes son familiares o amigos tuyos (tu mujer, tu padre), son personales, sea cual sea la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

**Nueva persona** en la parte superior de Personas, o **+** en la barra superior de un móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo muestra primero para que puedas abrir ese perfil. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se vincula a su perfil.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, su relación contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar. Las notas se conservan al fusionar perfiles. **Guardar** conserva los cambios; **Cancelar** deja todo como estaba.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el de sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las fotos encontradas o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y ajusta el zoom con el control deslizante, la rueda del ratón o un gesto de pellizco hasta que quepa toda la imagen. Las fotos grandes del móvil se reducen y se giran automáticamente para que queden del derecho. **Guardar** muestra la nueva foto en todas partes al instante. Se queda en tu Machine.

## Fusionar a dos personas

Cuando dos personas podrían ser la misma, su página pregunta si se trata de la misma persona y, en la parte superior de Personas, aparece cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas para siempre. Tu respuesta aparece un momento en el par y luego este desaparece de la lista. La lista desaparece cuando ya no queda nada por revisar.

Nunca se sugiere que alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example, sea la misma persona. Solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se sugiere unir dos direcciones de distintos dominios cuando hay algo más que las relacione, como las mismas personas o un proyecto pequeño. Para unir nombres de pila como "Sam" y "Sam Lee" hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se sugiere unir a alguien que usa tu nombre con una dirección que no es tuya. Añade tus otras direcciones en Ajustes, en [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se sugiere unirlos si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila en una reunión creada desde un chat, o la dirección pertenece a alguien que ya conocías y solo esa persona dice en el chat que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de correo, con las personas que escriben desde ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une todos los pares de la lista a la vez, excepto los que hayas marcado como **No es la misma**. **Deshacer** los separa de nuevo si lo haces justo después.

Para unir a dos personas tú, abre una de ellas y elige **⋯**, **Misma persona que…** y la otra persona. En la página de una persona unificada se muestra el motivo en **Fusionada a partir de**, con **Deshacer** para separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…** y luego **Eliminar**. Se elimina a la persona y todo lo que tu Machine sabe de ella: su ficha, direcciones, datos consultados, los mensajes que solo intercambiasteis entre los dos y tus notas sobre ella.

Las tareas en las que participa se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook con su nombre o dirección. No se puede deshacer.

## Dirección con error

Cuando un correo dirigido a alguien rebota, su dirección aparece como **Devuelto** junto con la fecha, y se muestra primero otra dirección suya. Si se conoce otra dirección, los borradores nuevos nunca se envían a la que ha rebotado. Si es la única, la pantalla de envío te avisa, pero aún puedes enviar el mensaje.

Se considera que un correo ha rebotado cuando el servidor de correo indica que la dirección no existe o después de 3 errores temporales en una semana. El aviso se borra cuando esa persona vuelve a escribir desde esa dirección o cuando se consigue enviar un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, LinkedIn y una ciudad que se consultan como [los datos de las organizaciones](organization-data.md). En una Machine alojada, solo se consultan su nombre y el dominio de la empresa. Para la foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactívalo en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparación para tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando la consulta encuentra información sobre alguien, su página también muestra su texto de presentación, desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación también usa estos datos, pero solo muestra el texto de presentación si esa persona no tiene una biografía propia.

Los contactos se completan con información que ya han consultado otras fuentes: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare si el servicio la guarda. Pasa el cursor por encima de la línea bajo su nombre para ver de dónde procede la información.

Outlook añade las fotos de tus compañeros de organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión de chats de Telegram: hasta 50 consultas al día en cada servicio, solo para personas que ya estén en tu Graph. Los grupos de WhatsApp comparten ese límite diario. Al importar cumpleaños de Facebook, se añade la foto de perfil de una persona que no tenga foto cuando guardes la importación ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en el perfil compartido de una persona. Nunca se incluyen fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, también los alias, siempre son tuyos y nunca corresponden a alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propia fila.

Sobre ti muestra tus direcciones y el origen de cada una. Cámbialas en **Ajustes**, en Cuenta. Para enviar tus datos de contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que muestran ese rol, como un cargo. Que alguien diga que es tu contable o cliente no basta: también hace falta algo de tu parte, como mensajes tuyos o reuniones con esa persona. No hace falta esperar a que lo confirmes. ¿No es correcto? **Editar** en su página lo corrige, o usa **⋯** en esa línea de **Cambios recientes**. Aprende de tus cambios.

## Qué sabe sobre alguien

Los datos sobre una persona aparecen en su página, en **Datos conocidos**. Aprendizaje guarda los datos generales. **Añadir** permite guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo en el momento.
- **No es sobre** esa persona lo convierte otra vez en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y el origen. Toca el origen para leer el mensaje.

Si una línea no es correcta, puedes corregirla desde **⋯**: **Editar**, **Quitar**, **No es sobre** esa persona o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas. **Mostrar más** muestra el resto.

Una persona sobre la que tu Machine haya actualizado información hoy tiene un punto junto a su nombre en la lista de Personas, y **4 personas actualizadas hoy** aparece en la parte superior de la lista con sus nombres. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

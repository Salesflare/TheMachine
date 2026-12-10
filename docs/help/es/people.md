---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadirlas, editarlas, fusionarlas o eliminarlas.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 04e7f82c1b2878d1
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea que resume cómo estáis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días»; si es anterior, aparece la fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con su origen (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde habláis. **Slack** los abre en Slack o muestra el hilo más reciente que tienes con esa persona.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si un correo del trabajo incluye su dirección personal en copia. También se unen cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, toca **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: qué se decidió, pidió, planeó o prometió, con todos los nombres. The Machine lo reescribe cuando hay novedades, solo para personas con las que realmente estás en contacto, y revisa cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una fecha límite nueva o una petición retirada.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten una fecha y muestran su cantidad, y se abren juntos.

**Editar** para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** le devuelve el control.

Los preparativos para reuniones también usan este resumen, solo con las líneas del lado de esa tarea, Trabajo o Personal. Se queda en tu Machine; tu equipo no lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga las anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que asistieron, una vez cada una. Las reuniones con notas o transcripción muestran **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son solo tuyas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo** encima de la cronología añade lo que han compartido tus compañeros. Cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como chat, desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el campo para escribir abajo. Las respuestas se envían al mismo chat de LinkedIn, WhatsApp, Slack y demás.

Un correo al que puedes responder se abre en su hilo, con el mensaje más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con **Para** y **Asunto** ya rellenados.

El asunto de un hilo de correo aparece destacado arriba, y cada mensaje se muestra en una tarjeta, con el más reciente en la parte superior de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …** debajo de quien lo envió para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca la parte superior de un chat o correo, como en WhatsApp, para ver **Información de la conversación**: con quién hablas, su número o dirección y el canal, **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (toca **Mostrar las completadas** para ver las terminadas), las fotos, los archivos y los enlaces de sus mensajes, sus personas y todas las organizaciones que Graph tiene asociadas, con sus dominios.

Cada elemento abre su propia página. Al volver, regresas a Información de la conversación donde la dejaste y, después, a la conversación. Si tocas el nombre de alguien en un hilo de correo, también se abre su página. Las personas que Graph aún no reconoce aparecen sin enlace.

Los grupos, canales o correos dirigidos a varias personas muestran su propio nombre arriba (un canal de Slack aparece como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto, si está disponible. Información de la conversación muestra primero a las personas que han escrito, empezando por la más reciente, y después al resto de miembros que indica el servicio, por nombre. Cada mensaje muestra la foto o las iniciales de quien lo envió.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro, para abrirla del mismo modo. En una pantalla ancha, la lista permanece a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para cambiar de conversación. Las conversaciones a las que no puedes responder desde aquí también se abren para que las leas, con una nota abajo que explica el motivo: por ejemplo, una publicación tuya en un canal de Slack, ya que desde aquí las respuestas se envían a una sola persona.

Si el único nombre disponible procede de la parte de una dirección de correo anterior a @, la bandeja de entrada, el encabezado de la conversación y **Información de la conversación** muestran la dirección completa. Si el nombre para mostrar procede de la fuente o Graph ya conoce a la persona, se muestra su nombre.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece de inmediato junto con «Cargando…», y aparece **Reintentar** si no se puede acceder.

Los chats tienen el aspecto de una app de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la app, su nombre y la app debajo. La conversación ocupa la pantalla, con los mensajes más recientes abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar el mensaje, o Mayús+Intro para empezar una línea nueva. En el móvil, Intro añade una línea nueva y el teclado solo se abre al tocar el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En el móvil, los mensajes se abren en una pantalla propia. Toca la flecha de atrás, arriba a la izquierda, o usa el botón de atrás del móvil para volver a la lista donde la dejaste.

Responder a un correo tiene el mismo aspecto que en Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir, con el cursor en el campo de texto. El icono que aparece antes de los nombres permite cambiar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección, o toca su × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje, con el hilo encima y tu foto al lado. Los nombres aparecen en una sola línea: haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Enter o ⌘Enter para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta; durante unos segundos puedes **Deshacer**.

En el móvil, o después de pulsar **Abrir en ventana emergente**, la flecha de atrás vuelve al hilo y guarda al final lo que has escrito como borrador. Para descartarlo, selecciona **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o arriba en una respuesta de correo. En el móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo. En los demás chats solo se puede enviar texto. Cada archivo aparece sobre el cuadro con una × para quitarlo. WhatsApp permite un archivo por mensaje y el texto que escribas aparece debajo. En un correo puedes incluir hasta cinco.

Pulsa **Reenviar** debajo de un hilo de correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, con el mensaje y sus archivos adjuntos debajo de tu texto. Toca la × de un archivo adjunto para quitarlo.

Pulsa la estrella (**Crea un borrador por mí**) para generar un borrador que puedes cambiar. No se envía nada hasta que pulses el botón de envío. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la app (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, ese menú también incluye **Información de la conversación** y **Abrir en**.

Después de pulsar el botón de envío, la conversación permanece abierta y tu mensaje aparece abajo de inmediato, con «Enviando…» hasta que se envíe. Si no se envía, aparece **No enviado**. Pulsa **Reintentar** para volver a enviarlo. El mensaje permanece en la conversación cuando la vuelves a abrir, antes de que se sincronice en la app.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad, como cualquier mensaje que envías. Si no se puede programar **Enviar más tarde** o configurar un reenvío, se guarda en una tarea para que puedas enviarlo desde ahí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes que comparten tus compañeros no tienen esa opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. La opción que elijas (**Editar**) tiene prioridad. Si no eliges ninguna, tu familia y tus amigos, y quienes son de tu familia o amigos (tu mujer, tu padre), aparecen como Personal, escriban desde la dirección que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si alguien parecido ya está en Graph, el formulario te lo muestra primero para que puedas abrir esa página en su lugar. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se le asociará.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar. Las notas se conservan al fusionar personas. **Guardar** conserva los cambios; **Cancelar** deja todo como estaba.

Tus cambios se conservan aunque vuelvas a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Deja un campo vacío para volver a usar el valor consultado. Si dejas el nombre vacío, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las fotos encontradas o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y ajusta el zoom con el control deslizante, la rueda del ratón o pellizcando la imagen, alejándola hasta que quepa entera. Las fotos grandes del móvil se reducen y se giran automáticamente para mostrarse del derecho. **Guardar** actualiza la foto en todas partes al instante. Se queda en tu Machine.

## Fusionar dos personas

Si dos personas podrían ser la misma, en su página se pregunta si son la misma persona, y en la parte superior de Personas aparece cuántas posibles coincidencias hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. La respuesta aparece un momento en el par y luego desaparece de la lista. La lista desaparece cuando ya no queda nada por revisar.

Nunca se propone que alguien cuya dirección solo se parece a otra que conoces, como acme-corp.example y acmecorp.example, sea la misma persona. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos si hay otra conexión, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila («Sam» y «Sam Lee»), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone que alguien use tu nombre con una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como «Sam» y «Sam Lee», solo se propone unirlos si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se asocia una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre tampoco se unen automáticamente: aparecen para que decidas.

**Fusionar todo** une todos los pares de la lista de una vez, excepto los que marcaste como **No es la misma**. Si pulsas **Deshacer** justo después, los separa de nuevo.

Para unir a dos personas tú, abre una de ellas y selecciona **⋯**, **Misma persona que…** y la otra persona. En la página de la persona fusionada aparece el motivo en **Unida desde**, con **Deshacer** para separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y selecciona **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se elimina a la persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, los mensajes que solo intercambiasteis entre los dos y las notas sobre ella.

Las tareas en las que participa se conservan, pero se quita su nombre. No volverá a añadirse, ni siquiera mediante una importación o una tarea de cumpleaños de Facebook que incluya su nombre o dirección. No se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo que enviaste a alguien, su dirección aparece como **No entregado**, junto con la fecha, y se muestra primero otra de sus direcciones. Si se conoce otra dirección, los borradores nuevos nunca se envían a la devuelta. Si es la única, la hoja de envío te avisa, pero puedes enviar el correo igualmente.

Una dirección cuenta como devuelta cuando el servidor de correo indica que no existe o después de 3 errores temporales en una semana. El aviso desaparece cuando esa persona vuelve a escribirte desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, LinkedIn y una ciudad, consultados igual que los [datos de la organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección del trabajo, nunca la dirección en sí. Desactívalo en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Así también se desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparativos para tus reuniones](calendar.md#ready-for-your-meetings)).

Si la búsqueda encuentra información, su página también muestra su descripción, desde cuándo ocupa su puesto actual y los dos puestos anteriores. Los preparativos también la consultan. Solo muestran la descripción cuando no tiene una biografía propia.

Tus contactos se enriquecen con información que ya han consultado: un cargo, un teléfono y una zona horaria de Slack; una biografía y una ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare, y la foto de un contacto de Salesflare si la tiene guardada. Pasa el cursor por encima de la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión de tus chats de Telegram: hasta 50 búsquedas al día en cada servicio, solo para personas que ya están en Graph. Los grupos de WhatsApp comparten ese límite diario. Al importar cumpleaños de Facebook, se añade la foto de perfil de alguien que no tiene foto cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en la ficha compartida de una persona. Nunca se incluyen las fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos y nunca corresponden a alguien de Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propia fila.

Sobre ti muestra tus direcciones y de dónde procede cada una. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, selecciona **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, solo con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta información de tu parte, como tus mensajes o reuniones con esa persona. No hace falta que confirmes nada. ¿Hay un error? **Editar** en su página lo corrige, o toca **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

La información sobre esa persona aparece en su página, en **Datos conocidos**. Aprendizaje guarda la información general. Pulsa **Añadir** para incluir otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia ahí mismo.
- **No es sobre esta persona** lo convierte de nuevo en información general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, desplegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ella: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea muestra la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, **⋯** permite corregirla ahí mismo: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas; **Mostrar más** enseña el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto junto a su nombre en la lista de Personas y, en la parte superior, **4 personas actualizadas hoy** indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre ese elemento.

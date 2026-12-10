---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 0a1a726d1f6ddab6
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como parte de su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo estáis en contacto («Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct.»). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días»; si es más antiguo, aparece la fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo encontrarás:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, con la fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengáis allí.
- Las **Personas** y los **Proyectos** de los que forma parte, lo **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a una misma persona, por ejemplo, si un correo de trabajo aparece con su dirección personal en copia. También ocurre cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste por ese chat y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: lo que se decidió, pidió, planeó o prometió, con los nombres de todos. The Machine lo reescribe cuando hay novedades, solo para personas con las que realmente estás en contacto, y comprueba cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición que se retira.

Si una línea es vaga, se omite; si no hay nada concreto que decir, no aparece ningún resumen. Cada línea lleva al lugar del que procede: los mensajes de un mismo día comparten fecha e indican cuántos son, y se abren juntos.

**Editar** el resumen para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** le devuelve el control.

La preparación de reuniones lo utiliza, pero solo incluye las líneas del ámbito de esa tarea (Trabajo o Personal). El resumen se queda en tu Machine; tu equipo nunca lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una cronología, ordenada de más reciente a más antigua: correo, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga los elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana; **Mostrar todos los próximos** muestra las demás. En cada reunión aparece quién asistió, una sola vez por persona. Si hay notas o una transcripción, aparece **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son privadas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros, e indica quién lo ha compartido en cada elemento; **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el chat en sí, desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el campo para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones similares.

Un correo al que puedes responder se abre como hilo, con el mensaje más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** ya rellenados.

En un hilo de correo, el asunto aparece destacado arriba y cada mensaje, en una tarjeta; el más reciente aparece en la parte superior de la pantalla. Los mensajes anteriores se contraen en una línea: toca uno para abrirlo. Los mensajes sin leer permanecen abiertos. En los hilos largos se muestran el primer y el último mensaje; haz clic en **más mensajes** para ver los demás. Toca **para …**, debajo del remitente, para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca la parte superior de un chat o correo, como en WhatsApp, para ver **Información de la conversación**: con quién estás hablando, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar completadas** para ver las terminadas), las fotos, los archivos y los enlaces de sus mensajes, sus personas y todas las organizaciones que Graph tiene registradas para ellas, con sus dominios.

Cada elemento abre su propia página. Al volver, regresas a **Información de la conversación** en el mismo punto y, después, a la conversación. El nombre de un remitente en un hilo de correo también abre su página. Las personas que Graph aún no conoce aparecen sin enlace.

En un grupo, un canal o un correo dirigido a varias personas, arriba aparece el grupo con su propio nombre (un canal de Slack aparece como #nombre), no con el nombre o la foto de quien escribió el último mensaje. Un grupo de Telegram muestra ahí su propia foto. Su información incluye a todas las personas que han escrito en él, de más recientes a más antiguas, y después al resto de sus miembros de WhatsApp, Telegram o Slack, por nombre. Cada mensaje muestra la foto del remitente o sus iniciales.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro, para abrirla de la misma forma. En una pantalla ancha, la lista permanece a la izquierda y la conversación se abre al lado; las teclas de flecha arriba y abajo permiten cambiar de conversación. También se abre ahí una conversación a la que no puedes responder, para que la leas. Abajo aparece el motivo, por ejemplo, que sea una publicación tuya en un canal de Slack, ya que desde aquí solo se puede responder a una persona.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto con «Cargando…» y, si no se puede acceder, **Reintentar**.

Un chat se muestra como en una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y, debajo, la aplicación. La conversación ocupa la pantalla y los mensajes más recientes aparecen abajo; desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para añadir una línea. En el móvil, Intro añade una línea y el teclado solo se abre al tocar el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega algo, selecciona **Mensajes nuevos** para ir abajo del todo.

En el móvil, cada mensaje se abre en su propia pantalla. Toca la flecha para volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista donde estabas.

La respuesta a un correo tiene el aspecto de la de Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir; el cursor aparecerá en el texto. El icono anterior a los nombres permite cambiar entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o toca la × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje; el hilo permanece arriba y tu foto aparece junto a la respuesta. Los destinatarios aparecen en una sola línea: haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador; el icono de la papelera lo descarta, y puedes **Deshacer** durante unos segundos.

En el móvil, o después de **Abrir en ventana emergente**, la flecha para volver te lleva al hilo y guarda al final lo que has escrito como borrador. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o arriba en la respuesta al correo. En el móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo; los demás chats solo permiten enviar texto. Cada archivo aparece encima del cuadro, con una × para quitarlo. WhatsApp permite un archivo por mensaje; el texto que escribas se envía debajo. En un correo se pueden adjuntar hasta cinco.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el hilo, y el correo original y sus archivos adjuntos aparecen debajo del texto. Quita un archivo adjunto con la ×.

Pulsa la estrella (**Crea un borrador por mí**) para generar un borrador que puedes modificar. No se envía nada hasta que pulses enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, ese menú también incluye **Información de la conversación** y **Abrir en**.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, queda pendiente en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes que han compartido tus compañeros no ofrecen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Prevalece la opción que elijas (**Editar**). Si no eliges ninguna, tu familia y tus amigos, así como quienes sean familia o amigos tuyos (tu mujer, tu padre), se consideran Personal, sea cual sea la dirección desde la que escriban. Tu equipo nunca ve tus contactos personales.

## Añadir a alguien

Usa **Nueva persona**, arriba en Personas, o **+** en la barra superior del móvil. Indica un nombre y, si los tienes, un correo y una organización. Si alguien parecido ya está en tu Graph, el formulario lo muestra primero para que puedas abrir esa ficha. **Añadir** abre la página nueva.

La persona que añadas se conserva aunque todavía no haya mensajes. Su primer mensaje se asociará a ella.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** conserva los cambios y **Cancelar** los descarta.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Borra el contenido de un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: elige **Subir una imagen**, selecciona una de las imágenes encontradas para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y usa el control deslizante, la rueda del ratón o un gesto de pellizco para alejar el zoom hasta que quepa la imagen entera. Las fotos grandes del móvil se reducen y se orientan correctamente de forma automática. **Guardar** actualiza la foto en todas partes al instante. Se queda en tu Machine.

## Fusionar dos personas

Si dos personas podrían ser la misma, su página pregunta si lo son, y en la parte superior de Personas aparece cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en la pareja; después, desaparece de la lista. La lista desaparece cuando ya no queda nada que consultar.

Nunca se propone como la misma persona a alguien que tenga una dirección parecida a otra conocida, como acme-corp.example y acmecorp.example. Solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir personas de dominios distintos, porque cualquiera puede escribirlo. Solo se ofrecen dos direcciones de dominios diferentes cuando hay algún otro vínculo, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila («Sam» y «Sam Lee»), hace falta algo más: la misma empresa, el mismo teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu mismo nombre con una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila entre dominios diferentes, como «Sam» y «Sam Lee», solo se ofrecen para fusionar si tienen el mismo teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con alguien de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se asocia una dirección compartida, como info@ o una lista de correo, con las personas que escriben a través de ella. Un contacto de trabajo externo a tu empresa y un chat personal que solo tienen un nombre en común no se unen automáticamente: se muestran como una pregunta.

**Fusionar todo** une de una vez todas las parejas de la lista, excepto las que marcaste como **No es la misma**. Si pulsas **Deshacer** justo después, se separan de nuevo todas.

Para unir tú mismo a dos personas, abre una de ellas y elige **⋯**, **Misma persona que…** y selecciona la otra. En la página de la persona fusionada aparece el motivo en **Fusionada desde**, con **Deshacer** para volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**; después, **Eliminar**. Se eliminarán la persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, mensajes que solo intercambiáis vosotros y notas sobre ella.

Las tareas relacionadas con esa persona se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación ni una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Si un correo que envías a alguien se devuelve, su dirección aparece como **Devuelto**, con la fecha, y otra dirección suya pasa a ser la primera. Los borradores nuevos nunca se envían a esa dirección si se conoce otra. Si es la única, la pantalla de envío te avisa, pero puedes seguir adelante.

Se considera que un correo se ha devuelto cuando el servidor de correo indica que la dirección no existe, o después de 3 fallos temporales a lo largo de una semana. El aviso desaparece cuando la persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

A las personas con una dirección de empresa se les busca el cargo, la foto, LinkedIn y la ciudad, como se explica en [Datos de la organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para obtener una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivarlo en **Ajustes**, dentro de Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también desactiva la consulta del sitio web antes de una primera reunión y la búsqueda web (consulta [Preparar tus reuniones](calendar.md#ready-for-your-meetings)).

Si la búsqueda encuentra información, su página también muestra su descripción, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación de reuniones también utiliza esa información; solo muestra la descripción cuando no tiene una propia.

Tus contactos se completan con la información que ya han consultado: cargo, teléfono y zona horaria de Slack; descripción y ubicación de X; titular y foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si Salesflare la conserva. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede.

Outlook añade las fotos de tus compañeros de organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión con tus chats de Telegram: hasta 50 al día en cada aplicación, y solo de personas que ya estén en tu Graph. No se les envía nada. Al importar cumpleaños de Facebook, se añade la foto de perfil de las personas que no tengan foto cuando guardes la importación ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con el registro compartido de la persona. Nunca se comparten las fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos y nunca se consideran otra persona de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propia fila.

En Sobre ti aparecen tus direcciones y su procedencia. Cámbialas en **Ajustes**, dentro de Cuenta. Para enviar tus datos de contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No hace falta que lo confirmes. ¿Es incorrecto? **Editar** en su página lo corrige, o puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Información conocida**; en Aprendizaje se guardan los datos generales. **Añadir** permite guardar otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo ahí mismo.
- **No se refiere a esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa entidad: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y la fuente; toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde su **⋯**: **Editar**, **Quitar**, **No se refiere a esta persona** o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas; **Mostrar más** enseña las demás.

Las personas cuyos datos haya actualizado tu Machine hoy tienen un punto junto a su nombre en la lista de Personas; arriba aparece **4 personas actualizadas hoy**, con sus nombres. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa entidad.

---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2dc71132cb41173c
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) se cuenta para su organización, no como una persona, incluso después de escribirle.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y lugar, y una línea sobre cómo estás en contacto con ella ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con su origen (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: otros sitios donde hablas con esa persona. **Slack** la abre en Slack o abre el hilo más reciente de Slack con ella.
- Las **Personas** y los **Proyectos** de los que forma parte, los **Pendiente entre ambos** (promesas en ambas direcciones, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que son de la misma persona, como un correo de trabajo con su dirección personal en copia. También cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste allí y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, toca **¿Algo va mal?** al final de la página.

## Resumen

Unas líneas breves en la parte superior de la página de una persona: qué se decidió, pidió, planeó o prometió, con los nombres de todas las personas. The Machine lo vuelve a redactar cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como una nueva fecha límite o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no hay resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten una fecha con el número de mensajes y se abren juntos.

Pulsa **Editar** para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo devuelve.

La preparación de reuniones usa este resumen, solo las líneas del ámbito de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una cronología, de lo más reciente a lo más antiguo: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de la parte superior muestran una fuente cada vez. **Mostrar más** carga los elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, ordenadas de la más cercana a la más lejana; **Mostrar todos los próximos** muestra las demás. En una reunión aparecen las personas que asistieron, cada una una sola vez. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son tuyas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que hayan compartido tus compañeros; cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el propio chat desde la cronología, la búsqueda o la bandeja de entrada, con el campo para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otras aplicaciones. Un correo al que puedes responder se abre en su hilo, con **Responder**, **Responder a todos** y **Reenviar** debajo del mensaje más reciente. La respuesta se añade a ese hilo, con los campos **Para** y **Asunto** ya completados.

Un hilo de correo largo se abre con el mensaje más reciente arriba y muestra el primero y el último. Haz clic en **mensajes anteriores** entre ambos para ver el resto.

Toca la parte superior de un chat o correo, como en WhatsApp, para ver **Información de la conversación**: con quién es, su número o dirección y el canal, **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar tareas hechas** para ver las completadas), las fotos, los archivos y los enlaces de sus mensajes, sus personas y todas las organizaciones que Graph tiene asociadas, con sus dominios.

Cada elemento abre su propia página, y el botón para volver te lleva a la conversación. El nombre de un remitente en un hilo de correo también abre su página. Las personas que Graph aún no reconoce aparecen sin enlace.

En un grupo, un canal o un correo dirigido a varias personas, arriba aparece el grupo, no la foto de un miembro. Los grupos de Telegram muestran allí su propia foto. En la información del grupo aparecen primero, de más recientes a más antiguos, todos los que han escrito en él; después, el resto de sus miembros de WhatsApp, Telegram o Slack, por nombre. Cada mensaje muestra la foto de quien lo envió o sus iniciales.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla del mismo modo. En una pantalla ancha, la lista permanece a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para cambiar de conversación.

Un chat tiene el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y, debajo, la aplicación. La conversación ocupa la pantalla y los mensajes más recientes aparecen abajo; desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para añadir una línea. En el móvil, Intro añade una línea y el teclado solo aparece cuando tocas el campo.

En el móvil, cada mensaje se abre en una pantalla propia. Toca la flecha para volver, arriba a la izquierda, o usa el botón para volver del móvil para regresar a la lista donde estabas.

Una respuesta por correo tiene el aspecto de una aplicación de correo. El asunto aparece arriba y el hilo, primero, para que puedas leerlo. Pulsa **Responder**, **Responder a todos** o **Reenviar** debajo para escribir. Usa la flecha junto a **Para** para añadir Cc y Cco. Quita a alguien con la × que aparece junto a su nombre, o escribe una dirección para añadirlo. Tu firma aparece debajo del texto y el correo al que respondes, citado debajo, como en las aplicaciones de correo. Pulsa **•••** para verlo.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la barra de herramientas de un correo. En el móvil, la cámara que aparece junto al clip permite hacer una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo; en los demás chats solo puedes enviar texto. Cada archivo aparece encima del campo, con una × para quitarlo. WhatsApp permite un archivo por mensaje y el texto que escribas aparece debajo. En un correo puedes adjuntar hasta cinco.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no en el mismo hilo, con el correo y sus archivos adjuntos debajo de tu texto. Pulsa la × de un archivo para quitarlo.

Pulsa la estrella (**Crea un borrador por mí**) para crear un borrador que puedes modificar. No se envía nada hasta que pulses el botón de envío. El menú **⋮**, arriba a la derecha, incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, el menú también incluye **Información de la conversación** y **Abrir en**.

Si cierras la ventana sin enviar el mensaje, se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, queda pendiente en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes que hayan compartido tus compañeros no tienen esa opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según el tipo que aparece en su página. Si eliges uno (**Editar**), prevalece tu elección. Si no, tu familia y tus amigos, y quienes son familia o amigos tuyos (tu mujer, tu padre), se consideran Personal, sea cual sea la dirección desde la que escriban. Tu equipo nunca ve tus contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo muestra primero para que puedas abrir esa ficha en su lugar. **Añadir** abre la nueva página.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se vincula a su ficha.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, la relación que tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar; las notas se conservan al fusionar fichas. **Guardar** conserva los cambios; **Cancelar** los descarta.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las que se hayan encontrado para esa persona o **Quitar imagen**. La foto se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, en sus páginas se pregunta si son la misma persona y, en la parte superior de Personas, se indica cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une, con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas. Tu respuesta aparece un momento en la pareja y luego esta desaparece de la lista. La lista desaparece cuando ya no queda nada que preguntar.

Nunca se propone que alguien con una dirección que solo se parece a otra conocida, como acme-corp.example y acmecorp.example, sea la misma persona. Solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para vincular a dos personas de dominios diferentes, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos si hay otra relación entre ellas, como las mismas personas o un proyecto pequeño. Para vincular solo por el nombre de pila ("Sam" y "Sam Lee") hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre en una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios diferentes, como "Sam" y "Sam Lee", solo se proponen si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para comprobarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se vincula a las personas que escriben a través de ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** fusiona de una vez todas las parejas de la lista, excepto las que hayas marcado como **No es la misma**. Si pulsas **Deshacer** justo después, las separa todas de nuevo.

Para unir dos personas manualmente, abre una de ellas y pulsa **⋯**, **Misma persona que…** y elige la otra. En la página de la persona fusionada aparece el motivo en **Fusionada desde**, con la opción **Deshacer** para volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**; después, pulsa **Eliminar**. Se elimina a la persona y lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, los mensajes que solo intercambiasteis entre los dos y las notas sobre ella.

Las tareas en las que participa se conservan, pero se elimina su nombre. No volverá a añadirse, tampoco mediante una importación ni una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Cuando un correo que envías a alguien se devuelve, su dirección aparece como **Devuelto**, con la fecha, y se muestra primero otra dirección suya. Si se conoce otra dirección, los borradores nuevos nunca se envían a la que se ha devuelto. Si es la única, la pantalla de envío te avisa, pero puedes enviar el correo igualmente.

Un correo se considera devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 fallos temporales en una semana. Se borra el aviso cuando esa persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, información de LinkedIn y una ciudad, consultados como los [datos de la organización](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para la foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también detiene la [búsqueda web antes de la primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también detiene la consulta de sitios web antes de la primera reunión y la búsqueda web (consulta [Preparación de tus reuniones](calendar.md#ready-for-your-meetings)).

Si la consulta encuentra información, en la página también aparecen su descripción, desde cuándo ocupa su cargo actual y sus dos cargos anteriores. La preparación también utiliza estos datos, pero solo incluye la descripción cuando la persona no tiene una biografía propia.

Tus contactos se completan con información que ya han consultado otras fuentes: un cargo, un teléfono y la zona horaria de Slack; una biografía y un lugar de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare cuando Salesflare la conserva. Pasa el cursor por encima de la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se añaden mediante la sincronización de WhatsApp y la conexión de chats de Telegram: hasta 50 al día de cada uno, solo para personas que ya estén en tu Graph. No se les envía nada. Al importar cumpleaños de Facebook, se añade la foto de perfil de quien no tenga una cuando guardas la tarea ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con la ficha de la persona. Nunca se comparten las fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, también los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Al importar, se omite tu propia fila.

Sobre ti muestra tus direcciones y el origen de cada una. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las funciones que tu Machine detecta en tus mensajes aparecen en su página, bajo **Para ti**, con solo las palabras que indican la función, como un cargo. Decir que es tu contable o tu cliente no basta: también hacen falta pruebas de tu lado, como tus propios mensajes o reuniones con esa persona. No hace falta que lo confirmes. ¿No es correcto? **Editar** en su página lo corrige. También puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Lo que sabe de esta persona**; Aprendizaje guarda los datos generales. Pulsa **Añadir** para guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia directamente.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, desplegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: una función, dónde trabajan, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y el origen. Toca el origen para leer el mensaje.

Si una línea no es correcta, puedes corregirla directamente con **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas; **Mostrar más** enseña el resto.

Las personas cuyos datos haya actualizado tu Machine hoy tienen un punto junto a su nombre en la lista Personas. En la parte superior de la lista, **4 personas actualizadas hoy** muestra quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona.

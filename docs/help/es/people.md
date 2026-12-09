---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f5ae2d1e6843f557
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Aparecen en **Remitentes ocultos**, debajo de la lista: Mostrar como persona añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) se cuenta para su organización, no como una persona, incluso después de escribir a esa dirección.

## La página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo os mantenéis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «justo ahora», «hace 3 horas», «ayer» o «hace 3 días», y el más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo encontrarás:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con el origen del dato (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si forma parte de tu familia o de tu Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengas con esa persona.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que son de la misma persona, por ejemplo, si un correo de trabajo incluye su dirección personal en copia. También se vinculan cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si vuelve a aparecer, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: qué se decidió, pidió, planeó o prometió, y quién participó. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y revisa cada línea antes. Suele hacerlo una vez al día, o en unas horas si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su origen: los mensajes de un mismo día se agrupan bajo una fecha con el número de mensajes, y se abren juntos.

Pulsa **Editar** para redactarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo devuelve.

La preparación de reuniones usa este resumen, pero solo las líneas del ámbito de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, de lo más reciente a lo más antiguo: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios en proyectos. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que participaron, una sola vez cada una. Las reuniones con notas o una transcripción muestran **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son solo tuyas: Graph del equipo muestra únicamente lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la Cronología, añade lo que han compartido tus compañeros, y cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Si puedes responder a un chat, se abre el chat desde la cronología, la búsqueda o la bandeja de entrada, con el campo para escribir abajo. La respuesta se envía al mismo chat de LinkedIn, WhatsApp, Slack y otros servicios. Si puedes responder a un correo, se abre el hilo con **Responder** y **Responder a todos** debajo del mensaje más reciente. La respuesta se envía en ese hilo y los campos **Para** y **Asunto** ya están rellenados.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro, para abrirla del mismo modo.

Los chats se muestran como en una aplicación de mensajería. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla y los mensajes más recientes aparecen abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para insertar una línea nueva. En el móvil, Intro añade una línea nueva y el teclado solo se abre cuando tocas el campo.

En el móvil, cada mensaje se abre en una pantalla propia. Toca la flecha atrás, arriba a la izquierda, o usa el botón Atrás del móvil para volver a la lista donde estabas.

Las respuestas a correos se muestran como en una aplicación de correo. El asunto aparece arriba y el hilo, primero, para que puedas leerlo. Pulsa **Responder**, **Responder a todos** o **Reenviar** debajo para escribir. Usa la flecha junto a **Para** para añadir Cc y Cco. Quita a alguien con la × que aparece junto a su nombre, o escribe una dirección para añadirlo. Tu firma aparece debajo del texto y, como en otras aplicaciones de correo, el mensaje al que respondes se cita debajo. Pulsa **•••** para verlo.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la barra de herramientas de un correo. En el móvil, la cámara que aparece al lado permite hacer una foto. Cada archivo aparece sobre el cuadro con una × para quitarlo. WhatsApp permite enviar un archivo por mensaje y el texto que escribas aparece debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar**, debajo del hilo de un correo, para enviárselo a otra persona. Se envía como un correo nuevo, fuera del hilo, con el mensaje y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con su ×.

Pulsa el destello (**Crea un borrador por mí**) para crear un borrador que puedes cambiar. No se envía nada hasta que pulses el botón de envío. El menú **⋮** de arriba a la derecha incluye **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Los mensajes a los que no puedes responder también tienen la opción **Abrir en**.

Si cierras la ventana sin enviar el mensaje, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, queda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece donde The Machine puede enviar la respuesta. Las reuniones, notificaciones y mensajes compartidos por compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su Tipo, que aparece en su página. Si eliges uno (**Editar**), prevalece tu selección. Si no, tu familia y tus amistades, así como la familia o las amistades de la otra persona (su mujer, su padre), son contactos personales, sea cual sea la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** arriba en Personas o **+** en la barra superior del móvil. Escribe un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo muestra primero para que puedas abrir ese perfil. **Añadir** abre la nueva página.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se vincula a su perfil.

## Editar a alguien

**Editar**, arriba en su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar. Las notas se conservan al fusionar perfiles. **Guardar** aplica los cambios y **Cancelar** los descarta.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el de sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las fotos encontradas o **Quitar imagen**. La foto se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, su página pregunta si se trata de la misma persona y, arriba en Personas, se muestra cuántos posibles duplicados hay. **Revisar** las abre en **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, relaciones y proyectos. **No es la misma** las mantiene separadas para siempre. Tu respuesta aparece un momento en el par y, después, este desaparece de la lista. La lista deja de mostrarse cuando ya no hay nada que revisar.

Nunca se propone como la misma persona a alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle una relación.

Un nombre por sí solo nunca basta para relacionar a dos personas de distintos dominios, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos si hay otro vínculo entre ellas, como las mismas personas o un proyecto pequeño. Para nombres que solo coinciden en el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre en una dirección que no es tuya. Añade tus otras direcciones en Ajustes, en [Tus direcciones](settings.md#your-addresses).

Cuando solo coincide el nombre de pila en distintos dominios, como "Sam" y "Sam Lee", solo se proponen si comparten número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila de alguien con el de una persona de una reunión creada a partir de un chat, o si la dirección es de alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de distribución, con las personas que escriben desde ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une de una vez todos los pares de la lista, excepto los que marcaste como **No es la misma**. Si pulsas **Deshacer** justo después, los separa de nuevo.

Para unir tú a dos personas, abre una de ellas y pulsa **⋯**, **Misma persona que…** y elige a la otra. En la página de la persona fusionada, **Unida desde** muestra el motivo y **Deshacer** permite volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se eliminan su perfil y la información que tu Machine conoce sobre esa persona: su ficha, direcciones, datos consultados, los mensajes que solo os implican a los dos y las notas sobre ella.

Las tareas que la incluyen se conservan, pero se quita su nombre. No volverá a añadirse, tampoco al importar datos o crear una tarea de cumpleaños de Facebook con su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo que has enviado a alguien, su dirección aparece como **Devuelto** con la fecha, y se muestra primero otra dirección suya. Si se conoce otra dirección, los borradores nuevos nunca se envían a la que se devolvió. Si es la única, la pantalla de envío te avisa, pero puedes enviar el correo.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe, o después de 3 errores temporales en una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

A las personas con una dirección de empresa se les consulta el cargo, la foto, LinkedIn y la ciudad, como se explica en [los datos de organizaciones](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparativos para tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando se encuentran estos datos, su página también muestra su descripción, desde cuándo tiene su puesto actual y los dos anteriores. La preparación de reuniones también los consulta. La descripción solo se usa si la persona no tiene una biografía propia.

Tus contactos se completan con la información que ya consultan: cargo, teléfono y zona horaria de Slack; biografía y ubicación de X; titular y foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare si el propio servicio la guarda. Pasa el cursor por encima de la línea que hay bajo su nombre para ver de dónde viene la información.

Outlook añade las fotos de tus compañeros de organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión con tus chats de Telegram: hasta 50 al día en cada servicio, solo para personas que ya estén en tu Graph. No se les envía nada. Una importación de cumpleaños de Facebook añade la foto de perfil de las personas que no tienen foto cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con la ficha de la persona. Nunca se comparten las fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y su origen. Cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, pulsa **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las relaciones que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, con solo las palabras que indican esa relación, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta información tuya, como tus propios mensajes o reuniones con esa persona. No espera a que se lo confirmes. ¿Hay algo mal? Corrígelo con **Editar** en su página o con **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Información conocida**. Los datos generales están en Aprendizaje. Pulsa **Añadir** para guardar otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo ahí mismo.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, desplegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa entidad: una relación, dónde trabaja alguien, cómo se relacionan dos personas, un dato o un cambio en un proyecto. Cada línea muestra la fecha y el origen. Toca el origen para leer el mensaje.

Si una línea no es correcta, usa **⋯** para corregirla ahí mismo: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; **Mostrar más** enseña las demás.

Si tu Machine ha actualizado a alguien hoy, aparece un punto pequeño junto a su nombre en la lista Personas. Arriba de la lista, **4 personas actualizadas hoy** muestra quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

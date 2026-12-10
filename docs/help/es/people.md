---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f78ab9daf196f6fe
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Un buzón compartido (info@, atención al cliente, el nombre de una tienda) se asigna a su organización, no a una persona, aunque le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo os relacionáis ("Habláis a diario · último contacto ayer · próxima reunión el mar, 27 oct"). El contacto reciente aparece como «justo ahora», «hace 3 horas», «ayer» o «hace 3 días»; los contactos más antiguos aparecen con una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y direcciones de correo. Toca uno para llamar o escribir, o **Copiar**. Aquí también aparece su **Cumpleaños**, con la fuente (contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tenéis, si es un contacto de Trabajo o Personal, y si pertenece a tu familia o a tu Fleet, con **Ver en Fleet**.
- **También en**: otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tienes con esa persona en Slack.
- Las **Personas** y los **Proyectos** de los que forma parte, lo que está **Pendiente entre ambos** (promesas de ambas partes, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, como una dirección de trabajo que aparece junto a su propia dirección en copia. También se unen cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si una página muestra **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas en la parte superior de la página de una persona: lo que se decidió, pidió, planeó o prometió, con todas las personas mencionadas. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente estás en contacto, y comprueba cada línea antes. Normalmente, una vez al día; en unas horas si cambia algún asunto con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite; si no hay nada concreto que decir, no hay resumen. Cada línea enlaza a su fuente: los mensajes de un mismo día comparten una fecha con el número de mensajes, y se abren juntos.

**Editar** para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo devuelve.

La preparación de reuniones usa el resumen, solo las líneas relacionadas con Trabajo o Personal de esa tarea. Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correo, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga las anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana; **Mostrar todos los próximos** muestra las demás. En una reunión aparecen las personas asistentes, una vez cada una. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son privadas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros. Cada elemento indica quién lo ha compartido. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedas responder se abre como chat, desde la cronología, la búsqueda o la bandeja de entrada, con el cuadro para escribir abajo. La respuesta se envía al mismo chat en LinkedIn, WhatsApp, Slack y otros servicios. Un correo al que puedas responder se abre en su hilo, con **Responder**, **Responder a todos** y **Reenviar** debajo del mensaje más reciente. La respuesta se envía en ese hilo, con **Para** y **Asunto** ya rellenados.

Un hilo de correo largo se abre con el mensaje más reciente arriba y muestra el primero y el último. Haz clic en **mensajes anteriores** entre ambos para ver el resto.

Toca la parte superior de un chat o correo, como en WhatsApp, para abrir **Información de la conversación**: con quién es, su número o dirección y el canal, **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar tareas hechas** para ver las terminadas), las fotos, los archivos y los enlaces de sus mensajes, sus personas y todas las organizaciones que Graph tiene asociadas, con sus dominios.

Cada elemento abre su propia página. Pulsa Atrás para volver a la conversación. El nombre de un remitente en un hilo de correo también abre su página. Las personas que Graph aún no conoce aparecen sin enlace.

En un grupo, canal o correo dirigido a varias personas, aparece el grupo arriba, no la foto de un miembro. La información del grupo incluye a todas las personas que han escrito en él. Cada mensaje muestra la foto del remitente o sus iniciales.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla de la misma manera. En una pantalla ancha, la lista permanece a la izquierda y la conversación se abre a su lado. Usa las flechas arriba y abajo para cambiar de conversación.

Un chat se parece a una app de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la app, su nombre y, debajo, la app. La conversación ocupa la pantalla y los mensajes más recientes están abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar, o Mayús+Intro para escribir en una línea nueva. En el móvil, Intro añade una línea nueva y el teclado solo se abre cuando tocas el campo.

En el móvil, cada mensaje se abre en una pantalla propia. Toca la flecha atrás de la esquina superior izquierda o usa el botón Atrás del móvil para volver a la lista donde estabas.

Una respuesta por correo se parece a una app de correo. El asunto aparece arriba y el hilo, debajo, para que puedas leerlo. Pulsa **Responder**, **Responder a todos** o **Reenviar** debajo para escribir. Usa la flecha junto a **Para** para añadir Cc y Cco. Quita a alguien con la × que aparece junto a su nombre o escribe una dirección para añadirlo. Tu firma aparece debajo del texto, y el correo al que respondes, citado debajo, como en las apps de correo. Pulsa **•••** para verlo.

Para enviar un archivo, pulsa el clip: en el campo de WhatsApp o en la barra de herramientas del correo. En el móvil, la cámara que aparece al lado hace una foto; en un chat, se aparta mientras escribes. Los archivos se envían por WhatsApp y correo; los demás chats solo permiten enviar texto. Cada archivo aparece sobre el cuadro, con una × para quitarlo. WhatsApp permite un archivo por mensaje y el texto que escribas aparece debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviarlo a otra persona. Se envía como un correo nuevo, no en el mismo hilo, con el correo y sus archivos adjuntos debajo del texto. Quita un archivo adjunto con la × que aparece junto a él.

Pulsa el destello (**Crea un borrador por mí**) para crear un borrador que puedes cambiar. No se envía nada hasta que pulses enviar. El menú **⋮** de la esquina superior derecha incluye **Información de la conversación**, **Abrir en** la app (WhatsApp, Gmail y otras) y **Enviar más tarde**. En los mensajes a los que no puedas responder también aparecen **Información de la conversación** y **Abrir en**.

Si cierras la ventana sin enviar el mensaje, se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, se queda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, notificaciones y mensajes compartidos por compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, que aparece en su página. Si eliges uno (**Editar**), prevalece tu elección. Si no, tu familia y amistades, y los familiares o amigos para quienes tú lo eres (tu esposa, tu padre), se consideran contactos personales, independientemente de la dirección desde la que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

**Nueva persona**, en la parte superior de Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si alguien parecido ya está en tu Graph, el formulario lo muestra primero para que puedas abrir ese perfil. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se vincula a su perfil.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, perfil de LinkedIn, teléfonos y correos, la relación que tenéis y si es de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar; las notas se conservan al fusionar perfiles. **Guardar** guarda los cambios. **Cancelar** los descarta.

Tus cambios se conservan aunque se vuelvan a consultar sus datos y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor encontrado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las fotos encontradas o **Quitar imagen**. Se queda en tu Machine.

## Fusionar dos personas

Si dos perfiles podrían ser de la misma persona, sus páginas preguntan si se trata de la misma persona y la parte superior de Personas indica cuántas posibles duplicaciones hay. **Revisar** los muestra en **¿Misma persona?**. **Fusionar** los une, incluidos todos sus mensajes, notas, funciones y proyectos. **No es la misma** los mantiene separados definitivamente. Tu respuesta se muestra durante un momento en el par y, después, este desaparece de la lista. La lista desaparece cuando ya no hay nada que revisar.

Nunca se propone como la misma persona a alguien con una dirección que solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para unir perfiles de dos dominios, porque cualquiera puede escribirlo: solo se proponen dos direcciones de dominios distintos si hay algún otro vínculo, como las mismas personas o un proyecto pequeño. Para un nombre de pila solo («Sam» y «Sam Lee»), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu mismo nombre con una dirección que no sea tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila y los dominios son distintos, como «Sam» y «Sam Lee», solo se proponen si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, te preguntamos. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se une a las personas que escriben desde ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparte un nombre no se unen automáticamente: aparecen como una pregunta.

**Fusionar todo** une todos los pares de la lista a la vez, excepto los que marcaste como **No es la misma**. **Deshacer**, justo después, los vuelve a separar.

Para unir dos personas por tu cuenta, abre una de ellas y selecciona **⋯**, **Misma persona que…** y la otra persona. En la página de la persona fusionada aparece el motivo debajo de **Fusionada desde**, con **Deshacer** para separarlas de nuevo.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se elimina a la persona y lo que tu Machine sabe sobre ella: su ficha, direcciones, datos consultados, los mensajes que solo intercambiasteis entre vosotros y las notas sobre ella.

Las tareas en las que participa se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación o una tarea de cumpleaños de Facebook con su nombre o dirección. No se puede deshacer.

## Devuelto

Cuando un correo dirigido a alguien rebota, su dirección aparece como **Devuelto**, con la fecha, y primero aparece otra dirección suya. Si se conoce otra dirección, los borradores nuevos nunca se envían a la que ha rebotado. Si es la única, la pantalla de envío te avisa, pero puedes enviarlo igualmente.

Se considera que un correo ha rebotado cuando el servidor de correo indica que la dirección no existe o después de 3 fallos temporales en una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se envía un correo correctamente a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, un perfil de LinkedIn y una ciudad, que se consultan como los [datos de la organización](organization-data.md). En una Machine alojada, la consulta solo obtiene su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivar esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Eso también desactiva la [búsqueda web antes de la primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también desactiva la lectura de sitios web antes de la primera reunión y la búsqueda web (consulta [Preparación de las reuniones](calendar.md#ready-for-your-meetings)).

Cuando encuentra información, la página también muestra su descripción, desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación de reuniones también la consulta, y solo usa la descripción cuando no tiene una biografía propia.

Tus contactos se completan con información que ya han leído: el cargo, el teléfono y la zona horaria de Slack; una biografía y una ubicación de X; un titular y una foto de LinkedIn; los cargos de los contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si la tiene guardada. Pasa el cursor por encima de la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión de tus chats de Telegram: hasta 50 al día de cada servicio, solo de personas que ya estén en tu Graph. No se les envía nada. Una importación de cumpleaños de Facebook añade la foto de perfil de alguien que no tenga foto cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con la ficha de la persona. Las fotos de contactos de Google, WhatsApp, Telegram o Facebook, así como las fotos que hayas cambiado o quitado, nunca se comparten.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propio registro.

En Sobre ti aparecen tus direcciones y su procedencia. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las funciones que tu Machine identifica en tus mensajes aparecen en su página, debajo de **Para ti**, junto con las palabras que indican la relación, como un cargo. Que alguien diga que es tu contable o cliente no basta: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No tienes que confirmar nada. ¿Hay un error? **Editar** en su página lo corrige. También puedes usar **⋯** en su línea de **Cambios recientes**. Aprende de tus cambios.

## Qué sabe de alguien

La información sobre esa persona aparece en su página, debajo de **Datos conocidos**. Aprendizaje conserva los datos generales. **Añadir** guarda otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo en el momento.
- **No es sobre esta persona** vuelve a convertirlo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, plegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido: una función, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde su menú **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas; **Mostrar más** muestra el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto junto a su nombre en la lista Personas, y **Hoy se han actualizado 4 personas** indica quiénes son en la parte superior de la lista. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

---
title: Personas
area: graph
summary: Todas las personas con las que tienes contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 56a6a50ed393d32e
---
Todas las personas con las que tienes contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos masivos no añaden a nadie hasta que respondes. Aparecen en Remitentes ocultos, debajo de la lista: Mostrar como persona añade a alguien. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Un buzón compartido (info@, atención al cliente, el nombre de una tienda) cuenta como parte de su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea que indica cómo mantenéis el contacto ("Habláis a diario · último contacto ayer · próxima reunión mar, 27 oct"). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el contacto más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo encontrarás:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. También aparece aquí su **Cumpleaños**, junto con la fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tienes con esa persona, si es un contacto de Trabajo o Personal, y tu familia o Fleet, con **Ver en Fleet**.
- **También en**: otros lugares donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengas con esa persona.
- **Personas** y **Proyectos** a los que pertenece, **Pendiente entre ambos** (promesas de ambas partes, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, un correo de trabajo con su dirección personal en copia. También se vinculan si alguien con quien chateas reserva una llamada desde el enlace que le enviaste allí y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: qué se decidió, pidió, planeó o prometió, con todas las personas mencionadas. The Machine lo vuelve a redactar cuando hay novedades, solo para las personas con las que tienes contacto de verdad, y comprueba cada línea antes. Normalmente, una vez al día; en unas horas si cambia algún asunto relacionado con esa persona, por ejemplo, un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día comparten una fecha con el número de mensajes y se abren juntos.

Pulsa **Editar** para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a ponerlo en sus manos.

La preparación de reuniones lo usa, pero solo las líneas de la parte correspondiente a esa tarea, Trabajo o Personal. Se queda en tu Machine; tu equipo nunca lo ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Los filtros de arriba muestran una fuente a la vez. **Mostrar más** carga los anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, ordenadas de la más cercana a la más lejana; **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que asistieron, una sola vez cada una. Las reuniones con notas o una transcripción muestran **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son privadas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que hayan compartido tus compañeros; cada elemento indica quién lo compartió. **Míos** muestra solo lo tuyo.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. **Responder**, al final, abre una ventana de respuesta en ese mismo lugar. Las respuestas a correos se añaden al hilo, con los campos **Para** y **Asunto** rellenados. Las respuestas a chats se envían al mismo chat de LinkedIn, WhatsApp, Slack y otros servicios similares. En tus propios mensajes aparece **Hacer seguimiento**.

Escribe la respuesta en el cuadro o pulsa **Crea un borrador por mí** para generar un borrador que puedes cambiar. No se envía nada hasta que pulses **Enviar ahora** o **Enviar más tarde**. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede enviar, queda pendiente en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece donde The Machine puede enviar la respuesta. Las reuniones, las notificaciones y los mensajes que comparten tus compañeros no tienen esta opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su Tipo, el que aparece en su página. Si eliges una opción (**Editar**), prevalece la tuya. Si no, tu familia y tus amigos, y quienes sean familiares o amigos tuyos (tu mujer, tu padre), aparecen como Personal, escriban desde la dirección que escriban. Tu equipo nunca ve tus contactos personales.

## Añadir a alguien

Pulsa **Nueva persona**, en la parte superior de Personas, o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo muestra primero para que puedas abrir ese perfil. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque aún no haya mensajes. Su primer mensaje se vincula a su perfil.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, la relación que tienes con esa persona y si es de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar; las notas se conservan al fusionar perfiles. **Guardar** conserva los cambios y **Cancelar** los descarta.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Borra un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las fotos encontradas para esa persona o **Quitar imagen**. La foto se queda en tu Machine.

## Fusionar a dos personas

Si dos perfiles podrían ser de la misma persona, sus páginas preguntan si son la misma persona y la parte superior de Personas indica cuántos posibles duplicados hay. **Revisar** los abre en **¿Misma persona?**. **Fusionar** los combina, junto con todos sus mensajes, notas, roles y proyectos. **No es la misma** los mantiene separados definitivamente. Tu respuesta aparece un momento en el par y luego este desaparece de la lista. La lista desaparece cuando ya no queda nada por revisar.

Nunca se propone como la misma persona a alguien cuya dirección solo se parece a la de un contacto, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para vincular perfiles de dos dominios, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos cuando hay otro vínculo, como las mismas personas o un proyecto pequeño. Para nombres de pila que coinciden, como «Sam» y «Sam Lee», hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu mismo nombre con una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como «Sam» y «Sam Lee», solo se proponen como la misma persona si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se vincula con las personas que escriben a través de ella. Un contacto de trabajo ajeno a tu empresa y un chat personal que solo comparten un nombre no se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** combina de una vez todos los pares de la lista, excepto los que hayas marcado como **No es la misma**. Si pulsas **Deshacer** justo después, los vuelve a separar.

Para vincular a dos personas por tu cuenta, abre uno de los perfiles y elige **⋯**, **Misma persona que…** y el otro perfil. En la página de la persona fusionada, **Fusionados desde** indica el motivo y **Deshacer** permite volver a separarlos.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se elimina su perfil y todo lo que tu Machine sabe sobre esa persona: su ficha, direcciones, datos consultados, los mensajes que solo intercambiasteis entre vosotros y las notas sobre esa persona.

Las tareas en las que participe se conservan, pero se elimina su nombre. No se volverá a añadir, tampoco mediante una importación ni una tarea de cumpleaños de Facebook que incluya su nombre o dirección. No se puede deshacer.

## Correos devueltos

Cuando se devuelve un correo que has enviado a alguien, su dirección aparece como **Devuelto** junto con la fecha, y otra de sus direcciones pasa a ocupar el primer lugar. Si se conoce otra dirección, los borradores nuevos nunca se envían a la devuelta. Si es la única que tiene, la pantalla de envío te avisa, pero puedes enviar el correo igualmente.

Se considera que un correo se ha devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 errores temporales a lo largo de una semana. El aviso desaparece cuando esa persona vuelve a escribir desde esa dirección o cuando se consigue enviar un correo a ella.

## Cargo y foto

A las personas con una dirección de empresa se les busca el cargo, la foto, el perfil de LinkedIn y la ciudad, como se explica en [los datos de la organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

También se desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparación para tus reuniones](calendar.md#ready-for-your-meetings)).

Si se encuentran sus datos, su página también muestra su descripción, desde cuándo ocupa su cargo actual y los dos cargos anteriores. La preparación de reuniones también los consulta, pero solo muestra la descripción si la persona no tiene una propia.

Tus contactos se completan con información que ya han consultado: el cargo, el teléfono y la zona horaria de Slack; una biografía y una ubicación de X; un titular y una foto de LinkedIn; los cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si la tiene guardada. Pasa el cursor por encima de la línea bajo su nombre para ver de dónde procede.

Outlook añade las fotos de tus compañeros de organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se obtienen mediante la sincronización de WhatsApp y la conexión con tus chats de Telegram: hasta 50 al día de cada servicio y solo de personas que ya estén en tu Graph. No se les envía nada. Al importar cumpleaños de Facebook, se añade la foto de perfil de las personas que no tienen foto cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con el perfil de una persona. Nunca se comparten fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, incluidos tus alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti** y se omite tu propia fila al importar.

Sobre ti muestra tus direcciones y su procedencia. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tienen contigo

Los roles que tu Machine detecta en tus mensajes aparecen en la página de la persona, en **Para ti**, junto con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta información de tu parte, como tus propios mensajes o reuniones con esa persona. No tienes que confirmar nada. ¿Hay un error? **Editar** en su página lo corrige, o puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Qué sabe sobre alguien

La página de esa persona muestra los datos que sabe sobre ella, en **Datos conocidos**; Aprendizaje conserva los datos generales. Pulsa **Añadir** para añadir otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo en el mismo lugar.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, desplegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre esa persona: un rol, dónde trabaja, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea indica la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, usa **⋯** para corregirla ahí mismo: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a su estado anterior. Se muestran tres líneas; **Mostrar más** muestra el resto.

Las personas cuyos datos ha actualizado tu Machine hoy aparecen con un punto pequeño en la lista de Personas, y el aviso **Actualizadas 4 personas hoy**, en la parte superior de la lista, indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona.

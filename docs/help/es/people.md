---
title: Personas
area: graph
summary: Todas las personas con las que tienes contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 4345240fa1c6e114
---
Todas las personas con las que tienes contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien a la lista. Los campos, las etiquetas y la importación funcionan igual en las tres listas, y cada una tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre cómo os mantenéis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como "ahora mismo", "hace 3 horas", "ayer" o "hace 3 días", y el más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo aparecen:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con su origen (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si pertenece a tu Familia o a tu Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengas con esa persona.
- Las **Personas** y los **Proyectos** de los que forma parte, **Pendiente entre ambos** (promesas de ambas partes, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que pertenecen a la misma persona, por ejemplo, si un correo del trabajo incluye su dirección personal en copia. También se unen cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste en el chat y coincide su empresa o apellido.

Si aparece el mensaje **No se ha podido cargar esta página.**, toca **Reintentar**. Si sigue apareciendo, toca **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: lo que se decidió, pidió, planeó o prometió, con los nombres de todas las personas implicadas. The Machine lo vuelve a redactar cuando hay novedades, solo para las personas con las que tienes contacto de verdad, y revisa primero cada línea. Normalmente, una vez al día; en unas horas, si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no se muestra ningún resumen. Cada línea enlaza con su origen: los mensajes de un mismo día comparten una fecha y muestran su cantidad; tócalos para abrirlos.

Pulsa **Editar** para expresarlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** se lo vuelve a dejar a ella.

La preparación de reuniones usa este resumen, solo las líneas relacionadas con el ámbito de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo no la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Las opciones de arriba muestran una fuente cada vez. **Mostrar más** carga las anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que asistieron, una sola vez cada una. Las reuniones con notas o una transcripción indican **Notas** o **Transcripción**; haz clic para leerlas.

Tus cronologías son privadas: el Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros, e indica quién compartió cada elemento; **Míos** muestra solo los tuyos.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, el que aparece en su página. Tiene prioridad el que hayas elegido tú (**Editar**). Si no has elegido uno, tu Familia y tus amigos, y tus familiares o amigos (por ejemplo, tu esposa o tu padre), son contactos personales, escriban desde la dirección que escriban. Tu equipo nunca ve los contactos personales.

## Añadir a alguien

Pulsa **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario te lo muestra primero para que puedas abrir esa página. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje se asociará a ella.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para guardar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** guarda los cambios y **Cancelar** los descarta.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también después de **Fusionar** y **Deshacer**. Borra el contenido de un campo para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las fotos encontradas o **Quitar imagen**. La foto se queda en tu Machine.

## Fusionar a dos personas

Cuando dos personas podrían ser la misma, su página pregunta si lo son y Personas las muestra en **¿Misma persona?**. **Fusionar** las une, junto con todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en la pareja y luego esta desaparece de la lista. La lista desaparece cuando ya no queda nada que consultar.

Nunca se propone como la misma persona a alguien cuya dirección solo se parece a otra que conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para unir a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se propone unir dos direcciones de dominios distintos cuando hay algo más que las vincula, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el número de teléfono o el perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre con una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se propone unirlos si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada desde un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o una lista de correo, nunca se asocia a las personas que escriben desde ella. Un contacto del trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común tampoco se unen automáticamente: aparecen como una pregunta.

**Fusionar todo** une de una vez todas las parejas de la lista, excepto las que hayas marcado como **No es la misma**. Si pulsas **Deshacer** justo después, las separa todas de nuevo.

Para unir a dos personas tú mismo, abre una de sus páginas y pulsa **⋯**, **Misma persona que…** y elige a la otra. En la página de la persona unida se indica el motivo en **Unida desde**, con la opción **Deshacer** para separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se elimina a esa persona y todo lo que tu Machine sabe de ella: su ficha, direcciones, datos consultados, los mensajes que solo os habéis intercambiado y las notas sobre ella.

Las tareas en las que participa se conservan, pero se quita su nombre. No se volverá a añadir, tampoco mediante una importación ni una tarea de cumpleaños de Facebook que incluya su nombre o dirección. Esta acción no se puede deshacer.

## Correos rebotados

Cuando rebota un correo que envías a alguien, su dirección aparece como **Rebotada**, junto con la fecha, y se prioriza otra dirección suya. Los borradores nuevos no se envían a esa dirección si se conoce otra. Si es la única, la pantalla de envío te avisa, pero puedes enviar el correo igualmente.

Un rebote cuenta cuando el servidor de correo indica que la dirección no existe o después de 3 fallos temporales en una semana. El aviso desaparece cuando la persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

A las personas con una dirección de empresa se les consultan el cargo, la foto, LinkedIn y la ciudad, igual que se explica en [los datos de organizaciones](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para obtener una foto, Gravatar recibe un hash de su dirección del trabajo, nunca la dirección en sí. Desactiva esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Esto también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparación para tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando la consulta encuentra información, su página también muestra su descripción, desde cuándo ocupa su puesto actual y sus dos puestos anteriores. La preparación de reuniones también la consulta y solo usa la descripción cuando no tiene una propia.

Tus Conexiones incorporan más datos de fuentes que ya han consultado: un cargo, teléfono y zona horaria de Slack; una descripción y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare; y la foto de un contacto de Salesflare, si Salesflare la conserva. Pasa el cursor por la línea debajo de su nombre para ver de dónde viene la información.

Outlook añade las fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram se añaden mediante la sincronización de WhatsApp y la conexión de tus chats de Telegram: hasta 50 al día de cada servicio, solo para personas que ya están en tu Graph. No se les envía nada. Una importación de cumpleaños de Facebook añade la foto de perfil de alguien que no tenga foto cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se comparte una copia pequeña de la foto de trabajo junto con la ficha de la persona. Nunca se comparten las fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni las fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, también los alias, siempre son tuyos, nunca de alguien de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y su origen. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican ese rol, como un cargo. Decir que alguien es tu contable o cliente no basta: también hacen falta señales de tu parte, como tus propios mensajes o reuniones con esa persona. No hace falta esperar a que confirmes nada. ¿Hay algo mal? **Editar** en su página lo corrige. También puedes pulsar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre una persona aparecen en su página, en **Información conocida**. Aprendizaje guarda los datos generales. Pulsa **Añadir** para guardar otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** permite cambiarlo en el momento.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, desplegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: un rol, dónde trabaja alguien, la relación entre dos personas, un dato o un cambio de proyecto. Cada línea incluye la fecha y el origen. Toca el origen para leer el mensaje.

Si una línea no es correcta, pulsa **⋯** para corregirla ahí mismo: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; **Mostrar más** enseña las demás.

Las personas cuyos datos haya actualizado tu Machine hoy aparecen con un punto en la lista de Personas. En la parte superior de la lista, **4 personas actualizadas hoy** indica quiénes son. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

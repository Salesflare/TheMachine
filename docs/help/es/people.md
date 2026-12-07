---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadirlas, editarlas, fusionarlas o eliminarlas.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2056ed69c6a019dd
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros envíos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, etiquetas e importaciones funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente, el nombre de una tienda) cuenta como parte de su organización, no como una persona, también después de que le escribas.

## Página de una persona

La página empieza con su foto, nombre, cargo, organización y ubicación, y una línea que indica cómo estáis en contacto ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el contacto más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar** para copiarlo. Aquí también aparece su **Cumpleaños**, junto con la fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si pertenece a tu familia o a tu Fleet, con **Ver en Fleet**.
- **También en**: otros sitios donde habláis. **Slack** abre su perfil en Slack o el hilo más reciente que tengáis en Slack.
- Las **Personas** y los **Proyectos** de los que forma parte, lo **Pendiente entre ambos** (promesas en ambos sentidos, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se unen automáticamente cuando está claro que son de la misma persona, por ejemplo, si se trata de un correo del trabajo con su dirección en copia. También se unen cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece el mensaje **No se ha podido cargar esta página.**, toca **Reintentar**. Si vuelve a aparecer, toca **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: qué se decidió, pidió, planeó o prometió, y quién estuvo implicado. The Machine lo reescribe cuando hay novedades, solo para personas con las que de verdad estás en contacto, y comprueba cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no hay resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día comparten una fecha que indica cuántos hay, y se abren juntos.

Toca **Editar** para ponerlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con las opciones **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a dejar el resumen en sus manos.

La preparación de reuniones usa el resumen, pero solo las líneas relacionadas con esa tarea, ya sean de Trabajo o Personal. Se queda en tu Machine; tu equipo nunca la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, con lo más reciente primero: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyecto. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga los elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que asistieron, una vez cada una. Si tiene notas o una transcripción, aparece **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son privadas: Graph del equipo solo muestra lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la cronología, añade lo que han compartido tus compañeros, e indica quién compartió cada elemento; **Míos** muestra solo los tuyos.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su Tipo, que aparece en su página. Si eliges una opción (**Editar**), prevalece la tuya. Si no, tu familia y amigos, y quienes son familia o amigos para ti (una esposa, un padre), son Personal, escriban desde la dirección que escriban. Tu equipo nunca ve tus contactos personales.

## Añadir a alguien

Toca **Nueva persona** en la parte superior de Personas o **+** en la barra superior del móvil. Añade un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en tu Graph, el formulario lo muestra primero para que puedas abrir esa ficha. **Añadir** abre la nueva página.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje la vincula.

## Editar a alguien

**Editar**, en la parte superior de su página, permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar; las notas se conservan al fusionar personas. **Guardar** conserva los cambios y **Cancelar** los descarta.

Tus cambios se mantienen aunque se vuelvan a buscar sus datos, y también después de **Fusionar** y **Deshacer**. Borra el contenido de un campo para volver a usar el valor encontrado. Si borras el nombre, vuelve a aparecer el que figura en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una de las fotos encontradas o **Quitar imagen**. La foto se queda en tu Machine.

## Fusionar dos personas

Si dos personas podrían ser la misma, en su página aparece una pregunta para confirmarlo, y en la parte superior de Personas se indica cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, roles y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en el par; después, desaparece de la lista. La lista desaparece cuando ya no queda nada por revisar.

Nunca se sugiere como la misma persona a alguien cuya dirección solo se parece a una que conoces, como acme-corp.example y acmecorp.example. Además, solo tú puedes asignarle un rol.

Un nombre por sí solo nunca basta para vincular a alguien de otro dominio, porque cualquiera puede escribirlo. Solo se sugieren dos direcciones de dominios distintos si hay otro vínculo, como las mismas personas o un proyecto pequeño. Para vincular un nombre de pila por sí solo ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo número de teléfono o el mismo perfil de LinkedIn.

Nunca se sugiere como la misma persona a alguien que use tu nombre en una dirección que no es tuya. En su lugar, añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se sugieren como la misma persona si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con una reunión creada desde un chat, o la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Una dirección compartida, como info@ o la de una lista de distribución, nunca se vincula a las personas que escriben desde ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo tienen un nombre en común tampoco se vinculan automáticamente: aparecen como una pregunta.

**Fusionar todo** une a la vez todos los pares de la lista, excepto los que marcaste como **No es la misma**. Si tocas **Deshacer** justo después, los vuelve a separar.

Para unir a dos personas por tu cuenta, abre una de ellas y toca **⋯**, **Misma persona que…** y elige a la otra. En la página de la persona fusionada, **Unida a partir de** indica por qué se unieron, y **Deshacer** vuelve a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú **⋯**, toca **Eliminar para siempre…** y luego **Eliminar**. Se elimina a la persona y todo lo que tu Machine sabe sobre ella: su ficha, direcciones, datos encontrados, los mensajes que solo os habéis enviado entre vosotros y las notas sobre ella.

Las tareas relacionadas con esa persona se conservan, pero se elimina su nombre. No volverá a añadirse, tampoco mediante una importación o una tarea de cumpleaños de Facebook que incluya su nombre o dirección. Esta acción no se puede deshacer.

## Correo devuelto

Cuando se devuelve un correo que has enviado a alguien, su dirección aparece como **Devuelto**, con la fecha, y otra dirección suya pasa a ser la primera. Los borradores nuevos nunca se envían a esa dirección si se conoce otra. Si es la única, la hoja de envío te avisa, pero puedes enviar el correo igualmente.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe o tras 3 errores temporales durante una semana. El aviso desaparece cuando la persona vuelve a escribir desde esa dirección o cuando se envía correctamente un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, un perfil de LinkedIn y una ciudad, que se buscan como [los datos de una organización](organization-data.md). En una Machine alojada, la búsqueda solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Puedes desactivar esta opción en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Eso también desactiva la [búsqueda web antes de una primera reunión](calendar.md#ready-for-your-meetings).

Ese ajuste también desactiva la consulta de sitios web antes de una primera reunión y la búsqueda web (consulta [Preparativos para tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando la búsqueda encuentra información, la página también muestra su descripción, desde cuándo tiene su puesto actual y los dos puestos anteriores. La preparación de reuniones también la consulta, pero solo usa la descripción si la persona no tiene una biografía propia.

Tus contactos incluyen más información a partir de lo que ya consultan: cargos, teléfonos y zonas horarias de Slack; biografías y ubicaciones de X; titulares y fotos de LinkedIn; cargos de Contactos de Google y Salesflare; y fotos de los contactos de Salesflare cuando Salesflare guarda una. Pasa el cursor por encima de la línea bajo su nombre para ver de dónde procede la información.

Outlook añade las fotos de tus compañeros de empresa y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram llegan a través de la sincronización de WhatsApp y la conexión de tus chats de Telegram: hasta 50 al día de cada servicio, solo para personas que ya estén en tu Graph. No se les envía nada. Al importar cumpleaños de Facebook, se añade la foto de perfil de alguien que no tiene foto cuando la guardas ([Rutinas](routines.md)). Todo se queda en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, una copia pequeña de la foto de trabajo se comparte en la ficha de la persona. Nunca se comparten fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o eliminado.

## Sobre ti

Tus propias direcciones y números, incluidos los alias, siempre son tuyos y nunca corresponden a otra persona de tu Graph. Si te buscas o añades a alguien con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y de dónde procede cada una. Puedes cambiarlas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, toca **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Los roles que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican el rol, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta algo de tu parte, como tus propios mensajes o reuniones con esa persona. No espera a que se lo confirmes. Si algo está mal, **Editar** en su página lo corrige, o puedes tocar **⋯** en la línea correspondiente de **Cambios recientes**. Aprende de tus cambios.

## Lo que sabe sobre alguien

Los datos sobre esa persona aparecen en su página, en **Datos conocidos**; Aprendizaje contiene los datos generales. Toca **Añadir** para guardar otro dato con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia ahí mismo.
- **No es sobre esta persona** lo convierte de nuevo en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, plegado justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: un rol, dónde trabaja alguien, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea muestra la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla desde **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas; **Mostrar más** muestra el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto pequeño junto a su nombre en la lista de Personas, y **4 personas actualizadas hoy** las identifica en la parte superior. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona, organización o proyecto.

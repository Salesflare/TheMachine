---
title: Personas
area: graph
summary: Todas las personas con las que estás en contacto: su página, resumen y cronología, y cómo añadir, editar, fusionar o eliminar a alguien.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1f1cc930c8d88e4f
---
Todas las personas con las que estás en contacto, empezando por las más cercanas, a partir de tus mensajes y reuniones. Los boletines, recibos y otros correos no añaden a nadie hasta que respondes. Están en Remitentes ocultos, debajo de la lista: **Mostrar como persona** añade a alguien. Los campos, etiquetas e importaciones funcionan igual en las tres listas, y cada lista tiene sus propios filtros: consulta [Graph](graph.md).

Una bandeja de entrada compartida (info@, atención al cliente o el nombre de una tienda) cuenta como parte de su organización, no como una persona, incluso después de que le escribas.

## Página de una persona

Empieza con su foto, nombre, cargo, organización y ubicación, y una línea sobre vuestra relación ("Habláis a diario · último contacto ayer · próxima reunión mar., 27 oct."). El contacto reciente aparece como «ahora mismo», «hace 3 horas», «ayer» o «hace 3 días», y el contacto más antiguo, como una fecha. Pasa el cursor por encima para ver la fecha exacta. Debajo:

- **Contacto**: sus teléfonos y correos. Toca uno para llamar o escribir, o **Copiar**. Aquí también aparece su **Cumpleaños**, junto con la fuente (Contactos de Google, Google Calendar, Facebook, tus notas o tú): consulta [Graph](graph.md#birthday).
- **Contigo**: qué relación tiene contigo, si es un contacto de Trabajo o Personal, y si pertenece a tu familia o a tu Fleet, con **Ver en Fleet**.
- **También en**: los otros sitios donde habláis. **Slack** lo abre en Slack o muestra el hilo más reciente que tenéis allí.
- Las **Personas** y los **Proyectos** de los que forma parte, las **Pendiente entre ambos** (promesas de ambas partes, con **Marcar como hecho** y **Descartar**) y su **Cronología**.

Las direcciones y los chats de una persona se vinculan automáticamente cuando está claro que son de la misma persona, por ejemplo, si un correo de trabajo aparece con su propia dirección en copia. También se vinculan cuando alguien con quien chateas reserva una llamada desde el enlace que le enviaste y coincide su empresa o apellido.

Si aparece **No se ha podido cargar esta página.**, toca **Reintentar**. Si el mensaje sigue apareciendo, usa **¿Algo va mal?** al final de la página.

## Resumen

Unas pocas líneas al principio de la página de una persona: qué se decidió, pidió, planeó o prometió, con todos los nombres. The Machine lo reescribe cuando hay novedades, solo para las personas con las que realmente tienes contacto, y comprueba cada línea antes. Normalmente, una vez al día; en unas horas si cambia algo relacionado con esa persona, como un nuevo plazo o una petición que se retira.

Si una línea es imprecisa, se omite. Si no hay nada concreto que decir, no aparece ningún resumen. Cada línea enlaza con su fuente: los mensajes de un mismo día se agrupan en una fecha con el número de mensajes y se abren juntos.

**Editar** te permite escribirlo a tu manera. Cuando hay novedades, The Machine muestra una **Actualización sugerida** con **Usarla** y **Mantener la mía**. **Que lo escriba The Machine** vuelve a dejar que se encargue.

La preparación de reuniones también usa este resumen, pero solo las líneas del tipo de esa tarea (Trabajo o Personal). Se queda en tu Machine; tu equipo no la ve.

## Cronología

Todas las páginas de personas y organizaciones tienen una, ordenada de más reciente a más antigua: correos, reuniones y sus resúmenes de Zoom, conversaciones de Intercom (con **Abrir en Intercom**), chats de WhatsApp, Telegram, Slack, LinkedIn y X, tareas, promesas y cambios de proyectos. Los filtros de arriba muestran una fuente cada vez. **Mostrar más** carga elementos anteriores.

Las próximas reuniones aparecen arriba, en **Lo próximo**, empezando por la más cercana. **Mostrar todos los próximos** muestra las demás. En cada reunión aparecen las personas que asistieron, una sola vez cada una. Si hay notas o transcripción, aparece **Notas** o **Transcripción**. Haz clic para leerlas.

Tus cronologías son solo tuyas: Graph del equipo muestra únicamente lo que permiten tus reglas para compartir. En una página, **Equipo**, encima de la Cronología, añade lo que han compartido tus compañeros y muestra quién compartió cada elemento. **Míos** muestra solo los tuyos.

### Responder desde la cronología

Haz clic en un mensaje para leerlo. Un chat al que puedes responder se abre como el propio chat desde la cronología, la búsqueda, la bandeja de entrada o una tarea, con el cuadro para escribir abajo. Las respuestas se envían al mismo chat en LinkedIn, WhatsApp, Slack y otros servicios.

Un correo al que puedes responder se abre como un hilo, con el mensaje más reciente abierto y las opciones **Responder**, **Responder a todos** y **Reenviar** debajo. La respuesta se envía en ese hilo, con los campos **Para** y **Asunto** rellenados.

En un hilo de correo, el asunto aparece destacado arriba y cada mensaje, en una tarjeta. El más reciente aparece al principio de la pantalla. Los mensajes anteriores se contraen en una línea: tócalos para abrirlos. Los mensajes sin leer permanecen abiertos. Si el hilo es largo, se muestran el primer y el último mensaje. Haz clic en **más mensajes** para ver el resto. Toca **para …** debajo del remitente para ver De, Para, Cc y la fecha. Los archivos adjuntos aparecen en tarjetas que puedes abrir o descargar.

Toca el nombre, la foto o un espacio vacío de la cabecera de un chat o correo para abrir **Información de la conversación**. También puedes encontrarla en **Más opciones** (⋮). En las pantallas táctiles, solo se resalta brevemente el control que pulses.

En la bandeja de entrada, si la pantalla es ancha, Información de la conversación aparece junto a la conversación. En un móvil, se abre en una pantalla aparte. Desplázate hacia abajo para ver las secciones siguientes.

Información de la conversación muestra con quién estás hablando, su número o dirección y el canal, además de **Perfil** y **Nueva tarea**. Debajo aparecen sus tareas (**Mostrar completadas** para ver las terminadas), fotos, archivos, enlaces, personas y organizaciones con sus dominios.

Cada elemento abre su propia página. Al volver, regresas a Información de la conversación en el mismo punto y, después, a la conversación. También puedes abrir a quien envió un mensaje tocando su nombre en un hilo de correo. Las personas que Graph aún no conoce aparecen sin enlace.

En un grupo, canal o correo dirigido a varias personas, arriba aparece su propio nombre (un canal de Slack, como #nombre). Los grupos de WhatsApp y Telegram muestran su propia foto, si está disponible. Información de la conversación muestra primero, de más reciente a más antigua, a las personas que han escrito y después a los demás miembros que indica el servicio, por nombre. La foto o las iniciales de quien ha enviado cada mensaje aparecen junto a este.

En la bandeja de entrada, haz clic o toca una fila, o pulsa Intro sobre ella, para abrirla de la misma manera. Si la pantalla es ancha, la lista permanece a la izquierda y la conversación se abre al lado. Usa las flechas arriba y abajo para moverte entre conversaciones. Si no puedes responder, abajo aparece el motivo.

En un [canal de Slack o mensaje directo de grupo](slack.md#what-it-can-send), escribe en el cuadro para publicar en la conversación o elige **Responder en el hilo** en un mensaje. Cierra la respuesta del hilo con **×** para volver al canal. El mensaje aparece abajo después de pulsar **Enviar**.

Si el único nombre procede de la parte de una dirección de correo anterior a @, la bandeja de entrada, la cabecera de la conversación y **Información de la conversación** muestran la dirección completa. Si la fuente incluye un nombre visible o Graph conoce el nombre, se muestra ese nombre.

Si tu Machine va lenta o se está reiniciando, el nombre de la conversación aparece enseguida junto a «Cargando…» y se muestra **Reintentar** si no se puede acceder a ella.

Un chat tiene el aspecto de una aplicación de chat. Arriba aparecen la foto o las iniciales de la persona junto al icono de la aplicación, su nombre y la aplicación debajo. La conversación ocupa la pantalla y los mensajes más recientes aparecen abajo. Desplázate hacia arriba para ver los anteriores. Escribe en el campo de abajo. Pulsa Intro o el botón redondo de envío para enviar el mensaje, o Mayús+Intro para añadir una línea. En un móvil, Intro añade una línea y el teclado solo se abre al tocar el campo.

Los chats se mantienen en el mensaje más reciente mientras se cargan las fotos. Si estás leyendo mensajes anteriores cuando llega uno nuevo, selecciona **Mensajes nuevos** para ir al final.

En un móvil, cada mensaje se abre en una pantalla aparte. Toca la flecha de volver, arriba a la izquierda, o usa el botón de volver del móvil para regresar a la lista, en el mismo punto donde la dejaste.

Responder a un correo es como en Gmail. Pulsa **Responder**, **Responder a todos** o **Reenviar** para escribir. El cursor aparece en el campo de texto. El icono que aparece antes de los nombres cambia entre las tres opciones. Elige **De** si tienes más de una dirección. La flecha junto a **Para** muestra Cco y el asunto. Toca un nombre para ver su dirección o toca × para quitarlo. Tu firma y el correo citado, detrás de **•••**, aparecen debajo del texto.

En un ordenador, la respuesta se abre en una tarjeta debajo del último mensaje, mientras el hilo permanece arriba, y tu foto aparece al lado. Los nombres aparecen en una sola línea: haz clic en ella para cambiar Para, Cc y Cco.

El menú del principio permite cambiar entre Responder, Responder a todos y Reenviar. También incluye **Editar asunto** y **Abrir en ventana emergente**, que abre la respuesta en toda la ventana.

Pulsa Ctrl+Intro o ⌘Intro para enviar. Esc cierra la tarjeta y guarda lo que has escrito como borrador. El icono de la papelera lo descarta, y durante unos segundos puedes usar **Deshacer**.

En un móvil, o después de **Abrir en ventana emergente**, la flecha de volver te lleva al hilo y guarda al final lo que has escrito como borrador. Para descartarlo, elige **Descartar borrador** en ⋮.

Para enviar un archivo, pulsa el clip: dentro del campo de WhatsApp o en la parte superior de una respuesta de correo. En un móvil, la cámara que aparece al lado permite hacer una foto. En un chat, se aparta mientras escribes. Puedes enviar archivos por WhatsApp y correo. En los demás chats, solo puedes enviar texto. Cada archivo aparece encima del cuadro con una × para quitarlo. WhatsApp permite enviar un archivo por mensaje y el texto que escribas aparece debajo. En un correo puedes adjuntar hasta cinco archivos.

Pulsa **Reenviar** debajo del hilo de un correo para enviárselo a otra persona. Se envía como un correo nuevo, no dentro del hilo, con el correo y sus archivos adjuntos debajo de tu texto. Quita un archivo adjunto con su ×.

Pulsa la chispa (**Crea un borrador por mí**) para crear un borrador que puedes cambiar. No se envía nada hasta que pulses Enviar. El menú **⋮** de arriba a la derecha incluye **Información de la conversación**, **Abrir en** la aplicación (WhatsApp, Gmail y otras) y **Enviar más tarde**. Si no puedes responder a un mensaje, en ese menú también aparecen **Información de la conversación** y **Abrir en**.

Después de pulsar Enviar, la conversación permanece abierta y el mensaje aparece enseguida abajo a la derecha, con «Enviando…» hasta que se envía. Si no se envía, aparece **No enviado**. Pulsa **Reintentar** para volver a enviarlo. El mensaje permanece en la conversación cuando vuelves a abrirla, antes de que la propia aplicación lo sincronice.

Si cierras la ventana sin enviar, el texto se guarda para la próxima vez. Aparece en Actividad como cualquier mensaje que envíes. Si no se puede configurar **Enviar más tarde** o reenviar un mensaje, este queda en una tarea para que puedas enviarlo desde allí.

**Responder** solo aparece cuando The Machine puede enviar la respuesta. Las reuniones, notificaciones y mensajes que comparten tus compañeros no tienen esa opción.

## Trabajo y Personal

Las pestañas **Trabajo** y **Personal** muestran a las personas según su tipo, indicado en su página. Si eliges uno (**Editar**), se aplica tu elección. De lo contrario, tu familia y tus amigos, y quienes son familia o amigos tuyos (tu mujer, tu padre), se consideran Personal, independientemente de la dirección desde la que escriban. Tu equipo nunca ve tus contactos personales.

## Añadir a alguien

**Nueva persona**, en la parte superior de Personas, o **+** en la barra superior de un móvil. Indica un nombre y, si los tienes, un correo y una organización. Si ya hay alguien parecido en Graph, el formulario te lo muestra primero para que puedas abrir esa ficha. **Añadir** abre la página nueva.

La persona que añadas se queda, aunque todavía no haya mensajes. Su primer mensaje la vincula.

## Editar a alguien

**Editar**, en la parte superior de su página, te permite cambiar su nombre, cargo, organización, ubicación, LinkedIn, teléfonos y correos, qué relación tiene contigo y si es de Trabajo o Personal. El campo **Notas** sirve para apuntar lo que quieras recordar. Las notas se conservan al fusionar personas. **Guardar** conserva los cambios y **Cancelar** los descarta.

Tus cambios se conservan aunque se vuelvan a consultar sus datos, y también al usar **Fusionar** y **Deshacer**. Deja un campo vacío para volver a usar el valor consultado. Si borras el nombre, se recupera el que aparece en sus mensajes.

Para cambiar su foto, haz clic en ella: **Subir una imagen**, elige una imagen encontrada para esa persona o **Quitar imagen**. Antes de guardarla, recórtala: arrástrala para moverla dentro del círculo y acércala o aléjala con el control deslizante, la rueda del ratón o un gesto de pellizco, hasta que quepa entera. Las fotos grandes del móvil se reducen y se giran correctamente. **Guardar** muestra la nueva foto en todas partes al instante. Se queda en tu Machine.

## Fusionar a dos personas

Si dos personas podrían ser la misma, en su página se pregunta si son la misma persona y, en la parte superior de Personas, se indica cuántos posibles duplicados hay. **Revisar** las muestra en **¿Misma persona?**. **Fusionar** las une con todos sus mensajes, notas, funciones y proyectos. **No es la misma** las mantiene separadas definitivamente. Tu respuesta aparece un momento en el par y, después, este desaparece de la lista. La lista desaparece cuando ya no hay nada que consultar.

Nunca se propone como la misma persona a alguien que usa una dirección que solo se parece a una que conoces, como acme-corp.example y acmecorp.example. Solo tú puedes asignarle una función.

Un nombre por sí solo nunca basta para vincular a dos personas de dominios distintos, porque cualquiera puede escribirlo. Solo se proponen dos direcciones de dominios distintos cuando hay otro vínculo, como las mismas personas o un proyecto pequeño. Si solo coincide el nombre de pila ("Sam" y "Sam Lee"), hace falta algo más: la misma empresa, el mismo teléfono o el mismo perfil de LinkedIn.

Nunca se propone a alguien que use tu nombre en una dirección que no es tuya. Añade tus otras direcciones en Ajustes, [Tus direcciones](settings.md#your-addresses).

Si solo coincide el nombre de pila en dominios distintos, como "Sam" y "Sam Lee", solo se proponen si tienen el mismo número de teléfono o perfil de LinkedIn.

Si solo coincide el nombre de pila con el de una reunión creada a partir de un chat, o si la dirección pertenece a alguien que ya conocías y solo la persona del chat dice que es suya, se te pregunta. The Machine nunca abre un enlace para averiguarlo.

Nunca se vincula una dirección compartida, como info@ o una lista de distribución, con las personas que escriben desde ella. Un contacto de trabajo de fuera de tu empresa y un chat personal que solo comparten un nombre tampoco se vinculan automáticamente: se muestran como una pregunta.

**Fusionar todo** fusiona de una vez todos los pares de la lista, excepto los que marcaste como **No es la misma**. Si pulsas **Deshacer** justo después, se separan todos otra vez.

Para unir a dos personas, abre una de ellas y elige **⋯**, **Misma persona que…** y la otra persona. En la página de la persona resultante aparece el motivo debajo de **Fusionada desde**, con **Deshacer** para volver a separarlas.

## Eliminar a alguien para siempre

En su página, abre el menú ⋯ y elige **Eliminar para siempre…**. Después, pulsa **Eliminar**. Se elimina a esa persona y todo lo que tu Machine sabe de ella: su ficha, direcciones, datos consultados, los mensajes que solo os conciernen a los dos y las notas sobre ella.

Las tareas en las que participa se conservan, pero se elimina su nombre. No volverá a añadirse, tampoco mediante una importación ni una tarea de cumpleaños de Facebook que incluya su nombre o dirección. Esta acción no se puede deshacer.

## Correos devueltos

Cuando se devuelve un correo que has enviado a alguien, su dirección aparece como **Devuelto**, junto con la fecha, y se muestra primero otra dirección suya. Si se conoce otra dirección, los borradores nuevos nunca se envían a la devuelta. Si es la única, la hoja de envío te avisa, pero aun así puedes enviar el correo.

Se considera devuelto cuando el servidor de correo indica que la dirección no existe o después de 3 errores temporales en una semana. Se elimina el aviso cuando esa persona vuelve a escribir desde esa dirección o cuando se consigue enviar un correo a ella.

## Cargo y foto

Las personas con una dirección de empresa tienen un cargo, una foto, LinkedIn y una ciudad, que se consultan como los [datos de una organización](organization-data.md). En una Machine alojada, la consulta solo recibe su nombre y el dominio de la empresa. Para buscar una foto, Gravatar recibe un hash de su dirección de trabajo, nunca la dirección en sí. Desactívalo en **Ajustes**, en Seguridad: **Buscar contactos de trabajo**.

Así también se desactiva la [búsqueda web antes de la primera reunión](calendar.md#ready-for-your-meetings).

Este ajuste también desactiva la consulta del sitio web antes de la primera reunión y la búsqueda web (consulta [Preparación para tus reuniones](calendar.md#ready-for-your-meetings)).

Cuando se encuentran sus datos, en su página también aparece su texto de presentación, desde cuándo ocupa su puesto actual y los dos puestos anteriores. La preparación también los consulta, pero solo usa el texto de presentación si no tiene una biografía propia.

Tus contactos se completan con los datos que ya consultan estos servicios: un cargo, teléfono y zona horaria de Slack; una biografía y ubicación de X; un titular y una foto de LinkedIn; cargos de Contactos de Google y Salesflare, y la foto de un contacto de Salesflare si el propio servicio la tiene. Pasa el cursor por la línea debajo de su nombre para ver de dónde procede la información.

Outlook añade fotos de los compañeros de tu organización y de tus contactos de Outlook, además de los cargos y las empresas de tus contactos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Las fotos de WhatsApp y Telegram de las personas se obtienen mediante la sincronización de WhatsApp y la conexión con tus chats de Telegram: hasta 50 consultas al día por servicio, solo para personas que ya están en Graph. Los grupos de WhatsApp comparten ese límite diario. Al importar cumpleaños de Facebook, se añade la foto de perfil de una persona que no tenga foto cuando la guardas ([Rutinas](routines.md)). Las fotos se quedan en tu Machine.

En el [Graph del equipo](team-graph.md) de un Fleet de trabajo, se incluye una copia pequeña de la foto de trabajo en la ficha compartida de la persona. Nunca se incluyen fotos de Contactos de Google, WhatsApp, Telegram o Facebook, ni fotos que hayas cambiado o quitado.

## Sobre ti

Tus propias direcciones y números, también los alias, siempre son tuyos y nunca de alguien de Graph. Si te buscas o añades a una persona con una de tus direcciones, se abre **Sobre ti**. Las importaciones omiten tu propia fila.

Sobre ti muestra tus direcciones y su procedencia. Cámbialas en **Ajustes**, en Cuenta. Para enviar tu contacto a un compañero o amigo, elige **Compartir mi contacto**. Consulta [Compartir un contacto](share-contact.md).

## Qué relación tiene contigo

Las funciones que tu Machine detecta en tus mensajes aparecen en su página, en **Para ti**, junto con las palabras que indican esa relación, como un cargo. Que alguien diga que es tu contable o tu cliente no basta: también hace falta algo de tu parte, como tus propios mensajes o reuniones con esa persona. No hace falta que lo confirmes. ¿Es incorrecto? **Editar** en su página lo corrige, o puedes usar **⋯** en la línea correspondiente de **Cambios recientes**. The Machine aprende de tus cambios.

## Qué sabe sobre alguien

Los datos sobre esa persona están en su página, en **Información conocida**. Aprendizaje conserva los datos generales. **Añadir** te permite guardar otro con tus propias palabras. Cada dato tiene un menú:

- **Editar** lo cambia directamente.
- **No es sobre esta persona** lo vuelve a convertir en un dato general, en **Aprendizaje**, **Datos**.
- **Quitar** lo elimina de todas partes.

## Cambios recientes

**Cambios recientes**, contraído justo encima de la cronología de una persona, organización o proyecto, muestra lo que tu Machine ha cambiado o aprendido sobre ellos: una función, dónde trabaja alguien, cómo se relacionan dos personas, un dato o un cambio de proyecto. Cada línea muestra la fecha y la fuente. Toca la fuente para leer el mensaje.

Si una línea es incorrecta, puedes corregirla directamente con **⋯**: **Editar**, **Quitar**, **No es sobre esta persona** o **Deshacer** para devolver un proyecto a donde estaba. Se muestran tres líneas. **Mostrar más** muestra el resto.

Si tu Machine ha actualizado a alguien hoy, aparece un punto junto a su nombre en la lista Personas, y **4 personas actualizadas hoy** las indica en la parte superior de la lista. Consulta [Graph](graph.md).

## Una tarea sobre alguien

**Nueva tarea**, en el menú **⋯** de una persona, organización o proyecto, crea una tarea sobre esa persona.

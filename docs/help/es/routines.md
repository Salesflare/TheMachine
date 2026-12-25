---
title: Rutinas
area: cards
summary: Trabajo que tu Machine hace por su cuenta, de forma periódica, como un resumen de los acuerdos abiertos cada lunes. Solo lee.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: bb080dc28d63bb65
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y di en una línea qué debería hacer y cuándo: «cada lunes a las 9, resume mis acuerdos abiertos» o «cada mañana entre semana, enumera los correos que todavía tengo pendientes de responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora es la del reloj de tu Machine. La primera vez que se ejecuta, se le asigna un nombre corto.

Al principio, **Añadir** ejecuta una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la mantiene activa según la frecuencia que hayas indicado, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la descarta.

## Pedir una desde un chat

En el chat de una tarea, en tu chat con The Machine o en [Hablar](talk-live.md), solo tienes que pedirlo: «¿podemos repetir esto cada semana?», «no pierdas esto de vista», «haz esto el primer lunes de cada mes hasta el 15 de junio». Se activa en el momento, sin prueba, y el chat muestra su nombre, frecuencia y próxima ejecución, con **Abrir** y **Cambiar**.

Si la pides desde una tarea, se basa en ella: cada ejecución lee el resultado de esa tarea y a quién ya has escrito, para no enviar el mismo mensaje dos veces. La tarea muestra «Se repite cada miércoles», incluso cuando ya está hecha. Tócala para abrir la rutina.

Cuando una ejecución tenga mensajes que redactar, recibirás hasta tres en una sola tarea, listos para que los leas y pulses **Enviar**. No se envía nada automáticamente. Si el resultado no incluye ningún mensaje, recibirás una notificación. Si no encuentra nada nuevo, no te avisará.

Pregunta por ellas del mismo modo: «¿qué haces por mí cada semana?», «ponlo a las 9», «paúsala», «ejecútala ahora», «deja de repetirlo». Si una respuesta dice que algo está programado, es así: The Machine comprueba la respuesta con tus rutinas antes de que la veas.

## Cuando pasa algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», añade lo que pasa, una coma y lo que hay que hacer: «cada vez que un cliente informe de un error, busca informes existentes en GitHub y prepara una respuesta de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: muestra qué mensajes de los últimos 14 días la habrían activado, pero no ejecuta nada. En una bandeja de entrada muy activa, comprueba los cientos de mensajes más recientes e indica hasta dónde ha llegado. Si tus mensajes empiezan más tarde, por ejemplo, porque acabas de conectar un buzón, indica dónde empiezan. Pulsa **Probar con el historial** en su tarjeta para repetir la prueba. La tarjeta muestra **Cuándo** y qué pasa, en lugar de una frecuencia.

Al pulsar **Pruébala con el más reciente.**, la rutina se ejecuta de verdad con el mensaje más reciente que haya encontrado y muestra el resultado, lo que ha leído y lo que ha omitido. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de este modo, selecciónala en **Ejecutar cuando…**, dentro de Aprendizaje > Habilidades. La tarjeta indica el nombre de la habilidad.

Revisa el correo y los chats, a menos que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para limitar la búsqueda a esos remitentes. Indica una empresa, Trabajo o Personal para limitarla a esa área.

Solo revisa los mensajes que lleguen después de añadir o reanudar la rutina. Nunca se ejecuta con el historial importado, lo que se importa al conectar una cuenta nueva por primera vez, tus propios mensajes ni nada que haya creado The Machine, como el borrador de una rutina.

Cada ejecución se limita al área de los mensajes que la han activado: solo lee los mensajes de esa área y usa lo que The Machine haya aprendido allí. Sus borradores esperan en una tarea, como los de cualquier otra rutina.

Primero se aplican comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y a qué área pertenece. Solo si tus instrucciones requieren una valoración, como «informa de un error», un modelo pequeño de IA lee los mensajes nuevos, por lotes y con un límite diario, para reducir el coste.

Los mensajes de una conversación inician una sola ejecución, y una conversación que ya ha iniciado una no vuelve a iniciarla durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, se tienen en cuenta los hilos. La nueva respuesta de un cliente en una conversación de Intercom cuenta como mensaje nuevo y el modelo pequeño la lee. Si una ejecución sigue en espera, también procesa los mensajes nuevos.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otro número. En **Cambiar cuándo**, puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica En pausa por hoy y cuenta los mensajes que ha omitido. Al aumentar el límite, se reanuda en el momento.

Aunque elijas Sin límite, siguen aplicándose el límite diario de mensajes que puede revisar el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto diario de uso de cada rutina: cuando se agota, la rutina se pausa hasta el día siguiente.

**Cambiar cuándo** permite alternar entre una frecuencia y las instrucciones «cada vez que…». **Pausar** detiene la revisión. Al pulsar **Reanudar**, empieza con los mensajes que lleguen a partir de entonces.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina predeterminada. Se ejecuta una vez en el momento y, después, cada mañana a las 7:30 (Limpieza de spam, cada hora; Hallazgos de segunda mano, cada 3 horas; Atar cabos, ¿Qué cambió? y Descubrimientos, una vez a la semana; Suscripciones y pruebas, una vez al mes). La tarjeta muestra sus instrucciones, como cualquier rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Si has conectado GitHub o Stripe, la lista empieza con un ejemplo de rutina que se ejecuta cuando pasa algo:

- «Cada vez que falle una comprobación en main en GitHub, dime qué ha fallado y por qué»
- «Cada vez que falle un pago de Stripe, redacta un correo amable para el cliente»

**Añadir** muestra primero la prueba con el historial. Pulsa **Añadir** ahí para guardar la rutina. La información que te ofrece aparece en su tarjeta y en una notificación; los borradores esperan en una tarea. El ejemplo desaparece cuando una rutina tuya se ejecuta en ese servicio.

Cuando recibes muchos boletines y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas que indica cuántos han llegado y qué haría la rutina, con **Activar** y **No, gracias**.

La Limpieza de spam se ofrece del mismo modo cuando has movido manualmente a spam 5 o más correos en una semana. **Activar** la añade igual que **Añadir**. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco volverá a ofrecerse una plantilla que ya tenías.

**Limpieza de newsletters** crea una tarea por área, Trabajo y Personal, con los boletines del último día. Cada uno tiene las opciones **Mantener** y **Darse de baja**. Para cancelar la suscripción, se usa el enlace de baja con un solo clic o, si está habilitado el envío, se envía un correo de baja desde tu dirección. Si no, The Machine cancela la suscripción en la página de la lista desde su propio navegador. Si hace falta iniciar sesión, resolver un captcha o elegir una opción, tendrás que hacerlo tú. La fila indica el motivo y ofrece **Abrir página de baja**.

Si no quieres que una lista genere tareas, pero quieres seguir recibiendo sus correos, di «No hace falta crear tareas para nada de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos que llegan a través de una dirección de grupo, como un Grupo de Google, aparecen agrupados por remitente y nunca cancelan tu suscripción al grupo. Si el remitente no tiene su propia opción de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con los correos de remitentes desconocidos que parecen spam. Cada uno tiene las opciones **Spam** y **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que normalmente el spam ya estará ahí cuando lo revises. Si llegan mensajes de spam nuevos mientras la tarea está abierta, se añaden a ella.

Si has conectado Gmail con acceso de solo lectura, como en una Machine alojada, no se pueden mover los correos a spam. En ese caso, **Spam** ofrece un enlace para marcarlos en Gmail y The Machine recuerda ese remitente como spam. Si no has conectado ninguna cuenta de correo, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como una conversación si has escrito en ese hilo. Los correos que llegan a través de una dirección de grupo, como un Grupo de Google, se agrupan por remitente, nunca por grupo.

No volverás a recibir preguntas sobre un remitente al que hayas marcado como **No es spam** en ese buzón. Si un remitente que has marcado como spam, en la tarea o en tu buzón, vuelve a enviar un correo a ese buzón, aparecerá en la próxima tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Basta con tocarlo para confirmarlo.

**Spam** solo mueve ese correo, nunca el resto de la conversación. Los correos recibidos a través de un grupo o una lista de correo se revisan desde cero cada vez. Los correos que tú hayas movido a spam también ayudan a detectar mensajes parecidos.

Nada cambia hasta que lo confirmes en la tarea o digas que sí en [Hablar](talk-live.md). Toca un remitente para leer primero el correo: seguirá como no leído y nada cambiará. Puedes leer un boletín mientras se cargan sus imágenes. En Limpieza de spam, las imágenes externas no se cargan, así que el remitente no puede saber que lo has abierto.

No volverás a recibir preguntas sobre los remitentes sobre los que ya hayas decidido. Si un día no hay boletines o spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indicará que ha terminado y mostrará **Marcar como hecho**.

**Resumen diario** elige, una vez al día y en una sola tarea, los pocos artículos de boletines que merecen tu atención. Cada uno explica en una línea por qué te interesa. Tócalo para leer el correo o pulsa **Abrir en tu correo**. Solo incluye boletines, nunca correos personales, recibos ni remitentes a los que hayas cancelado la suscripción. Tampoco incluye nada que ya hayas leído. Si nada destaca, no se crea ninguna tarea.

Aprende qué te interesa a partir de lo que abres, destacas o archivas sin leer, y de las opciones **Más como esto** y **Menos como esto** de cada selección. Los temas que elige aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Pulsa × para quitar un tema o añade uno propio. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que está abierto y nunca envía una notificación.

Solo lee el remitente, el asunto y el principio de cada boletín nuevo, y hace una pregunta breve a tu IA sobre ellos, con un límite diario para reducir el coste. **Cambiar cuándo** permite cambiar la hora. Si cambias las instrucciones, la rutina pasa a funcionar como cualquier otra, siguiendo tus instrucciones.

**Cumpleaños** crea una tarea por cada contacto cercano que cumpla años hoy: personas a las que escribes directamente, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve redactado en el medio por el que sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando tú lo envías. Si nadie cumple años ese día, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios, incluidos los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook; de tus contactos de Google en una Machine autoalojada y de un campo de fecha llamado Cumpleaños de una persona en Graph. Si aún no hay ningún cumpleaños, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Indicará cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellido. Si hay más de una persona con el mismo nombre, se omite y aparece en la lista.

Solo **Guardar** los añade, en la página de cada persona: el cumpleaños y la foto de perfil de Facebook, si aún no tiene una foto. Si ya has indicado una fecha de cumpleaños o una foto, se mantienen. Nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

No se vuelve a leer la página automáticamente. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no es así, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión ahí. Cuando hayas iniciado sesión, la página se leerá automáticamente. The Machine nunca inicia sesión por ti.

También se cuenta a las amistades que no están en tu Graph, junto con algunos nombres. **Añadir … como contactos personales** las añade todas a la vez, también después de guardar: se añade el nombre y el cumpleaños de cada una, y nunca se comparten con un Fleet de trabajo. Se omiten los nombres que ya estén en tu Graph o que pertenecieran a alguien que hayas eliminado de forma permanente. Los recordatorios de cumpleaños siguen siendo solo para las personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de pulsar **Importar de nuevo**.

**Suscripciones y pruebas** revisa tus recibos, facturas y avisos de renovación una vez al mes y reúne tus suscripciones en una sola tarea. Indica cuánto cuesta cada una, cuándo se cobrará de nuevo y si termina una prueba o sube el precio. Solo se muestran las que se han identificado con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Selecciona **Mantener** o **Cancelar** para cada una. No volverás a recibir preguntas sobre las que mantengas, a menos que cambie el precio. **Cancelar** ofrece la página para cancelarla o un borrador para pedir la cancelación, que solo se envía cuando tú lo envías. Entre una ejecución y otra, se hace una comprobación diaria y se crea una tarea si faltan 7 días o menos para que se cobre una prueba o una renovación.

Si quieres que la gestión se haga en la página del servicio, por ejemplo, para pasar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y cualquier acción que vaya más allá de lo que has pedido espera a que la confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo cuando hay un motivo real. En su tarjeta, elige a quién incluir de una lista breve de personas con las que llevas meses escribiendo directamente y con cierta frecuencia, en ambos sentidos. También puedes pulsar **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Pulsa Intro para añadir el primer resultado o Esc para cerrar. No aparecen contactos ni compañeros de trabajo. Pulsa × para quitar a alguien.

Solo recibirás un recordatorio cuando lleve mucho más tiempo de lo habitual desde la última vez que hablasteis y haya algo concreto que decir: novedades que haya compartido, también en el resumen de su página, una promesa pendiente o un mensaje que nunca respondiste.

Si las novedades incluyen una fecha futura, como una mudanza el mes que viene, se vuelven a revisar justo después de ese día, junto con sus mensajes más recientes. La tarea incluye el motivo y un mensaje breve redactado en el medio por el que sueles hablar con esa persona, y en su idioma. Solo se envía cuando tú lo envías. Si no hay nada que decir, no se crea ninguna tarea.

Se envían como máximo dos recordatorios por semana y uno por persona al mes. Tampoco se envía ninguno a alguien con quien hayas hablado hace poco. **No hace falta** hace que se tarde más en volver a preguntarte por esa persona, y cada vez se alarga más la espera.

Nunca envía notificaciones y se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en el trabajo, es decir, lo que haya llegado a tus cuentas de trabajo o una promesa o un dato relacionado con el trabajo, y se redacta en una conversación ajena al trabajo, si tienes alguna.

**Hallazgos de segunda mano** supervisa una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca ahí con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin anuncios de artículos para piezas». Cada búsqueda tiene su propia rutina, así que vuelve a añadirla para la siguiente.

Cada 3 horas, abre la búsqueda en el navegador de The Machine y busca anuncios que no haya visto antes. Primero comprueba el precio, la distancia y las palabras que hayas excluido con código sencillo.

Abre cada anuncio nuevo que cumpla los requisitos. Tu IA valora el estado a partir de las fotos y la descripción, y al vendedor a partir de sus reseñas, valoración y antigüedad de la cuenta. Los mejores anuncios aparecen en una sola tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea esté abierta, los nuevos hallazgos se añaden al principio, aumenta el contador y se te vuelve a avisar, porque las buenas ofertas desaparecen rápido. Cuando la marques como hecha, el próximo hallazgo iniciará una nueva tarea. Si en una ejecución no encuentra nada interesante, no cambia nada.

Para que la rutina sea eficiente y no moleste al sitio, solo busca una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día en todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA y una foto. En la primera ejecución comprueba los anuncios más recientes y marca el resto como vistos, para que las siguientes solo muestren las novedades.

Si el sitio te pide iniciar sesión, muestra una comprobación de robot o impide la lectura, la tarea te lo indica y ofrece **Abrir** para que lo veas en el navegador de The Machine. Inicia sesión o resuelve la comprobación tú. En la siguiente ejecución se volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda**, en la tarjeta de la rutina, permite introducir una dirección nueva o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online que recibes por correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando parece que toca volver a comprar algo, crea una tarea con el artículo, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [el proceso de pago de la tienda](shop.md) con el mismo artículo y la misma cantidad, cuando The Machine puede confirmar que coincide. Si no, abre la página del artículo. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo artículo a intervalos regulares. Por eso, una compra puntual o un intervalo irregular no crea una tarea. De momento, solo lee las tiendas que usan Shopify. Tu IA solo lee los correos nuevos sobre pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el artículo, se cierra la tarea abierta.

**Atar cabos** revisa en paralelo tus conversaciones recientes una vez a la semana para encontrar tareas que solo se detectan al juntar conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otra conversación incluye la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una cita los mensajes que ha relacionado e incluye un borrador o un plan listo. Nunca mezcla Trabajo y Personal. No crea tareas si la relación es débil, la fecha ya ha pasado o ya hay una tarea que cubre el tema. Tampoco vuelve a relacionar conversaciones que ya haya unido. Si no encuentra nada claro esa semana, indica **Nada nuevo**.

Lee cada conversación una vez y vuelve a leerla solo cuando llega un mensaje nuevo, así que cada semana hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** busca en el momento. **Pruébalo** en **Editar** muestra lo que crearía, sin crear tareas.

**¿Qué cambió?** compara cada semana los mensajes nuevos con los anteriores en tu correo y tus chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y más), también entre distintos servicios: un mensaje de WhatsApp puede cambiar lo que decía un correo de hace meses. Nunca compara Trabajo y Personal. Todavía no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se ha activado.

Una función que hayas publicado podría eliminar la objeción de un posible comprador, una recomendación podría encajar con una nueva necesidad o una decisión que explicaste podría basarse en una suposición que ya no se cumple.

La tarea explica claramente qué ha cambiado y con qué lo compara, por ejemplo: «Acme ahora dice que la exportación está disponible; en su correo de marzo decía que no lo estaba» o «tu mensaje de WhatsApp de marzo». Incluye los dos mensajes y un borrador o una comparación.

No se envía nada automáticamente. Los mensajes de seguimiento, los aniversarios, los boletines y las noticias sin cambios no crean tareas. Si pulsas **No hace falta**, se descarta esa conversación anterior, aunque llegue otra actualización. Revisa una muestra y crea como máximo cuatro tareas a la semana, así que puede que no encuentre alguna coincidencia. **Detener** pone fin a las comprobaciones.

**Descubrimientos** busca en la web una vez a la semana cosas que podrían cambiar lo que haces: una subvención o una fecha límite que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Se basa en tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y los temas de tu resumen. Es habitual que no encuentre nada. En ese caso, no se crea ninguna tarea.

Trabajo y Personal se revisan por separado. Cada hallazgo aparece como una tarea discreta en el área correspondiente, con una explicación breve y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni vuelve a mostrarte una página. **No hace falta**, junto con un motivo, le sirve de guía, y si marcas dos hallazgos de un mismo tema, deja de buscarlos. **Hazlo** en un hallazgo solo permite leer y redactar. Registrarse o enviar algo espera a que des tu visto bueno.

En las búsquedas solo se envían palabras sencillas en inglés, palabras de los temas de tu resumen y el año actual o el siguiente, por ejemplo, «subvención para innovación de pequeñas empresas de software». Se omiten todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las instrucciones, orientarás las búsquedas, pero la rutina seguirá usando su propio código y esas instrucciones nunca cambiarán lo que puede enviarse en una búsqueda.

Las búsquedas se hacen a través del servicio de búsqueda web que ya tenga tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene cuando lo alcanza.

Mientras la rutina de una plantilla mantenga las instrucciones originales, usa su propio código y no consume tu plan de IA. Por ejemplo, Limpieza de spam primero muestra en el código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno. Mantenerse en contacto solo pregunta por una o dos personas. Si cambias las instrucciones, la rutina pasa a funcionar como cualquier otra, siguiendo tus instrucciones.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción por correo. Si editas Cumpleaños, verás el resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla**, en **Editar**, restaura sus instrucciones originales.

## Qué hace una rutina

A la hora programada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** con el motivo o **No funcionó** con el motivo. Una ejecución que termina sin resultados cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían, responden, publican ni cambian nada. Abren las páginas que encuentran en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos. Nunca abren una dirección inventada para transmitir lo que han leído. Solo una plantilla puede cambiar el correo, y únicamente lo que confirmes en su tarea.

Cuando una rutina termina con una publicación o un mensaje, hace todo lo necesario hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, recibirás una tarea para aprobarlo. Una prueba solo muestra el borrador.

El nombre indica de qué trata y dónde aparecerá. La opción **De tu rutina**, debajo, abre la rutina. El botón indica el paso, por ejemplo, **Preparar publicación**: prepara el contenido, pero no lo publica. Publícalo desde el resultado. Si The Machine no puede hacerlo por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el área de la cuenta desde la que se publicará, por ejemplo, Trabajo para la cuenta de X de tu empresa. Por eso, nunca te pide que la cambies de área.

Una ejecución puede seguir tus [habilidades](skills.md) activadas, según lo que haga la rutina. Solo se leen completas las que sean pertinentes. El resultado las enumera en **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Si un resultado es largo, se muestra una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución tiene en cuenta el último resultado para indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede crear por su cuenta una receta para las lecturas que se repiten cada vez, como los correos o cambios de GitHub que debe revisar. En las siguientes ejecuciones, primero los lee con código sencillo. Después, la IA selecciona lo importante y lo redacta con menos tokens. Una receta solo lee. Si deja de funcionar, la ejecución vuelve a leer por su cuenta y la corrige. Aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin conexión

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta la más reciente una vez. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

La rutina se inicia aproximadamente un minuto después de la hora programada. Si hay dos a la misma hora, se ejecutan una después de la otra. Cuando el uso de tu plan de IA es bajo, todas esperan, igual que el resto del trabajo en segundo plano.

En un ordenador pequeño con OpenClaw, una rutina puede esperar hasta media hora a que termine la comprobación de tus mensajes.

**Ejecutar ahora** la ejecuta en el momento, antes de las ejecuciones programadas. El resultado aparece en la tarjeta cuando está listo. Si una ejecución se bloquea o no puede iniciarse ese día, aparece como fallida y la siguiente ejecución vuelve a intentarlo.

Si se interrumpe una ejecución por un reinicio, una conexión perdida o un servicio de IA demasiado ocupado, tu Machine vuelve a intentarlo ese mismo día: después de 1, 10, 30 y 120 minutos, y cuando haya espacio dentro del límite de tu plan de IA. La tarjeta indica cuándo. Sigue contando como la única ejecución de esa fecha, así que nunca recibirás dos resultados. ¿No quieres esperar? Pulsa **Ejecutar ahora**.

Si sigue sin funcionar o ya ha terminado el día, la tarjeta indica el motivo. **Ejecutar ahora** la vuelve a ejecutar. En las rutinas que se activan cuando pasa algo, la opción es **Ejecutar de nuevo**.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. La frecuencia y los resultados anteriores se mantienen. **Cambiar cuándo** permite elegir otra frecuencia con tus propias palabras, como «cada día entre semana a las 8». Ambas opciones tienen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las instrucciones nuevas y muestra el resultado. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas en pausa aparecen debajo de tus rutinas, en **En pausa**. Las ejecuciones que se hayan perdido durante la pausa no se ejecutan después. **Detener** pone fin a una rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las que están en pausa. Detén una para añadir otra.

Si pulsas **Pedir cambios** en una tarea de una rutina, o escribes en su chat, y la nota se aplica a todas las ejecuciones, por ejemplo, «no uses nunca emojis», la tarea ofrece la opción **Cambiar también la rutina**. Aparece en la tarea y en el chat, debajo de la respuesta. Muestra qué cambiaría en las instrucciones de la rutina. La rutina solo cambia cuando pulsas **Cambiarla**. **Dejarla así** la mantiene como está. Si solo pides corregir ese borrador, no se ofrece esta opción.

## Avanzado: pasos de script

No hace falta escribir scripts: explica con tus propias palabras lo que debería hacer una rutina y tu Machine se ocupa del resto.

Si tienes experiencia, también puedes hacer que una rutina ejecute tus propios comandos en tu Machine. Selecciona **Avanzado: pasos de script** en el menú ⋯. **Editar** solo los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando en su carpeta, o en tu carpeta de inicio si no indicas ninguna, durante el tiempo máximo establecido en segundos. Lo que muestre se pasa a la ejecución para que trabaje con ello. Si no hay instrucciones, lo que muestre será el resultado.

Si dos ejecuciones fallan del mismo modo, tu Machine comprueba si hay una habilidad desactivada, falta un comando o una carpeta, no se puede acceder a ellos o falta una página de búsqueda. Si encuentra alguno de estos problemas, te lo indica una vez y espera. Abre la rutina para corregirlo. Las ejecuciones automáticas se reanudan cuando vuelve a funcionar la configuración. Una rutina que hayas pausado sigue en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen una rutina en pausa. **Pruébalo** no cuenta como uno de los dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y lo que haya indicado la comprobación. Si falla un comando de Consultar datos, se muestra lo mismo.

Cada comando es una sola línea y se ejecuta sin una shell: no se pueden usar tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Tanto una prueba como **Pruébalo** también ejecutan Consultar datos y lo indican. Aun así, no envían ni guardan nada. Las rutinas nunca envían nada, así que los pasos de script solo deberían leer.

## Desde tus trabajos de OpenClaw

Si antes creaste tareas programadas en OpenClaw, tu Machine las lee, pero nunca las cambia, y ofrece las que encajan como rutinas en **Sugerido**. Cada una se ha ejecutado una vez, así que puedes ver un resultado real.

Mantiene las correcciones que hayas hecho a la tarea y omite lo que haya enviado o publicado. Si una tarea ejecutaba un script o leía lo que había recopilado otra tarea con un script, lo conserva como Consultar datos. **Añadir** la convierte en rutina. **No, gracias** hace que no vuelva a preguntarte por esa tarea. Si una tarea te recordaba que hicieras algo, aparecerá como una oferta de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes cambiarla como cualquier rutina desde **Editar** y **Cambiar cuándo**, en su menú ⋯. **Ejecutar de nuevo** la ejecuta con sus instrucciones actuales para ver resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee y se ejecuta una vez por cada toque. El resultado nuevo sustituye al anterior.

Si el chat de una tarea creó antes una tarea de este tipo para ti, también aparecerá en **Sugerido**, con un enlace a esa tarea. Al pulsar **Añadir**, la tarea antigua se desactiva en ese mismo paso para que no se ejecute dos veces.

Puede haber hasta tres sugerencias más en espera a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja ambos en ejecución.

## A partir de lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de asistencia abiertos» todos los lunes;
- un correo que envías periódicamente, como un informe semanal para tu equipo;
- boletines y correos de novedades que llegan cada semana;
- un canal de Slack activo en el que otras personas escriben cada semana;
- correos que reenvías uno a uno a la misma persona, como los del colegio o las actividades extraescolares que envías a tu pareja. Un resumen semanal le ahorra esos reenvíos;
- la misma solicitud que respondes periódicamente, como una aprobación mensual para la misma persona.

Cada sugerencia explica lo que ha detectado, por ejemplo, «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas», y se ha ejecutado una vez para que puedas ver un resultado real. Piensa en un resumen del equipo, una nota antes de una reunión semanal, un resumen de asistencia o desarrollo, un seguimiento de tus cifras o un resumen de los boletines que recibes.

Solo sugiere cosas que sean específicas para ti y claramente útiles: un resumen de noticias solo sobre tus propios boletines, nunca uno genérico. Si nada encaja, no se muestra ninguna sugerencia.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva a la semana, sin notificaciones. Si pulsas **No, gracias**, no volverá a mostrar esa sugerencia. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si cierras una tarea periódicamente, se ofrecerá como tarea periódica en su lugar.

## Rutinas y tareas periódicas

Depende de quién haga el trabajo cada vez. Si lo haces tú, una [tarea periódica](recurring.md) vuelve a aparecer. Si lo hace tu Machine, es una rutina, aunque tengas que aprobar el borrador. Si lo pides en un chat, elegirá la opción adecuada. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué acuerdos han dejado de avanzar».

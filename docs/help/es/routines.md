---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace sola y con una frecuencia establecida, como resumir tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 1ae1afb4d1c6e6d0
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y escribe en una línea qué debe hacer y cuándo: «cada lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, haz una lista de los correos a los que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora es la del reloj de tu Machine. La primera vez que se ejecuta, le pone un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa con la frecuencia indicada; **Cambiar** prueba otras palabras o un nombre nuevo, y **Cancelar** la descarta.

## Pedir una rutina en un chat

En el chat de una tarea, en tu chat con The Machine o en [Hablar](talk-live.md), solo tienes que pedirlo: «¿Podemos repetir esto cada semana?», «no pierdas de vista esto» o «hazlo cada primer lunes hasta el 15 de junio». Se activa enseguida, sin prueba, y el chat muestra su nombre, su frecuencia y la próxima ejecución, junto con **Abrir** y **Cambiar**.

Si la pides para una tarea, la rutina se basa en ella: cada vez que se ejecuta, lee el resultado de esa tarea y a quién ya has escrito, para que nadie reciba el mismo mensaje dos veces. La tarea muestra «Se repite cada miércoles», incluso cuando ya está hecha. Tócala para abrir la rutina.

Cuando una ejecución tiene mensajes que escribir, hasta tres se agrupan en una tarea para que los leas y pulses **Enviar**. No se envía nada automáticamente. Si el resultado no incluye ningún mensaje, recibes una notificación. Si no encuentra nada nuevo, no avisa.

Pregúntale sobre las rutinas igual que siempre: «¿Qué haces por mí cada semana?», «ponla a las 9», «páusala», «ejecútala ahora» o «deja de repetirlo». Cuando una respuesta dice que algo está programado, lo está: antes de que veas la respuesta, The Machine la comprueba con tus rutinas.

## Cuando ocurre algo

También puedes configurar una rutina para que se ejecute cuando recibas un mensaje. Empieza con «cada vez que», añade lo que ocurre, una coma y lo que debe hacer: «cada vez que un cliente informe de un error, busca informes anteriores en GitHub y prepara una respuesta de seguimiento». Para añadir una condición, usa «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba es **Probar con el historial**: muestra qué mensajes de los últimos 14 días la habrían activado, sin ejecutar nada. Si tienes muchos mensajes, comprueba los últimos cientos y te dice hasta dónde ha llegado. Si tus mensajes empiezan más tarde, como en un buzón que acabas de conectar, te indica desde cuándo hay mensajes. Pulsa **Probar con el historial** en la tarjeta para repetir la prueba. En lugar de mostrar una frecuencia, la tarjeta indica **Cuándo** se ejecuta y qué ocurre.

**Pruébala con el más reciente.** la ejecuta de verdad con el mensaje más reciente que haya encontrado y muestra el resultado, lo que ha leído y lo que ha dejado fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta forma, selecciónala en **Ejecutar cuando…** desde Aprendizaje > Habilidades. La tarjeta indica el nombre de la habilidad.

La rutina busca en el correo y los chats, salvo que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para limitar la búsqueda. Indica una empresa, Trabajo o Personal para mantenerla en ese ámbito.

Solo revisa los mensajes que lleguen después de añadirla o reanudarla. Nunca se ejecuta con el historial importado, lo que se recibe al conectar una cuenta nueva, tus propios mensajes ni nada creado por The Machine, como el borrador de una rutina.

Cada ejecución se limita al ámbito de los mensajes que la han activado: solo lee los mensajes de ese ámbito y usa lo que The Machine ha aprendido allí. Los borradores esperan en una tarea, como los de cualquier otra rutina.

Primero se aplican comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y a qué ámbito pertenece. Solo cuando tus instrucciones requieren interpretar algo, como «informa de un error», un modelo pequeño de IA lee los mensajes nuevos, por tandas y con un límite diario, para que el coste sea bajo.

Los mensajes de una conversación activan una sola ejecución. Una conversación que ya haya activado una ejecución no vuelve a hacerlo durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en los canales, se tienen en cuenta los hilos. Una nueva respuesta de un cliente en una conversación de Intercom cuenta como mensaje nuevo, y el modelo pequeño la lee.

Si una ejecución sigue pendiente, también incluye los mensajes nuevos de esa conversación. Si llegan mensajes de varias conversaciones a la vez, cada una tiene su propia ejecución, una tras otra.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otro número. En **Cambiar cuándo** puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica En pausa por hoy y cuenta los mensajes que ha dejado fuera. Si aumentas el límite, vuelve a activarse enseguida.

Con Sin límite, siguen aplicándose el límite diario de mensajes que puede revisar el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto diario de uso de cada rutina: cuando se agota, la rutina se pausa hasta mañana.

**Cambiar cuándo** permite alternar entre una frecuencia y las instrucciones «cada vez que…». **Pausar** detiene la revisión. Al pulsar **Reanudar**, vuelve a empezar con los próximos mensajes.

## Plantillas

En la parte inferior de Rutinas, ve a **Plantillas** y pulsa **Añadir** para activar una rutina prediseñada. Se ejecuta una vez enseguida y, después, cada mañana a las 7:30 (Limpieza de spam cada hora, Hallazgos de segunda mano cada 3 horas, Atar cabos, ¿Qué cambió? y Descubrimientos una vez por semana, Suscripciones y pruebas una vez al mes). La tarjeta muestra sus instrucciones, como cualquier otra rutina. Pulsa **Editar** para cambiarlas o cambiar el nombre.

Si has conectado GitHub o Stripe, la lista empieza con un ejemplo de rutina que se ejecuta cuando ocurre algo:

- «Cada vez que falle una comprobación en main en GitHub, dime qué ha fallado y por qué»
- «Cada vez que falle un pago de Stripe, redacta un correo amable para el cliente»

Al pulsar **Añadir**, primero se muestra la prueba con el historial. Pulsa **Añadir** ahí para activar la rutina. Lo que te indica aparece en su tarjeta y en una notificación; los borradores esperan en una tarea. El ejemplo desaparece cuando una de tus rutinas se ejecuta en ese servicio.

Si recibes muchos boletines y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparecerá una línea encima de tus tareas que indica cuántos han llegado y qué haría la rutina, junto con **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma manera si durante una semana has movido manualmente 5 correos o más a spam. **Activar** la añade igual que **Añadir** aquí. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco volverá a ofrecer una plantilla que ya tuvieras.

**Limpieza de newsletters** crea una tarea por ámbito (trabajo y personal) con los boletines del último día. Cada uno tiene las opciones **Mantener** y **Darse de baja**. Para darte de baja, usa el enlace de un solo clic de la lista o, si está activado el envío, envía el correo de baja desde tu dirección. En caso contrario, The Machine se da de baja en la página de la lista desde su propio navegador. Si hace falta iniciar sesión, completar un captcha o elegir opciones, tendrás que hacerlo tú. La fila indica el motivo y muestra **Abrir página de baja**.

Si solo quieres que una lista no genere tareas, pero quieres seguir recibiendo sus correos, escribe «Esta lista no necesita generar tareas» en el chat de uno de sus mensajes.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos que llegan a través de una dirección de grupo, como Google Groups, aparecen con el nombre de quien los ha escrito y nunca provocan que te des de baja del grupo. Si el remitente no tiene una opción para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por ámbito con los correos de remitentes desconocidos que parecen spam. Cada uno tiene las opciones **Spam** y **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba los mensajes cada hora, así que normalmente el spam ya está ahí cuando lo revisas. El spam nuevo se añade a la misma tarea mientras siga abierta.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover los correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda que el remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. «Re:» solo cuenta como conversación en un hilo en el que hayas escrito. Los correos que llegan a través de una dirección de grupo, como Google Groups, cuentan como mensajes de quien los ha escrito, no del grupo.

No volverá a preguntarte por un remitente al que hayas marcado como **No es spam** en ese buzón. Si vuelve a llegar a ese buzón un correo de un remitente que hayas marcado como spam, desde la tarea o desde el propio buzón, aparecerá en la siguiente tarea con la etiqueta **Marcado como spam antes** y la opción **Spam** ya seleccionada. Solo tienes que confirmarlo con un toque.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Los correos que llegan a través de un grupo o una lista de distribución se revisan de nuevo cada vez. Los correos que tú hayas movido a spam también ayudan a detectar mensajes similares.

No cambia nada hasta que lo confirmes en la tarea o digas que sí en [Hablar](talk-live.md). Toca un remitente para leer primero el correo: seguirá sin leer y no cambiará nada. Puedes leer un boletín mientras se cargan sus imágenes. En Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que lo has abierto.

No volverá a preguntarte por los remitentes sobre los que ya hayas decidido. Si un día no llegan boletines ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indica que ha terminado y muestra **Marcar como hecha**.

**Resumen diario** selecciona una vez al día, en una sola tarea, los pocos artículos de boletines que merecen tu atención. Cada uno incluye una frase que explica por qué te interesa. Tócalo para leer el correo o usa **Abrir en tu correo**. Solo incluye boletines, nunca correos de personas, recibos o remitentes de los que te hayas dado de baja. Tampoco incluye nada que ya hayas leído. Si nada destaca, no se crea ninguna tarea.

Aprende qué te interesa según lo que abres, destacas o archivas sin leer, y según lo que indiques con **Más como esto** y **Menos como esto** en cada selección. En la tarjeta de la rutina, puedes ver los temas que elige con **Más de** y **Menos de**. Para quitar un tema, pulsa ×. También puedes añadir los tuyos. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que esté abierto y nunca envía notificaciones.

Solo lee el remitente, el asunto y el comienzo de cada boletín nuevo, y le hace a tu IA una pregunta breve sobre ellos, con un límite diario para que el coste sea bajo. **Cambiar cuándo** permite ajustar la hora. Cuando cambias las instrucciones, se ejecuta como cualquier otra rutina, según lo que hayas escrito.

**Cumpleaños** crea una tarea para cada contacto cercano que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Para cada una, prepara una felicitación breve en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, en su idioma. Solo se envía cuando la envías tú. Si no hay ningún cumpleaños, no se crea ninguna tarea.

Los cumpleaños pueden venir de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se consulta cada mañana aunque no esté sincronizado, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autohospedada y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños, el resultado muestra **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activada, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te indica cuántos ha encontrado y quién coincide con personas de tu Graph por el nombre y los apellidos. Si varias personas tienen el mismo nombre, se omiten y aparecen en la lista.

Solo **Guardar** los añade, en la página de cada persona: el cumpleaños y, si no tiene foto, la foto de perfil de Facebook. Si ya habías añadido un cumpleaños o una foto, se conservan. Nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no es así, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Cuando hayas iniciado sesión, la página se leerá automáticamente. The Machine nunca inicia sesión por ti.

También se cuentan las amistades que no están en tu Graph, junto con algunos nombres. **Añadir … como contactos personales** las añade todas a la vez, también después de guardar: cada una con su nombre y cumpleaños, sin compartirlas nunca con un Fleet de trabajo. Se omite a quien ya tenga ese nombre en tu Graph o a quien hayas eliminado permanentemente. Solo recibirás recordatorios de cumpleaños de personas a las que escribes.

Si pulsas **Deshacer** en la tarea, se eliminan exactamente esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** lee una vez al mes los recibos, las facturas y los avisos de renovación, y reúne tus suscripciones en una tarea: cuánto cuesta cada una, cuándo se cobra de nuevo y si termina un periodo de prueba o sube el precio. Solo incluye las que puede identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por una suscripción que hayas decidido mantener, salvo que cambie el precio. Si eliges **Cancelar**, te muestra la página para cancelarla o un borrador en el que pide que la cancelen. El borrador solo se envía cuando lo envías tú. Entre una ejecución y otra, comprueba las suscripciones a diario y crea una tarea si un periodo de prueba o una renovación se cobra en los próximos 7 días.

Si quieres que haga algo en la página de la empresa, como cambiar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y espera a que confirmes cualquier cosa que vaya más allá de lo que has pedido (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que contactes con alguien cercano, solo si hay un motivo concreto. En la tarjeta, elige a quién incluir de una lista breve de personas con las que sueles hablar, y que también te escriben, durante varios meses. También puedes pulsar **Alguien más** para buscar a cualquier otra persona de tu Graph por nombre o dirección. Pulsa Intro para añadir el primer resultado o Esc para cerrar. Los contactos de trabajo y los compañeros no aparecen. Para quitar a alguien, pulsa ×.

Solo recibirás un recordatorio si hace mucho más tiempo de lo habitual que no habláis y hay algo concreto que decir: una noticia que hayan compartido, también en el resumen de su página, una promesa pendiente o un mensaje que nunca hayas contestado.

Si la noticia incluye una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de ese día, junto con sus mensajes más recientes. Se crea una tarea con el motivo y un mensaje breve en el lugar donde sueles hablar con esa persona, en su idioma. Solo se envía cuando lo envías tú. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana y uno por persona al mes. No envía ninguno a alguien con quien hayas hablado hace poco. Si marcas un recordatorio como **No hace falta**, esperará más tiempo antes de volver a escribirte sobre esa persona. El tiempo de espera aumenta cada vez.

Nunca envía notificaciones y siempre se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en asuntos laborales (lo que ha llegado a tus cuentas de trabajo o una promesa o un dato sobre el trabajo) y, si tienes una conversación fuera del trabajo, prepara el borrador allí.

**Hallazgos de segunda mano** vigila una búsqueda en un sitio de artículos de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz la búsqueda con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, nada de “para piezas”». Cada búsqueda tiene su propia rutina, así que tendrás que volver a añadirla para la siguiente.

Cada 3 horas, abre la búsqueda en el navegador propio de The Machine y busca anuncios que no haya visto antes. El precio, la distancia y las palabras que hayas excluido se comprueban primero con código sencillo.

Abre cada anuncio nuevo que cumpla los filtros. Tu IA evalúa el estado del artículo según la foto y la descripción, y al vendedor según sus reseñas, valoración y antigüedad de la cuenta. Los anuncios que parecen interesantes se agrupan en una tarea con la foto, el título, el precio y una valoración breve de cada uno. Toca un anuncio para abrirlo en el navegador de The Machine.

Mientras la tarea siga abierta, los nuevos hallazgos se añaden arriba, aumenta el contador y recibes otra notificación, porque las buenas ofertas desaparecen rápido. Cuando la marques como hecha, el siguiente hallazgo inicia una tarea nueva. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina limita el impacto y el coste: una lectura de la búsqueda por ejecución, un máximo de 6 anuncios abiertos por ejecución con una pausa entre ellos y un máximo de 40 anuncios comprobados al día entre todas tus búsquedas. Cada comprobación es una pregunta breve para tu IA con una foto. En la primera ejecución, comprueba los anuncios más recientes y marca el resto como ya vistos, para que las siguientes solo muestren las novedades.

Si el sitio te pide iniciar sesión, muestra una comprobación de robot o impide la lectura, una tarea te lo indicará y mostrará **Abrir** para que lo veas en el navegador de The Machine. Inicia sesión o completa la comprobación tú. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con un vendedor, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite usar otra dirección o filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online que recibes por correo y detecta qué compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que toca volver a comprar algo, crea una tarea con el artículo, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo artículo y la misma cantidad, si The Machine puede verificar que coincide. Si no puede, abre la página del artículo. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo artículo, con una frecuencia regular. Por eso, una compra puntual o un intervalo inusual no genera ninguna tarea. De momento, solo lee tiendas que usan Shopify. Tu IA lee únicamente los correos nuevos de pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el artículo, se cierra la tarea abierta.

**Atar cabos** compara tus conversaciones recientes una vez por semana para encontrar tareas que solo aparecen al conectar conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otra conversación incluye la solución, o una fecha familiar coincide con una reserva.

Crea un máximo de cuatro tareas a la semana. Cada una cita los mensajes que ha relacionado e incluye un borrador o un plan. Nunca mezcla Trabajo y Personal. Si la relación es débil, la fecha ya ha pasado o una tarea ya cubre el tema, no crea ninguna tarea. Tampoco vuelve a relacionar conversaciones que ya ha unido. Si una semana no encuentra nada claro, indica **Nada nuevo**.

Lee cada conversación una vez y vuelve a leerla solo cuando llega un mensaje nuevo, así que una semana requiere unas pocas preguntas breves a tu IA. **Ejecutar ahora** la inicia enseguida. **Pruébalo** en **Editar** muestra qué haría, sin crear tareas.

**¿Qué cambió?** compara cada semana los mensajes nuevos con los anteriores, en el correo y los chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y otros), también entre distintos servicios: un mensaje de WhatsApp puede cambiar lo que se dijo en un correo hace meses. Nunca compara Trabajo y Personal. Todavía no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se haya activado.

Una función que hayas publicado podría eliminar la objeción de un comprador, una recomendación podría responder a una necesidad nueva o una decisión que explicaste podría basarse en una suposición que ya no es válida.

La tarea explica claramente qué ha cambiado y con qué lo compara, por ejemplo: «Acme ahora dice que la exportación está disponible; en su correo de marzo decía que faltaba» o «tu mensaje de WhatsApp de marzo». También incluye los dos mensajes y un borrador o una comparación.

No se envía nada automáticamente. Las consultas, los aniversarios, los boletines y las noticias sin cambios no generan tareas. Si marcas una conversación anterior como **No hace falta**, se excluye aunque llegue otra actualización. La rutina revisa una muestra y crea como máximo cuatro tareas por semana, así que puede pasar por alto alguna coincidencia. Pulsa **Detener** para dejar de hacer comprobaciones.

**Descubrimientos** busca en la web una vez por semana cosas que podrían cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema que aparece en tus tareas. Tiene en cuenta tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y los temas de tu resumen. Es habitual que no encuentre nada. En ese caso, no crea ninguna tarea.

Revisa Trabajo y Personal por separado. Cada hallazgo aparece como una tarea discreta en su ámbito, con una explicación breve y enlaces a las fuentes. Nunca busca dos veces lo mismo en una semana ni te muestra dos veces la misma página. Si añades un motivo al marcarlo como **No hace falta**, le sirve de guía. Si encuentra dos cosas sobre el mismo tema, deja de buscarlo. **Hazlo** en un hallazgo solo permite leer y preparar borradores; para registrarse o enviar algo, tendrá que esperar a que des tu visto bueno.

Las búsquedas solo envían palabras en inglés sin formato, palabras de los temas de tu resumen y el año actual o el siguiente, como «subvención de innovación para pequeñas empresas de software». Se omiten todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las instrucciones, orientarás las búsquedas, pero la rutina seguirá ejecutándose con su propio código. Esos cambios nunca modifican lo que puede enviarse en una búsqueda.

Las búsquedas se hacen a través del buscador web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene cuando lo alcanza.

Mientras la rutina de una plantilla conserve sus instrucciones, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero muestra con código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno; Mantenerse en contacto solo pregunta por una o dos personas). Si cambias el nombre, eso se mantiene. Cuando cambias las instrucciones, se ejecuta como cualquier otra rutina, según lo que hayas escrito.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción para cada correo. Si editas Cumpleaños, muestra el resultado y como máximo un borrador, en lugar de crear una tarea por persona. Pulsa **Volver a la plantilla** en **Editar** para restaurar sus instrucciones.

## Cómo funciona una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas que han encontrado en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos. Nunca abren una dirección inventada para incluir lo que han leído. Solo una plantilla cambia el correo y solo lo que confirmes en su tarea.

Si una rutina debe terminar publicando o enviando un mensaje, hace todo lo anterior y muestra el borrador, por ejemplo, **Se publicaría en X:**. Tras una ejecución real, lo recibes en una tarea para que lo apruebes. Una prueba solo muestra el borrador.

El nombre indica de qué trata y adónde va. Pulsa **De tu rutina**, debajo del nombre, para abrirla. El botón indica el paso que puedes dar, como **Preparar publicación**: prepara el contenido, pero no publica nada. Puedes publicarlo desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el ámbito de la cuenta desde la que se enviará, como Trabajo para la cuenta de X de tu empresa, así que nunca te pedirá que la cambies de ámbito.

Una ejecución puede seguir tus [habilidades](skills.md) activadas, según lo que haga la rutina. Solo se leen por completo las que sean pertinentes. El resultado indica cuáles se han usado en **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Si un resultado es largo, se pliega y muestra una vista previa breve. Pulsa **Mostrar más**, o toca el resultado, para abrirlo.

Cada ejecución recuerda el último resultado, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede crear una receta para las comprobaciones que se repiten, como qué correos o cambios de GitHub debe revisar. En las siguientes ejecuciones, primero las revisa con código sencillo. Después, la IA selecciona lo importante y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina vuelve a leer por su cuenta y la corrige. La receta aparece en el menú ⋯, en **Avanzado: pasos de script**.

## Si se omiten días

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones que se perdió: solo ejecuta una vez la más reciente. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

La rutina empieza a ejecutarse aproximadamente un minuto después de la hora indicada. Si hay dos rutinas programadas a la vez, se ejecutan una tras otra. Como con cualquier tarea en segundo plano, todas esperan si queda poco uso en tu plan de IA.

En un ordenador pequeño con OpenClaw, una rutina puede esperar hasta media hora a que termine la comprobación de tus mensajes.

**Ejecutar ahora** la inicia enseguida, antes que las ejecuciones programadas. Cuando el resultado esté listo, aparece en la tarjeta. Si se queda bloqueada o no puede iniciarse ese día, indica que no ha funcionado. La siguiente ejecución vuelve a intentarlo.

Si se interrumpe una ejecución por un reinicio, una conexión perdida o un servicio de IA demasiado ocupado, tu Machine vuelve a intentarlo el mismo día: al cabo de 1, 10, 30 y 120 minutos, y cuando haya capacidad disponible dentro del límite de tu plan de IA. La tarjeta indica cuándo volverá a intentarlo. Sigue contando como la única ejecución de esa fecha, así que nunca recibirás dos resultados. ¿No quieres esperar? Pulsa **Ejecutar ahora**.

Si sigue sin funcionar o ya ha terminado el día, la tarjeta indica el motivo. Pulsa **Ejecutar ahora** para volver a ejecutarla. Si es una rutina que se inicia cuando ocurre algo, pulsa **Ejecutar de nuevo**.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. La frecuencia y los resultados anteriores se mantienen. **Cambiar cuándo** permite indicar una frecuencia nueva con tus propias palabras, como «cada día laborable a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas instrucciones y muestra el resultado. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas en pausa aparecen en **En pausa**, debajo de tus rutinas. Lo que no se haya ejecutado mientras estaban en pausa no se ejecuta después. Pulsa **Detener** para eliminar una rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las que están en pausa. Detén una para añadir otra.

Si pulsas **Pedir cambios** en la tarea de una rutina o escribes en su chat una nota que deba aplicarse a todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrece **Cambiar también la rutina**, tanto en la tarea como en el chat, debajo de la respuesta. Muestra qué cambiaría en las instrucciones. La rutina solo cambia si pulsas **Cambiarla**. Si pulsas **Dejarla así**, no cambia. Si la corrección solo afecta a ese borrador, no te ofrecerá esta opción.

## Avanzado: pasos de script

No hace falta usar scripts: escribe con tus propias palabras qué debe hacer la rutina y tu Machine se encargará del resto.

Si tienes experiencia, puedes configurar una rutina para que ejecute tus propios comandos en tu Machine: abre el menú ⋯ y selecciona **Avanzado: pasos de script**. **Editar** solo muestra los pasos cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando en su carpeta (tu carpeta de inicio si no indicas ninguna) durante el tiempo máximo que especifiques en segundos. El resultado del comando se pasa a la ejecución para que trabaje con él. Si no hay instrucciones, el resultado del comando será el resultado de la rutina.

Si dos ejecuciones fallan por el mismo motivo, tu Machine comprueba si hay una habilidad desactivada, un comando o una carpeta que falta o a los que no se puede acceder, o una página de búsqueda que ya no existe. Si encuentra alguno de estos problemas, te avisa una vez y espera. Abre la rutina para solucionarlo. Las ejecuciones automáticas se reanudarán cuando vuelva a funcionar. Si la rutina está en pausa, seguirá en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y los resultados **Nada nuevo** no ponen la rutina en pausa. **Pruébalo** no cuenta para las dos ejecuciones fallidas.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y el mensaje de la comprobación. Si falla un comando de Consultar datos, se muestra lo mismo.

Cada comando debe escribirse en una línea y se ejecuta sin un intérprete de comandos: no se admiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las pruebas y **Pruébalo** también ejecutan Consultar datos y lo indican, pero tampoco envían ni guardan nada. Una rutina nunca envía nada, así que los pasos de script solo deben leer.

## Desde tus trabajos de OpenClaw

Si antes habías creado trabajos programados en OpenClaw, tu Machine los lee, pero nunca los cambia, y te ofrece los que pueden servir como rutinas, en **Sugerido**. Cada uno se ejecuta una vez para que veas un resultado real.

Conserva las correcciones que hayas hecho al trabajo y omite lo que haya enviado o publicado. Si el trabajo ejecutaba un script o leía lo que había recopilado un trabajo con script, lo añade como Consultar datos. **Añadir** lo convierte en una rutina. Si pulsas **No, gracias**, no volverá a preguntarte por ese trabajo. Si el trabajo te recordaba que hicieras algo, aparece como una sugerencia de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes usar **Editar** y **Cambiar cuándo** en su menú ⋯ para modificarla como cualquier otra rutina. **Ejecutar de nuevo** la ejecuta con las instrucciones actuales para ver resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el resultado nuevo sustituye al anterior.

Si el chat de una tarea había creado un trabajo de este tipo por ti, también aparecerá en **Sugerido**, con un enlace a esa tarea. Al pulsar **Añadir**, se desactiva el trabajo anterior en el mismo toque, para que no se ejecute dos veces.

Puede haber hasta tres sugerencias más a la espera a la vez. Después de una semana de ejecuciones correctas, la rutina te pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo lo desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. Si pulsas **Mantener**, los dos seguirán ejecutándose.

## Según lo que haces

Tu Machine también detecta tareas que haces con frecuencia y te ofrece convertirlas en rutinas en **Sugerido**, incluso si no tienes OpenClaw. Busca lo siguiente:

- la misma petición tres veces seguidas o más, como «resume las solicitudes de asistencia abiertas» cada lunes;
- un correo que envías con frecuencia, como un informe semanal al equipo;
- boletines y correos de novedades que llegan todas las semanas;
- un canal de Slack activo en el que otras personas escriben todas las semanas;
- correos que reenvías de uno en uno a la misma persona, como mensajes del colegio o de una asociación que envías a tu pareja. Un resumen semanal le evitaría tener que reenviarlos;
- la misma solicitud a la que respondes con frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia explica qué ha detectado, por ejemplo, «Pedido 4 veces seguidas» o «Reenviaste 6 correos a Sam en 3 semanas», y se ejecuta una vez para que veas un resultado real. Podría servirte para hacer un resumen del equipo, preparar una reunión semanal, resumir solicitudes de asistencia o de desarrollo, seguir tus cifras o reunir los boletines que recibes.

Solo sugiere tareas que sean específicas para ti y claramente útiles: un resumen de noticias solo sobre tus propios boletines, nunca uno genérico. Si no encuentra ninguna tarea que encaje, no hace sugerencias.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva a la semana, sin notificaciones. Si pulsas **No, gracias**, no volverá a aparecer esa sugerencia. Los mensajes reenviados y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo permanece en tu Machine. Si marcas una tarea como hecha con frecuencia, aparecerá como sugerencia de tarea periódica.

## Rutinas y tareas periódicas

Depende de quién haga el trabajo cada vez. Si lo haces tú, una [tarea periódica](recurring.md) vuelve a aparecer. Si lo hace tu Machine, es una rutina, aunque tengas que aprobar el borrador. Si lo pides en un chat, elegirá la opción adecuada. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades se han quedado paradas».

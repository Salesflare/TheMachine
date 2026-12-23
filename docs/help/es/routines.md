---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta, con una frecuencia determinada, como un resumen de tus operaciones abiertas los lunes. Solo lee.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: af2b203f2cc05f8c
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y escribe en una línea qué quieres que haga y cuándo: «cada lunes a las 9, resume mis operaciones abiertas» o «cada mañana laborable, haz una lista de los correos que aún tengo pendientes de responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora es la del reloj de tu Machine. La primera vez que se ejecuta, se le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la elimina.

## Pedir una rutina en un chat

En el chat de una tarea, en tu chat con The Machine o en [Hablar](talk-live.md), solo tienes que pedirlo: «¿podemos repetir esto cada semana?», «no pierdas de vista esto», «hazlo cada primer lunes hasta el 15 de junio». Se activa enseguida, sin prueba, y el chat muestra su nombre, su frecuencia y la próxima ejecución, con **Abrir** y **Cambiar**.

Las rutinas que pides desde una tarea se basan en ella: cada ejecución lee el resultado de esa tarea y a quién ya has escrito, para que nadie reciba el mismo mensaje dos veces. La tarea muestra «Se repite cada miércoles», también cuando ya está hecha. Tócala para abrir la rutina.

Si una ejecución tiene mensajes que redactar, recibirás hasta tres en una sola tarea, listos para que los leas y pulses **Enviar**. No se envía nada por su cuenta. Si el resultado no incluye ningún mensaje, recibirás una notificación. Si no encuentra nada nuevo, no te avisará.

Pregúntale por ellas del mismo modo: «¿qué haces por mí cada semana?», «ponlo a las 9», «páusala», «ejecútala ahora», «deja de repetirlo». Si una respuesta dice que algo está programado, es porque lo está: The Machine comprueba la respuesta con tus rutinas antes de que la veas.

## Cuando ocurre algo

También puedes configurar una rutina para que se ejecute cuando llegue un mensaje. Empieza con «cada vez que», indica qué ocurre, añade una coma y di qué hay que hacer: «cada vez que un cliente informe de un error, busca informes existentes en GitHub y prepara una respuesta». Puedes añadir una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja de cálculo».

La prueba se llama **Probar con el historial**: muestra qué mensajes de los últimos 14 días la habrían activado, pero no ejecuta nada. Si tienes muchos mensajes, comprueba los últimos cientos e indica hasta qué fecha ha llegado. Si tus mensajes empiezan más tarde, como ocurre con un buzón que acabas de conectar, indica desde cuándo. Puedes volver a hacerlo con **Probar con el historial** en la tarjeta de la rutina. En vez de mostrar una frecuencia, la tarjeta indica **Cuándo** se ejecuta y qué ocurre.

Al pulsar **Pruébala con el más reciente.**, la rutina se ejecuta de verdad con el mensaje más reciente que haya encontrado. Verás el resultado y lo que ha leído y omitido. No envía ni guarda nada. **Pruébalo con el siguiente** la ejecuta con otro mensaje.

Para ejecutar una habilidad de este modo, selecciónala en **Ejecutar cuando…**, en Aprendizaje > Habilidades. La tarjeta indica el nombre de la habilidad.

La rutina revisa el correo y los chats, salvo que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para que se ocupe solo de esos remitentes. Indica una empresa, Trabajo o Personal para limitarla a esa área.

Solo revisa los mensajes que llegan después de añadirla o reanudarla. Nunca se ejecuta con el historial importado, con lo que se importa al conectar una cuenta nueva, con tus propios mensajes ni con nada que haya creado The Machine, como el borrador de una rutina.

Cada ejecución se limita al área de los mensajes que la han activado: solo lee los mensajes de esa área y solo usa lo que The Machine ha aprendido allí. Sus borradores quedan en una tarea, como los de cualquier otra rutina.

Primero aplica comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y a qué área pertenece. Solo si tus indicaciones requieren interpretar algo, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos en lotes y con un límite diario, para reducir el coste.

Los mensajes de una conversación inician una sola ejecución, y una conversación que ya haya iniciado una no vuelve a hacerlo durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, se tienen en cuenta los hilos. Una nueva respuesta de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, que lee el modelo pequeño. Si una ejecución sigue pendiente, también incluye los mensajes nuevos.

La tarjeta indica cuántas ejecuciones puede iniciar al día: hasta 50, salvo que elijas otro número. En **Cambiar cuándo**, puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se alcanza el límite diario, la tarjeta indica que está En pausa por hoy y cuenta los mensajes que se han omitido. Si aumentas el límite, la rutina se reanuda enseguida.

Aunque elijas Sin límite, se mantienen el límite diario de mensajes que puede comprobar el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto diario de uso de cada rutina: cuando se agota, la rutina se pausa hasta el día siguiente.

**Cambiar cuándo** permite alternar entre una frecuencia y las indicaciones «cada vez que...». **Pausar** hace que deje de revisar los mensajes. Después de pulsar **Reanudar**, vuelve a empezar con los mensajes que lleguen a partir de ese momento.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina predeterminada. Se ejecuta una vez enseguida y, después, cada día a las 7:30 (Limpieza de spam, cada hora; Hallazgos de segunda mano, cada 3 horas; Atar cabos, ¿Qué cambió? y Descubrimientos, una vez por semana; Suscripciones y pruebas, una vez al mes). La tarjeta muestra sus instrucciones, como cualquier rutina, y **Editar** permite cambiarlas o cambiarle el nombre.

Si recibes muchos boletines y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparecerá un aviso encima de tus tareas con la cantidad recibida y lo que haría la rutina, junto con **Activar** y **No, gracias**.

Limpieza de spam se ofrece del mismo modo si has movido a mano 5 o más correos a spam en una semana. **Activar** la añade igual que **Añadir** en esta página. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco se volverá a ofrecer una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por área (trabajo y personal) con los boletines del último día. En cada uno puedes elegir **Mantener** o **Darse de baja**. Para darte de baja, usa el enlace de baja con un solo clic del remitente o envía un correo de baja desde tu dirección, si tienes habilitado el envío. Si no, The Machine se da de baja en la página del remitente con su propio navegador. Si la página pide iniciar sesión, resolver un captcha o elegir opciones, te toca hacerlo a ti: la fila indica el motivo y muestra **Abrir página de baja**.

Si solo quieres que una lista no genere tareas, pero quieres seguir recibiendo sus correos, di «Ningún correo de esta lista necesita una tarea» en el chat de uno de ellos.

Se omiten los recibos, los pedidos y los avisos de pago. Los correos que lleguen a través de una dirección de grupo, como un Google Group, aparecen con el nombre de quien los haya enviado y nunca hacen que te des de baja del grupo. Si el remitente no tiene su propio sistema para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con los correos de remitentes desconocidos que parecen spam. En cada uno puedes elegir **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina revisa el correo cada hora, así que normalmente encontrarás el spam antes de que lo haga. Mientras la tarea siga abierta, el spam nuevo se añade a ella.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** muestra un enlace para marcar el correo como spam en Gmail y The Machine recuerda que ese remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en vez de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como conversación si tú has participado en el hilo. Los correos que llegan a través de una dirección de grupo, como un Google Group, se atribuyen a quien los haya enviado, nunca al grupo.

No volverán a preguntarte por un remitente que hayas marcado como **No es spam** en ese buzón. Si vuelve a llegar a ese buzón un correo de un remitente que marcaste como spam, ya sea desde la tarea o desde tu buzón, aparecerá en la siguiente tarea con la indicación **Marcado como spam antes** y la opción **Spam** ya seleccionada. Solo tienes que confirmarlo con un toque.

**Spam** mueve únicamente ese correo, nunca el resto de la conversación. Los correos que llegan a través de un grupo o una lista de correo se revisan desde cero cada vez. Los correos que hayas movido a spam también ayudan a detectar otros similares.

No cambia nada hasta que lo confirmes en la tarea o digas que sí en [Hablar](talk-live.md). Toca el remitente para leer primero el correo: seguirá como no leído y no cambiará nada. Puedes leer un boletín mientras se cargan sus imágenes. Desde Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que lo has abierto.

No volverán a preguntarte por los remitentes que ya hayas revisado. Si un día no recibes boletines ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas revisado todos los remitentes, la tarea indica que está terminada y aparece **Marcar como hecho**.

**Resumen diario** selecciona, una vez al día y en una sola tarea, los artículos de tus boletines que merecen la pena. Cada uno explica brevemente por qué te interesa. Tócalo para leer el correo o pulsa **Abrir en tu correo**. Solo incluye boletines: nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja, y tampoco incluye lo que ya hayas leído. Si no encuentra nada interesante, no crea ninguna tarea.

Aprende qué te interesa según lo que abras, marques con una estrella o archives sin leer, y según lo que indiques con **Más como esto** y **Menos como esto** en cada sugerencia. En la tarjeta de la rutina, encontrarás los temas que selecciona en **Más de** y **Menos de**. Toca × para quitar un tema o añade uno propio. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que esté abierto. Nunca envía notificaciones.

Solo lee el remitente, el asunto y el comienzo de cada boletín nuevo, y le hace a tu IA una pregunta breve sobre ellos, con un límite diario para reducir el coste. **Cambiar cuándo** permite configurar la hora. Si cambias las instrucciones, la rutina se ejecuta con ellas como cualquier otra.

**Cumpleaños** crea una tarea por cada contacto cercano que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un breve saludo, redactado en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando tú lo envías. Si no hay ningún cumpleaños, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se revisa cada mañana aunque no esté sincronizado, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine alojada por ti y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay cumpleaños en ninguno de ellos, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te mostrará cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellidos. Omitirá y mostrará en una lista los nombres que correspondan a más de una persona.

Solo **Guardar** los añade a la página de cada persona: el cumpleaños y, si todavía no tiene foto, su foto de perfil de Facebook. Si ya habías añadido un cumpleaños o una foto, se conservarán. Nunca se sustituirá una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión. Cuando hayas iniciado sesión, la página se leerá automáticamente. The Machine nunca inicia sesión por ti.

También cuenta las amistades que no están en Graph y muestra algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, incluso después de pulsar Guardar: cada persona se añade con su nombre y cumpleaños, y nunca se comparte con un Fleet de trabajo. Se omiten los nombres que ya tenga alguien de tu Graph o que haya tenido alguien que eliminaste definitivamente. Solo recibirás recordatorios de cumpleaños de las personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de pulsar **Importar de nuevo**.

**Suscripciones y pruebas** revisa tus recibos, facturas y avisos de renovación una vez al mes, y reúne tus suscripciones en una tarea. Para cada una indica el precio, la próxima fecha de cobro y si termina una prueba o sube el precio. Solo incluye las que puede identificar con seguridad. Si no encuentra ninguna, no crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada suscripción. No volverá a preguntarte por las que mantengas, salvo que cambie el precio. **Cancelar** te muestra la página para darte de baja o un borrador para pedir que cancelen la suscripción. El mensaje solo se envía cuando tú lo envías. Entre una ejecución y otra, comprueba cada día si una prueba o renovación se cobrará en los próximos 7 días y crea una tarea si es así.

Para que cancele la suscripción en su página, por ejemplo, cambiándote a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace desde su navegador y cualquier acción que vaya más allá de lo que has pedido espera a que la confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo si hay un motivo de verdad. En la tarjeta, elige a quién incluir de una lista breve de personas con las que llevas meses escribiéndote tú, en ambas direcciones. También puedes pulsar **Alguien más** para buscar por nombre o dirección a cualquier otra persona de Graph. Pulsa Intro para añadir el primer resultado y Esc para cerrar. Los contactos del trabajo y los compañeros no aparecen. Toca × para eliminar a alguien.

Solo recibirás un recordatorio si hace mucho más de lo habitual que no habláis y hay un motivo concreto para escribirle: noticias que haya compartido, también en el resumen de su página, una promesa pendiente o un mensaje que nunca respondiste.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de ese día, teniendo en cuenta sus mensajes más recientes. La tarea incluye el motivo y un mensaje breve redactado en el lugar donde sueles hablar con esa persona, en su idioma. Solo se envía cuando tú lo envías. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios por semana y uno por persona al mes. No envía ninguno a alguien con quien hayas hablado hace poco. Si pulsas **No hace falta** en un recordatorio, tardará más en volver a aparecer para esa persona, y cada vez tardará más.

Nunca envía notificaciones y se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en el trabajo (lo que haya llegado a tus cuentas de trabajo o una promesa o dato sobre el trabajo) y, si tienes una conversación fuera del trabajo, redacta el mensaje allí.

**Hallazgos de segunda mano** supervisa una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz una búsqueda en el sitio con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda tiene su propia rutina, así que tendrás que añadirla otra vez para crear otra.

Cada 3 horas, abre la búsqueda en el navegador de The Machine y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y las palabras que has excluido, con código sencillo.

Abre cada anuncio nuevo que cumpla los filtros. Tu IA evalúa su estado a partir de la foto y la descripción, y al vendedor según sus opiniones, su puntuación y la antigüedad de su cuenta. Los anuncios interesantes aparecen en una sola tarea, cada uno con su foto, título, precio y una valoración breve. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea esté abierta, los nuevos hallazgos se añaden al principio, aumenta el contador y recibirás otra notificación, porque las buenas ofertas duran poco. Cuando la marques como hecha, el siguiente hallazgo creará una tarea nueva. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina es moderada y económica: hace una lectura de la búsqueda por ejecución, abre como máximo 6 anuncios por ejecución, con una pausa entre ellos, y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA y una foto. La primera ejecución comprueba los anuncios más recientes y marca el resto como vistos, para que las siguientes solo muestren lo nuevo.

Si el sitio te pide iniciar sesión, muestra una verificación para robots o impide la lectura, una tarea te lo indicará y mostrará **Abrir** para que lo veas en el navegador de The Machine. Inicia sesión o resuelve la verificación tú. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve verificaciones por ti, y nunca se pone en contacto con un vendedor, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite usar otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online que recibes por correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando calcula que pronto volverás a necesitar algo, crea una tarea con el artículo, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [el pago de la tienda](shop.md) con el mismo artículo y la misma cantidad, si The Machine puede verificar que coinciden. Si no puede, abre la página del artículo. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo artículo a un ritmo regular. Por eso, una compra puntual o un intervalo poco habitual no generan ninguna tarea. Por ahora, lee las tiendas que utilizan Shopify. Tu IA solo lee los correos nuevos de pedidos de esas tiendas y hace una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el artículo, se cierra la tarea abierta.

**Atar cabos** revisa en paralelo tus conversaciones recientes una vez por semana, para encontrar tareas que solo se detectan al relacionar conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otra conversación contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas por semana. Cada una cita los mensajes que relaciona e incluye un borrador o un plan listo. Nunca mezcla Trabajo y Personal. No crea ninguna tarea si la conexión es débil, la fecha ya ha pasado o la información ya está incluida en una tarea. Tampoco vuelve a relacionar conversaciones que ya haya combinado. Si en una semana no encuentra nada claro, muestra **Nada nuevo**.

Lee cada conversación una vez y solo vuelve a leerla si llega un mensaje nuevo, así que cada semana hace unas pocas consultas breves a tu IA. **Ejecutar ahora** la inicia enseguida. **Pruébalo** en **Editar** muestra lo que crearía, pero no genera tareas.

**¿Qué cambió?** compara cada semana los mensajes nuevos con los antiguos, tanto en tu correo como en tus chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y otros), también entre servicios. Por ejemplo, un mensaje de WhatsApp puede cambiar el sentido de lo que decía un correo de hace meses. Nunca compara Trabajo y Personal. Todavía no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se haya activado.

Una función que hayas lanzado puede resolver la objeción de un comprador, una recomendación puede responder a una necesidad nueva o una decisión que explicaste puede basarse en algo que ya no es cierto.

La tarea explica claramente qué ha cambiado y con qué se compara, por ejemplo: «Acme ahora dice que la exportación está disponible; en su correo de marzo decía que faltaba» o «tu mensaje de WhatsApp de marzo». También muestra los dos mensajes y un borrador o una comparación.

No se envía nada automáticamente. Las comprobaciones de seguimiento, los aniversarios, los boletines y las noticias sin cambios no crean tareas. Si pulsas **No hace falta**, se descarta esa conversación anterior, aunque llegue otra actualización. La rutina revisa una muestra y crea como máximo cuatro tareas por semana, así que puede pasar por alto alguna coincidencia. **Detener** pone fin a las comprobaciones.

**Descubrimientos** busca en la web una vez por semana cosas que podrían cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Tiene en cuenta tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen diario. Es habitual que no encuentre nada. En ese caso, no crea ninguna tarea.

Revisa Trabajo y Personal por separado. Cada hallazgo aparece como una tarea discreta en su área, con una explicación breve y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. Si pulsas **No hace falta** e indicas un motivo, la búsqueda se ajusta. Si descartas dos hallazgos sobre un mismo tema, dejará de mostrarlo. **Hazlo** en un hallazgo solo sirve para leer y redactar. Para registrarte o enviar algo, espera a que des tu visto bueno.

Las búsquedas solo incluyen palabras sencillas en inglés, palabras de los temas de tu resumen diario y el año actual o el siguiente, como «small software firm innovation grant». Se omite cualquier otra palabra: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las palabras de la búsqueda, cambiará lo que busca, pero la rutina seguirá usando su propio código y eso nunca cambiará lo que puede incluir en una búsqueda.

Las búsquedas se hacen con el servicio de búsqueda web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras una rutina de plantilla conserve las instrucciones originales, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero muestra en una lista el correo nuevo de remitentes desconocidos en código y solo hace una pregunta breve a tu IA si encuentra alguno; Mantenerse en contacto solo pregunta por una o dos personas). Si le cambias el nombre, seguirá funcionando así. Si cambias sus instrucciones, se ejecutará con ellas como cualquier otra rutina.

Limpieza de newsletters y Limpieza de spam siguen creando una tarea con una opción por correo. Si editas Cumpleaños, mostrará el resultado y como máximo un borrador, no una tarea por persona. Pulsa **Volver a la plantilla** en **Editar** para recuperar las instrucciones originales.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Una ejecución que termina sin resultado cuenta como un error, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X desde el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas encontradas en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos. Nunca abren una dirección inventada para incluir lo que han leído. Solo las plantillas modifican el correo, y únicamente lo que confirmes en su tarea.

Si la rutina termina con una publicación o un mensaje, hace todo hasta ese paso y muestra el borrador, por ejemplo **Se publicaría en X:**. Después de una ejecución real, lo recibirás como una tarea para aprobar. Una ejecución de prueba solo lo muestra.

El nombre indica de qué trata la rutina y adónde va. **Desde tu rutina**, debajo del nombre, abre la rutina. El botón indica el paso, como **Preparar publicación**: deja la publicación lista, pero no la publica. Puedes publicarla desde el resultado. Si The Machine no puede publicarla por ti, el botón abrirá la página donde puedes hacerlo.

La tarea empieza en el área de la cuenta desde la que se enviará, como Trabajo para la cuenta de X de tu empresa, así que nunca te pedirá que la cambies de área.

La rutina puede seguir tus [habilidades](skills.md) activadas, según lo que tenga que hacer: solo se leen por completo las que sean pertinentes. El resultado las muestra en **Usado:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Encontrarás tus rutinas en **Tus rutinas**, debajo de las sugerencias. Los resultados largos se contraen y muestran una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución recuerda el resultado anterior, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede crear por su cuenta una receta para las tareas de lectura que siempre son iguales, como qué correos o cambios de GitHub revisar. En las siguientes ejecuciones, primero las lee con código sencillo. Después, la IA selecciona lo importante y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina lee por su cuenta y la corrige. Puedes verla en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin ejecución

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta una vez la más reciente. Cada fecha se procesa una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, como cualquier tarea en segundo plano. **Ejecutar ahora** inicia la rutina enseguida, antes de las ejecuciones programadas. Cuando el resultado esté listo, aparecerá en la tarjeta. Si una ejecución se bloquea o no puede iniciarse ese día, se indica que no funcionó y se vuelve a intentar en la siguiente.

## Cambiar o detener una rutina

Encontrarás estas opciones en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. La frecuencia y los resultados anteriores se conservan. **Cambiar cuándo** permite elegir otra frecuencia con tus propias palabras, como «cada día laborable a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes pulsar Esc o hacer clic fuera para cancelar.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas instrucciones y muestra el resultado. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas pausadas aparecen en **En pausa**, debajo de tus rutinas. No se ejecutarán después las tareas que se hayan omitido mientras estaban pausadas. **Detener** elimina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si pulsas **Pedir cambios** en la tarea de una rutina o escribes en su chat, y tus indicaciones son para todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrecerá **Cambiar también la rutina**, tanto en la tarea como debajo de la respuesta en el chat. Te mostrará qué cambiaría en las instrucciones de la rutina, y solo la cambiará cuando pulses **Cambiarla**. **Dejarla así** no hace ningún cambio. Si solo quieres corregir ese borrador, no aparecerá esta opción.

## Avanzado: pasos de script

No necesitas escribir ningún script: explica con tus propias palabras qué debe hacer la rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes configurar una rutina para que ejecute tus propios comandos en tu Machine. En el menú ⋯, selecciona **Avanzado: pasos de script**. **Editar** solo muestra los pasos cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando en su carpeta (o en tu carpeta personal, si no indicas ninguna) durante el tiempo máximo establecido en segundos. El resultado del comando se envía a la ejecución para que trabaje con él. Si no escribes instrucciones, el resultado del comando será el resultado de la rutina.

Si dos ejecuciones seguidas fallan del mismo modo, tu Machine comprueba si una habilidad está desactivada, si falta un comando o una carpeta, si no se puede acceder a ellos o si falta una página de búsqueda. Si encuentra un problema, te lo indica una vez y espera. Abre la rutina para solucionarlo. Las ejecuciones automáticas se reanudarán cuando vuelva a funcionar. Si habías pausado la rutina, seguirá en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen una rutina en pausa. **Pruébalo** no cuenta como uno de los dos errores.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución indica **No funcionó** y muestra lo que ha dicho la comprobación. Si falla un comando de Consultar datos, se muestra el mismo mensaje.

Cada comando debe ir en una sola línea y se ejecuta sin una shell: no se permiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las pruebas y **Pruébalo** también ejecutan Consultar datos y te lo indican. Aun así, no envían ni guardan nada. Las rutinas nunca envían nada, así que los pasos de script solo deben leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee, pero nunca los modifica, y te ofrece como rutinas los que encajan en **Sugerido**. Cada uno se ha ejecutado una vez, así que podrás ver un resultado real.

Conserva las correcciones que hayas hecho al trabajo y omite lo que haya enviado o publicado. Si el trabajo ejecutaba un script o leía lo que había recopilado un trabajo con script, lo añade como Consultar datos. **Añadir** lo convierte en una rutina. **No, gracias** hace que no vuelva a preguntarte por ese trabajo. Si el trabajo te recordaba hacer algo, aparecerá como una oferta de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes cambiarla como cualquier rutina desde **Editar** y **Cambiar cuándo**, en el menú ⋯. **Ejecutar de nuevo** la ejecuta ahora con sus instrucciones actuales para que veas resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el resultado nuevo sustituye al anterior.

Si el chat de una tarea creó uno de esos trabajos, también aparecerá en **Sugerido**, con un enlace a la tarea. Al pulsar **Añadir**, el trabajo anterior se desactiva en el mismo momento, para que no se ejecute dos veces.

Puede haber hasta tres sugerencias más a la espera. Después de una semana de ejecuciones correctas, la rutina te preguntará **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. Si pulsas **Mantener**, seguirán ejecutándose los dos.

## A partir de lo que haces

Tu Machine también detecta las tareas que haces de forma periódica y te las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres o más veces seguidas, como «resume los casos de asistencia abiertos» cada lunes;
- un correo que envíes periódicamente, como un informe semanal a tu equipo;
- boletines y correos con novedades que recibas cada semana;
- un canal de Slack muy activo en el que otras personas escriban cada semana;
- correos que reenvías uno por uno a la misma persona, como correos del colegio y de actividades extraescolares a tu pareja: un resumen semanal evita tener que reenviarlos;
- la misma solicitud a la que respondes de forma periódica, como una aprobación mensual a la misma persona.

Cada sugerencia explica qué ha detectado, como «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas», y se ha ejecutado una vez para que veas un resultado real. Por ejemplo, puede ser un resumen del equipo, una preparación para una llamada semanal, un resumen de asistencia o desarrollo, un seguimiento de tus cifras o un resumen de los boletines que recibes.

Solo sugiere tareas que sean específicas para ti y claramente útiles: un resumen de noticias se limita a tus propios boletines, nunca es genérico. Si nada encaja, no habrá sugerencias.

Busca como máximo una vez al día y presenta como máximo una sugerencia nueva por semana, sin enviarte una notificación. **No, gracias** impide que vuelva a aparecer esa sugerencia. Los reenvíos y las respuestas se quedan en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si completas una tarea de forma periódica, aparecerá como una oferta de tarea recurrente.

## Rutinas y tareas recurrentes

Depende de quién haga el trabajo cada vez. Si lo haces tú, una [tarea recurrente](recurring.md) vuelve a aparecer. Si lo hace tu Machine, es una rutina, aunque sigas aprobando lo que redacta. Si lo pides en un chat, elegirá la opción adecuada. Usa una tarea recurrente para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué operaciones llevan tiempo sin moverse».

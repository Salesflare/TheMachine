---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta y con cierta frecuencia, como un resumen de tus oportunidades abiertas los lunes. Solo lee.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3aedb98c1f81442c
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y escribe en una línea qué debe hacer y cuándo: «cada lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, haz una lista de los correos a los que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora se basa en el reloj de tu Machine. La primera vez que se ejecuta, se le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de conservarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la elimina.

## Pedirla en un chat

En el chat de una tarea, en tu chat con The Machine o en [Hablar](talk-live.md), basta con pedirlo: «¿Podemos repetir esto cada semana?», «No pierdas esto de vista», «Hazlo cada primer lunes hasta el 15 de junio». Se activa enseguida, sin prueba, y el chat muestra su nombre, su frecuencia y cuándo se ejecutará por primera vez, con **Abrir** y **Cambiar**.

Si la pides desde una tarea, la rutina se basa en ella: cada vez que se ejecuta, lee el resultado de esa tarea y a quién has escrito ya, para que nadie reciba el mismo mensaje dos veces. La tarea indica «Se repite cada miércoles», incluso cuando ya está hecha. Tócala para abrir la rutina.

Si una ejecución tiene mensajes que redactar, hasta tres se agrupan en una tarea, listos para que los leas y pulses **Enviar**. No se envía nada automáticamente. Si el resultado no incluye ningún mensaje, recibes una notificación. Si no encuentra nada nuevo, no avisa.

Pregunta por ellas de la misma forma: «¿Qué haces por mí cada semana?», «Ponlo a las 9», «Páusala», «Ejecútala ahora», «Deja de repetirlo». Cuando una respuesta dice que algo está programado, es verdad: The Machine comprueba la respuesta con tus rutinas antes de que la veas.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», indica qué ocurre, añade una coma y di qué debe hacer: «cada vez que un cliente informe de un error, busca informes similares en GitHub y prepara una respuesta de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: muestra qué mensajes de los últimos 14 días la habrían activado, pero no ejecuta nada. Si tienes mucho correo, comprueba los últimos cientos de mensajes e indica hasta qué fecha ha llegado. Si tus mensajes empiezan más tarde, como en un buzón que acabas de conectar, indica desde dónde empieza. Puedes volver a hacerlo con **Probar con el historial** en la tarjeta. En vez de una frecuencia, la tarjeta muestra **Cuándo** y qué ocurre.

**Pruébala con el más reciente.** la ejecuta de verdad con el mensaje más reciente que haya encontrado y muestra el resultado, lo que ha leído y lo que ha dejado fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta forma, selecciónala en **Ejecutar cuando…** en Aprendizaje > Habilidades. La tarjeta muestra el nombre de la habilidad.

Busca en el correo y los chats, salvo que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para limitar la búsqueda a esos remitentes. Indica una empresa, Trabajo o Personal para ceñirte a esa área.

Solo comprueba los mensajes que llegan después de añadir o reanudar la rutina. Nunca se ejecuta con el historial importado, lo que se importa al conectar una cuenta nueva, tus propios mensajes ni nada creado por The Machine, como el borrador de una rutina.

Cada ejecución se mantiene en el área de los mensajes que la activaron: solo lee los mensajes de esa área y solo usa lo que The Machine ha aprendido allí. Los borradores quedan en una tarea, como los de cualquier rutina.

Primero se aplican comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y a qué área pertenece. Solo si tus palabras requieren una valoración, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos por lotes y con un límite diario, para reducir el coste.

Los mensajes de una conversación inician una sola ejecución, y una conversación que ya la ha iniciado no puede iniciar otra durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; un canal se divide por hilos. La nueva respuesta de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, y el modelo pequeño la lee. Si una ejecución sigue pendiente, incorpora los mensajes nuevos.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otro número. En **Cambiar cuándo** puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica En pausa por hoy y cuenta los mensajes que ha dejado fuera. Al subir el límite, vuelve a ejecutarse enseguida.

Con Sin límite, siguen aplicándose el límite diario de mensajes que comprueba el modelo pequeño y tu presupuesto de uso, así como el presupuesto de uso diario de cada rutina. Cuando se agota, la rutina se pausa hasta mañana.

**Cambiar cuándo** alterna entre una frecuencia y las instrucciones que empiezan por «cada vez que…». **Pausar** detiene las comprobaciones. Al pulsar **Reanudar**, vuelve a ejecutarse con los siguientes mensajes que lleguen.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina lista para usar. Se ejecuta una vez enseguida y, después, cada mañana a las 7:30 (Limpieza de spam cada hora, Hallazgos de segunda mano cada 3 horas, Atar cabos, ¿Qué cambió? y Descubrimientos una vez a la semana, y Suscripciones y pruebas una vez al mes). Su tarjeta muestra sus instrucciones, como la de cualquier rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Si recibes muchos newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas que indica cuántos han llegado y qué haría la rutina, con **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma forma si has movido manualmente 5 o más correos a spam en una semana. **Activar** la añade igual que **Añadir** aquí. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco se volverá a ofrecer una plantilla que ya tuvieras.

**Limpieza de newsletters** crea una tarea por área, Trabajo y Personal, con los newsletters del último día. Cada uno incluye **Mantener** o **Darse de baja**. Para darte de baja, usa el enlace de un solo clic de la lista o envía un correo de baja desde tu dirección, si el envío está activado. Si no, The Machine se da de baja en la página de la lista desde su propio navegador. Si hace falta iniciar sesión, pasar un captcha o elegir opciones, tendrás que hacerlo tú. La fila indica el motivo y muestra **Abrir página de baja**.

Si solo quieres que una lista no genere tareas, pero quieres seguir recibiendo sus correos, di «Esta lista no necesita generar tareas» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos que llegan a través de una dirección de grupo, como Google Groups, aparecen bajo el nombre de quien los ha escrito y nunca cancelan tu suscripción al grupo. Si el remitente no tiene una opción para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con correos de remitentes desconocidos que parecen spam. Cada uno incluye **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que normalmente el spam aparece antes de que llegues a verlo. El spam nuevo se añade a la misma tarea mientras siga abierta.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda que ese remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en vez de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como una conversación si has escrito en ese hilo. Los correos que llegan a través de una dirección de grupo, como Google Groups, cuentan como mensajes de quien los ha escrito, nunca del grupo.

No se volverá a preguntar por un remitente que hayas marcado como **No es spam** en ese buzón. Si vuelve a llegar a ese buzón un mensaje de un remitente que marcaste como spam, desde la tarea o en tu buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** seleccionado. Basta con confirmarlo con un toque.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Los mensajes que llegan a través de un grupo o una lista de correo se comprueban desde cero cada vez. Los correos que tú mismo has movido a spam también ayudan a detectar mensajes similares.

Nada cambia hasta que lo confirmas en la tarea o dices que sí en [Hablar](talk-live.md). Toca un remitente para leer primero el correo: seguirá como no leído y nada cambiará. Puedes leer un newsletter mientras se cargan sus imágenes. En Limpieza de spam no se cargan sus imágenes de Internet, así que el remitente no puede saber que lo has abierto.

No se volverá a preguntar por los remitentes sobre los que ya hayas decidido. Si un día no llegan newsletters o spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indica que ha terminado y muestra **Marcar como hecho**.

**Resumen diario** selecciona una vez al día los pocos artículos de newsletters que merecen la pena y los reúne en una tarea. Cada uno explica en una línea por qué te interesa. Tócalo para leer el correo o pulsa **Abrir en tu correo**. Solo incluye newsletters, nunca correos de personas, recibos o remitentes de los que te hayas dado de baja, ni mensajes que ya hayas leído. Si nada destaca, no se crea ninguna tarea.

Aprende qué te interesa a partir de lo que abres, marcas con una estrella o archivas sin leer, y de **Más como esto** y **Menos como esto** en cada selección. Los temas que elige aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Elimina un tema con × o añade los tuyos. Los temas con línea discontinua los ha aprendido la propia rutina. Un resumen nuevo sustituye al que esté abierto y nunca envía notificaciones.

Solo lee el remitente, el asunto y el principio de cada newsletter nuevo, y hace a tu IA una pregunta breve sobre ellos, con un límite diario para reducir el coste. **Cambiar cuándo** permite ajustar la hora. Si cambias las instrucciones, se ejecuta como cualquier rutina y sigue lo que le hayas indicado.

**Cumpleaños** crea una tarea por cada persona cercana que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve redactado en el medio por el que sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando tú lo envías. Si nadie cumple años ese día, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se consultan cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autoalojada y de un campo de fecha llamado Birthday en la ficha de una persona de Graph. Si ninguno contiene todavía una fecha de cumpleaños, el resultado muestra **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te mostrará cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellidos. Si más de una persona tiene el mismo nombre, se omite y se incluye en la lista.

Solo se guardan al pulsar **Guardar**, en la página de cada persona: el cumpleaños y la foto de perfil de Facebook, si aún no tiene ninguna. El cumpleaños o la foto que añadas ahí se mantienen, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta: puedes hacerlo con **Importar de nuevo** en la tarea. Tienes que haber iniciado sesión en Facebook desde el navegador. Si no, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión. Cuando lo hayas hecho, leerá la página automáticamente. The Machine nunca inicia sesión por ti.

También se cuentan las amistades que no están en tu Graph, junto con algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de pulsar Guardar: cada una con su nombre y cumpleaños, sin compartirlas nunca con un Fleet de trabajo. Se omite a quien ya tenga ese nombre en tu Graph y a cualquier persona que hayas eliminado de forma permanente. Los recordatorios de cumpleaños siguen limitándose a las personas a las que escribes.

Al pulsar **Deshacer** en la tarea, se eliminan exactamente esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** lee una vez al mes los recibos, facturas y avisos de renovación, y reúne tus suscripciones en una sola tarea. Muestra cuánto cuesta cada una, cuándo se cobrará de nuevo y una marca si se acaba una prueba o sube el precio. Solo incluye las que puede identificar con seguridad. Si no encuentra ninguna, no crea una tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por una suscripción que mantengas, salvo que cambie el precio. **Cancelar** te lleva a la página de cancelación o crea un borrador para pedir la baja. Solo se envía cuando tú lo envías. Entre una ejecución y otra, comprueba el estado cada día y crea una tarea si una prueba o renovación se cobra en los próximos 7 días.

Para completar la acción en la página del proveedor, por ejemplo, pasar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace desde su navegador y te pedirá confirmación para cualquier cosa que vaya más allá de lo que has pedido (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo si hay un motivo real. En la tarjeta, elige a quién incluir en una lista breve de personas con las que intercambias mensajes desde tu cuenta personal durante varios meses, o pulsa **Alguien más** para buscar por nombre o dirección a cualquiera de las demás personas de tu Graph. Pulsa Intro para añadir el primer resultado y Esc para cerrar. Los contactos del trabajo y los compañeros no aparecen. Elimina a alguien con ×.

Solo recibirás un recordatorio si hace mucho más tiempo de lo habitual que no habláis y hay algo concreto que decir: novedades que haya compartido, también en el resumen de su página, una promesa pendiente o un mensaje al que nunca respondiste.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a comprobar justo después de ese día con sus mensajes más recientes. Se crea una tarea con el motivo y un mensaje breve redactado en el medio por el que sueles hablar con esa persona, en su idioma. Solo se envía cuando tú lo envías. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana y uno por persona al mes. No envía ninguno a alguien con quien hayas hablado hace poco. **No hace falta** en un recordatorio hace que espere más tiempo antes de volver a preguntarte por esa persona. La espera aumenta cada vez.

Nunca envía notificaciones y siempre se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en asuntos de trabajo (lo que ha llegado a tus cuentas de trabajo o una promesa o un dato sobre el trabajo) y, si existe, redacta el mensaje en una conversación ajena al trabajo.

**Hallazgos de segunda mano** busca anuncios en una web de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca allí con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que tienes que volver a añadirla para buscar otra cosa.

Cada 3 horas abre la búsqueda en el navegador de The Machine y busca anuncios que no haya visto. Primero comprueba el precio, la distancia y las palabras que has excluido, con código sencillo.

Abre cada anuncio nuevo que cumpla los criterios. Después, tu IA evalúa su estado a partir de la foto y la descripción, y al vendedor a partir de sus reseñas, valoración y antigüedad de la cuenta. Los anuncios interesantes aparecen en una sola tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca uno para abrirlo en el navegador de The Machine.

Mientras la tarea esté abierta, los hallazgos nuevos se añaden al principio, aumenta el total y recibes otra notificación, porque las buenas ofertas duran poco. Cuando la marcas como hecha, el siguiente hallazgo crea una tarea nueva. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina es prudente y económica: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios en cada ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA y una foto. En la primera ejecución comprueba los anuncios más recientes y marca los demás como vistos, para que las siguientes solo incluyan novedades.

Si la web te pide iniciar sesión, muestra una comprobación para robots o impide leer la página, una tarea te lo indicará y mostrará **Abrir** para verla en el navegador de The Machine. Inicia sesión o supera la comprobación tú mismo. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite introducir otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online que llegan a tu correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que se te está acabando, crea una tarea con el artículo, la tienda, el último precio y cuándo lo compraste por última vez.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo artículo y la misma cantidad, si The Machine puede verificar que es el correcto. Si no, abre la página del artículo. Revísalo y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita detectar al menos tres pedidos del mismo artículo a intervalos regulares. Por eso, una compra puntual o un intervalo inusual no genera ninguna tarea. De momento, solo lee tiendas que usan Shopify. Tu IA solo lee los correos nuevos de pedidos de esas tiendas y hace una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el artículo, se cierra la tarea abierta.

**Atar cabos** lee una junto a otra tus conversaciones recientes una vez a la semana y busca asuntos de trabajo que solo se aprecian al conectar conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otra conversación incluye la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una cita los mensajes que conecta e incluye un borrador o un plan listo para usar. Nunca mezcla Trabajo y Personal. Si la relación es poco clara, la fecha ya ha pasado o una tarea ya abarca el asunto, no crea ninguna. Tampoco vuelve a conectar conversaciones que ya haya relacionado. Si en una semana no encuentra nada claro, muestra **Nada nuevo**.

Lee cada conversación una vez y vuelve a leerla solo cuando llega un mensaje nuevo, así que una semana supone unas pocas preguntas breves a tu IA. **Ejecutar ahora** la ejecuta enseguida. **Pruébalo** en **Editar** muestra lo que crearía, sin crear tareas.

**¿Qué cambió?** compara cada semana los mensajes nuevos con los anteriores, en tu correo y tus chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y otros), también entre ellos: un mensaje de WhatsApp puede cambiar el sentido de lo que se dijo en un correo hace meses. Nunca compara Trabajo con Personal. Todavía no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se ha activado.

Una función que hayas publicado podría despejar las dudas de un comprador, una recomendación podría encajar con una necesidad nueva o una decisión que explicaste podría basarse en una suposición que ya no se cumple.

Una tarea explica claramente qué ha cambiado y con qué lo compara. Por ejemplo: «Acme ahora dice que la exportación ya está disponible; en su correo de marzo decía que faltaba» o «tu mensaje de WhatsApp de marzo». Incluye los dos mensajes y un borrador o una comparación.

No se envía nada automáticamente. Los mensajes de seguimiento, los aniversarios, los newsletters y las noticias que no reflejan ningún cambio no generan tareas. **No hace falta** descarta esa conversación anterior, aunque llegue otra actualización. Comprueba una muestra y crea como máximo cuatro tareas a la semana, así que puede pasar por alto alguna coincidencia. **Detener** pone fin a las comprobaciones.

**Descubrimientos** busca en Internet una vez a la semana cosas que podrían cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Se basa en tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es habitual que no encuentre nada; en ese caso, no crea ninguna tarea.

Busca por separado en Trabajo y Personal. Cada hallazgo es una tarea discreta en su área, con una breve explicación y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni vuelve a mostrarte una página. Si pulsas **No hace falta** e indicas un motivo, la búsqueda se ajusta, y dos hallazgos sobre un mismo tema bastan para detenerla. **Hazlo** en un hallazgo solo lee y prepara un borrador. Para registrarte o enviar algo, necesitará tu visto bueno.

Las búsquedas solo envían palabras en inglés sencillo, palabras de los temas de tu resumen y este año o el que viene, como «small software firm innovation grant». Omite todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Cambiar las palabras ajusta lo que busca, pero la rutina sigue usando su propio código y las palabras nunca cambian lo que puede enviar una búsqueda.

Las búsquedas se hacen con el buscador web que ya tenga tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras una rutina de plantilla conserve las instrucciones de la plantilla, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero enumera en código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno; Mantenerse en contacto solo pregunta por una o dos personas que ha seleccionado). Si cambias las instrucciones, se ejecuta como cualquier rutina y sigue las que le hayas dado.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción por correo. Si editas Cumpleaños, muestra el resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla** en **Editar** restaura sus instrucciones.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y deja el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Una ejecución que termina sin resultado cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían ni responden mensajes, publican ni cambian nada. Abren páginas que han encontrado en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos, nunca una dirección creada para transportar lo que han leído. Solo una plantilla cambia el correo, y solo cuando lo confirmas en su tarea.

Si la rutina termina con una publicación o un mensaje, hace todo lo anterior y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, lo recibes como tarea para aprobarlo. La prueba solo lo muestra.

Su nombre indica de qué trata y adónde va. **De tu rutina**, debajo del nombre, abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara el contenido, pero no lo publica. Puedes publicarlo desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea se crea en el área de la cuenta desde la que se enviará, por ejemplo, Trabajo para la cuenta de X de tu empresa, así que nunca te pedirá que la cambies de área.

Una rutina puede usar tus [habilidades](skills.md) activadas, según lo que haga: solo consulta completas las que sean pertinentes. El resultado las indica en **Usadas:**. Una habilidad nunca hace que la rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Los resultados largos se pliegan para mostrar una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución conoce el último resultado, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir una receta para automatizar la lectura que siempre es igual, como qué correos o cambios de GitHub debe revisar. Las siguientes ejecuciones consultan primero esa receta, escrita en código sencillo, y la IA solo selecciona lo importante y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina vuelve a leer por su cuenta y la corrige. La receta aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin actividad

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta la más reciente, una vez. Cada fecha se procesa una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, como cualquier tarea en segundo plano. **Ejecutar ahora** la ejecuta enseguida, antes que las ejecuciones programadas. Cuando esté lista, el resultado aparece en la tarjeta. Si una ejecución se bloquea o no puede iniciarse ese día, aparece como fallida y la siguiente lo vuelve a intentar.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** cambia su nombre y lo que hace. La frecuencia y los resultados que ya tenga se mantienen. **Cambiar cuándo** permite indicar otra frecuencia con tus propias palabras, como «cada día entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas instrucciones y muestra el resultado. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas pausadas aparecen en **En pausa**, debajo de tus rutinas. Las ejecuciones que se hayan perdido durante la pausa no se hacen después. **Detener** elimina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Cuando pulsas **Pedir cambios** en la tarea de una rutina o escribes en su chat, y la nota sirve para todas las ejecuciones, como «no uses nunca emojis», la tarea ofrece **Cambiar también la rutina**, en la propia tarea y en el chat, debajo de la respuesta. Muestra qué cambiaría en las instrucciones de la rutina, y esta solo cambia cuando pulsas **Cambiarla**. **Dejarla así** la mantiene igual. Si solo corriges el borrador, no aparece esta opción.

## Avanzado: pasos de script

No hace falta escribir scripts: describe con tus propias palabras qué debe hacer una rutina y tu Machine se encargará del resto.

Si tienes experiencia, una rutina también puede ejecutar comandos tuyos en tu Machine. Selecciona **Avanzado: pasos de script** en el menú ⋯. **Editar** muestra los pasos solo cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando, en su carpeta (la carpeta personal si no indicas otra), durante el tiempo máximo que especifiques en segundos. El resultado del comando se pasa a la rutina. Si no hay instrucciones, el resultado del comando es el resultado de la rutina.

Si dos ejecuciones fallan por el mismo motivo, tu Machine comprueba si hay una habilidad desactivada, falta un comando o una carpeta, no se puede acceder a ellos o falta una página de búsqueda. Si es así, te lo indica una vez y espera. Abre la rutina para solucionar el problema. Las ejecuciones automáticas se reanudan cuando vuelve a funcionar la configuración. Si habías pausado la rutina, seguirá en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen una rutina en pausa. **Pruébalo** no cuenta para los dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, el resultado de la rutina muestra **No funcionó** y lo que indicó la comprobación. Si falla un comando de Consultar datos, muestra lo mismo.

Cada comando debe ir en una línea y se ejecuta sin un shell: no se pueden usar tuberías ni variables. Los pasos de script son tuyos y solo se configuran en el panel. Las pruebas y **Pruébalo** también ejecutan Consultar datos y lo indican, pero no envían ni guardan nada. Una rutina nunca envía nada, así que los pasos de script solo deberían leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee, pero nunca los cambia, y ofrece los que encajan como rutinas en **Sugerido**. Cada uno se ha ejecutado una vez, así que puedes ver un resultado real.

Conserva las correcciones que hiciste al trabajo y omite lo que haya enviado o publicado. Si un trabajo ejecutaba un script o leía datos recopilados por un trabajo con script, los incorpora como pasos de Consultar datos. **Añadir** lo convierte en una rutina. **No, gracias** hace que no vuelva a preguntarte por ese trabajo. Si un trabajo te recordaba que tenías que hacer algo, aparece en Tareas una propuesta de tarea periódica.

Antes de añadir una sugerencia, **Editar** y **Cambiar cuándo**, en su menú ⋯, permiten modificarla como cualquier rutina. **Ejecutar de nuevo** la ejecuta ahora con las instrucciones actuales para obtener resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el nuevo resultado sustituye al anterior.

Si el chat de una tarea creó antes un trabajo de este tipo, también aparece en **Sugerido**, con un enlace a esa tarea. Al pulsar **Añadir**, se desactiva el trabajo anterior en el mismo paso para que no se ejecute dos veces.

Puede haber hasta tres sugerencias más a la vez. Tras una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo lo desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja los dos en marcha.

## A partir de lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los casos de soporte abiertos» cada lunes;
- un correo que envías con cierta frecuencia, como un informe semanal a tu equipo;
- newsletters y correos de novedades que llegan todas las semanas;
- un canal de Slack concurrido donde otras personas escriben cada semana;
- correos que reenvías uno a uno a la misma persona, como los del colegio y las actividades de tus hijos a tu pareja: un resumen semanal le evitaría recibirlos reenviados;
- la misma solicitud a la que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia explica qué ha detectado, por ejemplo, «Pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas», y ya se ha ejecutado una vez para que veas un resultado real. Piensa en un resumen del equipo, una reunión informativa antes de una llamada semanal, un resumen de soporte o desarrollo, un seguimiento de tus cifras o un resumen de los newsletters que recibes.

Solo sugiere cosas específicas para ti y claramente útiles: un resumen de noticias solo sobre tus propios newsletters, nunca uno genérico. Si nada encaja, no aparece ninguna sugerencia.

Busca como máximo una vez al día y ofrece como máximo una sugerencia nueva a la semana, sin notificaciones. **No, gracias** hace que esa sugerencia no vuelva a aparecer. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si marcas una tarea como hecha con cierta frecuencia, se ofrece como tarea periódica.

## Rutinas y tareas periódicas

Depende de quién haga el trabajo cada vez. Si lo haces tú, una [tarea periódica](recurring.md) vuelve a aparecer. Si lo hace tu Machine, es una rutina, incluso si sigues aprobando lo que redacta. Si la pides en un chat, elegirá la opción adecuada. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades llevan tiempo sin avanzar».

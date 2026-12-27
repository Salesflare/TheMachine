---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace sola, con una frecuencia determinada, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 43aa386c76410362
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y di en una sola línea qué debe hacer y cuándo: «cada lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, haz una lista de los correos a los que todavía tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora es la del reloj de tu Machine. La primera ejecución le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de conservar la rutina. No se envía ni se guarda nada. Después, **Añadir** la deja activa con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la elimina.

## Pedir una rutina en un chat

En el chat de una tarea, en tu chat con The Machine o en [Hablar](talk-live.md), solo tienes que pedirlo: «¿podemos repetir esto cada semana?», «no pierdas de vista esto», «hazlo cada primer lunes hasta el 15 de junio». Se activa enseguida, sin prueba, y el chat muestra su nombre, su frecuencia y la próxima ejecución, con **Abrir** y **Cambiar**.

Si la pides para una tarea, se basa en ella: cada ejecución lee el resultado de esa tarea y a quién has escrito ya, para que nadie reciba el mismo mensaje dos veces. La tarea muestra «Se repite cada miércoles», también cuando ya está hecha. Tócala para abrir la rutina.

Si una ejecución tiene mensajes que redactar, hasta tres se reúnen en una tarea para que los leas y los **Enviar**. No se envía nada automáticamente. Si el resultado no incluye ningún mensaje, recibes una notificación. Si no encuentra nada nuevo, no avisa.

Pregúntale por las rutinas de la misma manera: «¿qué haces por mí cada semana?», «ponlo a las 9», «páusala», «ejecútala ahora», «deja de repetirlo». Cuando una respuesta dice que algo está programado, lo está: The Machine comprueba la respuesta con tus rutinas antes de que la veas.

## Cuando ocurre algo

Una rutina también puede ejecutarse al recibir un mensaje. Empieza con «cada vez que», indica qué ocurre, añade una coma y di qué debe hacer: «cada vez que un cliente informe de un error, busca informes existentes en GitHub y prepara un seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: muestra qué mensajes de los últimos 14 días la habrían activado, pero no ejecuta nada. Si tienes muchos mensajes, comprueba los últimos cientos y te indica hasta qué fecha llega. Si tus mensajes empiezan más tarde, como en un buzón que acabas de conectar, te indica cuándo empiezan. **Probar con el historial**, en su tarjeta, vuelve a hacer la prueba. En lugar de una frecuencia, la tarjeta indica **Cuándo** y qué ocurre.

**Pruébala con el más reciente.** la ejecuta de verdad con el mensaje más reciente que encontró y muestra el resultado, lo que leyó y lo que dejó fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta forma, selecciónala con **Ejecutar cuando…** en Aprendizaje > Habilidades. La tarjeta indica el nombre de la habilidad.

La rutina consulta el correo y los chats, salvo que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para limitar lo que vigila. Indica una empresa, Trabajo o Personal para limitarla a ese ámbito.

Solo consulta los mensajes que llegan después de añadir o reanudar la rutina. Nunca se ejecuta con el historial importado, lo que llega al conectar una cuenta nueva por primera vez, tus propios mensajes ni nada creado por The Machine, como un borrador de una rutina.

Cada ejecución se limita al ámbito de los mensajes que la activaron: solo lee los mensajes de ese ámbito y solo usa lo que The Machine ha aprendido allí. Sus borradores aparecen en una tarea, como los de cualquier otra rutina.

Primero se aplican comprobaciones sencillas: el tipo de mensaje, quién lo envió y su ámbito. Solo cuando tus indicaciones requieren interpretar algo, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos por lotes y con un límite diario para reducir el coste.

Los mensajes de una misma conversación inician una sola ejecución, y una conversación que ya haya iniciado una no puede iniciar otra durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, se tienen en cuenta los hilos. Una respuesta nueva de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, y el modelo pequeño la lee.

Si una ejecución sigue pendiente, incorpora los mensajes nuevos de su conversación. Si llegan mensajes de varias conversaciones a la vez, cada una inicia su propia ejecución, de una en una.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otro número. En **Cambiar cuándo**, puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica En pausa por hoy y cuenta los mensajes que ha dejado fuera. Si aumentas el límite, se reanuda enseguida.

Aunque elijas Sin límite, se aplican el límite diario de mensajes que puede comprobar el modelo pequeño, el presupuesto de uso y el presupuesto diario de uso de cada rutina. Cuando se agota el de una rutina, se pausa hasta mañana.

**Cambiar cuándo** alterna entre una frecuencia y las indicaciones que empiezan por «cada vez que…». **Pausar** hace que deje de buscar. Al pulsar **Reanudar**, empieza con los mensajes que lleguen a partir de ese momento.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina lista para usar. Se ejecuta enseguida y luego cada mañana a las 7:30. Limpieza de spam se ejecuta cada hora; Hallazgos de segunda mano, cada 3 horas; Atar cabos, ¿Qué cambió? y Descubrimientos, una vez a la semana; y Suscripciones y pruebas, una vez al mes. Su tarjeta muestra las indicaciones, como cualquier rutina. **Editar** permite cambiarlas o cambiar el nombre.

Si tienes GitHub o Stripe conectado, la lista empieza con un ejemplo de rutina que se ejecuta cuando ocurre algo:

- «Cada vez que falle una comprobación en main en GitHub, dime qué ha fallado y por qué»
- «Cada vez que falle un pago de Stripe, redacta un correo amable para el cliente»

**Añadir** primero muestra la prueba con el historial. Si pulsas **Añadir** ahí, se conserva la rutina. Lo que te cuenta aparece en la tarjeta y en una notificación; los borradores aparecen en una tarea. El ejemplo desaparece cuando una rutina tuya se ejecuta con ese servicio.

Si recibes muchas newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea sobre tus tareas con el número recibido y lo que haría la rutina, y las opciones **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma manera si has movido a spam 5 correos o más a mano en una semana. **Activar** la añade igual que **Añadir** aquí. Si eliges **No, gracias**, no volverá a ofrecerse. Tampoco se vuelve a ofrecer una plantilla que ya tenías.

**Limpieza de newsletters** crea una tarea por ámbito (trabajo y personal) con las newsletters del último día. Cada una incluye las opciones **Mantener** o **Darse de baja**. Para darte de baja, usa el enlace de un solo clic de la lista o, si el envío está activado, envía un correo de baja desde tu dirección. Si no, The Machine lo hace desde la página de la lista en su propio navegador. Si hace falta iniciar sesión, resolver un captcha o elegir opciones, te lo indica en la fila y muestra **Abrir página de baja**.

Si solo quieres que una lista no genere tareas y mantener sus correos, di «No hace falta crear una tarea por nada de esta lista» en el chat de una de ellas.

Se excluyen los recibos, pedidos y avisos de pago. Los correos que llegan a través de una dirección de grupo, como Google Groups, aparecen bajo el nombre de quien los escribió y nunca te dan de baja del grupo. Si el remitente no tiene una opción propia para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por ámbito con los correos de remitentes desconocidos que parecen spam. Cada uno incluye las opciones **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que normalmente el spam ya está ahí antes de que lo veas. Si la tarea sigue abierta, los nuevos mensajes de spam se añaden a ella.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda que el remitente es spam. Si no tienes ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como conversación si has escrito en ese hilo. Los correos que llegan a través de una dirección de grupo, como Google Groups, cuentan bajo el nombre de quien los escribió, no bajo el del grupo.

No volverá a preguntarte por un remitente al que hayas marcado como **No es spam** en ese buzón. Si un remitente que marcaste como spam, en la tarea o en tu buzón, vuelve a escribirte, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Basta con tocarlo una vez para confirmarlo.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Cada vez se vuelven a revisar los correos de grupos o listas de correo. Los mensajes que tú mismo has movido a spam también ayudan a detectar correos parecidos.

No cambia nada hasta que lo confirmes en la tarea o respondas que sí en [Hablar](talk-live.md). Toca un remitente para leer el correo primero: seguirá como no leído y no cambiará nada. Puedes leer una newsletter mientras se cargan sus imágenes. Desde Limpieza de spam, sus imágenes web no se cargan para que el remitente no sepa que la has abierto.

No volverá a preguntarte por los remitentes sobre los que ya hayas decidido. Si un día no hay newsletters ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indica que ha terminado y muestra **Marcar como hecho**.

**Resumen diario** selecciona, una vez al día y en una sola tarea, unas pocas newsletters que merecen la pena. Cada una incluye una frase que explica por qué te interesa. Tócala para leer el correo o usa **Abrir en tu correo**. Solo incluye newsletters, nunca correos de personas, recibos o remitentes de los que te hayas dado de baja, y nunca correos que ya hayas leído. Si no hay nada que destaque, no se crea ninguna tarea.

Aprende qué te interesa a partir de lo que abres, marcas con una estrella o archivas sin leer, y de las opciones **Más como esto** y **Menos como esto** de cada selección. Los temas que selecciona aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Toca × para quitar un tema o añade uno propio. Los temas con línea discontinua los ha aprendido por su cuenta. Cada resumen nuevo sustituye al que esté abierto y nunca envía una notificación.

Solo lee el remitente, el asunto y el principio de cada newsletter nueva, y hace a tu IA una pregunta breve sobre ellas, con un límite diario para reducir el coste. **Cambiar cuándo** permite ajustar la hora. Cuando cambias las indicaciones, la rutina se ejecuta con ellas como cualquier otra.

**Cumpleaños** crea una tarea por cada persona cercana que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Para cada una, redacta un saludo breve en el lugar donde sueles hablar con ella, como su chat de WhatsApp o el hilo de correo, en su idioma. Solo se envía cuando tú lo haces. Si nadie cumple años, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se consulta cada mañana aunque no esté sincronizado, y el calendario Cumpleaños de Outlook), tus contactos de Google en una Machine alojada por ti y un campo de fecha llamado Cumpleaños en una persona de Graph. Si todavía no hay ningún cumpleaños, el resultado muestra **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activada, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y la fecha de cumpleaños de cada amistad. Indica cuántos encontró y quién coincide con personas de tu Graph por el nombre y los apellidos. Si varias personas tienen el mismo nombre, las omite y las incluye en una lista.

Solo se guardan al pulsar **Guardar**, en la página de cada persona: su fecha de cumpleaños y su foto de perfil de Facebook si todavía no tiene foto. La fecha de cumpleaños o la foto que añadas se mantienen, y nunca se reemplaza una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta: para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Cuando hayas iniciado sesión, la página se lee automáticamente. The Machine nunca inicia sesión por ti.

También se cuentan las amistades que no están en tu Graph, y se muestran algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de guardar: con el nombre y la fecha de cumpleaños, pero nunca se comparten con un Fleet de trabajo. Se omite cualquier persona que ya tenga alguien en tu Graph o que alguien haya eliminado de forma permanente. Los recordatorios de cumpleaños solo se envían para las personas a las que escribes.

Al pulsar **Deshacer** en la tarea, se eliminan exactamente esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** lee tus recibos, facturas y avisos de renovación una vez al mes y reúne tus suscripciones en una tarea. Muestra cuánto cuesta cada una, cuándo se cobrará la próxima vez y avisa si termina un periodo de prueba o sube el precio. Solo aparecen las que ha podido identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por las que mantengas, salvo que cambie el precio. **Cancelar** muestra la página para cancelar o prepara un borrador para pedir la cancelación, que solo se envía cuando tú lo haces. Entre una ejecución y otra, comprueba cada día y crea una tarea si un periodo de prueba o una renovación se cobrará en los próximos 7 días.

Si quieres que haga algo en la página del servicio, como cambiarte a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y cualquier acción que vaya más allá de lo que has pedido espera a que la confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo si hay un motivo real. En su tarjeta, elige a quién incluir en una lista breve de personas con las que intercambias mensajes durante meses. También puedes tocar **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Al pulsar Intro, se añade el primer resultado; Esc cierra la búsqueda. Los contactos y compañeros de trabajo no aparecen. Toca × para eliminar a alguien.

Solo te lo recuerda cuando hace mucho más de lo habitual que no hablas con esa persona y hay algo concreto que decir: una noticia que compartió, también la del resumen de su página, una promesa pendiente o un mensaje que nunca respondiste.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, vuelve a revisarla justo después de esa fecha, junto con los mensajes más recientes. Crea una tarea con el motivo y un mensaje breve redactado en el lugar donde sueles hablar con esa persona, en su idioma. Solo se envía cuando tú lo haces. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana y uno por persona al mes, y no envía ninguno a alguien con quien hayas hablado hace poco. Al elegir **No hace falta** en un recordatorio, esperará más antes de volver a recordártelo. Cada vez esperará más.

Nunca envía notificaciones y siempre se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en el trabajo (lo que haya llegado a tus cuentas de trabajo o una promesa o un dato laboral) y, si tienes una conversación fuera del trabajo, redacta el mensaje allí.

**Hallazgos de segunda mano** vigila una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz una búsqueda con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin anuncios “para piezas”». Cada búsqueda es una rutina independiente, así que tendrás que añadirla de nuevo para otra búsqueda.

Cada 3 horas, abre la búsqueda en el navegador propio de The Machine y busca anuncios que no haya visto. Primero comprueba el precio, la distancia y las palabras que has excluido mediante código sencillo.

Abre cada anuncio nuevo que cumpla los filtros para que tu IA valore el estado del producto a partir de la foto y la descripción, y al vendedor a partir de sus reseñas, valoración y antigüedad de la cuenta. Los anuncios que parezcan interesantes se reúnen en una tarea, cada uno con su foto, título, precio y una valoración breve. Toca un anuncio para abrirlo en el navegador de The Machine.

Mientras la tarea esté abierta, los nuevos hallazgos se añaden al principio, aumenta el número y recibes otra notificación, porque las buenas ofertas vuelan. Cuando la marques como hecha, el siguiente hallazgo inicia una tarea nueva. Si una ejecución no encuentra nada interesante, no cambia nada.

La búsqueda es comedida y económica: lee los resultados una vez por ejecución, abre como máximo 6 anuncios por ejecución y hace una pausa entre ellos. Comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA con una foto. En la primera ejecución comprueba los anuncios más recientes y marca el resto como vistos. Así, las siguientes ejecuciones solo incluyen anuncios nuevos.

Si el sitio te pide que inicies sesión, muestra una comprobación de robot o bloquea la lectura, una tarea te lo indica y muestra **Abrir** para que veas la página en el navegador de The Machine. Inicia sesión o resuelve la comprobación por tu cuenta. En la siguiente ejecución, vuelve a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con vendedores, puja ni compra nada.

**Cambiar búsqueda**, en la tarjeta de la rutina, permite cambiar la dirección o los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online que recibes por correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando parece que ha llegado el momento de volver a comprar algo, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y cantidad, si The Machine puede confirmar que ha encontrado el producto correcto. Si no, abre la página del producto. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo producto a intervalos regulares. Si solo lo has comprado una vez o hay un intervalo poco habitual, no crea ninguna tarea. Por ahora, lee tiendas que usan Shopify. Tu IA solo lee los nuevos correos de pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el producto, se cierra la tarea abierta.

**Atar cabos** lee tus conversaciones recientes una al lado de la otra una vez a la semana y busca tareas que solo se hacen visibles al relacionar conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otra conversación contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una cita los mensajes que relaciona e incluye un borrador o un plan. Nunca mezcla Trabajo y Personal. Si la relación es débil, la fecha ya ha pasado o una tarea ya cubre el tema, no crea ninguna. Tampoco vuelve a relacionar conversaciones que ya haya unido. Si no encuentra nada claro durante la semana, muestra **Nada nuevo**.

Lee cada conversación una vez y solo vuelve a leerla si llega un mensaje nuevo. Así, cada semana solo hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** la inicia enseguida. **Pruébalo**, en **Editar**, muestra lo que crearía sin crear tareas.

**¿Qué cambió?** compara cada semana los mensajes nuevos con los anteriores, tanto en el correo como en los chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y otros), y también entre servicios. Por ejemplo, un mensaje de WhatsApp puede cambiar el sentido de lo que decía un correo de hace meses. Nunca compara Trabajo con Personal. Todavía no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se ha activado.

Una función que has publicado podría quitar las dudas de un posible cliente, una recomendación podría responder a una necesidad nueva o una decisión que explicaste podría basarse en una suposición que ya no es válida.

La tarea explica claramente qué ha cambiado y con qué lo compara, por ejemplo, «Acme ahora dice que la exportación está disponible; en su correo de marzo decía que faltaba» o «tu mensaje de WhatsApp de marzo». Incluye ambos mensajes y un borrador o una comparación.

No se envía nada automáticamente. Los mensajes de seguimiento, los aniversarios, las newsletters y las noticias que no suponen un cambio no crean tareas. Si eliges **No hace falta**, descarta esa conversación anterior, aunque llegue otra actualización. Comprueba una muestra y crea como máximo cuatro tareas a la semana, así que puede que no detecte algún cambio. **Detener** cancela las comprobaciones.

**Descubrimientos** busca en la web una vez a la semana cosas que podrían cambiar lo que haces: una subvención o una fecha límite que encaje con tu trabajo, una normativa que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Se basa en tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es habitual que no encuentre nada. En ese caso, no se crea ninguna tarea.

Consulta Trabajo y Personal por separado. Cada hallazgo aparece como una tarea discreta en el ámbito correspondiente, con una explicación breve y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. Si eliges **No hace falta** y das un motivo, la rutina lo tiene en cuenta. Si descartas dos hallazgos del mismo tema, deja de mostrarlos. **Hazlo** en un hallazgo solo permite leer y redactar. Registrarse o enviar algo requiere tu visto bueno.

Las búsquedas solo envían palabras en inglés corriente, palabras de los temas de tu resumen y el año actual o el siguiente. Por ejemplo, «small software firm innovation grant». Se excluye cualquier otra palabra: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las palabras, influirán en lo que busca, pero seguirá funcionando con su propio código y esas palabras nunca cambiarán lo que puede enviar una búsqueda.

Las búsquedas se hacen con el buscador web que ya tenga tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras la rutina de una plantilla conserve las indicaciones de la plantilla, funciona con su propio código, sin usar tu plan de IA. Por ejemplo, Limpieza de spam primero muestra mediante código los mensajes nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno. Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado. Si cambias las indicaciones, la rutina se ejecuta con ellas como cualquier otra.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea, con una opción para cada correo. Si editas Cumpleaños, el resultado incluirá como máximo un borrador, no una tarea por persona. **Volver a la plantilla**, en **Editar**, restaura las indicaciones originales.

## Qué hace una rutina

A la hora programada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y publica el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas que hayan encontrado en lo que leen o en una búsqueda, direcciones de páginas normales y sitios conocidos. Nunca abren una dirección inventada para transmitir lo que han leído. Solo una plantilla puede cambiar el correo, y únicamente lo que confirmes en su tarea.

Si una rutina debe acabar con una publicación o un mensaje, hace todo hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, el borrador aparece en una tarea para que lo apruebes. La prueba solo lo muestra.

El nombre indica de qué trata y dónde se publica. Al pulsar **De tu rutina**, debajo del nombre, se abre la rutina. El botón indica el paso, por ejemplo, **Preparar publicación**: prepara la publicación, pero no publica nada. Publícala desde el resultado. Si The Machine no puede publicarla por ti, el botón del resultado abre la página donde puedes hacerlo.

La tarea se crea en el ámbito de la cuenta desde la que se publicará, como Trabajo para la cuenta de X de tu empresa, así que nunca te pide que la cambies de ámbito.

Una ejecución puede seguir tus [habilidades](skills.md) activadas que encajen con lo que hace la rutina. Solo lee por completo las que sean pertinentes. El resultado las indica en **Usadas:**. Una habilidad nunca hace que una rutina envíe mensajes ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias, si las hay. Los resultados largos se muestran primero como una vista previa breve. **Mostrar más**, o tocar el resultado, permite abrirlo.

Cada ejecución conoce el resultado anterior, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución satisfactoria, tu Machine puede crear una receta para consultar de la misma forma cada vez, por ejemplo, qué correos o cambios de GitHub debe revisar. En las siguientes ejecuciones, primero los lee mediante código sencillo. Después, la IA selecciona lo importante y lo redacta usando menos tokens. La receta solo lee. Si deja de funcionar, la ejecución continúa por su cuenta y la corrige. Aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin ejecución

Si tu Machine está apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta la más reciente, una vez. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

La rutina empieza a ejecutarse aproximadamente un minuto después de la hora programada. Si dos coinciden, se ejecutan de una en una. Todas esperan si el uso de tu plan de IA es bajo, como cualquier tarea en segundo plano.

En un ordenador pequeño con OpenClaw, una rutina puede esperar hasta media hora a que termine la comprobación de tus mensajes.

**Ejecutar ahora** la ejecuta enseguida, antes que las ejecuciones programadas. Cuando el resultado esté listo, aparece en la tarjeta. Si se bloquea o no puede empezar ese día, indica que no funcionó y vuelve a intentarlo en la siguiente ejecución.

Si se interrumpe una ejecución por un reinicio, una pérdida de conexión o un servicio de IA demasiado ocupado, tu Machine vuelve a intentarlo ese mismo día: al cabo de 1, 10, 30 y 120 minutos y, cuando haya espacio, al llegar al límite de tu plan de IA. La tarjeta indica cuándo. Sigue contando como la única ejecución de esa fecha, así que nunca recibes dos resultados. ¿No quieres esperar? Pulsa **Ejecutar ahora**.

Si sigue sin funcionar o ya ha terminado el día, la tarjeta indica el motivo. **Ejecutar ahora** vuelve a intentarlo una vez. En una rutina que se ejecuta cuando ocurre algo, el botón es **Ejecutar de nuevo**.

## Cambiar una rutina o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** cambia el nombre y lo que hace. La hora de ejecución y los resultados anteriores se mantienen. **Cambiar cuándo** permite indicar una nueva frecuencia con tus propias palabras, como «cada día entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar pulsando Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas indicaciones y muestra el resultado. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas en pausa aparecen en **En pausa**, debajo de tus rutinas. No se ejecuta nada de lo que se haya perdido durante la pausa. **Detener** elimina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las que están en pausa. Detén una para añadir otra.

Si en la tarea de una rutina eliges **Pedir cambios** o escribes en su chat algo que quieres aplicar a todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrece **Cambiar también la rutina**. La opción aparece en la tarea y en el chat, debajo de la respuesta. Muestra qué cambiará en las indicaciones de la rutina, que solo se actualizan al pulsar **Cambiarla**. **Dejarla así** mantiene la rutina como está. Si solo pides corregir ese borrador, no aparece ninguna opción.

## Avanzado: pasos de script

No hace falta escribir scripts: explica con tus propias palabras qué debe hacer una rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes ejecutar tus propios comandos en tu Machine. En el menú ⋯, elige **Avanzado: pasos de script**. **Editar** solo muestra los pasos cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando, en su carpeta (tu carpeta personal si no indicas ninguna), durante el tiempo máximo en segundos que hayas establecido. El resultado que muestra se entrega a la ejecución para que trabaje con él. Si no hay más indicaciones, el resultado que muestra es el resultado final.

Después de dos ejecuciones con el mismo fallo, tu Machine comprueba si hay una habilidad desactivada, un comando o una carpeta que falte o no sea accesible, o una página de búsqueda que haya desaparecido. Si encuentra algo, te lo indica una vez y espera. Abre la rutina para solucionarlo. Las ejecuciones automáticas se reanudan cuando vuelve a funcionar. Si habías pausado la rutina, seguirá en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no pausan una rutina. **Pruébalo** no cuenta para el límite de dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y el mensaje de la comprobación. Si falla un comando de Consultar datos, se muestra lo mismo.

Cada comando ocupa una línea y se ejecuta sin shell: no se admiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las pruebas y **Pruébalo** también ejecutan Consultar datos y lo indican. Aun así, no envían ni guardan nada. Las rutinas nunca envían nada, así que los pasos de script solo deberían leer.

## Desde tus tareas de OpenClaw

Si antes creaste tareas programadas en OpenClaw, tu Machine las lee (nunca las modifica) y ofrece como rutinas las que encajan, en **Sugerido**. Cada una se ejecutó una vez, así que puedes ver un resultado real.

Conserva las correcciones que hiciste a la tarea y excluye lo que envió o publicó. Si la tarea ejecutaba un script o leía datos recopilados por una tarea de script, los incluye como Consultar datos. **Añadir** la convierte en una rutina. **No, gracias** hace que no vuelva a preguntarte por esa tarea. Si una tarea te recordaba que hicieras algo, aparece en Tareas como una opción para crear una tarea periódica.

Antes de añadir una sugerencia, puedes cambiarla como cualquier rutina con **Editar** y **Cambiar cuándo**, en su menú ⋯. **Ejecutar de nuevo** la ejecuta con las indicaciones actuales para ver resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por cada toque y sustituye el resultado anterior por el nuevo.

Si el chat de una tarea creó antes una tarea de ese tipo por ti, también aparece en **Sugerido**, con un enlace a esa tarea. Al pulsar **Añadir**, se desactiva la tarea antigua en ese mismo momento para que no se ejecute dos veces.

Puede haber como máximo otras tres sugerencias pendientes a la vez. Después de una semana de ejecuciones satisfactorias, la rutina te pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo lo desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. Si pulsas **Mantener**, seguirán ejecutándose las dos.

## A partir de lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca lo siguiente:

- la misma petición tres veces seguidas o más, como «resume los tickets de asistencia pendientes» cada lunes;
- un correo que envíes con cierta frecuencia, como un informe semanal para tu equipo;
- newsletters y correos de novedades que llegan todas las semanas;
- un canal de Slack activo en el que otras personas escriben cada semana;
- correos que reenvías uno por uno a la misma persona, como correos del colegio y de actividades extraescolares a tu pareja: un resumen semanal evita que tengas que reenviarlos;
- la misma solicitud a la que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia explica qué ha detectado, como «Petición repetida 4 veces seguidas» o «Reenviaste 6 correos a Sam en 3 semanas». También se ha ejecutado una vez para que veas un resultado real. Puede servir para preparar un resumen del equipo, un informe antes de una llamada semanal, un resumen de asistencia o desarrollo, una revisión de tus cifras o un resumen de las newsletters que recibes.

Solo sugiere cosas específicas para ti y claramente útiles. Por ejemplo, un resumen de noticias solo incluirá tus propias newsletters, nunca uno genérico. Si nada encaja, no hay ninguna sugerencia.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva a la semana, sin enviar notificaciones. Si eliges **No, gracias**, no volverá a mostrar esa sugerencia. Los reenvíos y las respuestas se mantienen en la cuenta desde la que los enviaste, así que no se mezcla Trabajo con Personal. Todo se queda en tu Machine. Si cierras una tarea con frecuencia, aparece como una opción para crear una tarea periódica.

## Rutinas y tareas periódicas

Depende de quién haga el trabajo cada vez. Si lo haces tú, una [tarea periódica](recurring.md) vuelve a aparecer. Si lo hace tu Machine, es una rutina, aunque sigas aprobando lo que redacte. Si lo pides en un chat, elegirá la opción adecuada. Usa una tarea periódica para «pagar el alquiler el primero de cada mes» y una rutina para «cada viernes, dime qué oportunidades llevan tiempo sin avanzar».

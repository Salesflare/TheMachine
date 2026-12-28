---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta y con cierta frecuencia, como un resumen de los tratos abiertos cada lunes. Solo lee.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: e1300bc2603b37e8
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y di en una línea qué debe hacer y cuándo: «cada lunes a las 9, resume mis tratos abiertos» o «cada mañana entre semana, enumera los correos a los que aún tengo que responder». Después, **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. Usa la hora de tu Machine. La primera vez que se ejecuta, se le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa con la frecuencia indicada; **Cambiar** prueba otras palabras o un nombre nuevo, y **Cancelar** la descarta.

## Pedir una en un chat

En el chat de una tarea, en tu chat con The Machine o en [Hablar](talk-live.md), solo tienes que pedirlo: «¿podemos repetir esto cada semana?», «no le pierdas la pista» o «hazlo cada primer lunes hasta el 15 de junio». Se activa de inmediato, sin una prueba, y el chat muestra su nombre, su frecuencia y cuándo se ejecuta la próxima vez, junto con **Abrir** y **Cambiar**.

Si la pides desde una tarea, la rutina se basa en ella: cada vez que se ejecuta, lee el resultado de esa tarea y a quién ya escribiste, para no enviar el mismo mensaje dos veces. La tarea indica «Se repite cada miércoles», también cuando ya está hecha. Tócala para abrir la rutina.

Si una ejecución tiene mensajes que redactar, hasta tres se agrupan en una tarea, lista para que los leas y pulses **Enviar**. No se envía nada por su cuenta. Si el resultado no incluye un mensaje, recibes una notificación. Si no encuentra nada nuevo, no te avisa.

Pregúntale por ellas del mismo modo: «¿qué haces por mí cada semana?», «ponlo a las 9», «páusala», «ejecútala ahora» o «deja de repetirlo». Si una respuesta dice que algo está programado, lo está: antes de que la veas, The Machine comprueba la respuesta con tus rutinas.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», indica qué ocurre, añade una coma y di qué hacer: «cada vez que un cliente informe de un error, busca informes existentes en GitHub y prepara un mensaje de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: enumera los mensajes de los últimos 14 días que la habrían activado, sin ejecutar nada. Si tienes muchos mensajes, comprueba los últimos cientos e indica hasta qué fecha ha llegado. Si tus mensajes empiezan más tarde, como en un buzón recién conectado, indica desde cuándo. Puedes volver a hacerlo con **Probar con el historial** en la tarjeta. En vez de una frecuencia, la tarjeta muestra **Cuándo** y qué ocurre.

Al pulsar **Pruébala con el más reciente.**, la rutina se ejecuta de verdad con el mensaje más reciente que encontró y muestra el resultado, lo que leyó y lo que dejó fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de este modo, selecciónala en **Ejecutar cuando…**, dentro de Aprendizaje > Habilidades. La tarjeta indica el nombre de la habilidad.

Busca en el correo y los chats, a menos que indiques un servicio («en Slack», «por correo») o una reunión («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para limitar la búsqueda a esas personas. Indica una empresa, Trabajo o Personal para limitarla a esa área.

Solo busca en los mensajes que lleguen después de que añadas o reanudes la rutina. Nunca se ejecuta con el historial importado, lo que se importa al conectar una cuenta nueva, tus propios mensajes ni nada que haya creado The Machine, como el borrador de una rutina.

Cada ejecución se limita al área de los mensajes que la activaron: solo lee los mensajes de esa área y usa lo que The Machine haya aprendido allí. Sus borradores te esperan en una tarea, como los de cualquier rutina.

Primero se hacen comprobaciones sencillas: el tipo de mensaje, quién lo envió y a qué área pertenece. Solo cuando tus instrucciones requieren valorar algo, como «informa de un error», un modelo pequeño de IA lee los mensajes nuevos, por lotes y con un límite diario, para que el coste sea bajo.

Los mensajes de una conversación activan una sola ejecución, y una conversación que ya la haya activado no vuelve a hacerlo durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, cada hilo cuenta como una. Una respuesta nueva de un cliente en una conversación de Intercom cuenta como mensaje nuevo, y el modelo pequeño la lee.

Si una ejecución sigue pendiente, incluye los mensajes nuevos de su conversación. Si llegan mensajes de varias conversaciones a la vez, cada una activa su propia ejecución, una detrás de otra.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otro número. En **Cambiar cuándo**, puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica «En pausa por hoy» y cuenta los mensajes que ha dejado fuera. Si aumentas el límite, se reactiva de inmediato.

Aunque elijas Sin límite, se siguen aplicando el límite diario de mensajes que comprueba el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto diario de uso de cada rutina: cuando se agota, la rutina se pausa hasta el día siguiente.

**Cambiar cuándo** alterna entre una frecuencia y las instrucciones «cada vez que…». **Pausar** detiene la búsqueda. Al pulsar **Reanudar**, empieza con los mensajes que lleguen a partir de ese momento.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina lista para usar. Se ejecuta una vez de inmediato y, después, cada mañana a las 7:30. Limpieza de spam se ejecuta cada hora; Hallazgos de segunda mano, cada 3 horas; Atar cabos, ¿Qué cambió? y Descubrimientos, una vez a la semana; y Suscripciones y pruebas, una vez al mes. Su tarjeta muestra las instrucciones, como cualquier otra rutina, y **Editar** permite cambiarlas o modificar el nombre.

En una Machine nueva, puede que algunas ya estén activadas: Cumpleaños, Suscripciones y pruebas, y Descubrimientos. Cada una se activa por su cuenta cuando tiene algo que hacer: cuando encuentra un cumpleaños, cargos en correos antiguos o algo que buscar y una IA que pueda buscar en la web.

En su tarjeta se indica **The Machine la ha activado por ti**, y la primera tarea incluye **Desactivar**. Una rutina que hayas tenido antes, pausada o detenida, nunca vuelve a activarse por su cuenta.

Si has conectado GitHub o Stripe, la lista empieza con ejemplos de rutinas que se ejecutan cuando ocurre algo:

- «Cada vez que falle una comprobación en main en GitHub, dime qué ha fallado y por qué»
- «Cada vez que falle un pago de Stripe, redacta un correo amable para el cliente»

Primero, **Añadir** muestra la prueba con el historial. **Añadir** en esa pantalla guarda la rutina. La información que te da aparece en su tarjeta y en una notificación; si hay un borrador, te espera en una tarea. El ejemplo desaparece cuando se ejecuta una rutina tuya en ese servicio.

Si recibes muchos newsletters y Limpieza de newsletters está desactivada, aparece una línea encima de tus tareas cuando recibes 25 o más en una semana de al menos 5 remitentes. Indica cuántos han llegado y qué haría la rutina, con **Activar** y **No, gracias**.

Limpieza de spam se ofrece del mismo modo si has movido manualmente 5 o más correos a spam en una semana. **Activar** la añade como lo hace **Añadir** aquí. Si pulsas **No, gracias**, no vuelve a ofrecerse. Tampoco se vuelven a ofrecer las plantillas que ya habías tenido.

**Limpieza de newsletters** crea una tarea por área, Trabajo y Personal, con los newsletters del último día. Cada uno incluye **Mantener** o **Darse de baja**. Para cancelar la suscripción, usa el enlace de baja con un solo clic o envía un correo de baja desde tu dirección, si está habilitado el envío. Si no, The Machine cancela la suscripción desde la página de la lista en su propio navegador. Si hace falta iniciar sesión, completar un captcha o elegir opciones, te toca hacerlo a ti. La fila explica el motivo e incluye **Abrir página de baja**.

Si solo quieres evitar que una lista genere tareas, pero seguir recibiendo sus correos, escribe «No hace falta crear tareas con nada de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pagos. Los correos enviados a través de una dirección de grupo, como Google Groups, aparecen bajo el nombre de quien los escribió y nunca cancelan tu suscripción al grupo. Si el remitente no tiene su propio sistema para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con correos de remitentes desconocidos que parecen spam. Cada uno incluye **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que el spam suele aparecer antes de que lo veas. Si la tarea sigue abierta, el spam nuevo se añade a ella.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda que ese remitente es spam. Si no tienes ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en vez de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como conversación si has escrito en el hilo. Los correos enviados a través de una dirección de grupo, como Google Groups, se atribuyen a quien los escribió, no al grupo.

Si has seleccionado **No es spam** para un remitente, no se te vuelve a preguntar por él en ese buzón. Si vuelve a llegar a ese buzón un correo de un remitente que marcaste como spam, desde la tarea o en tu buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** solo mueve ese correo, nunca el resto de la conversación. Los correos de grupos o listas de distribución se revisan desde cero cada vez. Los correos que hayas movido a spam también ayudan a detectar mensajes parecidos.

Nada cambia hasta que lo confirmes en la tarea o digas que sí en [Hablar](talk-live.md). Toca un remitente para leer primero el correo: seguirá sin leerse y no cambiará nada. Puedes leer un newsletter mientras se cargan sus imágenes. En Limpieza de spam no se cargan imágenes de la web, así el remitente no puede saber que lo has abierto.

No se te vuelve a preguntar por los remitentes sobre los que ya hayas decidido. Si un día no recibes newsletters o spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido qué hacer con todos los remitentes, la tarea indica que ha terminado y muestra **Marcar como hecho**.

**Resumen diario** elige, una vez al día y en una sola tarea, los artículos de newsletters que merecen la pena. Cada uno explica brevemente por qué te puede interesar. Tócalo para leer el correo o pulsa **Abrir en tu correo**. Solo incluye newsletters, nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja, y tampoco incluye los que ya hayas leído. Si nada destaca, no se crea ninguna tarea.

Aprende qué te interesa según los correos que abras, marques con una estrella o archives sin leer, y según lo que indiques con **Más como esto** y **Menos como esto** en cada selección. Los temas que elige aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Quita un tema con × o añade uno. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que siga abierto y nunca envía una notificación.

Solo lee el remitente, el asunto y el principio de cada newsletter nuevo. Luego le hace una pregunta breve a tu IA sobre esos datos, con un límite diario para mantener bajo el coste. **Cambiar cuándo** establece la hora. Si cambias las instrucciones, la rutina se ejecuta con ellas como cualquier otra.

**Cumpleaños** crea una tarea por cada persona cercana que cumpla años ese día: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye una felicitación breve, redactada en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía si la envías tú. Si nadie cumple años ese día, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios, incluidos los eventos de cumpleaños de Google y el calendario Cumpleaños, que se consulta cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook; de tus contactos de Google, si usas una Machine autoalojada; y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños está activada, una tarea te ofrece consultar la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine la abre en su navegador, se desplaza hasta que se hayan cargado todos los meses y lee el nombre y el cumpleaños de cada amistad. Muestra cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellidos. Si un nombre coincide con más de una persona, se omite y se indica en la lista.

Solo se guardan al pulsar **Guardar**, en la página de cada persona: su cumpleaños y, si aún no tiene foto, la foto de perfil de Facebook. Los cumpleaños y las fotos que añadas allí se conservan, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Cuando hayas iniciado sesión, leerá la página automáticamente. The Machine nunca inicia sesión por ti.

También se cuentan las amistades que no están en tu Graph y se muestran algunos nombres. **Añadir … como contactos personales** las añade todas a la vez, también después de pulsar Guardar. Se crea un contacto con su nombre y cumpleaños, que nunca se comparte con un Fleet de trabajo. Se omiten los nombres que ya tenga alguien en tu Graph y los de las personas que hayas eliminado definitivamente. Los recordatorios de cumpleaños siguen apareciendo solo para las personas a las que escribes.

Al pulsar **Deshacer** en la tarea, se eliminan exactamente esas personas, también si antes has pulsado **Importar de nuevo**.

**Suscripciones y pruebas** revisa tus recibos, facturas y avisos de renovación una vez al mes y reúne tus suscripciones en una tarea. Indica cuánto cuesta cada una, cuándo se cobra el próximo pago y si termina un periodo de prueba o sube el precio. Solo se incluyen las que identifica con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Selecciona **Mantener** o **Cancelar** para cada una. No se te vuelve a preguntar por una suscripción que mantengas, a menos que cambie de precio. **Cancelar** te lleva a la página para cancelarla o crea un borrador para pedir la cancelación, que solo se envía si lo envías tú. Entre una revisión y otra, comprueba cada día las fechas y crea una tarea cuando falten 7 días o menos para un cobro de renovación o el final de un periodo de prueba.

Si quieres que gestione algo en el sitio de la empresa, como cambiar a un plan gratuito, pídelo en el chat de la tarea. La petición cuenta como tu visto bueno: The Machine lo hace en su navegador y espera tu confirmación para cualquier acción que no hayas pedido (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo si hay un motivo real. En la tarjeta, elige a las personas de una lista breve de contactos con quienes llevas meses escribiéndote directamente en ambos sentidos, o pulsa **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Al pulsar Intro se añade el primer resultado y con Esc se cierra. No aparecen contactos ni compañeros de trabajo. Pulsa × para quitar a alguien.

Solo te recuerda que escribas si hace mucho más tiempo de lo habitual que no habláis y hay algo concreto que decir: una noticia que compartió, también en el resumen de su página, una promesa pendiente o un mensaje que nunca respondiste.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de ese día, junto con sus mensajes más recientes. Se crea una sola tarea con el motivo y un mensaje breve redactado en el lugar donde sueles hablar con esa persona, en su idioma. Solo se envía si lo envías tú. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana, uno por persona al mes, y ninguno a alguien con quien hayas hablado hace poco. Si pulsas **No hace falta** en un recordatorio, tardará más en volver a aparecer para esa persona, y cada vez tardará aún más.

Nunca envía notificaciones y se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en asuntos laborales, como lo que ha llegado a tus cuentas de trabajo o una promesa o un dato relacionado con el trabajo, y redacta el mensaje en una conversación no laboral, si tienes alguna.

**Hallazgos de segunda mano** sigue una búsqueda en un sitio de artículos de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca allí con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, que no ponga “para piezas”». Cada búsqueda tiene su propia rutina, así que añade otra para la siguiente.

Cada 3 horas, abre la búsqueda en el navegador de The Machine y busca anuncios que no haya visto antes. El precio, la distancia y las palabras que hayas excluido se comprueban primero con código sencillo.

Abre cada anuncio nuevo que cumpla los filtros. Tu IA evalúa su estado a partir de las fotos y la descripción, y al vendedor según sus opiniones, valoración y antigüedad de la cuenta. Los anuncios interesantes se agrupan en una tarea, cada uno con su foto, título, precio y una valoración breve. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea siga abierta, los nuevos hallazgos se añaden al principio, aumenta el contador y vuelves a recibir una notificación, porque las buenas ofertas vuelan. Cuando la marques como hecha, el siguiente hallazgo iniciará otra tarea. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina está diseñada para ser moderada y mantener bajo el coste: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución, con una pausa entre ellos, y comprueba como máximo 40 anuncios al día en todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA y una foto. La primera ejecución comprueba los anuncios más recientes y marca los demás como vistos. Así, las siguientes solo muestran novedades.

Si el sitio te pide que inicies sesión, te muestra una comprobación para detectar robots o bloquea la lectura, una tarea te lo indica y ofrece **Abrir** para verlo en el navegador de The Machine. Inicia sesión o completa la comprobación allí. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni completa comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite usar otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online en tu correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando parece que va a tocar comprarlo de nuevo, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y la misma cantidad, si The Machine puede confirmar que ha encontrado el producto correcto. Si no puede, abre la página del producto. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita encontrar al menos tres pedidos del mismo producto a intervalos regulares, así que no crea tareas por compras puntuales ni por periodos inusuales. Por ahora, solo lee tiendas que usan Shopify. Tu IA solo lee los correos nuevos de pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el producto, se cierra la tarea abierta.

**Atar cabos** lee tus conversaciones recientes en paralelo una vez a la semana para encontrar trabajo que solo se detecta al relacionar conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otra conversación tiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana, cada una con citas de los mensajes que relaciona y un borrador o plan preparado. Nunca mezcla Trabajo y Personal. Si la conexión entre los mensajes no está clara, la fecha ya ha pasado o una tarea ya cubre el tema, no crea ninguna tarea. Tampoco vuelve a relacionar conversaciones que ya haya unido. Si en una semana no encuentra nada claro, indica **Nada nuevo**.

Lee cada conversación una vez y solo vuelve a leerla cuando llega un mensaje nuevo, así que en una semana le hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** la ejecuta de inmediato. **Pruébalo** en **Editar** muestra lo que haría, sin crear tareas.

**¿Qué cambió?** compara cada semana los mensajes nuevos con los anteriores en tu correo y tus chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y otros), también entre servicios. Por ejemplo, un mensaje de WhatsApp puede cambiar el sentido de algo que decía un correo de hace meses. Nunca compara Trabajo y Personal. Aún no está disponible para todos: solo aparece en **Plantillas** en las Machines donde se ha activado.

Una función que hayas publicado podría resolver las dudas de un comprador, una recomendación podría ajustarse a una nueva necesidad o una decisión que explicaste podría basarse en una suposición que ya no se sostiene.

Una tarea explica claramente qué ha cambiado y con qué lo compara, por ejemplo: «Ahora Acme dice que la exportación está disponible; en su correo de marzo decía que no» o «tu mensaje de WhatsApp de marzo». Incluye ambos mensajes y un borrador o una comparación.

No se envía nada automáticamente. Las conversaciones para ponerse al día, los aniversarios, los newsletters y las noticias sin cambios no generan tareas. **No hace falta** descarta esa conversación anterior, incluso si llega otra actualización. Comprueba una muestra y crea como máximo cuatro tareas a la semana, así que puede pasar por alto alguna coincidencia. Pulsa **Detener** para dejar de hacer comprobaciones.

**Descubrimientos** busca en la web una vez a la semana cosas que podrían cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para resolver un problema de tus tareas. Se basa en tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es habitual no encontrar nada; en ese caso, no se crea ninguna tarea.

Trabajo y Personal se revisan por separado. Cada hallazgo crea una tarea sin notificación en el área correspondiente, con una explicación breve y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. Al pulsar **No hace falta** y explicar el motivo, orientas las búsquedas. Dos hallazgos sobre un mismo tema hacen que deje de buscarlo. Si pulsas **Hazlo** en un hallazgo, solo lee y redacta. Para registrarte o enviar algo, necesita tu visto bueno.

Las búsquedas solo envían palabras corrientes en inglés, palabras de los temas de tu resumen y referencias a este año o al siguiente, como «small software firm innovation grant». Se omite cualquier otra palabra: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Cambiar las instrucciones modifica lo que busca, pero la rutina sigue ejecutándose con su propio código y esas instrucciones nunca cambian lo que puede enviar una búsqueda.

Las búsquedas usan el servicio de búsqueda web que ya tenga tu Machine: tu propia sesión de ChatGPT o Claude, o un proveedor de búsquedas que hayas configurado en OpenClaw, si lo tienes. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

La IA incluida y una clave de API no pueden hacer búsquedas. En ese caso, no se busca nada ni se usa la IA, y el resultado indica qué tienes que activar.

Mientras la rutina de una plantilla conserve sus instrucciones originales, se ejecuta con su propio código y no utiliza tu plan de IA. Por ejemplo, Limpieza de spam enumera primero con código los correos nuevos de remitentes desconocidos y solo le hace una pregunta breve a tu IA si encuentra alguno. Mantenerse en contacto solo pregunta por una o dos personas seleccionadas. Si le cambias el nombre, conserva ese comportamiento. Si cambias las instrucciones, se ejecuta con ellas como cualquier otra rutina.

Limpieza de newsletters y Limpieza de spam siguen creando la misma tarea con una opción para cada correo. Si modificas Cumpleaños, muestra el resultado y, como máximo, un borrador, en vez de crear una tarea por persona. Pulsa **Volver a la plantilla** en **Editar** para restaurar las instrucciones originales.

## Qué hace una rutina

A la hora programada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** con el motivo o **No funcionó** con el motivo. Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren las páginas que encuentran en lo que leen o en una búsqueda, direcciones de páginas normales y sitios conocidos. Nunca abren una dirección inventada para incluir lo que han leído. Solo una plantilla puede cambiar el correo, y solo lo que confirmes en su tarea.

Si el objetivo de una rutina es publicar o enviar un mensaje, hace todo lo necesario hasta ese paso y muestra el borrador, por ejemplo **Publicaría en X:**. Después de una ejecución real, aparece como tarea para que lo apruebes. Una prueba solo lo muestra.

El nombre indica el tema y dónde va, y **De tu rutina**, debajo, abre la rutina. El botón indica el paso, como **Preparar publicación**: lo deja listo, pero no publica nada. Puedes publicarlo desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea se crea en el área de la cuenta desde la que se enviará, como Trabajo para la cuenta de X de tu empresa, así que nunca te pide cambiarla de área.

Una ejecución puede seguir tus [habilidades](skills.md) activadas que encajen con la tarea: solo lee por completo las que sean pertinentes. El resultado las enumera en **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias, si las hay. Los resultados largos se contraen y muestran una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución recuerda el último resultado para poder indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir por su cuenta una receta para repetir las mismas comprobaciones cada vez, como qué correos o cambios de GitHub revisar. En las siguientes ejecuciones, primero las lee con código sencillo. La IA solo selecciona lo importante y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina lee por su cuenta y la corrige. La receta aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin conexión

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones que se perdió: solo ejecuta la más reciente, una vez. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

La rutina empieza a ejecutarse aproximadamente un minuto después de la hora programada. Si hay dos a la misma hora, se ejecutan una detrás de otra. Como cualquier tarea en segundo plano, todas esperan cuando queda poco uso en tu plan de IA.

En un ordenador pequeño con OpenClaw, una rutina puede esperar hasta media hora a que termine la comprobación de tus mensajes.

**Ejecutar ahora** la ejecuta de inmediato, antes de las próximas ejecuciones programadas. Cuando el resultado esté listo, aparece en la tarjeta. Si se bloquea o no puede empezar ese día, indica que no funcionó y vuelve a intentarlo en la siguiente ejecución.

Si una ejecución se interrumpe por un reinicio, una pérdida de conexión o un servicio de IA demasiado ocupado, tu Machine vuelve a intentarlo ese mismo día: después de 1, 10, 30 y 120 minutos, y cuando el límite de tu plan de IA vuelva a dejar espacio. La tarjeta indica cuándo. Sigue contando como la única ejecución de ese día, así que nunca recibes dos resultados. ¿No quieres esperar? Pulsa **Ejecutar ahora**.

Si sigue sin funcionar o ya ha terminado el día, la tarjeta explica el motivo. **Ejecutar ahora** vuelve a ejecutarla una vez más. En una rutina que se activa cuando ocurre algo, el botón se llama **Ejecutar de nuevo**.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. La frecuencia y los resultados anteriores se conservan. **Cambiar cuándo** permite indicar otra frecuencia con tus propias palabras, como «cada día entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las instrucciones nuevas y muestra el resultado allí. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas pausadas aparecen en **En pausa**, debajo de tus rutinas. Las ejecuciones que se hayan perdido mientras estaban pausadas no se recuperan después. **Detener** elimina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si pulsas **Pedir cambios** en la tarea de una rutina o escribes en su chat una nota que se aplica a todas las ejecuciones, como «no uses emojis», la tarea te ofrece **Cambiar también la rutina**. La opción aparece en la tarea y en su chat, debajo de la respuesta. Muestra qué cambiaría en las instrucciones de la rutina, que solo se modifican cuando pulsas **Cambiarla**. **Dejarla así** conserva la rutina. Si solo quieres corregir ese borrador, no aparece ninguna opción.

## Avanzado: pasos de script

No necesitas usar scripts: explica con tus propias palabras qué debe hacer una rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes hacer que una rutina ejecute tus propios comandos en tu Machine. En el menú ⋯, selecciona **Avanzado: pasos de script**. **Editar** solo los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando en su carpeta, o en tu carpeta personal si no indicas ninguna, durante un máximo de los segundos que especifiques. El resultado del comando se envía a la ejecución para que trabaje con él. Si no añades instrucciones, el resultado del comando se usa como resultado de la ejecución.

Si dos ejecuciones seguidas fallan del mismo modo, tu Machine comprueba si hay una habilidad desactivada, falta un comando o una carpeta, no se puede acceder a ellos o falta una página de búsqueda. Si ese es el caso, te avisa una vez y espera. Abre la rutina para corregirlo. Las ejecuciones automáticas se reanudan cuando la configuración vuelve a funcionar. Si habías pausado una rutina, seguirá pausada.

Los cortes temporales del servicio, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen una rutina en pausa. **Pruébalo** no cuenta como uno de los dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, el resultado indica **No funcionó** e incluye lo que dijo la comprobación. Si falla un comando de Consultar datos, se muestra lo mismo.

Los comandos se escriben en una sola línea y se ejecutan sin un shell: no se permiten tuberías ni variables. Los pasos de script son tuyos y se configuran solo en tu panel. Las pruebas y **Pruébalo** también ejecutan Consultar datos y lo indican, pero no envían ni guardan nada. Las rutinas nunca envían nada, así que los pasos de script solo deberían leer.

## Desde tus trabajos de OpenClaw

Si antes habías creado tareas programadas en OpenClaw, tu Machine las lee, pero nunca las modifica, y ofrece las que sirven como rutinas en **Sugerido**. Cada una ya se ejecutó una vez, así que puedes ver un resultado real.

Conserva las correcciones que hiciste en las instrucciones de la tarea y omite lo que haya enviado o publicado. Si la tarea ejecutaba un script o leía datos recopilados por uno, lo conserva como Consultar datos. **Añadir** la convierte en una rutina. **No, gracias** hace que no vuelva a preguntar por esa tarea. Si una tarea te recordaba que hicieras algo, en su lugar aparece como una oferta de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes modificarla como cualquier rutina desde **Editar** y **Cambiar cuándo**, en su menú ⋯. **Ejecutar de nuevo** la ejecuta con las instrucciones actuales para que veas resultados más recientes, por ejemplo después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el nuevo resultado sustituye al anterior.

Si el chat de una tarea había creado una tarea de OpenClaw de este tipo, también aparece en **Sugerido**, con un enlace a la tarea. Al pulsar **Añadir**, se desactiva la tarea anterior en el mismo paso para que no se ejecute dos veces.

Puede haber hasta tres sugerencias más en espera a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si pulsas **Desactivar**. Puedes volver a activarla en OpenClaw. **Mantener** deja las dos en marcha.

## Según lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres o más veces seguidas, como «resume los tickets de asistencia abiertos» todos los lunes;
- un correo que envías con cierta frecuencia, como un informe semanal para tu equipo;
- newsletters y correos de novedades que llegan todas las semanas;
- un canal de Slack con mucha actividad en el que otras personas escriben todas las semanas;
- correos que reenvías uno a uno a la misma persona, como correos del colegio y del club a tu pareja: un resumen semanal le evitaría que se los tuvieras que reenviar;
- la misma solicitud que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia indica qué ha detectado, como «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas». También se ha ejecutado una vez para que veas un resultado real. Piensa en un resumen para tu equipo, un informe antes de una llamada semanal, un resumen de asistencia o desarrollo, una actualización de tus cifras o un resumen de los newsletters que recibes.

Solo sugiere rutinas que sean específicas para ti y claramente útiles: un resumen de noticias solo incluiría tus propios newsletters, nunca uno genérico. Si nada encaja, no se sugiere ninguna rutina.

Busca como máximo una vez al día y ofrece como máximo una sugerencia nueva a la semana, sin enviar notificaciones. **No, gracias** hace que no vuelva a mostrar esa sugerencia. Los correos reenviados y las respuestas siguen asociados a la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si cierras una tarea periódica, aparece una oferta para convertirla en una tarea periódica.

## Rutinas y tareas periódicas

Depende de quién haga el trabajo cada vez. Si lo haces tú, una [tarea periódica](recurring.md) te lo recuerda. Si lo hace tu Machine, es una rutina, aunque sigas aprobando lo que redacta. Si lo pides en un chat, elige la opción adecuada. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué tratos se han quedado parados».

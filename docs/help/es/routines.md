---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta siguiendo un ritmo, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 6a600b66594e1c12
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y di en una línea qué debe hacer y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «todas las mañanas entre semana, enumera los correos a los que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora se basa en el reloj de tu Machine. La primera ejecución le pone un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa para que siga el ritmo indicado; **Cambiar** prueba otras palabras o un nombre nuevo, y **Cancelar** la descarta.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», indica qué ocurre, añade una coma y di qué debe hacer: «cada vez que un cliente informe de un error, busca informes anteriores en GitHub y prepara una respuesta de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: enumera los mensajes de los últimos 14 días que la habrían iniciado, pero no ejecuta nada. Si tienes una bandeja de entrada con mucha actividad, comprueba los últimos cientos de mensajes e indica hasta dónde ha llegado. Si tus mensajes empiezan más tarde, por ejemplo, porque acabas de conectar un buzón, indica desde dónde. **Probar con el historial**, en la tarjeta de la rutina, vuelve a hacerlo. En la tarjeta aparecen **Cuándo** y lo que ocurre, en lugar de un ritmo.

Al pulsar **Pruébala con el más reciente.**, la rutina se ejecuta de verdad con el mensaje más reciente que haya encontrado y muestra el resultado, lo que ha leído y lo que ha dejado fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta forma, selecciónala en **Ejecutar cuando…**, en Aprendizaje > Habilidades. La tarjeta de la rutina muestra el nombre de la habilidad.

La rutina consulta el correo y los chats, a menos que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para vigilar solo esos mensajes. Indica una empresa, Trabajo o Personal para limitarla a ese ámbito.

Solo consulta los mensajes que llegan después de que la añadas o la reanudes. Nunca se ejecuta con el historial importado, con lo que llega al conectar una cuenta nueva por primera vez, con tus propios mensajes ni con nada que haya creado The Machine, como el borrador de una rutina.

Cada ejecución se mantiene en el ámbito de los mensajes que la iniciaron: solo lee los mensajes de ese ámbito y usa lo que The Machine ha aprendido en él. Sus borradores quedan en una tarea para que los revises, como los de cualquier rutina.

Primero se hacen comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y su ámbito. Solo si tus instrucciones requieren valorar algo, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos, por lotes y con un límite diario, para que el coste sea bajo.

Los mensajes de una conversación inician una sola ejecución, y una conversación que ya haya iniciado una no vuelve a iniciarla durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, se tienen en cuenta los hilos. Una nueva respuesta de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, y el modelo pequeño lee esa respuesta. Si una ejecución sigue esperando, incorpora los mensajes nuevos.

La tarjeta indica cuántas ejecuciones puede iniciar al día: hasta 50, a menos que elijas otro número. En **Cambiar cuándo**, puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica En pausa por hoy y cuenta los mensajes que se han quedado fuera. Al aumentar el límite, la rutina se reanuda de inmediato.

Aunque elijas Sin límite, siguen aplicándose el límite diario de mensajes que comprueba el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto de uso diario de cada rutina. Cuando se agota, la rutina queda en pausa hasta mañana.

**Cambiar cuándo** permite alternar entre un ritmo y las instrucciones «cada vez que...». **Pausar** detiene la búsqueda de mensajes. Al pulsar **Reanudar**, la rutina empieza con los mensajes que lleguen a partir de entonces.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina prediseñada. Se ejecuta una vez de inmediato y luego cada mañana a las 7:30 (Limpieza de spam, cada hora; Hallazgos de segunda mano, cada 3 horas; Atar cabos, ¿Qué cambió? y Descubrimientos, una vez a la semana; Suscripciones y pruebas, una vez al mes). La tarjeta muestra sus instrucciones, como cualquier rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Si recibes muchos boletines y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas con la cantidad recibida y lo que haría la rutina, junto con **Activar** y **No, gracias**.

La Limpieza de spam se ofrece de la misma manera si has movido a mano 5 o más correos a spam en una semana. **Activar** la añade igual que **Añadir** en esta página. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco se ofrece una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por ámbito, Trabajo y Personal, con los boletines del último día. Cada uno incluye **Mantener** o **Darse de baja**. Para darte de baja, usa el enlace de un solo clic de la lista o envía un correo de baja desde tu dirección, si el envío está activado. Si no, The Machine se da de baja en la página de la lista desde su propio navegador. Si la página requiere iniciar sesión, resolver un captcha o elegir opciones, tendrás que hacerlo tú. La fila indica el motivo e incluye **Abrir página de baja**.

Si solo quieres evitar que una lista genere tareas y seguir recibiendo sus correos, di «No necesito una tarea para nada de esta lista» en el chat de uno de esos correos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos enviados a través de una dirección de grupo, como Google Groups, aparecen bajo el nombre de quien los ha escrito y nunca te dan de baja del grupo. Si el remitente no ofrece una opción para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por ámbito con los correos de remitentes desconocidos que parecen spam. Cada uno incluye **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba los mensajes cada hora, así que normalmente el spam ya está ahí cuando lo consultas. Mientras la tarea siga abierta, los mensajes nuevos que parezcan spam se añaden a ella.

Si Gmail está conectado con acceso de solo lectura, como en una Machine alojada, no se pueden mover los correos a spam. En ese caso, **Spam** incluye un enlace para marcarlos en Gmail y The Machine recuerda que ese remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como conversación si el hilo incluye un mensaje que hayas escrito. Los correos enviados a través de una dirección de grupo, como Google Groups, se cuentan bajo el nombre de quien los ha escrito, nunca del grupo.

No volverá a preguntarte sobre los remitentes que marques como **No es spam** en ese buzón. Si un remitente cuyo mensaje marcaste como spam, en la tarea o en tu buzón, vuelve a escribirte, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tendrás que confirmarlo con un toque.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Los correos recibidos a través de un grupo o una lista de distribución se revisan desde cero cada vez. Los correos que hayas movido a spam también ayudan a detectar otros parecidos.

No cambia nada hasta que lo confirmes en la tarea o respondas que sí en [Habla](talk-live.md). Toca el remitente para leer el correo antes: seguirá sin leerse y no cambiará nada. Puedes leer un boletín mientras se cargan sus imágenes. En Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que lo has abierto.

No volverá a preguntarte por los remitentes sobre los que ya hayas decidido. Si un día no recibes boletines ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indica que ha terminado e incluye **Marcar como hecho**.

**Resumen diario** elige los artículos de boletines que merecen tu atención y los reúne en una tarea al día. Cada uno explica brevemente por qué te interesa. Tócalo para leer el correo o pulsa **Abrir en tu correo**. Solo incluye boletines: nunca correos de personas, recibos o remitentes de los que te hayas dado de baja, ni nada que ya hayas leído. Si no hay nada destacable, no se crea ninguna tarea.

La rutina aprende qué te interesa a partir de lo que abres, marcas con una estrella o archivas sin leer, y de **Más como esto** y **Menos como esto** en cada selección. En la tarjeta de la rutina, los temas que elige aparecen en **Más de** y **Menos de**. Elimina uno con × o añade uno. Los temas con línea discontinua los ha aprendido por su cuenta. Un nuevo resumen sustituye al que esté abierto y nunca envía notificaciones.

Solo lee el remitente, el asunto y el inicio de cada boletín nuevo, y hace una pregunta breve a tu IA sobre ellos, con un límite diario para que el coste sea bajo. **Cambiar cuándo** establece la hora. Si cambias las instrucciones, se ejecuta como cualquier rutina, siguiendo lo que le hayas indicado.

**Cumpleaños** crea una tarea por cada contacto cercano que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve redactado en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o vuestro hilo de correo, y en su idioma. Solo se envía cuando lo envías tú. Si nadie cumple años, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se consultan cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autoalojada y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños en esas fuentes, el resultado muestra **Aún no hay información sobre cumpleaños** y cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá consultar la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine la abrirá en su navegador, bajará por la página hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te mostrará cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellido. Si hay más de una persona con el mismo nombre, se omite y se incluye en la lista.

Solo al pulsar **Guardar** se guardan los datos en la página de cada persona: el cumpleaños y la foto de perfil de Facebook si esa persona aún no tiene foto. Se conserva cualquier cumpleaños o foto que ya hayas añadido, y nunca se sustituye una foto existente. No se escribe nada en Facebook.

No vuelve a consultar Facebook por su cuenta. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión. Una vez dentro, consulta la página por su cuenta. The Machine nunca inicia sesión por ti.

Se cuenta a las amistades que no están en tu Graph y se muestran algunos nombres. **Añadir … como contactos personales** las añade todas a la vez, incluso después de pulsar Guardar: cada una con su nombre y cumpleaños, nunca compartidos con un Fleet de trabajo. Se omite a quien ya tenga alguien en tu Graph con ese nombre, así como a quien hayas eliminado definitivamente. Los recordatorios de cumpleaños siguen llegando solo para las personas a las que escribes.

Al pulsar **Deshacer** en la tarea, se eliminan exactamente esas personas, también después de pulsar **Importar de nuevo**.

**Suscripciones y pruebas** consulta tus recibos, facturas y avisos de renovación una vez al mes y reúne las suscripciones en una tarea: cuánto cuesta cada una, cuándo se cobra el próximo pago y si termina una prueba o sube el precio. Solo se incluyen las que identifica con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por las que mantengas, salvo que cambie el precio. **Cancelar** muestra la página para cancelarla o un borrador para pedir la cancelación, que solo se envía cuando lo envías tú. Entre ejecuciones, la rutina comprueba cada día si una prueba o renovación se cobrará en los próximos 7 días y, en ese caso, crea una tarea.

Si quieres que la cancelación se haga en la página del servicio, por ejemplo, para pasar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace desde su navegador y cualquier acción que vaya más allá de lo que has pedido queda pendiente de tu confirmación (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo si hay un motivo real. En la tarjeta, elige a quién incluir de una lista breve de personas con las que intercambias mensajes directamente, en ambos sentidos, desde hace meses. También puedes pulsar **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Pulsa Intro para añadir el primer resultado y Esc para cerrar. Los contactos de trabajo y compañeros no aparecen. Elimina a alguien con ×.

Solo recibirás un recordatorio si hace mucho más tiempo de lo habitual que no habláis y hay algo concreto que decir: noticias que haya compartido, también las del resumen de su página, una promesa pendiente o un mensaje que no hayas respondido.

Si la noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a consultar justo después de ese día, junto con sus mensajes más recientes. Se crea una sola tarea con el motivo y un mensaje breve redactado en el lugar donde sueles hablar con esa persona, en su idioma. Solo se envía cuando lo envías tú. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana y uno por persona al mes. No envía ninguno a alguien con quien hayas hablado hace poco. Si pulsas **No hace falta** en un recordatorio, esperará más tiempo antes de volver a sugerir a esa persona, y ese plazo aumentará cada vez.

Nunca envía notificaciones y se mantiene en Personal: no se comparte con un Fleet de trabajo, nunca se basa en información laboral (lo que haya llegado a tus cuentas de trabajo o una promesa o un dato sobre el trabajo) y, si existe una conversación fuera del trabajo, redacta el mensaje ahí.

**Hallazgos de segunda mano** vigila una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca ahí con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda tiene su propia rutina, así que tendrás que volver a añadirla para la siguiente.

Cada 3 horas abre la búsqueda en el navegador de The Machine y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y las palabras que has excluido, mediante código sencillo.

Abre cada anuncio nuevo que cumpla los criterios. Tu IA valora su estado a partir de la foto y la descripción, y al vendedor a partir de sus reseñas, valoración y antigüedad de la cuenta. Los anuncios interesantes aparecen en una tarea, cada uno con su foto, título, precio y una valoración en una línea. Toca uno para abrirlo en el navegador de The Machine.

Mientras la tarea siga abierta, los nuevos hallazgos se añaden al principio, aumenta el recuento y vuelve a avisarte, porque las buenas ofertas vuelan. Cuando la marques como hecha, el siguiente hallazgo inicia una tarea nueva. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina actúa con cuidado y mantiene los costes bajos: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA con una foto. En la primera ejecución comprueba los anuncios más recientes y marca el resto como vistos, para que las siguientes solo muestren novedades.

Si el sitio te pide iniciar sesión, muestra una comprobación para robots o impide la lectura, una tarea te lo indicará e incluirá **Abrir** para verlo en el navegador de The Machine. Inicia sesión o resuelve tú la comprobación. En la siguiente ejecución se volverá a leer la búsqueda. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda**, en la tarjeta de la rutina, permite introducir otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otro ritmo, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online que recibes por correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando probablemente vuelva a tocar comprarlo, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y la misma cantidad, si The Machine puede confirmar que coinciden. Si no puede, abre la página del producto. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo producto y a un ritmo constante, así que una compra puntual o una pausa inusual no generan tareas. De momento, lee las tiendas que usan Shopify. Tu IA solo lee los correos nuevos de pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones y, cuando vuelves a pedir el producto, se cierra la tarea abierta.

**Atar cabos** lee en paralelo los hilos recientes una vez a la semana y busca trabajo que solo se ve al combinar hilos distintos. Por ejemplo, tres clientes informan del mismo error y otro hilo contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una cita los mensajes que relaciona e incluye un borrador o un plan listo. Nunca mezcla Trabajo y Personal. Si la relación no está clara, la fecha ya ha pasado o una tarea ya cubre el tema, no crea una tarea. Tampoco vuelve a relacionar hilos que ya haya combinado. Si en una semana no hay nada claro, muestra **Nada nuevo**.

Lee cada hilo una vez y solo vuelve a leerlo si llega un mensaje nuevo, así que cada semana hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** inicia la rutina de inmediato. **Pruébalo** en **Editar** muestra lo que haría, sin crear tareas.

**¿Qué cambió?** compara los mensajes nuevos con los antiguos cada semana, en tu correo y tus chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y otros), también entre servicios: un mensaje de WhatsApp puede cambiar el sentido de un correo de hace meses. Nunca compara Trabajo con Personal. Aún no está disponible para todos: solo aparece en Plantillas en las Machines donde se ha activado.

Una función que hayas lanzado podría eliminar una objeción de un comprador, una recomendación podría encajar con una nueva necesidad o una decisión que explicaste podría basarse en una suposición que ya no se sostiene.

La tarea explica claramente qué ha cambiado y con respecto a qué, por ejemplo: «Acme dice ahora que la exportación está disponible; en su correo de marzo decía que faltaba» o «tu mensaje de WhatsApp de marzo». Incluye los dos mensajes y un borrador o una comparación.

No se envía nada automáticamente. Las puestas al día, los aniversarios, los boletines y las noticias sin cambios no generan tareas. **No hace falta** descarta ese hilo anterior, aunque llegue otra actualización. Se comprueba una muestra y se crean como máximo cuatro tareas a la semana, así que puede que se pase por alto alguna coincidencia. **Detener** termina las comprobaciones.

**Descubrimientos** busca en la web una vez a la semana cosas que podrían cambiar lo que haces: una subvención o fecha límite que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para resolver un problema de tus tareas. Tiene en cuenta tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es habitual que no encuentre nada. En ese caso, no crea ninguna tarea.

Consulta por separado Trabajo y Personal. Cada hallazgo crea una tarea discreta en el ámbito correspondiente, con una breve explicación y enlaces a las fuentes. Nunca busca dos veces lo mismo en una semana ni te muestra dos veces la misma página. Si pulsas **No hace falta** y explicas el motivo, la rutina lo tiene en cuenta. Dos hallazgos sobre un mismo tema bastan para que deje de buscarlo. **Hazlo** en un hallazgo solo permite leer y redactar. Para registrarte o enviar algo, tendrás que dar tu visto bueno.

Las búsquedas solo envían palabras corrientes en inglés, palabras de los temas de tu resumen y referencias a este año o al siguiente, como «small software firm innovation grant». Se omiten todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las instrucciones, orientarás la búsqueda, pero la rutina seguirá ejecutando su propio código y esas instrucciones nunca cambiarán lo que puede enviar una búsqueda.

Las búsquedas se hacen con el servicio de búsqueda web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras la rutina de una plantilla mantenga las instrucciones de la plantilla, se ejecuta con su propio código, sin usar tu plan de IA. Por ejemplo, Limpieza de spam primero enumera en código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno. Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado. Cambiar el nombre no modifica este comportamiento. Si cambias las instrucciones, se ejecuta como cualquier rutina, siguiendo lo que le hayas indicado.

Limpieza de newsletters y Limpieza de spam siguen creando una misma tarea con una opción por correo. Si editas Cumpleaños, el resultado incluye como máximo un borrador, no una tarea por persona. **Volver a la plantilla**, en **Editar**, restaura sus instrucciones.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y publica el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Una ejecución que termina sin resultado cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren las páginas que han encontrado en lo que han leído o en una búsqueda, direcciones web sencillas y sitios conocidos. Nunca abren una dirección inventada para transmitir lo que han leído. Solo una plantilla puede cambiar el correo, y únicamente lo que confirmes en su tarea.

Si el trabajo de una rutina termina con una publicación o un mensaje, hace todo lo necesario hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, aparece como tarea para que lo apruebes. Una prueba solo lo muestra.

El nombre indica de qué trata y adónde va. Al pulsar **De tu rutina**, debajo del nombre, se abre la rutina. El botón indica el paso que hay que dar, como **Preparar publicación**: prepara el contenido, pero no publica nada. Lo publicas desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el ámbito de la cuenta desde la que se enviará, como Trabajo para la cuenta de X de tu empresa, así que no te pide que la cambies de ámbito.

Una ejecución puede seguir tus [habilidades](skills.md) activadas, según lo que haga la rutina: solo se consultan en su totalidad las que sean pertinentes. El resultado las enumera en **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias, si las hay. Los resultados largos se contraen y muestran una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución conoce el último resultado, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir una receta para las lecturas que se repiten, como qué correos o cambios de GitHub debe consultar. En las siguientes ejecuciones, primero los lee con código sencillo. La IA solo selecciona lo relevante y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina lee por su cuenta y la corrige. La receta aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin actividad

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta una vez la más reciente. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan cuando queda poco uso disponible en tu plan de IA, como todo el trabajo en segundo plano. **Ejecutar ahora** la inicia de inmediato, antes que las ejecuciones programadas. El resultado aparece en la tarjeta cuando está listo. Si una ejecución se queda bloqueada o no puede iniciarse ese día, aparece como fallida y se vuelve a intentar en la siguiente.

## Cambiar o detener una rutina

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. Se mantienen el horario y los resultados anteriores. **Cambiar cuándo** permite indicar otro ritmo con tus propias palabras, como «todos los días entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las instrucciones nuevas y muestra el resultado ahí. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas en pausa aparecen en **En pausa**, debajo de tus rutinas. Lo que se haya perdido durante la pausa no se ejecuta después. **Detener** termina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las que están en pausa. Para añadir otra, detén una.

Si en la tarea de una rutina pulsas **Pedir cambios** o escribes en su chat, y tu nota se aplica a todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrece **Cambiar también la rutina**. La opción aparece tanto en la tarea como en su chat, debajo de la respuesta. Muestra qué cambiará en las instrucciones de la rutina. La rutina solo cambia cuando pulsas **Cambiarla**. **Dejarla así** la mantiene como está. Si la corrección es solo para ese borrador, no aparece ninguna opción.

## Avanzado: pasos de script

No necesitas scripts: di con tus propias palabras qué debe hacer una rutina y tu Machine se encargará del resto.

Si tienes experiencia, también puedes configurar una rutina para que ejecute tus propios comandos en tu Machine. En el menú ⋯, selecciona **Avanzado: pasos de script**. **Editar** solo los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando, en su carpeta (o en tu carpeta de inicio si no indicas ninguna), durante el tiempo máximo especificado. Lo que imprima pasa a la ejecución para que trabaje con ello. Si no indicas instrucciones, lo que imprima será el resultado.

Si dos ejecuciones fallan por el mismo motivo, tu Machine comprueba si hay una habilidad desactivada, si falta un comando o una carpeta o no se puede acceder a ellos, o si falta una página de búsqueda. Si encuentra uno de estos problemas, te avisa una sola vez y espera. Abre la rutina para corregirlo. Las ejecuciones automáticas se reanudan cuando la configuración vuelve a funcionar. Una rutina que hayas pausado seguirá en pausa.

Los fallos temporales del servicio, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen una rutina en pausa. **Pruébalo** no cuenta para el límite de dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** e indica lo que ha dicho la comprobación. Si falla un comando de Consultar datos, ocurre lo mismo.

Cada comando ocupa una línea y se ejecuta sin un shell: no se admiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las pruebas y **Pruébalo** también ejecutan Consultar datos y lo indican, pero siguen sin enviar ni guardar nada. Una rutina nunca envía nada, así que un paso de script solo debería leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee, pero nunca los cambia, y ofrece los que encajan como rutinas en **Sugerido**. Cada uno se ha ejecutado una vez, así que puedes ver un resultado real.

Conserva las correcciones que hayas hecho al trabajo y omite lo que haya enviado o publicado. Si el trabajo ejecutaba un script o leía los datos que recopilaba otro trabajo con un script, lo incluye como Consultar datos. **Añadir** lo convierte en una rutina. **No, gracias** hace que no vuelva a preguntarte por ese trabajo. Si un trabajo te recordaba que hicieras algo, aparece como una sugerencia de tarea recurrente en Tareas.

Antes de añadir una sugerencia, puedes usar **Editar** y **Cambiar cuándo**, en el menú ⋯, para modificarla como cualquier rutina. **Ejecutar de nuevo** la ejecuta ahora con las instrucciones actuales para obtener resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por cada toque y sustituye el resultado anterior por el nuevo.

Puede haber un máximo de tres sugerencias a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo lo desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja los dos en marcha.

## Según lo que haces

Tu Machine también detecta las tareas que haces con regularidad y las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca lo siguiente:

- la misma petición tres veces seguidas o más, como «resume los tickets de soporte abiertos» todos los lunes;
- un correo que envías con regularidad, como un informe semanal a tu equipo;
- boletines y correos de novedades que recibes todas las semanas;
- un canal de Slack con mucha actividad en el que otras personas escriben cada semana;
- correos que reenvías uno a uno a la misma persona, como correos del colegio y de actividades extraescolares a tu pareja. Un resumen semanal le evitaría tener que reenviarlos;
- la misma solicitud a la que respondes con regularidad, como una aprobación mensual para la misma persona.

Cada sugerencia explica lo que ha detectado, por ejemplo, «Se ha pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas», y se ha ejecutado una vez para que veas un resultado real. Piensa en un resumen del equipo, un informe previo a una llamada semanal, un resumen de soporte o desarrollo, un seguimiento de tus cifras o un resumen de los boletines que recibes.

Solo sugiere rutinas que sean específicas para ti y claramente útiles: un resumen de noticias basado solo en tus propios boletines, nunca uno genérico. Si no encuentra nada que encaje, no hace sugerencias.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva a la semana, sin enviar notificaciones. Si pulsas **No, gracias**, no volverá a sugerir esa rutina. Los correos reenviados y las respuestas se mantienen en la cuenta desde la que se enviaron, para no mezclar Trabajo y Personal. Todo permanece en tu Machine. Si cierras una tarea con regularidad, aparece como sugerencia de tarea recurrente.

## Rutinas y tareas recurrentes

Una [tarea recurrente](recurring.md) te recuerda que tienes que hacer algo. Una rutina es un trabajo que tu Machine hace y te muestra por su cuenta. Usa una tarea recurrente para «pagar el alquiler el día uno» y una rutina para «todos los viernes, dime qué oportunidades se han quedado paradas».

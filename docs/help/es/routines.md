---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta, con cierta frecuencia, como resumir tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3c49c6f11a61f16a
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y di en una sola línea qué debe hacer y cuándo: «cada lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, enumera los correos que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecutará a las 8:00. La hora se basa en el reloj de tu Machine. La primera ejecución le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de conservar la rutina. No se envía ni se guarda nada. Después, **Añadir** la deja activa con la frecuencia elegida; **Cambiar** prueba otras palabras o un nombre nuevo, y **Cancelar** la descarta.

## Pedir una rutina en un chat

En el chat de una tarea, en tu chat con The Machine o en [Hablar](talk-live.md), basta con pedirlo: «¿podemos repetir esto cada semana?», «no pierdas de vista esto», «hazlo cada primer lunes hasta el 15 de junio». Se activa de inmediato, sin prueba, y el chat muestra el nombre, la frecuencia y la próxima ejecución, con **Abrir** y **Cambiar**.

Si la pides desde una tarea, se basa en ella: cada ejecución lee el resultado de esa tarea y a quién ya has escrito, para que nadie reciba el mismo mensaje dos veces. La tarea muestra «Se repite cada miércoles», también cuando ya está hecha. Tócala para abrir la rutina.

Cuando una ejecución tenga mensajes que redactar, recibirás hasta tres en una sola tarea, listos para leer y **Enviar**. No se envía nada automáticamente. Si el resultado no incluye ningún mensaje, recibirás una notificación. Si no encuentra nada nuevo, no avisará.

Puedes preguntar por las rutinas del mismo modo: «¿qué haces por mí cada semana?», «ponlo a las 9», «paúsala», «ejecútala ahora», «deja de repetirlo». Si una respuesta dice que algo está programado, lo está: The Machine comprueba la respuesta con tus rutinas antes de que la veas.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza por «cada vez que», añade lo que ocurre, una coma y lo que hay que hacer: «cada vez que un cliente informe de un error, busca informes anteriores en GitHub y prepara una respuesta de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: muestra qué mensajes de los últimos 14 días la habrían activado, pero no ejecuta nada. Si hay mucho correo, comprueba los últimos cientos de mensajes e indica hasta dónde ha llegado. Si los mensajes empiezan más tarde, como cuando se acaba de conectar un buzón, indica desde dónde. **Probar con el historial** en la tarjeta vuelve a hacer la prueba. La tarjeta muestra **Cuándo** y qué ocurre, en lugar de una frecuencia.

**Pruébala con el más reciente.** la ejecuta de verdad en el mensaje más reciente que encontró y muestra el resultado, lo que leyó y lo que dejó fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de este modo, selecciónala en **Ejecutar cuando…**, en Aprendizaje > Habilidades. La tarjeta muestra el nombre de la habilidad.

La rutina revisa el correo y los chats, a menos que tus palabras indiquen un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para limitar la búsqueda a esos remitentes. Indica una empresa, Trabajo o Personal para limitarla a esa área.

Solo revisa los mensajes que lleguen después de añadirla o reanudarla. Nunca se ejecuta con el historial importado, con lo que se importa al conectar una cuenta nueva por primera vez, con tus propios mensajes ni con contenido creado por The Machine, como el borrador de una rutina.

Cada ejecución se limita al área de los mensajes que la activaron: solo lee los mensajes de esa área y usa lo que The Machine haya aprendido allí. Sus borradores te esperan en una tarea, como los de cualquier rutina.

Primero hace comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y su área. Solo si tus palabras requieren juzgar el contenido, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos por lotes y con un límite diario para reducir el coste.

Los mensajes de una misma conversación inician una sola ejecución, y una conversación que ya haya iniciado una no puede iniciar otra durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, se tienen en cuenta los hilos. Una respuesta nueva de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, y el modelo pequeño la lee. Si una ejecución sigue en curso, también incluye los mensajes nuevos.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, a menos que elijas otro número. En **Cambiar cuándo**, puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica «En pausa por hoy» y cuenta los mensajes que ha dejado fuera. Si aumentas el límite, se reanuda de inmediato.

Aunque elijas Sin límite, se mantienen el límite diario de mensajes que puede revisar el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto de uso diario de cada rutina: cuando se agota, la rutina se pausa hasta el día siguiente.

**Cambiar cuándo** alterna entre una frecuencia y una instrucción como «cada vez que…». **Pausar** detiene la revisión. Al pulsar **Reanudar**, vuelve a ejecutarse con los mensajes que lleguen a partir de ese momento.

## Plantillas

En la parte inferior de Rutinas, ve a **Plantillas** y pulsa **Añadir** para activar una rutina lista para usar. Se ejecuta una vez de inmediato y después cada mañana a las 7:30 (Limpieza de spam cada hora; Hallazgos de segunda mano cada 3 horas; Atar cabos, ¿Qué cambió? y Descubrimientos una vez a la semana; Suscripciones y pruebas una vez al mes). Su tarjeta muestra las instrucciones, como cualquier rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Si recibes muchas newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparecerá un mensaje encima de tus tareas con la cantidad recibida y lo que haría la rutina, junto con **Activar** y **No, gracias**.

Limpieza de spam se ofrece del mismo modo si en una semana has movido manualmente 5 o más correos a spam. **Activar** la añade como **Añadir** aquí. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco se vuelve a ofrecer una plantilla que ya habías tenido.

**Limpieza de newsletters** crea una tarea por área (trabajo y personal) con las newsletters del último día. Cada una tiene las opciones **Mantener** y **Darse de baja**. Para darte de baja, usa el enlace de un solo clic de la lista o, si el envío de correo está activado, envía el correo para darte de baja desde tu dirección. Si no, The Machine lo hace en la página de la lista desde su propio navegador. Si hace falta iniciar sesión, resolver un captcha o elegir una opción, tendrás que hacerlo tú. La fila indica el motivo y muestra **Abrir página de baja**.

Si no quieres que una lista genere tareas, pero quieres conservar sus correos, di «No necesito tareas de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos enviados a través de una dirección de grupo, como un Grupo de Google, se muestran bajo el nombre de quien los escribió. Nunca se cancela tu suscripción al grupo. Si el remitente no tiene un método propio para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con correos de remitentes desconocidos que parecen spam. Cada correo tiene las opciones **Spam** y **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que normalmente encontrarás el spam ahí antes de que lo veas. Si la tarea sigue abierta, el spam nuevo se añade a ella.

Una cuenta de Gmail conectada en modo de solo lectura, como en una Machine alojada, no puede mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda que ese remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Se considera desconocido a un remitente al que nunca has escrito. Un «Re:» solo cuenta como conversación si se trata de un hilo en el que has participado. Los correos enviados a través de una dirección de grupo, como un Grupo de Google, se clasifican bajo el nombre de quien los escribió, nunca bajo el del grupo.

No volverá a preguntarte por un remitente al que hayas marcado como **No es spam** en ese buzón. Si un remitente que marcaste como spam, en la tarea o en tu buzón, vuelve a escribir a ese buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Los correos que llegan a través de un grupo o una lista de distribución se evalúan de nuevo cada vez. Los correos que tú mismo hayas movido a spam también ayudan a detectar otros parecidos.

No se cambia nada hasta que confirmes la tarea o respondas que sí en [Hablar](talk-live.md). Toca el remitente para leer el correo antes: seguirá como no leído y no se cambiará nada. Puedes leer una newsletter mientras se cargan sus imágenes. En Limpieza de spam no se cargan las imágenes de Internet, para que el remitente no pueda saber que la has abierto.

No volverá a preguntarte por los remitentes sobre los que ya hayas decidido. Si en un día no hay newsletters ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido qué hacer con todos los remitentes, la tarea indica que ha terminado y muestra **Marcar como hecho**.

**Resumen diario** elige una vez al día, en una sola tarea, las pocas newsletters que merecen la pena. Cada una incluye una frase que explica por qué te interesa. Tócala para leer el correo o pulsa **Abrir en tu correo**. Solo se incluyen newsletters, nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja. Tampoco se incluyen los correos que ya hayas leído. Si nada destaca, no se crea ninguna tarea.

Aprende qué te interesa según lo que abres, marcas con una estrella o archivas sin leer, y según lo que indicas con **Más como esto** y **Menos como esto** en cada selección. Los temas que usa aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Elimina un tema con × o añade el que quieras. Los temas con línea discontinua los ha aprendido la rutina por su cuenta. Un resumen nuevo sustituye al que siga abierto y nunca envía una notificación.

Solo lee el remitente, el asunto y el comienzo de cada newsletter nueva, y hace una pregunta breve sobre ellos a tu IA, con un límite diario para reducir el coste. **Cambiar cuándo** permite ajustar la hora. Cuando cambias las instrucciones, se ejecuta con ellas, como cualquier rutina.

**Cumpleaños** crea una tarea para cada contacto cercano que cumpla años hoy: las personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve, redactado en el idioma de la persona y en el lugar donde sueles hablar con ella, como su chat de WhatsApp o el hilo de correo. Solo se envía cuando tú lo envías. Si nadie cumple años, no se crea ninguna tarea.

Los cumpleaños se consultan en tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se revisan cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), en tus contactos de Google si usas una Machine autohospedada y en un campo de fecha llamado Birthday de una persona en Graph. Si todavía no hay ningún cumpleaños en esas fuentes, el resultado muestra **Aún no hay información sobre cumpleaños** e indica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños está activado, una tarea te ofrece leer la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine la abrirá en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Indica cuántos ha encontrado y quién coincide por nombre y apellidos con alguien de tu Graph. Si hay más de una persona con el mismo nombre, se omite y se incluye en la lista.

Solo **Guardar** los añade a la página de cada persona: su cumpleaños y, si todavía no tiene foto, su foto de perfil de Facebook. Los cumpleaños y las fotos que añadas ahí se conservan, y nunca se reemplaza una foto que ya tenga. No se escribe nada en Facebook.

No se vuelve a leer automáticamente. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Cuando hayas iniciado sesión, leerá la página automáticamente. The Machine nunca inicia sesión por ti.

Se cuenta a las amistades que no están en tu Graph y se muestran algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de guardar: cada una con su nombre y cumpleaños, nunca en un Fleet de trabajo. Se omite a quien ya tenga ese nombre en tu Graph y a quien hayas eliminado definitivamente. Los recordatorios de cumpleaños solo se envían para las personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de pulsar **Importar de nuevo**.

**Suscripciones y pruebas** revisa una vez al mes tus recibos, facturas y avisos de renovación, y reúne tus suscripciones en una tarea: cuánto cuesta cada una, cuándo se cobrará y si una prueba está a punto de terminar o ha subido el precio. Solo incluye las que ha podido identificar con seguridad. Si no encuentra ninguna, no crea una tarea.

Elige **Mantener** o **Cancelar** para cada suscripción. No volverá a preguntarte por una que mantengas, a menos que cambie el precio. **Cancelar** te lleva a la página de cancelación o prepara un borrador para pedir la cancelación. Solo se envía cuando lo envías tú. Entre una ejecución y otra, comprueba las suscripciones a diario y crea una tarea si una prueba o renovación se va a cobrar en los próximos 7 días.

Para completar la acción en la página de la empresa, como cambiar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace desde su navegador y cualquier cosa que vaya más allá de lo que has pedido esperará a que la confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, pero solo cuando haya un motivo real. En su tarjeta, elige a quién incluir en una lista breve de personas con las que intercambias mensajes durante meses, o pulsa **Alguien más** para buscar a cualquier otra persona de tu Graph por nombre o dirección. Pulsa Intro para añadir el primer resultado y Esc para cerrar. Los contactos y compañeros de trabajo no aparecen. Elimina a alguien con ×.

Recibirás un recordatorio solo si hace mucho más de lo habitual que no habláis y hay algo concreto que decir: noticias que esa persona haya compartido, también las del resumen de su página; una promesa pendiente o un mensaje que nunca respondiste.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a comprobar justo después de ese día con sus mensajes más recientes. Se crea una sola tarea con el motivo y un mensaje breve redactado en el idioma de la persona, en el lugar donde sueles hablar con ella. Solo se envía cuando lo envías tú. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios por semana y uno por persona al mes. No envía ninguno a alguien con quien hayas hablado hace poco. Si pulsas **No hace falta** en un recordatorio, esperará más antes de volver a escribir a esa persona. Cada vez, esperará aún más.

Nunca envía notificaciones y se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en el trabajo (lo que llegue a tus cuentas de trabajo o una promesa o un dato laboral) y, si tienes una conversación personal con esa persona, el borrador se redacta allí.

**Hallazgos de segunda mano** sigue una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que tendrás que añadirla por separado.

Cada 3 horas, abre la búsqueda en el navegador de The Machine y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y las palabras que quieres excluir mediante código sencillo.

Cada anuncio nuevo que supere esos filtros se abre. Tu IA evalúa el estado según la foto y la descripción, y al vendedor según sus reseñas, valoración y antigüedad de la cuenta. Los anuncios que parezcan buenos se reúnen en una tarea, cada uno con su foto, título, precio y un veredicto de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea siga abierta, se añadirán los nuevos hallazgos al principio, aumentará el contador y recibirás otra notificación, porque las buenas ofertas duran poco. Cuando marques la tarea como hecha, el siguiente hallazgo iniciará otra. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina limita la actividad para no molestar y reducir costes: una lectura de la búsqueda por ejecución, un máximo de 6 anuncios abiertos por ejecución con una pausa entre ellos y un máximo de 40 anuncios revisados al día en todas tus búsquedas. Cada revisión consiste en una pregunta breve a tu IA y una foto. La primera ejecución revisa los anuncios más recientes y marca el resto como vistos, así que las siguientes solo muestran novedades.

Si el sitio te pide iniciar sesión, muestra una comprobación de robot o impide la lectura, la tarea te lo indica y muestra **Abrir** para verlo en el navegador de The Machine. Inicia sesión o resuelve la comprobación tú mismo. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y tampoco contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite cambiar la dirección o los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** revisa las confirmaciones de pedidos de tiendas online en tu correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que te toca volver a comprar algo, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y la misma cantidad, si The Machine puede confirmar que es el producto correcto. Si no, abre la página del producto. Comprueba el pedido y paga en la página de la tienda. The Machine nunca compra por ti.

Necesita al menos tres pedidos del mismo producto a un ritmo constante. Por eso, una compra puntual o un intervalo inusual no genera ninguna tarea. De momento, solo lee tiendas que usan Shopify. Tu IA solo lee los correos nuevos de pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el producto, se cierra la tarea abierta.

**Atar cabos** compara tus hilos recientes una vez a la semana para encontrar asuntos de trabajo que solo se descubren al juntar conversaciones separadas. Por ejemplo, tres clientes informan del mismo error y otro hilo incluye la solución, o una fecha familiar coincide con una reserva.

Crea un máximo de cuatro tareas por semana. Cada una cita los mensajes relacionados e incluye un borrador o un plan. Nunca mezcla Trabajo y Personal. Si la relación es poco clara, la fecha ya ha pasado o una tarea ya cubre el tema, no crea ninguna. Tampoco vuelve a relacionar hilos que ya haya relacionado una vez. Si durante una semana no encuentra nada claro, muestra **Nada nuevo**.

Lee cada hilo una vez y solo vuelve a leerlo cuando llega un mensaje nuevo, así que una semana supone unas pocas preguntas breves a tu IA. **Ejecutar ahora** inicia una revisión inmediata. **Pruébalo** en **Editar** muestra lo que crearía, pero no crea ninguna tarea.

**¿Qué cambió?** compara cada semana los mensajes nuevos con los antiguos en tu correo y tus chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y otros), también entre servicios. Por ejemplo, un mensaje de WhatsApp puede cambiar el sentido de un correo de hace meses. Nunca compara Trabajo con Personal. Todavía no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se ha activado.

Una función que has lanzado puede resolver la objeción de un comprador, una recomendación puede responder a una nueva necesidad o una decisión que explicaste puede basarse en algo que ya no es cierto.

La tarea explica claramente qué ha cambiado y con qué lo compara, por ejemplo: «Acme ahora dice que la exportación está disponible; en su correo de marzo decía que faltaba» o «tu mensaje de WhatsApp de marzo». También muestra ambos mensajes y un borrador o una comparación.

No se envía nada automáticamente. Los mensajes de seguimiento, aniversarios, newsletters y noticias sin cambios no crean tareas. **No hace falta** descarta ese hilo anterior, aunque llegue otra novedad. Revisa una muestra y crea un máximo de cuatro tareas por semana, así que puede que no detecte alguna coincidencia. **Detener** pone fin a las comprobaciones.

**Descubrimientos** busca en la web una vez a la semana algo que pueda influir en lo que haces: una subvención o un plazo relacionado con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Se basa en tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen diario. Es habitual que no encuentre nada; en ese caso, no crea ninguna tarea.

Revisa Trabajo y Personal por separado. Cada hallazgo se convierte en una tarea discreta dentro de su área, con una breve explicación y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. **No hace falta**, si incluyes un motivo, le sirve de guía. Si ya hay dos hallazgos sobre un tema, deja de buscarlo. **Hazlo** en un hallazgo solo sirve para leer y redactar. Para registrarte o enviar algo, tendrás que dar tu visto bueno.

Las búsquedas solo incluyen palabras sencillas en inglés, palabras de los temas de tu resumen y el año actual o el siguiente. Por ejemplo: «subvención para innovación de pequeñas empresas de software». Se omiten todas las demás palabras, incluidos nombres de personas, empresas, proyectos y lugares, dominios de correo electrónico, números y direcciones. Si cambias las palabras, orientarás las búsquedas, pero estas siguen usando su propio código y esos cambios nunca modifican lo que puede enviarse en una búsqueda.

Las búsquedas se hacen con el buscador web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras una rutina de plantilla conserve las instrucciones de la plantilla, se ejecutará con su propio código, sin usar tu plan de IA. (Limpieza de spam primero muestra los correos nuevos de remitentes desconocidos mediante código y solo hace una pregunta breve a tu IA si encuentra alguno; Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado). Si cambias el nombre, se mantiene igual. Cuando cambias las instrucciones, se ejecuta con ellas, como cualquier rutina.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción por correo. Si editas Cumpleaños, muestra el resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla** en **Editar** restaura sus instrucciones.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Una ejecución que termina sin resultado cuenta como un fallo, nunca como una ejecución completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas encontradas en el contenido que han leído o en una búsqueda, direcciones de páginas sencillas y sitios conocidos. Nunca abren una dirección inventada para incluir en ella lo que han leído. Solo una plantilla puede cambiar el correo, y únicamente lo que confirmes en su tarea.

Si el trabajo de una rutina termina con una publicación o un mensaje, hace todo hasta ese paso y muestra el borrador, por ejemplo, **Publicaría en X:**. Después de una ejecución real, recibirás el borrador en una tarea para que lo apruebes. Una prueba solo lo muestra.

El nombre indica de qué trata y adónde va. **De tu rutina**, debajo del nombre, abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara el contenido, pero no publica nada. Publícalo desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea aparece en el área de la cuenta desde la que se enviará, como Trabajo para la cuenta de X de tu empresa, así que nunca tendrás que cambiarla de área.

Una rutina puede seguir tus [habilidades](skills.md) activadas, según lo que haga. Solo se leen completas las que sean relevantes. El resultado las muestra en **Usadas:**. Una habilidad nunca hace que una rutina envíe o cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Los resultados largos se contraen para mostrar una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución conoce el resultado anterior, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir una receta para sí misma para repetir la misma lectura cada vez, como qué correos o cambios de GitHub debe revisar. En las siguientes ejecuciones, primero los lee mediante código sencillo. Después, la IA elige lo importante y lo redacta con menos tokens. La receta solo lee. Si deja de funcionar, la rutina vuelve a leer por su cuenta y la corrige. Puedes verla en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin actividad

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes. Solo ejecuta una vez la más reciente. Cada fecha se ejecuta una sola vez, también después de reiniciar.

Las rutinas se ejecutan de una en una y esperan cuando queda poco uso en tu plan de IA, como cualquier tarea en segundo plano. **Ejecutar ahora** inicia la rutina de inmediato, antes que las ejecuciones programadas. Cuando el resultado esté listo, aparecerá en la tarjeta. Si una ejecución se queda bloqueada o no puede iniciarse ese día, aparece como fallida y se vuelve a intentar en la siguiente ejecución.

Si se interrumpe una ejecución por un reinicio, una pérdida de conexión o porque un servicio de IA está demasiado ocupado, tu Machine vuelve a intentarlo ese mismo día: al cabo de 1, 10, 30 y 120 minutos, y cuando haya espacio dentro del límite de tu plan de IA. La tarjeta indica cuándo lo intentará. Sigue contando como la única ejecución de ese día, así que nunca recibirás dos resultados. ¿No quieres esperar? Pulsa **Ejecutar ahora**.

Si sigue sin funcionar o ya ha terminado el día, la tarjeta indica el motivo. Pulsa **Ejecutar ahora** para volver a ejecutarla una vez. Si es una rutina que se activa cuando ocurre algo, pulsa **Ejecutar de nuevo**.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace; la frecuencia y los resultados anteriores se mantienen. **Cambiar cuándo** permite escribir otra frecuencia con tus propias palabras, como «cada día entre semana a las 8». Ambas opciones muestran **Guardar** y **Cancelar**. En un ordenador, Esc o un clic fuera también cancela.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas instrucciones y muestra el resultado ahí. La rutina se mantiene sin cambios hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas pausadas aparecen bajo **En pausa**, debajo de tus rutinas, y lo que no se haya ejecutado durante la pausa no se ejecutará después. **Detener** pone fin a una rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si en la tarea de una rutina pulsas **Pedir cambios** o escribes en su chat algo que debe aplicarse a todas las ejecuciones, como «no uses emojis», la tarea te ofrece **Cambiar también la rutina**, tanto en la tarea como debajo de la respuesta en el chat. Muestra qué cambiará en las instrucciones de la rutina. La rutina solo cambia cuando pulsas **Cambiarla**. **Dejarla así** la mantiene sin cambios. Si solo corriges ese borrador, no aparecerá ninguna opción.

## Avanzado: pasos de script

No hace falta usar scripts: explica con tus propias palabras lo que debe hacer una rutina y tu Machine se encargará del resto.

Si tienes experiencia, también puedes ejecutar tus propios comandos en tu Machine. En el menú ⋯, selecciona **Avanzado: pasos de script**. **Editar** solo los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando en su carpeta (o en tu carpeta de inicio, si no indicas ninguna), durante un máximo de los segundos establecidos. Lo que imprima se incluye en la ejecución. Si no hay instrucciones, el resultado será lo que imprima el comando.

Si dos ejecuciones fallan del mismo modo, tu Machine comprueba si hay una habilidad desactivada, falta un comando o una carpeta, no se puede acceder a ellos o falta una página de búsqueda. Si es así, te avisa una vez y espera. Abre la rutina para corregirlo. Las ejecuciones automáticas se reanudarán cuando vuelva a funcionar. Una rutina que hayas pausado seguirá en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen una rutina en pausa. **Pruébalo** no cuenta como uno de los dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y lo que haya indicado la comprobación. Si falla un comando de Consultar datos, se muestra de la misma manera.

Los comandos deben ir en una sola línea y se ejecutan sin una shell: no se admiten tuberías ni variables. Los pasos de script solo están disponibles en tu panel y los defines tú. Las pruebas y **Pruébalo** también ejecutan Consultar datos y lo indican. Aun así, no envían ni conservan nada. Las rutinas nunca envían mensajes, así que los pasos de script solo deben leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee (nunca los cambia) y ofrece los que encajan como rutinas, en **Sugerido**. Cada uno se ha ejecutado una vez, así que puedes ver un resultado real.

Conserva las correcciones que hayas hecho al trabajo y omite lo que haya enviado o publicado. Si el trabajo ejecutaba un script o leía datos recopilados por uno, esos datos se añaden como Consultar datos. **Añadir** lo convierte en rutina. Si pulsas **No, gracias**, no volverá a preguntarte por ese trabajo. Si un trabajo te recordaba que hicieras algo, aparecerá como una oferta de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes cambiarla como cualquier rutina con **Editar** y **Cambiar cuándo** en su menú ⋯. **Ejecutar de nuevo** la ejecuta con las instrucciones actuales para ver resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y su nuevo resultado sustituye al anterior.

Si el chat de una tarea creó antes uno de esos trabajos por ti, también aparecerá en **Sugerido**, con un enlace a la tarea. Al pulsar **Añadir**, se desactiva el trabajo antiguo al mismo tiempo para que no se ejecute dos veces.

Puede haber un máximo de tres sugerencias adicionales a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo lo desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja los dos en funcionamiento.

## Según lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de soporte pendientes» cada lunes;
- un correo que envías con frecuencia, como un informe semanal a tu equipo;
- newsletters y correos de novedades que llegan todas las semanas;
- un canal de Slack activo en el que otras personas escriben cada semana;
- correos que reenvías uno por uno a la misma persona, como correos del colegio o de actividades extraescolares a tu pareja. Preparar un resumen semanal para esa persona evita que tengas que reenviarlos;
- la misma solicitud a la que respondes con frecuencia, como aprobar algo cada mes para la misma persona.

Cada sugerencia explica lo que ha detectado, por ejemplo, «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas». Ya se ha ejecutado una vez, así que puedes ver un resultado real. Piensa en un resumen para el equipo, un informe antes de una reunión semanal, un resumen de soporte o desarrollo, una visión general de tus cifras o un resumen de las newsletters que recibes.

Solo sugiere cosas concretas para ti y que sean claramente útiles: un resumen de noticias incluiría solo tus newsletters, nunca uno genérico. Si nada encaja, no habrá sugerencias.

Como máximo, comprueba si hay algo nuevo una vez al día y añade una sugerencia nueva por semana. No envía notificaciones. Si pulsas **No, gracias**, no volverá a aparecer esa sugerencia. Los mensajes reenviados y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si completas una tarea con cierta frecuencia, aparecerá como una oferta de tarea periódica.

## Rutinas y tareas periódicas

Depende de quién haga el trabajo cada vez. Si lo haces tú, una [tarea periódica](recurring.md) vuelve a aparecer. Si lo hace tu Machine, es una rutina, aunque sigas aprobando lo que redacta. Si lo pides en un chat, elegirá la opción adecuada. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades se han quedado paradas».

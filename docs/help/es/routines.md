---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta, con cierta frecuencia, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 5748955876c052a3
---
## Crea una rutina

Abre **Rutinas** en la barra lateral y di en una sola línea qué debe hacer y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «todas las mañanas entre semana, enumera los correos que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. Usa la hora de tu Machine. La primera vez que se ejecuta, le asigna un nombre breve.

Al principio, **Añadir** ejecuta una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la mantiene con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la elimina.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», luego indica qué ocurre, una coma y qué debe hacer: «cada vez que un cliente informe de un error, busca informes existentes en GitHub y prepara una respuesta de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja de cálculo».

La prueba se llama **Probar con el historial**: enumera los mensajes de los últimos 14 días que la habrían activado, pero no ejecuta nada. Si tienes una bandeja de entrada muy activa, comprueba los cientos de mensajes más recientes y te dice hasta dónde llega. Si tus mensajes empiezan más tarde, por ejemplo, porque acabas de conectar un buzón, te dice desde dónde empieza. **Probar con el historial** en su tarjeta vuelve a hacer la prueba. En la tarjeta aparecen **Cuándo** y lo que ocurre, en lugar de una frecuencia.

**Pruébala con el más reciente.** ejecuta la rutina de verdad con el mensaje más reciente que haya encontrado y muestra el resultado, lo que ha leído y lo que ha dejado fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta forma, selecciónala en **Ejecutar cuando…**, dentro de Aprendizaje > Habilidades. En la tarjeta aparece el nombre de la habilidad.

La rutina revisa el correo y los chats, salvo que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para que revise solo esos mensajes. Indica una empresa, Trabajo o Personal para limitarla a esa área.

Solo revisa los mensajes que llegan después de añadirla o reanudarla. Nunca se ejecuta con el historial importado, lo que trae una cuenta recién conectada al principio, tus propios mensajes ni nada que haya creado The Machine, como el borrador de una rutina.

Cada ejecución se mantiene en el área de los mensajes que la activaron: solo lee los mensajes de esa área y usa lo que The Machine ha aprendido allí. Sus borradores esperan a que los revises en una tarea, como los de cualquier rutina.

Primero hace comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y su área. Solo cuando tus indicaciones requieren interpretar algo, como «informa de un error», un modelo pequeño de IA lee los mensajes nuevos por tandas y con un límite diario, para que el coste sea bajo.

Los mensajes de una conversación inician una sola ejecución, y una conversación que ya la haya iniciado no vuelve a hacerlo durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, cada hilo cuenta por separado. Una nueva respuesta de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, y el modelo pequeño la lee. Si una ejecución sigue esperando, incorpora los mensajes nuevos.

En la tarjeta aparece cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otro número. En **Cambiar cuándo**, puedes elegir **Ejecuciones al día**: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica En pausa por hoy y cuenta los mensajes que se han quedado fuera. Si aumentas el límite, se vuelve a activar de inmediato.

Aunque elijas Sin límite, siguen aplicándose el límite diario de mensajes que comprueba el modelo pequeño, tu presupuesto de uso y el presupuesto diario de uso de cada rutina. Cuando se agota el presupuesto de una rutina, se pausa hasta mañana.

**Cambiar cuándo** permite alternar entre una frecuencia y las indicaciones «cada vez que...». **Pausar** detiene las revisiones. Cuando la **Reanudar**, empezará con los mensajes nuevos que lleguen.

## Plantillas

En la parte inferior de Rutinas, **Añadir** en **Plantillas** activa una rutina lista para usar. Se ejecuta una vez de inmediato y, después, todas las mañanas a las 7:30 (Limpieza de spam, cada hora; Hallazgos de segunda mano, cada 3 horas; Atar cabos, ¿Qué cambió? y Descubrimientos, una vez por semana; Suscripciones y pruebas, una vez al mes). Su tarjeta muestra las indicaciones, como en cualquier rutina. **Editar** permite cambiarlas o cambiar el nombre.

Si recibes muchos boletines y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas con la cantidad recibida y lo que haría, junto con **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma forma si has movido a mano 5 correos o más a spam durante una semana. **Activar** la añade, igual que **Añadir** aquí. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco volverá a ofrecerse una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por área (trabajo y personal) con los boletines del último día. Cada uno incluye la opción **Mantener** o **Darse de baja**. Para darte de baja, usa el enlace de un clic de la lista o el correo de baja enviado desde tu dirección, si está activado el envío. Si no, The Machine se da de baja en la página de la lista desde su propio navegador. Si necesitas iniciar sesión, resolver un captcha o elegir alguna opción, te lo indica en la fila con **Abrir página de baja**.

Si solo quieres que una lista no genere tareas, pero quieres seguir recibiendo sus correos, di «No hace falta crear tareas para nada de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos que llegan a través de una dirección de grupo, como un Google Group, aparecen bajo el nombre de quien los escribió y nunca se cancela tu suscripción al grupo. Si el remitente no tiene una opción propia para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con correos de remitentes desconocidos que parecen spam. Cada uno incluye la opción **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que normalmente el spam ya está ahí antes de que lo veas. Si llegan más correos de spam mientras la tarea está abierta, se añaden a esa misma tarea.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover los correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda que ese remitente es spam. Si no tienes una cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como conversación si has escrito en ese hilo. Los correos que llegan a través de una dirección de grupo, como un Google Group, cuentan como mensajes de quien los escribió, nunca del grupo.

No volverá a preguntarte por un remitente que hayas marcado como **No es spam** en ese buzón. Si un remitente que marcaste como spam, en una tarea o en tu buzón, vuelve a enviar un correo a ese buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Los correos enviados a través de un grupo o una lista de distribución se revisan desde cero cada vez. Los correos que tú hayas movido a spam también ayudan a identificar mensajes similares.

Nada cambia hasta que lo confirmes en la tarea o respondas que sí en [Hablar](talk-live.md). Toca un remitente para leer primero el correo: seguirá sin leerse y nada cambiará. Puedes leer un boletín mientras se cargan sus imágenes. En Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que lo has abierto.

No volverá a preguntarte por los remitentes sobre los que ya hayas decidido. Si un día no recibes boletines ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indicará que está terminada y mostrará **Marcar como hecho**.

**Resumen diario** selecciona los pocos artículos de los boletines que merecen tu tiempo y los reúne en una tarea diaria. Cada uno explica en una línea por qué te interesa. Tócalo para leer el correo o usa **Abrir en tu correo**. Solo incluye boletines, nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja, y nunca contenido que ya hayas leído. Si no hay nada que destaque, no se crea ninguna tarea.

Aprende qué te interesa a partir de lo que abres, destacas o archivas sin leer, y de las opciones **Más como esto** y **Menos como esto** de cada selección. Los temas que tiene en cuenta aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Elimina un tema con × o añade uno propio. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que esté abierto. Nunca envía una notificación.

Solo lee el remitente, el asunto y el comienzo de cada boletín nuevo. Después, hace una pregunta breve sobre ellos a tu IA, con un límite diario para que el coste sea bajo. **Cambiar cuándo** permite ajustar la hora. Cuando cambias las indicaciones, se ejecuta como cualquier rutina, siguiendo tus indicaciones.

**Cumpleaños** crea una tarea por cada persona cercana cuyo cumpleaños sea hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve preparado en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando tú lo haces. Si no hay cumpleaños ese día, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autoalojada y de los campos de fecha llamados Birthday de las personas de Graph. Si todavía no hay ningún cumpleaños, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños está activado, una tarea te ofrece leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te muestra cuántos ha encontrado y quién coincide con personas de Graph por su nombre y apellido. Si un nombre corresponde a más de una persona, se omite y aparece en la lista.

Solo **Guardar** guarda la información en la página de cada persona: el cumpleaños y la foto de perfil de Facebook, si aún no tiene foto. Los cumpleaños y las fotos que añadas se mantienen, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta: para hacerlo, toca **Importar de nuevo** en la tarea. El navegador debe tener iniciada la sesión de Facebook. Si no es así, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Cuando hayas iniciado sesión, leerá la página automáticamente. The Machine nunca inicia sesión por ti.

Cuenta las amistades que no están en Graph e incluye algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de guardar: incluye el nombre y el cumpleaños de cada una, pero nunca se comparte con un Fleet de trabajo. Se omite cualquier nombre que ya tenga alguien en Graph o que tuviera alguien que hayas eliminado permanentemente. Los recordatorios de cumpleaños solo se envían para las personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** revisa tus recibos, facturas y avisos de renovación una vez al mes, y reúne tus suscripciones en una sola tarea. Muestra cuánto cuesta cada una, cuándo se cobrará la próxima vez y avisa si termina una prueba o sube el precio. Solo aparecen las suscripciones que puede identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Selecciona **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por una suscripción que mantengas, salvo que cambie su precio. **Cancelar** muestra la página para cancelarla o prepara un borrador para pedir la cancelación, que solo se envía cuando tú lo haces. Entre ejecuciones, comprueba las suscripciones cada día y crea una tarea si se va a cobrar una prueba o una renovación en los próximos 7 días.

Para que lo haga en la página del servicio, por ejemplo, para cambiarte a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y cualquier cosa que vaya más allá de lo que has pedido espera a que lo confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que contactes con alguien cercano, solo cuando haya un motivo real. En su tarjeta, selecciona a quién quieres incluir de una lista breve de personas con las que intercambias mensajes durante meses, o toca **Alguien más** para buscar a cualquier otra persona de Graph por nombre o dirección. Pulsa Intro para añadir el primer resultado y Esc para cerrar. Aquí no aparecen contactos ni compañeros de trabajo. Elimina a alguien con ×.

Solo recibirás un recordatorio si hace mucho más tiempo de lo habitual que no habláis y hay algo concreto que decir: noticias que haya compartido, también en el resumen de su página, una promesa pendiente o un mensaje que nunca respondiste.

Si una noticia se refiere a una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de ese día con sus mensajes más recientes. Se crea una tarea con el motivo y un mensaje breve preparado en el lugar donde sueles hablar con esa persona, y en su idioma. Solo se envía cuando tú lo haces. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana y uno por persona al mes. No envía ninguno a alguien con quien hayas hablado hace poco. Si seleccionas **No hace falta** en un recordatorio, esperará más tiempo antes de volver a recordártelo para esa persona, y cada vez esperará más.

Nunca envía notificaciones y siempre se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en el trabajo (lo que llega a tus cuentas de trabajo o una promesa o un dato sobre el trabajo) y, si existe, prepara los mensajes en una conversación ajena al trabajo.

**Hallazgos de segunda mano** supervisa una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca lo que quieras con los filtros que necesites, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que tendrás que añadirla de nuevo para hacer otra.

Cada 3 horas, abre la búsqueda en el navegador propio de The Machine y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y las palabras que has excluido con código sencillo.

Abre cada anuncio nuevo que cumpla los requisitos. Tu IA evalúa el estado del artículo a partir de la foto y la descripción, y al vendedor a partir de sus reseñas, valoración y antigüedad de la cuenta. Los anuncios que parecen interesantes aparecen en una sola tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea está abierta, los nuevos hallazgos se añaden arriba, aumenta el recuento y vuelve a avisarte, porque las buenas ofertas duran poco. Cuando la marques como hecha, el siguiente hallazgo empezará una tarea nueva. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina respeta los sitios y mantiene el coste bajo: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación es una pregunta breve a tu IA y usa una foto. En la primera ejecución comprueba los anuncios más recientes y marca el resto como vistos. Así, en las siguientes solo aparecen anuncios nuevos.

Si el sitio te pide que inicies sesión, muestra una verificación para robots o impide la lectura, una tarea te lo indica y muestra **Abrir** para que lo veas en el navegador de The Machine. Inicia sesión o supera la verificación por tu cuenta. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve verificaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite indicar otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online en tu correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando parece que va a tocar comprarlo de nuevo, crea una tarea con el artículo, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo artículo y la misma cantidad, si The Machine puede verificar que coinciden. Si no puede, abre la página del artículo. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo artículo a intervalos regulares, así que una compra puntual o un intervalo poco habitual no genera una tarea. Por ahora, lee las tiendas que usan Shopify. Tu IA solo lee los correos nuevos de pedido de esas tiendas y hace una pregunta breve por ejecución. Estas tareas nunca envían notificaciones y volver a pedir el artículo cierra la tarea abierta.

**Atar cabos** lee lado a lado los hilos recientes una vez por semana para encontrar trabajo que solo se detecta al relacionar hilos distintos. Por ejemplo, tres clientes informan del mismo error y otro hilo contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una cita los mensajes que relaciona e incluye un borrador o un plan listo para usar. Nunca mezcla Trabajo y Personal. Si la relación no está clara, la fecha ya ha pasado o una tarea ya cubre el tema, no se crea ninguna tarea. Tampoco vuelve a relacionar los hilos que ya ha unido una vez. Si no encuentra nada claro durante una semana, muestra **Nada nuevo**.

Lee cada hilo una vez y solo vuelve a leerlo cuando llega un mensaje nuevo, así que cada semana hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** la ejecuta de inmediato. **Pruébalo** en **Editar** muestra lo que crearía, sin crear tareas.

**¿Qué cambió?** comprueba cada semana los mensajes nuevos comparándolos con los anteriores, tanto en el correo como en los chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y más), incluso entre distintos servicios: un mensaje de WhatsApp puede cambiar el sentido de lo que decía un correo de hace meses. Nunca compara Trabajo con Personal. Todavía no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se ha activado.

Puede que una función que hayas lanzado elimine las objeciones de un comprador, que una recomendación encaje con una nueva necesidad o que una decisión que explicaste dependa de una suposición que ya no se sostiene.

Una tarea explica con claridad qué ha cambiado y con qué lo compara, por ejemplo: «Acme ahora dice que la exportación está disponible; en su correo de marzo decía que faltaba» o «tu mensaje de WhatsApp de marzo». Incluye los dos mensajes y un borrador o una comparación.

Nada se envía automáticamente. Las conversaciones de seguimiento, los aniversarios, los boletines y las noticias que no indiquen ningún cambio no generan tareas. **No hace falta** descarta el hilo anterior, incluso si llega otra actualización. Revisa una muestra y crea como máximo cuatro tareas a la semana, así que puede que no encuentre alguna coincidencia. **Detener** termina las comprobaciones.

**Descubrimientos** busca en la web una vez por semana algo que pueda cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Tiene en cuenta tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses para el resumen. Es habitual que no encuentre nada y, en ese caso, no se crea ninguna tarea.

Revisa Trabajo y Personal por separado. Cada hallazgo aparece como una tarea discreta en el área correspondiente, con una breve explicación y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. **No hace falta**, junto con un motivo, ayuda a orientar las búsquedas, y si hay dos hallazgos sobre un mismo tema, los detiene. **Hazlo** en un hallazgo solo sirve para leer y preparar borradores. Registrarse o enviar algo espera a que des tu visto bueno.

Las búsquedas solo envían palabras sencillas en inglés, palabras de los temas de tu resumen y el año actual o el siguiente, como «subvención para innovación de pequeñas empresas de software». Se omite cualquier otra palabra: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las palabras, orientarás lo que busca, pero seguirá ejecutándose con su propio código y eso nunca cambiará lo que puede enviar una búsqueda.

Las búsquedas se hacen con el servicio de búsqueda web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras la rutina de una plantilla conserve las indicaciones originales, se ejecuta con su propio código, sin usar tu plan de IA. Por ejemplo, Limpieza de spam primero enumera los correos nuevos de remitentes desconocidos con código y solo hace una pregunta breve a tu IA cuando encuentra alguno. Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado. Si cambias las indicaciones, se ejecutará como cualquier rutina, siguiendo tus indicaciones.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción por correo. Si editas Cumpleaños, te muestra el resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla**, en **Editar**, restaura las indicaciones originales.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y publica el resultado en la página Rutinas. Cada resultado muestra **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Una ejecución que termina sin resultado cuenta como una ejecución fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas que encuentran en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos, pero nunca una dirección inventada para transmitir lo que han leído. Solo una plantilla puede cambiar el correo, y solo lo que confirmes en su tarea.

Cuando el trabajo de una rutina termina con una publicación o un mensaje, hace todo hasta ese paso y muestra el borrador, por ejemplo, **Publicaría en X:**. Después de una ejecución real, lo recibes en una tarea para aprobarlo. En una ejecución de prueba solo se muestra.

El nombre indica el tema y el lugar donde se publicará. **De tu rutina**, debajo del nombre, abre la rutina. El botón indica el paso, como **Preparar publicación**: deja todo listo, pero no publica nada. Puedes publicar desde el resultado. Si The Machine no puede hacerlo por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el área de la cuenta desde la que se publicará, como Trabajo para la cuenta X de tu empresa, así que nunca te pedirá que la muevas.

Una ejecución puede seguir tus [habilidades](skills.md) activadas, seleccionadas según lo que haga la rutina. Solo lee por completo las que sean pertinentes. El resultado las enumera en **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Si un resultado es largo, se contrae y muestra una vista previa breve. **Mostrar más**, o tocar el resultado, permite abrirlo.

Cada ejecución conoce el resultado anterior, así que puede explicar qué ha cambiado desde entonces.

Después de una ejecución satisfactoria, tu Machine puede crear por su cuenta una receta para las tareas de lectura que se repiten, como qué correos o cambios de GitHub debe revisar. En las siguientes ejecuciones, primero los lee con código sencillo. La IA solo selecciona lo que importa y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la ejecución lee por su cuenta y la corrige. Aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin ejecución

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta una vez la más reciente. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, como cualquier tarea en segundo plano. **Ejecutar ahora** la ejecuta de inmediato, antes que las ejecuciones programadas. Cuando esté listo, el resultado aparecerá en la tarjeta. Si una ejecución se queda bloqueada o no puede iniciarse ese día, se indica que no funcionó y se vuelve a intentar en la siguiente.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. La frecuencia y los resultados anteriores se mantienen. **Cambiar cuándo** permite indicar otra frecuencia con tus propias palabras, como «todos los días entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas indicaciones y muestra el resultado. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que selecciones **Reanudar** en la tarjeta. Las rutinas en pausa aparecen en **En pausa**, debajo de tus rutinas. Lo que no se haya ejecutado mientras estaban en pausa no se ejecutará después. **Detener** termina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si usas **Pedir cambios** en la tarea de una rutina, o escribes en su chat, y tu nota debe aplicarse a todas las ejecuciones, por ejemplo, «no uses nunca emojis», la tarea te ofrece **Cambiar también la rutina**. La opción aparece en la tarea y en su chat, debajo de la respuesta. Te muestra qué cambiaría en las indicaciones de la rutina y esta solo cambia si pulsas **Cambiarla**. **Dejarla así** la mantiene sin cambios. Si la corrección solo afecta a ese borrador, no se ofrece esta opción.

## Avanzado: pasos de script

No necesitas un script: explica con tus propias palabras qué debe hacer una rutina y tu Machine se encargará del resto.

Si tienes experiencia, también puedes ejecutar tus propios comandos en tu Machine desde una rutina. En el menú ⋯, selecciona **Avanzado: pasos de script**. **Editar** solo los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando, en su carpeta (o en tu carpeta personal si no indicas ninguna), durante un máximo de los segundos especificados. Lo que imprima se envía a la ejecución para que trabaje con ello. Si no hay indicaciones, lo que imprima será el resultado.

Si dos ejecuciones fallan de la misma manera, tu Machine comprueba si una habilidad está desactivada, falta un comando o una carpeta, no se puede acceder a ellos o falta una página de búsqueda. Si es así, te lo dice una vez y espera. Abre la rutina para solucionarlo. Las ejecuciones automáticas se reanudarán cuando la configuración vuelva a funcionar. Una rutina que hayas pausado seguirá en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen una rutina en pausa. **Pruébalo** no cuenta como uno de los dos fallos.

**Comprobación** recibe como entrada el resultado de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y lo que haya indicado la comprobación. Si falla un comando de Consultar datos, se muestra lo mismo.

Los comandos deben estar en una sola línea y se ejecutan sin un intérprete de comandos: no se admiten tuberías ni variables. Los pasos de script los configuras tú solo en tu panel. Tanto las ejecuciones de prueba como **Pruébalo** ejecutan también Consultar datos y lo indican. Aun así, no envían ni guardan nada. Como una rutina nunca envía nada, los pasos de script solo deben leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee (nunca los cambia) y ofrece como rutinas los que encajan, en **Sugerido**. Cada uno se ha ejecutado una vez, así que puedes ver un resultado real.

Conserva las correcciones que hayas hecho en el trabajo y omite lo que se haya enviado o publicado. Si un trabajo ejecutaba un script o leía datos recopilados por un trabajo con script, lo incluye como Consultar datos. **Añadir** lo convierte en rutina. **No, gracias** hace que no vuelva a preguntar por ese trabajo. Si un trabajo te recordaba que tenías que hacer algo, aparece en Tareas como una propuesta de tarea recurrente.

Antes de añadir una sugerencia, puedes cambiarla como cualquier rutina con **Editar** y **Cambiar cuándo**, en el menú ⋯. **Ejecutar de nuevo** la ejecuta ahora con las indicaciones actuales para que veas resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el resultado nuevo sustituye al anterior.

Puede haber como máximo tres sugerencias pendientes a la vez. Después de una semana de ejecuciones satisfactorias, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja ambos en ejecución.

## A partir de lo que haces

Tu Machine también detecta las tareas que haces con cierta frecuencia y te las ofrece como rutinas en **Sugerido**, incluso si no usas OpenClaw. Busca:

- la misma solicitud tres veces seguidas o más, como «resume los tickets de soporte abiertos» todos los lunes;
- un correo que envías con cierta frecuencia, como un informe semanal a tu equipo;
- boletines y correos de novedades que llegan todas las semanas;
- un canal de Slack muy activo donde otras personas escriben cada semana;
- correos que reenvías de uno en uno a la misma persona, como los del colegio y las actividades extraescolares a tu pareja. Un resumen semanal para esa persona evita que tengas que reenviarlos;
- la misma solicitud que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia explica qué ha detectado, por ejemplo, «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas», y se ejecuta una vez para que veas un resultado real. Piensa en un resumen para el equipo, un informe breve antes de una llamada semanal, un resumen de soporte o desarrollo, un seguimiento de tus cifras o un resumen de los boletines que recibes.

Solo sugiere cosas que sean específicas para ti y claramente útiles: un resumen de noticias solo sobre tus propios boletines, nunca uno genérico. Si nada encaja, no se muestra ninguna sugerencia.

Comprueba como máximo una vez al día y ofrece como máximo una sugerencia nueva a la semana, sin enviarte una notificación. **No, gracias** hace que esa sugerencia no vuelva a aparecer. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo permanece en tu Machine. Si cierras una tarea con cierta frecuencia, se ofrece como tarea recurrente.

## Rutinas y tareas recurrentes

Una [tarea recurrente](recurring.md) te recuerda que tienes que hacer algo. Una rutina es una tarea que tu Machine hace por su cuenta y te muestra. Usa una tarea recurrente para «pagar el alquiler el día 1» y una rutina para «todos los viernes, dime qué oportunidades llevan tiempo sin avanzar».

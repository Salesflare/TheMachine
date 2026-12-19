---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta, con una frecuencia determinada, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 71506a80bed96b89
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y escribe en una línea qué debe hacer y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «todas las mañanas entre semana, haz una lista de los correos que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora es la del reloj de tu Machine. La primera vez que se ejecuta, se le asigna un nombre corto.

Al pulsar **Añadir** primero se hace una prueba para que veas el resultado antes de guardar la rutina. No se envía ni se guarda nada. Después, **Añadir** la activa con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo, y **Cancelar** la descarta.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», añade lo que ocurre, una coma y lo que hay que hacer: «cada vez que un cliente informe de un error, comprueba en GitHub si ya hay informes y prepara una respuesta de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: muestra qué mensajes de los últimos 14 días la habrían activado, sin ejecutar nada. Si tienes muchos mensajes, comprueba los últimos cientos y te indica hasta dónde ha llegado. Si tus mensajes empiezan más tarde, como cuando acabas de conectar un buzón, te indica desde dónde. Al pulsar **Probar con el historial** en la tarjeta, se vuelve a hacer la prueba. En vez de mostrar una frecuencia, la tarjeta indica **Cuándo** y qué ocurre.

Al pulsar **Pruébala con el más reciente.** se ejecuta de verdad con el mensaje más reciente que haya encontrado y se muestra el resultado, junto con lo que leyó y lo que dejó fuera. No se envía ni se guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta manera, selecciónala en **Ejecutar cuando…**, en Aprendizaje > Habilidades. La tarjeta muestra el nombre de la habilidad.

La rutina revisa el correo y los chats, a menos que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para que revise solo esos mensajes. Indica una empresa, Trabajo o Personal para limitarla a esa área.

Solo revisa los mensajes que llegan después de añadir o reanudar la rutina. Nunca se ejecuta con el historial importado, los mensajes que se importan al conectar una cuenta nueva, tus propios mensajes ni nada que haya creado The Machine, como el borrador de una rutina.

Cada ejecución se limita al área de los mensajes que la activaron: solo lee los mensajes de esa área y usa únicamente lo que The Machine ha aprendido en ella. Sus borradores quedan en una tarea para que los revises, como los de cualquier rutina.

Primero se hacen comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y a qué área pertenece. Solo cuando tus indicaciones requieren interpretar algo, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos, por lotes y con un límite diario, para reducir el coste.

Los mensajes de una conversación inician una sola ejecución, y una conversación que ya la ha iniciado no puede iniciar otra durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, cada hilo cuenta como una conversación. Una respuesta nueva de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, y el modelo pequeño la lee. Si hay una ejecución en curso, esta también incluye los mensajes nuevos.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otro número. En **Cambiar cuándo**, puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica «En pausa por hoy» y cuenta los mensajes que se han quedado fuera. Si aumentas el límite, la rutina se reanuda enseguida.

Aunque elijas Sin límite, se aplican el límite diario de mensajes que puede revisar el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto diario de uso de cada rutina: cuando se agota, la rutina se pausa hasta mañana.

**Cambiar cuándo** alterna entre una frecuencia y las indicaciones «cada vez que...». **Pausar** detiene la revisión. Al pulsar **Reanudar**, vuelve a ejecutarse con los próximos mensajes que lleguen.

## Plantillas

En **Plantillas**, al final de Rutinas, pulsa **Añadir** para activar una rutina lista para usar. Se ejecuta una vez enseguida y, después, cada mañana a las 7:30 (Limpieza de spam cada hora, Hallazgos de segunda mano cada 3 horas, Atar cabos y Descubrimientos una vez a la semana, Suscripciones y pruebas una vez al mes). La tarjeta muestra sus indicaciones, como la de cualquier rutina, y **Editar** permite cambiarlas o modificar el nombre.

Si recibes muchos newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), verás sobre tus tareas un aviso que indica cuántos han llegado y qué haría la rutina, junto con **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma manera si has movido a mano 5 o más correos a spam en una semana. **Activar** la añade como lo haría **Añadir** aquí. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco volverá a ofrecerse una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por área (trabajo y personal) con los newsletters del último día. En cada uno puedes elegir **Mantener** o **Darse de baja**. Para darte de baja, usa el enlace de baja con un clic de la lista o envía un correo de baja desde tu dirección si tienes activado el envío. Si no, The Machine se da de baja en la página de la lista desde su propio navegador. Si hace falta iniciar sesión, resolver un captcha o elegir una opción, tendrás que hacerlo tú. La fila explica el motivo e incluye **Abrir página de baja**.

Si solo quieres evitar que una lista genere tareas, pero seguir recibiendo sus correos, escribe «Esta lista no necesita generar tareas» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos que llegan a través de una dirección de grupo, como un grupo de Google, aparecen bajo el nombre de quien los ha escrito y nunca te dan de baja del grupo. Si el remitente no tiene un sistema propio para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con correos de remitentes desconocidos que parecen spam. En cada uno puedes elegir **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba cada hora, así que normalmente el spam aparece antes de que lo veas. Mientras la tarea siga abierta, los mensajes nuevos de spam se añaden a ella.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover los correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail, y The Machine recuerda que el remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en vez de **Añadir**.

Se considera desconocido a alguien a quien nunca has escrito. Un «Re:» solo cuenta como conversación si el hilo incluye un mensaje tuyo. Los correos que llegan a través de una dirección de grupo, como un grupo de Google, se atribuyen a quien los ha escrito, nunca al grupo.

No volverá a preguntarte por un remitente que hayas marcado como **No es spam** en ese buzón. Si un remitente que marcaste como spam, en la tarea o en tu buzón, vuelve a llegar a ese buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Los correos que llegan a través de un grupo o una lista de correo se revisan desde cero cada vez. Los correos que tú mismo mueves a spam también ayudan a detectar mensajes parecidos.

Nada cambia hasta que lo confirmas en la tarea o dices que sí en [Hablar](talk-live.md). Toca un remitente para leer primero el correo: seguirá sin leerse y no cambiará nada. Puedes leer un newsletter mientras se cargan sus imágenes. Desde Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que lo has abierto.

No volverá a preguntarte por los remitentes sobre los que ya hayas decidido. Si en un día no hay newsletters ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido qué hacer con todos los remitentes, la tarea indicará que ha terminado y aparecerá **Marcar como hecho**.

**Resumen diario** selecciona una vez al día, en una sola tarea, los artículos de newsletters que más te pueden interesar. Cada uno explica en una línea por qué te interesa. Tócalo para leer el correo o usa **Abrir en tu correo**. Solo incluye newsletters: nunca correos de personas, recibos o remitentes de los que te hayas dado de baja, ni contenido que ya hayas leído. Si no encuentra nada destacable, no crea ninguna tarea.

Aprende qué te interesa a partir de lo que abres, marcas con una estrella o archivas sin leer, y de las opciones **Más como esto** y **Menos como esto** de cada selección. En la tarjeta de la rutina, los temas que selecciona aparecen en **Más de** y **Menos de**. Elimina un tema con × o añade uno propio. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que esté abierto y nunca envía una notificación.

Solo lee el remitente, el asunto y el comienzo de cada newsletter nuevo, y hace una pregunta breve sobre ellos a tu IA, con un límite diario para reducir el coste. **Cambiar cuándo** permite elegir la hora. Si cambias las indicaciones, la rutina se ejecuta como cualquier otra, siguiendo las que escribas.

**Cumpleaños** crea una tarea por cada persona cercana que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Para cada una prepara un saludo breve en el lugar donde sueles hablar con ella, como su chat de WhatsApp o tu conversación de correo, y en su idioma. Solo se envía cuando lo haces tú. Si no hay cumpleaños ese día, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autohospedada y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te mostrará cuántos ha encontrado y cuáles coinciden con personas de tu Graph por nombre y apellidos. Si un nombre corresponde a más de una persona, se omitirá y aparecerá en la lista.

Solo **Guardar** los añade a la página de cada persona: el cumpleaños y la foto de perfil de Facebook, si todavía no tiene foto. Los cumpleaños y las fotos que añadas allí se conservan, y una foto que ya tenga nunca se sustituye. No se escribe nada en Facebook.

No vuelve a leer los cumpleaños automáticamente. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Cuando lo hayas hecho, leerá la página automáticamente. The Machine nunca inicia sesión por ti.

También se cuentan las amistades que no están en tu Graph y se muestran algunos nombres. **Añadir … como contactos personales** las añade todas a la vez, incluso después de guardar: cada una con su nombre y cumpleaños, sin compartirlas nunca con un Fleet de trabajo. Se omiten los nombres que ya tiene alguien en tu Graph y los de las personas que hayas eliminado definitivamente. Los recordatorios de cumpleaños siguen apareciendo solo para las personas a las que escribes.

Al pulsar **Deshacer** en la tarea, se eliminan exactamente esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** revisa una vez al mes los recibos, las facturas y los avisos de renovación, y reúne tus suscripciones en una tarea: cuánto cuesta cada una, cuándo se cobrará de nuevo y un aviso si termina una prueba o sube el precio. Solo se muestran las suscripciones de las que tiene certeza. Si no encuentra ninguna, no crea una tarea.

Para cada una, elige **Mantener** o **Cancelar**. No volverá a preguntarte por una suscripción que mantengas, salvo que cambie el precio. **Cancelar** te lleva a la página de cancelación o prepara un borrador para pedir la cancelación. El mensaje solo se envía cuando lo haces tú. Entre una revisión y otra, comprueba cada día si una prueba o renovación se cobrará en los próximos 7 días. En ese caso, crea una tarea.

Para que lo haga en la página del servicio, por ejemplo, para cambiar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y cualquier paso que vaya más allá de lo que has pedido queda pendiente de tu confirmación (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo cuando haya un motivo real. En su tarjeta, elige quién quieres incluir de una lista breve de personas con las que hablas directamente en ambos sentidos desde hace meses. También puedes tocar **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Pulsa Intro para añadir el primer resultado y Esc para cerrar. No aparecen contactos de trabajo ni compañeros. Elimina a alguien con ×.

Solo te recuerda escribir si hace mucho más de lo habitual que no habláis y hay algo concreto que decir: noticias que haya compartido, también en el resumen de su página, una promesa pendiente o un mensaje que nunca respondiste.

Si una noticia incluye una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de esa fecha, junto con sus mensajes más recientes. Se crea una tarea con el motivo y un mensaje breve preparado en el lugar donde sueles hablar con esa persona, en su idioma. Solo se envía cuando lo haces tú. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana y uno por persona al mes. Tampoco envía ninguno a alguien con quien hayas hablado hace poco. Si eliges **No hace falta** en un recordatorio, tardará más en volver a sugerir a esa persona, y el intervalo aumentará cada vez.

Nunca envía notificaciones y se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en el trabajo (lo que llega a tus cuentas de trabajo o una promesa o un dato sobre el trabajo) y, si tienes una conversación fuera del trabajo, el borrador se prepara allí.

**Hallazgos de segunda mano** vigila una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz una búsqueda con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que tendrás que volver a añadirla para la siguiente.

Cada 3 horas abre la búsqueda en el navegador de The Machine y busca anuncios que aún no haya visto. El precio, la distancia y las palabras que hayas excluido se comprueban primero con código sencillo.

Abre cada anuncio nuevo que cumpla los requisitos. Tu IA evalúa el estado a partir de la foto y la descripción, y al vendedor según sus reseñas, su valoración y la antigüedad de su cuenta. Los anuncios que parecen buenos se añaden a una sola tarea, cada uno con su foto, título, precio y una valoración breve. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea esté abierta, los nuevos hallazgos se añaden al principio, aumenta el recuento y recibes otra notificación, porque las buenas ofertas duran poco. Marca la tarea como hecha y el siguiente hallazgo iniciará una nueva. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina funciona de forma sencilla y económica: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución, con una pausa entre ellos, y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA y una foto. En la primera ejecución comprueba los anuncios más recientes y da por vistos los demás, así que las siguientes solo muestran novedades.

Si el sitio te pide iniciar sesión, muestra una comprobación para robots o impide la lectura, una tarea te lo indicará e incluirá **Abrir** para que lo veas en el navegador de The Machine. Inicia sesión o completa allí la comprobación. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite introducir otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** revisa las confirmaciones de pedidos de tiendas online que recibes en el correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que toca volver a comprarlo, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y la misma cantidad, si The Machine puede confirmar que es el correcto. Si no puede, abre la página del producto. Comprueba el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo producto a intervalos regulares, así que una compra puntual o un intervalo inusual no genera una tarea. Por ahora, revisa las tiendas que usan Shopify. Tu IA solo lee los correos nuevos de pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones y volver a pedir el producto cierra la tarea abierta.

**Atar cabos** revisa una vez a la semana tus conversaciones recientes en paralelo para encontrar trabajo que solo se detecta al relacionar conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otra conversación contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana, cada una con las citas de los mensajes que relaciona y un borrador o plan listo. Nunca mezcla Trabajo y Personal. Si la relación no está clara, la fecha ya ha pasado o una tarea ya cubre el tema, no crea ninguna. Tampoco vuelve a relacionar conversaciones que ya haya unido. Si durante una semana no encuentra nada claro, muestra **Nada nuevo**.

Lee cada conversación una vez y vuelve a leerla solo cuando llega un mensaje nuevo, así que cada semana hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** la inicia enseguida. **Pruébalo** en **Editar** muestra lo que crearía, sin generar tareas.

**Descubrimientos** busca en la web una vez a la semana cosas que podrían cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Usa tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es normal que no encuentre nada; en ese caso, no crea ninguna tarea.

Revisa Trabajo y Personal por separado. Cada hallazgo aparece como una tarea discreta en su área, con una explicación breve y enlaces a las fuentes. Nunca vuelve a buscar lo mismo dos veces en una semana ni te muestra dos veces la misma página. Si marcas **No hace falta** y explicas el motivo, orientas las búsquedas. Si marcas dos hallazgos del mismo tema, dejará de buscarlo. **Hazlo** en un hallazgo solo sirve para leer y preparar un borrador. Para registrarte o enviar algo, tendrá que esperar a que des tu visto bueno.

Las búsquedas solo envían palabras corrientes en inglés, palabras de los temas de tu resumen y el año actual o el siguiente. Por ejemplo, «small software firm innovation grant». Se excluyen todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Cambiar las indicaciones orienta lo que busca, pero la rutina sigue ejecutándose con su propio código y las indicaciones nunca cambian lo que puede enviar una búsqueda.

Las búsquedas se hacen con el buscador web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras la rutina de una plantilla conserve las indicaciones originales de la plantilla, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero muestra en código los mensajes nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno; Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado). Si cambias el nombre, las indicaciones se mantienen. Si cambias las indicaciones, la rutina se ejecuta como cualquier otra, siguiendo las que escribas.

Limpieza de newsletters y Limpieza de spam siguen creando la misma tarea, con una opción por correo. Una rutina de Cumpleaños editada muestra el resultado y, como máximo, un borrador, no una tarea por persona. Pulsa **Volver a la plantilla** en **Editar** para restaurar las indicaciones originales.

## Qué hace una rutina

A la hora programada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y publica el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas que han encontrado en lo que han leído o en una búsqueda, direcciones de páginas sencillas y sitios conocidos. Nunca abren una dirección inventada para transmitir lo que han leído. Solo una plantilla puede modificar el correo, y solo aquello que confirmes en su tarea.

Si una rutina tiene que acabar publicando o enviando un mensaje, hace todo lo anterior a ese paso y muestra el borrador, por ejemplo, **Publicaría en X:**. Después de una ejecución real, lo recibirás como una tarea para aprobarlo. Una prueba solo lo muestra.

El nombre indica de qué trata la rutina y dónde se publica. Pulsa **De tu rutina**, debajo del nombre, para abrirla. El botón indica el paso que se va a realizar, como **Preparar publicación**: prepara el contenido, pero no publica nada. Puedes publicarlo desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el área de la cuenta desde la que se va a enviar, como Trabajo para la cuenta X de tu empresa, así que nunca te pedirá que la cambies de área.

Una ejecución puede seguir tus [habilidades](skills.md) activadas que encajen con la tarea de la rutina. Solo se leen completas las que encajan. El resultado las indica bajo **Usadas:**. Una habilidad nunca hace que una rutina envíe o cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias, si las hay. Los resultados largos se reducen a una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución tiene en cuenta el resultado anterior, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir por su cuenta una receta para las lecturas que siempre son iguales, como qué correos o cambios de GitHub hay que revisar. En las siguientes ejecuciones, primero los lee con código sencillo. Después, la IA selecciona lo importante y lo redacta con menos tokens. La receta solo lee. Si deja de funcionar, la rutina vuelve a leer por su cuenta y la corrige. La receta aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin actividad

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones que se perdió. Solo ejecuta una vez la más reciente. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, como cualquier tarea en segundo plano. **Ejecutar ahora** la inicia de inmediato, antes de las ejecuciones programadas. El resultado aparece en la tarjeta cuando esté listo. Si una ejecución se queda atascada o no puede iniciarse ese día, aparecerá como fallida y volverá a intentarlo en la siguiente ejecución.

## Cambiar o detener una rutina

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. La frecuencia y los resultados anteriores se mantienen. **Cambiar cuándo** permite indicar una nueva frecuencia con tus propias palabras, como «todos los días entre semana a las 8». Ambas opciones tienen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas indicaciones y muestra el resultado. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en su tarjeta. Las rutinas pausadas aparecen en **En pausa**, debajo de tus rutinas. Las ejecuciones que se pierdan durante la pausa no se harán después. **Detener** termina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si eliges **Pedir cambios** en la tarea de una rutina o escribes en su chat, y la indicación sirve para todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrecerá **Cambiar también la rutina**, tanto en la tarea como debajo de la respuesta en su chat. Verás qué cambiará en las indicaciones de la rutina. La rutina solo cambiará cuando pulses **Cambiarla**. **Dejarla así** la deja como está. Si solo quieres corregir ese borrador, no se mostrará ninguna opción.

## Avanzado: pasos de script

No hace falta escribir scripts: explica con tus propias palabras qué debe hacer una rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes ejecutar tus propios comandos en tu Machine: abre el menú ⋯ y selecciona **Avanzado: pasos de script**. **Editar** solo aparece cuando la rutina ya tiene pasos. **Consultar datos** ejecuta primero un comando en su carpeta, o en tu carpeta de inicio si no indicas ninguna, durante un máximo de los segundos que hayas especificado. Lo que imprima se usará en la ejecución. Si no escribes ninguna indicación, lo que imprima será el resultado.

Si dos ejecuciones fallan de la misma manera, tu Machine comprueba si hay una habilidad desactivada, falta un comando o una carpeta, no se puede acceder a ellos o no está disponible una página de búsqueda. Si es así, te lo indica una vez y espera. Abre la rutina para corregirlo. Las ejecuciones automáticas se reanudan cuando la configuración vuelve a funcionar. Si habías pausado la rutina, seguirá en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen una rutina en pausa. **Pruébalo** no cuenta para el límite de dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** junto con el mensaje de la comprobación. Si falla un comando de Consultar datos, se muestra lo mismo.

Cada comando debe ocupar una línea y se ejecuta sin un shell: no se permiten tuberías ni variables. Los pasos de script los defines tú y solo se configuran en tu panel. Las pruebas y las ejecuciones de **Pruébalo** también ejecutan Consultar datos y lo indican, pero siguen sin enviar ni guardar nada. Una rutina nunca envía nada, así que los pasos de script solo deben leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee, pero nunca los modifica, y te ofrece como rutinas los que encajan, en **Sugerido**. Cada uno se ejecuta una vez para que puedas ver un resultado real.

Conserva las correcciones que hiciste al trabajo y excluye lo que haya enviado o publicado. Si el trabajo ejecutaba un script o leía datos recopilados por un trabajo con script, los añade como Consultar datos. **Añadir** lo convierte en una rutina. Si eliges **No, gracias**, no volverá a preguntarte por ese trabajo. Si el trabajo te recordaba que hicieras algo, aparecerá en Tareas como una oferta de tarea periódica.

Antes de añadir una sugerencia, puedes cambiarla como cualquier rutina con **Editar** y **Cambiar cuándo**, en su menú ⋯. **Ejecutar de nuevo** la ejecuta ahora con las indicaciones actuales para que veas resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el resultado nuevo sustituye al anterior.

Puede haber como máximo tres sugerencias pendientes a la vez. Después de una semana de ejecuciones correctas, la rutina te pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. Si eliges **Mantener**, ambos seguirán en marcha.

## A partir de lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y te las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de asistencia abiertos» todos los lunes;
- un correo que envías habitualmente, como un informe semanal a tu equipo;
- newsletters y correos de novedades que recibes cada semana;
- un canal de Slack activo donde otras personas escriben todas las semanas;
- correos que reenvías uno a uno a la misma persona, como los del colegio o las actividades extraescolares a tu pareja. Un resumen semanal para esa persona evita tener que reenviarlos;
- la misma petición que respondes con frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia explica qué ha detectado, por ejemplo, «Petición repetida 4 veces seguidas» o «Reenviaste 6 correos a Sam en 3 semanas», y se ejecuta una vez para que veas un resultado real. Piensa en un resumen para el equipo, una introducción antes de una llamada semanal, un resumen de asistencia o desarrollo, un seguimiento de tus cifras o un resumen de los newsletters que recibes.

Solo sugiere rutinas que sean específicas para ti y claramente útiles: un resumen de noticias incluirá únicamente tus propios newsletters, nunca uno genérico. Si no encuentra nada que encaje, no habrá sugerencias.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva a la semana, sin enviar notificaciones. Si eliges **No, gracias**, no volverá a mostrar esa sugerencia. Los reenvíos y las respuestas se quedan en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si completas una tarea con regularidad, en su lugar recibirás una oferta de tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que tienes que hacer algo. Una rutina es una tarea que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades llevan tiempo sin novedades».

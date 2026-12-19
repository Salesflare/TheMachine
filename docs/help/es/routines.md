---
title: Rutinas
area: cards
summary: Trabajo que tu Machine hace por su cuenta, con cierta frecuencia, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: f778e30313d2c38d
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y di en una línea qué debe hacer y cuándo: «cada lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, enumera los correos a los que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecutará a las 8:00. La hora es la del reloj de tu Machine. La primera ejecución le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la mantiene con la frecuencia elegida, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la elimina.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», indica qué ocurre, añade una coma y di qué debe hacer: «cada vez que un cliente informe de un error, busca informes existentes en GitHub y prepara una respuesta». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: enumera los mensajes de los últimos 14 días que la habrían activado, pero no ejecuta nada. Si tienes muchos mensajes, comprueba los últimos cientos y te dice hasta qué fecha ha llegado. Si tus mensajes empiezan más tarde, como en un buzón que acabas de conectar, te indica dónde empiezan. **Probar con el historial**, en la tarjeta, vuelve a hacerlo. En lugar de una frecuencia, la tarjeta indica **Cuándo** y qué ocurre.

**Pruébala con el más reciente.** la ejecuta de verdad con el mensaje más reciente que haya encontrado y muestra el resultado, lo que ha leído y lo que ha dejado fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta forma, selecciónala en **Ejecutar cuando…**, en Aprendizaje > Habilidades. La tarjeta muestra el nombre de la habilidad.

La rutina consulta el correo y los chats, salvo que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o dominio («cualquiera de acme.com») para limitar la búsqueda. Indica una empresa, Work o Personal para ceñirte a esa área.

Solo consulta los mensajes que lleguen después de añadirla o reanudarla. Nunca se ejecuta con el historial importado, lo que se importa al principio al conectar una cuenta, tus propios mensajes ni nada que haya creado The Machine, como el borrador de una rutina.

Cada ejecución se mantiene en el área de los mensajes que la han activado: solo lee los mensajes de esa área y solo usa lo que The Machine ha aprendido allí. Sus borradores quedan en una tarea para que los revises, como los de cualquier rutina.

Primero se hacen comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y su área. Solo si tus indicaciones requieren una valoración, como «informa de un error», un modelo pequeño de IA lee los mensajes nuevos, por lotes y con un límite diario, para que el coste sea bajo.

Los mensajes de una conversación activan una sola ejecución, y una conversación que ya haya activado una no vuelve a hacerlo durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en los canales se tienen en cuenta los hilos. Una nueva respuesta de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, que lee el modelo pequeño. Si una ejecución sigue pendiente, se añaden los mensajes nuevos.

La tarjeta indica cuántas ejecuciones inicia al día: hasta 50, salvo que elijas otra cantidad. En **Cambiar cuándo**, puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica En pausa por hoy y cuenta los mensajes que se han quedado fuera. Al aumentar el límite, se reanuda de inmediato.

Aunque elijas Sin límite, se mantienen el límite diario de mensajes que comprueba el modelo pequeño, tu presupuesto de uso y el presupuesto diario de uso de cada rutina. Cuando se agota el presupuesto de una rutina, se pausa hasta mañana.

**Cambiar cuándo** permite alternar entre una frecuencia y una indicación del tipo «cada vez que…». **Pausar** detiene la búsqueda. Al pulsar **Reanudar**, vuelve a ejecutarse con los mensajes que lleguen a partir de ese momento.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina prediseñada. Se ejecuta una vez de inmediato y, después, cada mañana a las 7:30 (Limpieza de spam, cada hora; Hallazgos de segunda mano, cada 3 horas; Atar cabos, ¿Qué cambió? y Descubrimientos, una vez a la semana; Suscripciones y pruebas, una vez al mes). La tarjeta muestra sus indicaciones, como en cualquier rutina, y **Editar** permite cambiarlas o cambiar su nombre.

Si llega una gran cantidad de newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas que indica cuántas han llegado y qué haría la rutina, con las opciones **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma forma cuando has movido manualmente 5 o más correos a spam en una semana. **Activar** la añade igual que **Añadir** aquí. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco se ofrece una plantilla que ya hayas tenido antes.

**Limpieza de newsletters** crea una tarea por área (trabajo y personal) con las newsletters del último día. Cada una incluye las opciones **Mantener** o **Darse de baja**. La opción para darse de baja usa el enlace de baja de un solo clic de la lista o, si está activado el envío, el correo de baja desde tu dirección. Si no, The Machine se da de baja en la página de la lista desde su propio navegador. Si allí hace falta iniciar sesión, pasar un captcha o elegir opciones, te lo indica en la fila con **Abrir página de baja**.

Si no quieres que una lista genere tareas, pero quieres conservar sus correos, di «Esta lista no necesita tareas» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos recibidos a través de una dirección de grupo, como un grupo de Google, aparecen bajo el nombre de quien los ha escrito y nunca te dan de baja del grupo. Si el remitente no tiene su propia opción para darse de baja, la fila indica **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con correos de remitentes desconocidos que parecen spam. Cada uno incluye las opciones **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que normalmente el spam ya estará allí cuando llegues. Mientras la tarea esté abierta, el spam nuevo se añade a ella.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda que ese remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como conversación en un hilo en el que hayas escrito. Los correos recibidos a través de una dirección de grupo, como un grupo de Google, se cuentan bajo el nombre de quien los ha escrito, nunca bajo el del grupo.

No volverán a preguntarte por un remitente que hayas marcado como **No es spam** en ese buzón. Si vuelve a llegar a ese buzón un correo de un remitente que hayas marcado como spam, en la tarea o en tu buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Basta con confirmarlo con un toque.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Los correos de un grupo o una lista de correo se revisan desde cero cada vez. Los correos que hayas movido a spam también ayudan a identificar otros parecidos.

No se cambia nada hasta que confirmes la tarea o digas que sí en [Hablar](talk-live.md). Toca un remitente para leer el correo primero: seguirá como no leído y no se cambiará nada. Puedes leer una newsletter mientras se cargan sus imágenes. En Limpieza de spam no se cargan las imágenes de la web, así el remitente no puede ver que la has abierto.

No volverán a preguntarte por los remitentes sobre los que ya hayas decidido. Si un día no llegan newsletters ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indicará que ha terminado y aparecerá **Marcar como hecho**.

**Resumen diario** selecciona una vez al día, en una sola tarea, unas pocas noticias de newsletters que merecen tu atención. Cada una explica en una línea por qué te interesa. Tócala para leer el correo o usa **Abrir en tu correo**. Solo incluye newsletters, nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja, y tampoco incluye nada que ya hayas leído. Si no encuentra nada destacable, no se crea ninguna tarea.

Aprende qué te interesa según lo que abres, marcas con una estrella o archivas sin leer, y según las opciones **Más como esto** y **Menos como esto** de cada selección. Los temas que elige aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Elimina uno con × o añade los tuyos. Los temas con línea discontinua los ha aprendido la rutina por su cuenta. Un resumen nuevo sustituye al que esté abierto y nunca envía una notificación.

Solo lee el remitente, el asunto y el comienzo de cada newsletter nueva, y hace a tu IA una pregunta breve sobre ellas, con un límite diario para mantener el coste bajo. **Cambiar cuándo** permite establecer la hora. Cuando cambias sus indicaciones, funciona como cualquier rutina y las sigue.

**Cumpleaños** crea una tarea para cada contacto cercano que cumpla años hoy: personas a las que escribes tú, como amigos, familiares y contactos habituales. Cada tarea incluye un saludo breve, redactado en el idioma de esa persona y en el canal donde sueles hablar con ella, como su chat de WhatsApp o el hilo de correo. Solo se envía cuando lo haces tú. Si hoy no cumple años nadie, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se consultan cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), tus contactos de Google en una Machine alojada por ti y un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, aparecerá una tarea que ofrece consultar la página de cumpleaños de Facebook. Toca **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amigo. Indica cuántos ha encontrado y quiénes coinciden con personas de tu Graph por nombre y apellidos. Si hay más de una persona con el mismo nombre, se omite y se muestra en una lista.

Solo se guardan al pulsar **Guardar**, en la página de cada persona: el cumpleaños y la foto de perfil de Facebook si aún no tiene foto. Los cumpleaños y las fotos que hayas añadido allí se conservan, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

La rutina no vuelve a leer la página por su cuenta. Para hacerlo, toca **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Una vez dentro, leerá la página por su cuenta. The Machine nunca inicia sesión por ti.

Se cuentan los amigos que no estén en tu Graph y se muestran algunos nombres. **Añadir … como contactos personales** los añade todos a la vez, también después de guardar: incluye el nombre y el cumpleaños de cada uno, y nunca los comparte con un Fleet de trabajo. Se omite un nombre que ya tenga alguien de tu Graph o que tuviera alguien que eliminaste definitivamente. Los recordatorios de cumpleaños siguen limitándose a las personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** consulta una vez al mes tus recibos, facturas y avisos de renovación, y reúne tus suscripciones en una tarea: cuánto cuesta cada una, cuándo se cobra la próxima vez y si termina una prueba o sube el precio. Solo incluye las que puede identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. Si eliges mantener una, no volverá a preguntarte por ella salvo que cambie el precio. **Cancelar** muestra la página para cancelarla o un borrador para pedir la baja, que solo se envía cuando tú lo haces. Entre una ejecución y otra, la rutina comprueba el estado cada día y crea una tarea si una prueba o renovación se cobra en los próximos 7 días.

Para que la rutina lo haga en la página del servicio, como cambiarte a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y cualquier cosa que vaya más allá de lo que has pedido queda pendiente de tu confirmación (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo cuando haya un motivo real. En la tarjeta, elige a quién incluir de una lista breve de personas con las que mantienes contacto en ambas direcciones durante meses, o toca **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Pulsa Intro para añadir la primera coincidencia o Esc para cerrar. Los contactos de trabajo y compañeros no aparecen. Elimina a alguien con ×.

Solo recibirás un recordatorio cuando lleves mucho más tiempo de lo habitual sin hablar con alguien y tengas algo concreto que decir: noticias que haya compartido, también en el resumen de su página, una promesa pendiente o un mensaje que nunca hayas contestado.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a consultar justo después de ese día, junto con sus mensajes más recientes. Se crea una sola tarea con el motivo y un mensaje breve en borrador, en el idioma de esa persona y en el canal donde sueles hablar con ella. Solo se envía cuando lo haces tú. Si no hay nada que decir, no se crea ninguna tarea.

Se envían como máximo dos recordatorios por semana y uno por persona al mes. Tampoco se envía ninguno a alguien con quien hayas hablado hace poco. Si eliges **No hace falta** en un recordatorio, la rutina esperará más tiempo antes de volver a avisarte de esa persona. El tiempo de espera aumenta cada vez.

Nunca envía una notificación y se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en asuntos laborales (lo que ha llegado a tus cuentas de trabajo o una promesa o un hecho sobre el trabajo) y, si es posible, redacta el mensaje en una conversación ajena al trabajo.

**Hallazgos de segunda mano** hace un seguimiento de una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca allí con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, nada de “para piezas”». Cada búsqueda es una rutina independiente, así que tendrás que añadirla de nuevo para la siguiente.

Cada 3 horas, abre la búsqueda en el navegador propio de The Machine y busca anuncios que no haya visto antes. Primero comprueba el precio, la distancia y las palabras que hayas excluido, con código sencillo.

Abre cada anuncio nuevo que cumpla los requisitos. Tu IA valora su estado a partir de la foto y la descripción, y al vendedor según sus reseñas, puntuación y antigüedad de la cuenta. Los anuncios que parecen buena opción se reúnen en una tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea esté abierta, los nuevos hallazgos se añaden arriba, aumenta el contador y se te vuelve a avisar, porque las buenas ofertas duran poco. Si marcas la tarea como hecha, el siguiente hallazgo crea una nueva. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina limita las consultas para ser cuidadosa y mantener el coste bajo: una consulta de la búsqueda por ejecución, un máximo de 6 anuncios abiertos por ejecución con una pausa entre ellos y un máximo de 40 anuncios comprobados al día entre todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA con una foto. La primera ejecución comprueba los anuncios más recientes y marca los demás como vistos, para que las siguientes solo incluyan los nuevos.

Si el sitio pide que inicies sesión, muestra una verificación de robot o impide la lectura, una tarea te lo indica y ofrece **Abrir** para mostrarlo en el navegador de The Machine. Inicia sesión o completa la verificación tú mismo. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve verificaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda**, en la tarjeta de la rutina, permite introducir otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee en tu correo las confirmaciones de compra de tiendas online y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando calcula que pronto volverás a necesitarlo, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [el proceso de pago de la tienda](shop.md) con el mismo producto y la misma cantidad cuando The Machine puede confirmar que coincide. Si no puede, abre la página del producto. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

La rutina necesita al menos tres pedidos del mismo producto con una frecuencia estable, así que una compra puntual o un intervalo inusual no genera una tarea. Por ahora, lee las tiendas que usan Shopify. Tu IA solo lee los nuevos correos de pedido de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones y volver a pedir el producto cierra la tarea abierta.

**Atar cabos** lee en paralelo tus conversaciones recientes una vez a la semana para encontrar trabajo que solo se detecta al relacionar conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otra conversación contiene la solución, o una fecha familiar coincide con una reserva.

Crea un máximo de cuatro tareas a la semana. Cada una incluye los mensajes que relaciona y un borrador o un plan listo. Nunca mezcla Trabajo y Personal. Si la relación entre conversaciones no está clara, la fecha ya ha pasado o la información ya aparece en una tarea, no crea nada. Tampoco vuelve a relacionar conversaciones que ya haya unido una vez. Si una semana no encuentra nada claro, muestra **Nada nuevo**.

Lee cada conversación una vez y solo vuelve a leerla cuando llega un mensaje nuevo. Así, cada semana solo hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** la ejecuta de inmediato. **Pruébalo** en **Editar** muestra lo que crearía, sin crear tareas.

**¿Qué cambió?** compara cada semana los correos nuevos con los antiguos del mismo buzón. Todavía no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se ha activado. Una función que hayas lanzado podría resolver la objeción de un comprador, una recomendación podría encajar con una necesidad nueva o una decisión que explicaste podría basarse en una suposición que ya no se cumple.

La tarea explica claramente qué ha cambiado y con respecto a qué, como «Ahora Acme dice que la exportación está disponible; en su correo de marzo decía que no lo estaba», e incluye ambos mensajes y un borrador o una comparación.

No se envía nada automáticamente. Los mensajes de seguimiento, los aniversarios, las newsletters y las noticias sin cambios no generan tareas. **No hace falta** descarta esa conversación anterior, aunque llegue otra actualización. La rutina comprueba una muestra de mensajes y crea un máximo de cuatro tareas a la semana, así que puede que no detecte alguna coincidencia. **Detener** pone fin a las comprobaciones.

**Descubrimientos** busca en la web una vez a la semana cosas que podrían cambiar tu forma de actuar: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema que aparezca en tus tareas. Tiene en cuenta tus proyectos, las tareas que lleven varios días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es habitual que no encuentre nada; en ese caso, no se crea ninguna tarea.

Trabajo y Personal se consultan por separado. Cada hallazgo crea una tarea discreta en su área, con una breve explicación y enlaces a las fuentes. La rutina nunca busca lo mismo dos veces en una semana ni te muestra la misma página dos veces. Si pulsas **No hace falta** y explicas el motivo, la búsqueda se ajusta. Si ya hay dos hallazgos sobre el mismo tema, no añade más. **Hazlo** en un hallazgo solo sirve para leer y redactar; para registrarte o enviar algo, tendrá que esperar a que des tu visto bueno.

Las búsquedas solo envían palabras sencillas en inglés, palabras de los temas de tu resumen y el año actual o el siguiente, como «subvención para innovación de pequeñas empresas de software». Se omite cualquier otra palabra: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las palabras, la búsqueda se ajusta, pero sigue usando su propio código y esos cambios nunca alteran lo que puede enviar.

Las búsquedas se hacen con el servicio de búsqueda web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras la rutina de una plantilla conserve las indicaciones originales, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero enumera en código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno; Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado). Si cambias el nombre, se conserva ese funcionamiento. Cuando cambias sus indicaciones, funciona como cualquier rutina y las sigue.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción por correo. Si editas Cumpleaños, muestra el resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla**, en **Editar**, restablece sus indicaciones.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Si una ejecución termina sin resultado, cuenta como un intento fallido, nunca como completado.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas que han encontrado en lo que leen o en una búsqueda, direcciones de páginas normales y sitios conocidos. Nunca abren una dirección inventada para transportar lo que han leído. Solo una plantilla puede cambiar el correo, y únicamente lo que confirmes en su tarea.

Si una rutina debe terminar con una publicación o un mensaje, hace todo hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, aparece como tarea para que la apruebes. Una ejecución de prueba solo lo muestra.

El nombre indica de qué trata y adónde va. **De tu rutina**, debajo, abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara el contenido, pero no publica nada. Puedes publicarlo desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea se crea en el área de la cuenta desde la que se enviará, como Trabajo para la cuenta de X de tu empresa, así que nunca te pedirá que la cambies de área.

Una ejecución puede seguir tus [habilidades](skills.md) activadas, seleccionadas según lo que haga la rutina: solo se leen por completo las que encajan. El resultado las enumera debajo de **Usadas:**. Una habilidad nunca hace que una rutina envíe o cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias, si las hay. Los resultados largos se contraen en una vista previa breve. **Mostrar más** o tocar el resultado lo abre.

Cada ejecución conoce el resultado anterior, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir por su cuenta una receta para las consultas que sean iguales cada vez, como qué correos o cambios de GitHub debe revisar. En las siguientes ejecuciones, primero se consultan con código sencillo. Después, la IA selecciona lo que importa y lo redacta con menos tokens. La receta solo lee. Si deja de funcionar, la rutina vuelve a leer por su cuenta y la corrige. La receta aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin ejecutar

Si tu Machine está apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta la más reciente, una vez. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan cuando tu plan de IA tiene poco uso disponible, como el resto del trabajo en segundo plano. **Ejecutar ahora** la ejecuta de inmediato, antes que las ejecuciones programadas. Cuando el resultado esté listo, aparecerá en la tarjeta. Si una ejecución se queda bloqueada o no puede empezar ese día, indica que no funcionó y vuelve a intentarlo en la siguiente ejecución.

## Cambiar o detener una rutina

Estas opciones están en el menú ⋯ de la rutina. **Editar** cambia su nombre y lo que hace; conserva la frecuencia y los resultados anteriores. **Cambiar cuándo** permite escribir una nueva frecuencia con tus propias palabras, como «cada día entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas indicaciones y muestra el resultado. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas en pausa aparecen debajo de tus rutinas, en **En pausa**, y las ejecuciones que se hayan perdido durante la pausa no se recuperan. **Detener** pone fin a la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si usas **Pedir cambios** en la tarea de una rutina o escribes en su chat una indicación que debe aplicarse a todas las ejecuciones, como «no uses emojis», la tarea te ofrece **Cambiar también la rutina**, tanto en la tarea como en el chat, debajo de la respuesta. Muestra qué cambiaría en las indicaciones de la rutina, que solo cambia cuando tocas **Cambiarla**. **Dejarla así** la mantiene como está. Si el cambio solo afecta a ese borrador, no se ofrece esta opción.

## Avanzado: pasos de script

No hace falta ningún script: describe con tus propias palabras lo que debe hacer una rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes ejecutar tus propios comandos en tu Machine desde una rutina. Elige **Avanzado: pasos de script** en el menú ⋯. **Editar** solo muestra los pasos cuando la rutina ya tiene alguno. **Consultar datos** ejecuta un comando primero, en su carpeta (tu carpeta de inicio si no indicas ninguna), durante un máximo de los segundos establecidos. Lo que muestre se pasa a la rutina para que lo utilice. Si no hay instrucciones, eso será el resultado.

Si dos ejecuciones seguidas fallan de la misma forma, tu Machine comprueba si hay una habilidad desactivada, falta un comando o una carpeta, no se puede acceder a algo o ha desaparecido una página de búsqueda. Si es así, te avisa una vez y espera. Abre la rutina para corregir el problema. Las ejecuciones automáticas se reanudan cuando la configuración vuelve a funcionar. Si has pausado la rutina, seguirá en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen una rutina en pausa. **Pruébalo** no cuenta como uno de los dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, el resultado indica **No funcionó** y muestra lo que haya dicho la comprobación. Si falla un comando de Consultar datos, se muestra lo mismo.

Cada comando debe ocupar una línea y se ejecuta sin shell: no se permiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las ejecuciones de prueba y **Pruébalo** también ejecutan Consultar datos y lo indican, pero tampoco envían ni guardan nada. Una rutina nunca envía nada, así que los pasos de script solo deben leer.

## Desde tus trabajos de OpenClaw

Si ya habías creado trabajos programados en OpenClaw, tu Machine los lee, pero nunca los cambia, y ofrece como rutinas los que encajan en **Sugerido**. Cada uno se ha ejecutado una vez, así que puedes ver un resultado real.

Conserva las correcciones que hayas hecho al trabajo y omite lo que haya enviado o publicado. Si el trabajo ejecutó un script o leyó datos recopilados por un trabajo de script, los añade como Consultar datos. **Añadir** lo convierte en una rutina. **No, gracias** hace que no vuelva a preguntarte por ese trabajo. Si un trabajo te recordaba que hicieras algo, en su lugar aparece una oferta de tarea periódica en Tareas.

Antes de añadir una sugerencia, **Editar** y **Cambiar cuándo**, en su menú ⋯, permiten cambiarla como cualquier rutina. **Ejecutar de nuevo** la ejecuta ahora con las indicaciones actuales para que veas resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y sustituye el resultado anterior por el nuevo.

Puede haber un máximo de tres sugerencias pendientes. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si tocas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja ambos en funcionamiento.

## A partir de lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las ofrece como rutinas en **Sugerido**, aunque no tengas OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de soporte abiertos» cada lunes;
- un correo que envías con cierta frecuencia, como un informe semanal a tu equipo;
- newsletters y correos de novedades que llegan cada semana;
- un canal de Slack con mucha actividad donde otras personas escriben cada semana;
- correos que reenvías uno a uno a la misma persona, como los del colegio y las actividades extraescolares que reenvías a tu pareja: un resumen semanal evitaría que tuvieras que reenviarlos;
- la misma solicitud a la que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia indica lo que ha detectado, como «Petición repetida 4 veces seguidas» o «Reenviados 6 correos a Sam en 3 semanas», y se ejecuta una vez para que veas un resultado real. Puede servir para preparar un resumen del equipo, un informe antes de una llamada semanal, un resumen de soporte o desarrollo, un seguimiento de tus cifras o un resumen de las newsletters que recibes.

Solo sugiere rutinas que sean específicas para ti y claramente útiles: un resumen de noticias incluirá solo tus propias newsletters, nunca noticias genéricas. Si no encuentra nada que encaje, no muestra sugerencias.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva a la semana, sin enviar notificaciones. Si pulsas **No, gracias**, no volverá a mostrar esa sugerencia. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo permanece en tu Machine. Si cierras una tarea con cierta frecuencia, aparecerá una oferta de tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que hagas algo. Una rutina es trabajo que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades llevan tiempo sin avanzar».

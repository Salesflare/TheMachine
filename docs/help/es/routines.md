---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta y con cierta frecuencia, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: ca907ca675d6b334
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y escribe en una sola línea qué quieres que haga y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, enumera los correos que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecutará a las 8:00. La hora es la del reloj de tu Machine. La primera vez que se ejecuta, recibe un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa con la frecuencia que hayas elegido, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la descarta.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», añade qué ocurre, una coma y qué hay que hacer: «cada vez que un cliente informe de un error, busca informes anteriores en GitHub y prepara una respuesta de seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: enumera qué mensajes de los últimos 14 días la habrían activado, sin ejecutar nada. Si la bandeja de entrada está muy activa, comprueba los cientos de mensajes más recientes e indica hasta qué fecha llegó. Si tus mensajes empiezan más tarde, por ejemplo, porque acabas de conectar un buzón, indica dónde empiezan. **Probar con el historial**, en la tarjeta de la rutina, vuelve a hacer la prueba. En la tarjeta aparece **Cuándo** y lo que ocurre, en vez de la frecuencia.

**Pruébala con el más reciente.** la ejecuta de verdad con el mensaje más reciente que haya encontrado y muestra el resultado, lo que leyó y lo que dejó fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta manera, selecciónala en **Ejecutar cuando…**, en Aprendizaje > Habilidades. La tarjeta de la rutina muestra el nombre de la habilidad.

La rutina revisa el correo y los chats, salvo que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para limitar la búsqueda a esos remitentes. Indica una empresa, Trabajo o Personal para limitarla a esa área.

Solo revisa los mensajes que lleguen después de añadir o reanudar la rutina. Nunca se ejecuta con el historial importado, lo que se importa al principio al conectar una cuenta nueva, tus propios mensajes ni nada creado por The Machine, como el borrador de una rutina.

Cada ejecución se mantiene en el área de los mensajes que la activaron: solo lee los mensajes de esa área y solo usa lo que The Machine ha aprendido en ella. Sus borradores quedan en una tarea para que los revises, como los de cualquier rutina.

Primero se aplican comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y a qué área pertenece. Solo si tus instrucciones requieren valorar algo, como «informa de un error», un modelo de IA pequeño lee los mensajes nuevos por lotes y con un límite diario, para que el coste sea bajo.

Los mensajes de una conversación activan una sola ejecución, y una conversación que ya la haya activado no vuelve a hacerlo durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, se tienen en cuenta los hilos. Una nueva respuesta de un cliente en una conversación de Intercom cuenta como un mensaje nuevo, y el modelo pequeño la lee. Si una ejecución sigue pendiente, incorpora los mensajes nuevos.

La tarjeta indica cuántas veces puede ejecutarse al día: hasta 50, a menos que elijas otro número. En **Cambiar cuándo**, encontrarás «Ejecuciones al día»: 20, 50, 100 o «Sin límite». Cuando se agotan las ejecuciones del día, la tarjeta muestra «En pausa por hoy» y cuenta los mensajes que se han dejado fuera. Si aumentas el límite, la rutina se reanuda enseguida.

Aunque elijas «Sin límite», siguen aplicándose el límite diario de mensajes que revisa el modelo pequeño y tu presupuesto de uso, además del presupuesto diario de uso de cada rutina. Cuando se agota, la rutina se pausa hasta mañana.

**Cambiar cuándo** permite alternar entre una frecuencia y las instrucciones «cada vez que...». **Pausar** detiene las comprobaciones. Al pulsar **Reanudar**, la rutina empieza con los siguientes mensajes que lleguen.

## Plantillas

En **Plantillas**, al final de Rutinas, pulsa **Añadir** para activar una rutina lista para usar. Se ejecuta una vez enseguida y luego cada mañana a las 7:30 (Limpieza de spam, cada hora; Hallazgos de segunda mano, cada 3 horas; Atar cabos y Descubrimientos, una vez a la semana; Suscripciones y pruebas, una vez al mes). La tarjeta muestra sus instrucciones, como las de cualquier rutina. Pulsa **Editar** para cambiarlas o cambiar el nombre.

Si recibes muchas newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), verás sobre tus tareas un aviso con cuántas han llegado y lo que haría la rutina, junto con **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma manera si has movido manualmente 5 correos o más a spam en una semana. **Activar** la añade igual que **Añadir** aquí. Si pulsas **No, gracias**, no volverá a ofrecerse. Tampoco volverá a ofrecerse una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por área (trabajo y personal) con las newsletters del último día. Cada una incluye **Mantener** o **Darse de baja**. Para darte de baja, se usa el enlace de baja en un clic de la lista o, si está activado el envío, se envía un correo de baja desde tu dirección. En los demás casos, The Machine se da de baja desde la página de la lista en su propio navegador. Si tienes que iniciar sesión, resolver un captcha o elegir opciones, tendrás que hacerlo tú. La fila explica el motivo e incluye **Abrir página de baja**.

Si solo quieres dejar de recibir tareas de una lista, pero conservar sus correos, escribe «No necesito tareas de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos que llegan a través de una dirección de grupo, como Google Groups, aparecen bajo el nombre de quien los ha escrito. Nunca te dan de baja del grupo. Si el remitente no tiene un sistema propio para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con correos de remitentes desconocidos que parecen spam. Cada uno incluye **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que normalmente el spam ya estará ahí cuando vayas a revisarlo. El spam nuevo se añade a la misma tarea mientras siga abierta.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlos en Gmail, y The Machine recuerda que el remitente es spam. Si no tienes ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como conversación si has escrito en ese hilo. Los correos que llegan a través de una dirección de grupo, como Google Groups, cuentan como correos de quien los ha escrito, nunca del grupo.

No volverás a recibir una consulta sobre un remitente al que hayas marcado como **No es spam** en ese buzón. Si vuelve a llegar a ese buzón un correo de un remitente que marcaste como spam en la tarea o en tu buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Los correos que llegan a través de un grupo o una lista de correo se revisan de nuevo cada vez. Los correos que tú hayas movido a spam también ayudan a detectar otros parecidos.

Nada cambia hasta que confirmes la tarea o digas que sí en [Hablar](talk-live.md). Toca un remitente para leer el correo antes: seguirá como no leído y no cambiará nada. Puedes leer una newsletter mientras se cargan sus imágenes. Desde Limpieza de spam no se cargan las imágenes de la web, así que el remitente no puede saber que la has abierto.

No volverás a recibir consultas sobre los remitentes que ya hayas revisado. Si un día no recibes newsletters o spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas revisado todos los remitentes, la tarea indica que ha terminado e incluye **Marcar como hecho**.

**Resumen diario** selecciona una vez al día, en una sola tarea, las pocas noticias de newsletters que merecen tu atención. Cada una explica brevemente por qué te interesa. Tócala para leer el correo o pulsa **Abrir en tu correo**. Solo se incluyen newsletters, nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja, y tampoco contenido que ya hayas leído. Si no hay nada que destacar, no se crea ninguna tarea.

La rutina aprende qué te interesa según lo que abras, marques con una estrella o archives sin leer, y con **Más como esto** y **Menos como esto** en cada selección. Los temas que tiene en cuenta aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Pulsa × para quitar un tema o añade uno. Los temas con línea discontinua los ha aprendido por su cuenta. Cada resumen nuevo sustituye al que esté abierto. Nunca envía notificaciones.

Solo lee el remitente, el asunto y el principio de cada newsletter nueva. Después, hace una pregunta breve a tu IA sobre esos datos y aplica un límite diario para que el coste sea bajo. **Cambiar cuándo** permite fijar la hora. Si cambias las instrucciones, la rutina se ejecuta con ellas, como cualquier otra.

**Cumpleaños** crea una tarea por cada persona cercana que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Para cada una, prepara un saludo corto en el lugar donde sueles hablar con ella, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando tú lo envías. Si nadie cumple años ese día, no se crea ninguna tarea.

Los cumpleaños pueden venir de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autoalojada y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños en esas fuentes, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te mostrará cuántos cumpleaños ha encontrado y qué personas coinciden con las de tu Graph por nombre y apellido. Si hay más de una persona con el mismo nombre, se omitirá y aparecerá en la lista.

Solo **Guardar** los añade, en la página de cada persona: el cumpleaños y la foto de perfil de Facebook si aún no tiene una. Se conservarán los cumpleaños y las fotos que hayas añadido allí, y nunca se sustituirá una foto que ya tenga. No se escribe nada en Facebook.

La rutina no vuelve a leer la página por su cuenta. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener la sesión iniciada en Facebook. Si no es así, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Cuando hayas iniciado sesión, leerá la página por su cuenta. The Machine nunca inicia sesión por ti.

La rutina cuenta las amistades que no están en tu Graph e incluye algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de guardar. Para cada una, añade el nombre y el cumpleaños, y nunca comparte esos datos con un Fleet de trabajo. Se omite cualquier persona cuyo nombre ya tenga alguien en tu Graph o que alguien haya eliminado de forma permanente. Los recordatorios de cumpleaños siguen apareciendo solo para las personas a las que escribes.

Al pulsar **Deshacer** en la tarea, se eliminan exactamente esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** revisa una vez al mes los recibos, las facturas y los avisos de renovación, y reúne tus suscripciones en una tarea: cuánto cuesta cada una, cuándo se cobrará de nuevo y si termina una prueba o sube el precio. Solo muestra las que puede identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por las que mantengas, salvo que cambie su precio. **Cancelar** te lleva a la página de cancelación o prepara un borrador para pedir la baja. El mensaje solo se envía cuando tú lo envías. Entre cada ejecución, comprueba las suscripciones a diario y crea una tarea si un cobro de prueba o renovación está previsto para los próximos 7 días.

Si quieres que lo haga en la página del servicio, por ejemplo, para pasar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y, si surge algo que no hayas pedido, esperará a que lo confirmes. Consulta [Hazlo](do-it.md).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, pero solo si hay un motivo concreto. En la tarjeta de la rutina, elige a quién incluir en una lista corta de personas con las que escribes tú, en ambos sentidos, desde hace meses. También puedes pulsar **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Pulsa Intro para añadir el primer resultado y Esc para cerrar. Los contactos y compañeros de trabajo no aparecen. Pulsa × para eliminar a alguien.

Solo recibirás un recordatorio si hace mucho más de lo habitual que no hablas con esa persona y hay algo concreto que decir: noticias que haya compartido, también en el resumen de su página, una promesa pendiente o un mensaje que no hayas respondido.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, la rutina la vuelve a revisar justo después de ese día, junto con sus mensajes más recientes. Se crea una sola tarea con el motivo y un mensaje corto preparado en el lugar donde sueles hablar con esa persona, y en su idioma. Solo se envía cuando tú lo envías. Si no hay nada que decir, no se crea ninguna tarea.

Se envían como máximo dos recordatorios a la semana y uno al mes por persona. No se envía ninguno a alguien con quien hayas hablado hace poco. Al marcar un recordatorio como **No hace falta**, la rutina espera más tiempo antes de volver a avisarte sobre esa persona. Cada vez, espera todavía más.

Nunca envía notificaciones y siempre se queda en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en información laboral (lo que haya llegado a tus cuentas de trabajo o una promesa o un dato sobre el trabajo) y, si tienes una conversación personal con esa persona, el borrador se prepara allí.

**Hallazgos de segunda mano** vigila una búsqueda en una web de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz la búsqueda con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que vuelve a añadirla para crear otra.

Cada 3 horas, la rutina abre la búsqueda en el navegador propio de The Machine y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y las palabras que hayas excluido, con código sencillo.

Abre cada anuncio nuevo que cumpla los filtros. Tu IA evalúa el estado del artículo a partir de la foto y la descripción, y al vendedor según sus reseñas, valoración y antigüedad de la cuenta. Los mejores resultados aparecen en una sola tarea, cada uno con su foto, título, precio y una breve valoración. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea siga abierta, los hallazgos nuevos se añaden al principio, aumenta el contador y recibirás otra notificación, porque las buenas ofertas duran poco. Cuando marques la tarea como hecha, el siguiente hallazgo creará una nueva. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina limita su actividad para no molestar y mantener el coste bajo: hace una sola lectura de la búsqueda por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA y una foto. En la primera ejecución comprueba los anuncios más recientes y marca los demás como vistos, para que las siguientes solo traigan novedades.

Si la web te pide iniciar sesión, muestra una comprobación de robot o bloquea la lectura, una tarea te lo indica e incluye **Abrir** para que lo veas en el navegador de The Machine. Inicia sesión o resuelve la comprobación tú. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti. Tampoco contacta con vendedores, puja ni compra.

**Cambiar búsqueda**, en la tarjeta de la rutina, permite usar otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** revisa las confirmaciones de pedidos de tiendas online en tu correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que toca volver a comprar algo, crea una tarea con el artículo, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo artículo y la misma cantidad, si The Machine puede comprobar que se trata del mismo producto. Si no puede, abre la página del artículo. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

La rutina necesita al menos tres pedidos del mismo artículo a intervalos regulares. Por eso, una compra puntual o un intervalo inusual no genera ninguna tarea. Por ahora, solo lee tiendas que usan Shopify. Tu IA solo lee los correos nuevos de pedidos de esas tiendas y hace una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el artículo, se cierra la tarea abierta.

**Atar cabos** compara tus hilos recientes una vez a la semana para encontrar tareas que solo se ven al juntar conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otro hilo contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una cita los mensajes relacionados e incluye un borrador o un plan listo. Nunca mezcla Trabajo y Personal. Si la relación entre los mensajes es débil, la fecha ya ha pasado o una tarea ya cubre el tema, no crea ninguna. Tampoco vuelve a relacionar hilos que ya haya unido. Si no encuentra nada claro esa semana, muestra **Nada nuevo**.

Lee cada hilo una vez y solo vuelve a leerlo cuando llega un mensaje nuevo. Por eso, una semana supone unas pocas preguntas breves a tu IA. **Ejecutar ahora** inicia la búsqueda enseguida. **Pruébalo** en **Editar** muestra lo que crearía, sin crear tareas.

**Descubrimientos** busca en la web una vez a la semana información que podría cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para resolver una tarea pendiente. Se basa en tus proyectos, las tareas que lleven días abiertas, lo que haya aprendido sobre ti y tus intereses del resumen. Es habitual que no encuentre nada. En ese caso, no crea ninguna tarea.

Revisa Trabajo y Personal por separado. Cada hallazgo crea una tarea discreta en el área correspondiente, con una breve explicación y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. Si marcas **No hace falta** e indicas el motivo, la rutina lo tendrá en cuenta. Si marcas dos hallazgos del mismo tema, dejará de buscarlos. **Hazlo** en un hallazgo solo permite leer y preparar borradores. Para registrarte o enviar algo, primero tendrá que esperar a que des tu visto bueno.

En las búsquedas solo se envían palabras en inglés, palabras de los temas de tu resumen y el año actual o el siguiente, por ejemplo, «small software firm innovation grant». Se excluyen todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las instrucciones, orientarás lo que busca, pero la rutina seguirá ejecutándose con su propio código. Las instrucciones nunca cambian lo que se puede enviar en una búsqueda.

Las búsquedas se hacen con el buscador web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras la rutina de una plantilla conserve las instrucciones de la plantilla, se ejecuta con su propio código, sin usar tu plan de IA. Por ejemplo, Limpieza de spam primero encuentra con código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA cuando encuentra alguno. Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado. Si cambias el nombre, se mantiene igual. Si cambias las instrucciones, la rutina se ejecuta con ellas, como cualquier otra.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción para cada correo. Si editas Cumpleaños, el resultado incluye como máximo un borrador, no una tarea por persona. Pulsa **Volver a la plantilla**, en **Editar**, para recuperar las instrucciones originales.

## Qué hace una rutina

A la hora programada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas que encuentran en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos. Nunca abren una dirección inventada para transmitir lo que han leído. Solo una plantilla puede cambiar el correo, y únicamente lo que confirmes en su tarea.

Si el trabajo de una rutina termina con una publicación o un mensaje, hace todo hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, recibirás una tarea para aprobarlo. Una prueba solo lo muestra.

El nombre indica de qué trata y dónde se publica. Pulsa **De tu rutina**, debajo del nombre, para abrirla. El botón indica el paso, por ejemplo, **Preparar publicación**: prepara la publicación, pero no publica nada. Puedes publicarla desde el resultado. Si The Machine no puede publicarla por ti, el botón abre la página donde puedes hacerlo.

La tarea se crea en el área de la cuenta desde la que se publicaría, por ejemplo, Trabajo para la cuenta de X de tu empresa. Así, nunca te pedirá que la cambies de área.

Una rutina puede seguir tus [habilidades](skills.md) activadas según lo que haga. Solo lee completas las que sean pertinentes. El resultado las muestra en **Usadas:**. Una habilidad nunca hace que una rutina envíe o cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Si un resultado es largo, se muestra una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución tiene en cuenta el último resultado para indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir una receta para las comprobaciones que siempre sean iguales, por ejemplo, qué correos o cambios de GitHub debe revisar. En las siguientes ejecuciones, primero las comprueba con código sencillo. Después, la IA selecciona lo importante y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina vuelve a leerlo por su cuenta y la corrige. La receta aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin actividad

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta una vez la más reciente. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, igual que el resto de tareas en segundo plano. **Ejecutar ahora** inicia la rutina enseguida, antes que las ejecuciones programadas. El resultado aparece en la tarjeta cuando esté listo. Si se bloquea o no puede empezar ese día, aparece como fallida y se vuelve a intentar en la siguiente ejecución.

## Cambiar o detener una rutina

Encontrarás estas opciones en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. Se mantienen la frecuencia y los resultados anteriores. **Cambiar cuándo** permite escribir otra frecuencia con tus propias palabras, como «todos los días entre semana a las 8». En ambas opciones aparecen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera de la ventana.

En **Editar**, **Pruébalo** ejecuta una vez las instrucciones nuevas y muestra el resultado allí. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en su tarjeta. Las rutinas pausadas aparecen en **En pausa**, debajo de tus rutinas. Lo que se haya perdido mientras estaban pausadas no se ejecutará después. **Detener** elimina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si pulsas **Pedir cambios** en una tarea de una rutina o escribes en su chat, y tu nota se aplica a todas las ejecuciones, por ejemplo, «no uses nunca emojis», la tarea te ofrecerá **Cambiar también la rutina**, tanto en la tarea como en el chat, debajo de la respuesta. Te mostrará los cambios en las instrucciones de la rutina, que solo cambiará si pulsas **Cambiarla**. **Dejarla así** la mantiene sin cambios. Si solo quieres corregir ese borrador, no aparecerá esta opción.

## Avanzado: pasos de script

No necesitas escribir scripts. Explica con tus propias palabras qué debe hacer la rutina y tu Machine se encargará del resto.

Si tienes experiencia, también puedes hacer que una rutina ejecute tus propios comandos en tu Machine. Elige **Avanzado: pasos de script** en el menú ⋯. **Editar** los muestra solo cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando, en su carpeta (si no indicas ninguna, usa tu carpeta personal), durante un máximo de los segundos especificados. El resultado del comando se envía a la ejecución para que trabaje con él. Si no escribes instrucciones, el resultado del comando será el resultado de la rutina.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si el comando termina con un error, la ejecución muestra **No funcionó** y el mensaje de la comprobación. Si falla un comando de Consultar datos, también se muestra de la misma manera.

Cada comando debe ocupar una línea y se ejecuta sin un shell: no se admiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las pruebas y **Pruébalo** también ejecutan Consultar datos y lo indican. Aun así, no envían ni guardan nada. Una rutina nunca envía nada, así que los pasos de script solo deberían leer.

## Desde tus trabajos de OpenClaw

Si ya habías creado trabajos programados en OpenClaw, tu Machine los lee, pero nunca los cambia, y te ofrece como rutinas los que encajan, en **Sugerido**. Cada uno se ha ejecutado una vez, así que puedes ver un resultado real.

Se conservan las correcciones que hayas hecho al trabajo y se omite lo que haya enviado o publicado. Si un trabajo ejecutaba un script o leía datos recopilados por un trabajo de script, se añade como Consultar datos. **Añadir** lo convierte en una rutina. Si pulsas **No, gracias**, no volverá a preguntarte por ese trabajo. Si un trabajo te recordaba hacer algo, aparecerá como una oferta de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes cambiarla en el menú ⋯ con **Editar** y **Cambiar cuándo**, como cualquier rutina. **Ejecutar de nuevo** la ejecuta enseguida con las instrucciones actuales, para que veas resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y sustituye el resultado anterior por el nuevo.

Puede haber hasta tres sugerencias a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. Si pulsas **Mantener**, ambos seguirán ejecutándose.

## A partir de lo que haces

Tu Machine también detecta tareas que haces periódicamente y te las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de soporte abiertos» todos los lunes;
- un correo que envíes con frecuencia, como un informe semanal a tu equipo;
- newsletters y correos de novedades que llegan todas las semanas;
- un canal de Slack activo en el que otras personas escriben cada semana;
- correos que reenvías uno a uno a la misma persona, como mensajes del colegio y del club a tu pareja. Preparar un resumen semanal evita que tengas que reenviarlos;
- la misma solicitud que respondes periódicamente, como una aprobación mensual para la misma persona.

Cada sugerencia explica lo que ha detectado, por ejemplo, «Petición repetida 4 veces seguidas» o «Reenviaste 6 correos a Sam en 3 semanas». Se ha ejecutado una vez para que veas un resultado real. Puedes usarla para preparar un resumen del equipo, un informe antes de una reunión semanal, un resumen de soporte o desarrollo, una vista de tus cifras o un resumen de las newsletters que recibes.

Solo sugiere rutinas que sean específicas para ti y claramente útiles: un resumen de noticias se limitaría a tus propias newsletters, nunca sería genérico. Si ninguna encaja, no aparece ninguna sugerencia.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva a la semana, sin enviar notificaciones. Si pulsas **No, gracias**, no volverá a aparecer esa sugerencia. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo permanece en tu Machine. Si sueles cerrar una tarea con cierta frecuencia, aparecerá como una oferta de tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que hagas algo. Una rutina es un trabajo que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día uno» y una rutina para «todos los viernes, dime qué oportunidades se han quedado paradas».

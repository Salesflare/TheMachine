---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta, con cierta frecuencia, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a1715788e2c97eb0
---
## Crea una rutina

Abre **Rutinas** en la barra lateral y escribe en una línea qué quieres que haga y cuándo: «cada lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, haz una lista de los correos a los que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora se basa en el reloj de tu Machine. En la primera ejecución se le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa con esa frecuencia, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la descarta.

## Plantillas

En la parte inferior de Rutinas, **Añadir**, debajo de **Plantillas**, activa una rutina ya preparada. Se ejecuta una vez en ese momento y, después, cada mañana a las 7:30 (Limpieza de spam cada hora, Hallazgos de segunda mano cada 3 horas, Atar cabos y Descubrimientos una vez a la semana, Suscripciones y pruebas una vez al mes). Su tarjeta muestra las instrucciones, como cualquier otra rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Cuando recibes muchos newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas que indica cuántos han llegado y qué haría la rutina, con **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma forma cuando has movido a mano 5 correos o más a spam durante una semana. **Activar** la añade, igual que **Añadir** en este caso. Si pulsas **No, gracias**, no vuelve a ofrecerse. Tampoco vuelve a ofrecerse una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por área (trabajo y personal) con los newsletters del último día. Cada uno incluye **Mantener** o **Darse de baja**. Para darte de baja, se usa el enlace de un clic de la lista o se envía un correo desde tu dirección, si está activado el envío. Si no, The Machine se da de baja desde la página de la lista en su propio navegador. Si hace falta iniciar sesión, resolver un captcha o elegir una opción, tendrás que hacerlo tú. La fila te explica el motivo e incluye **Abrir página de baja**.

Si solo quieres dejar de recibir tareas de una lista, pero conservar sus correos, escribe «No hace falta crear tareas con nada de esta lista» en el chat de uno de esos correos.

No se incluyen recibos, pedidos ni avisos de pago. Los correos que llegan a través de una dirección de grupo, como Google Group, se muestran bajo el nombre de quien los escribió y nunca te dan de baja del grupo. Si el remitente no tiene una opción propia para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con correos de remitentes desconocidos que parecen spam. Cada uno incluye **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que normalmente el spam ya estará ahí cuando llegues. Si la tarea sigue abierta, el spam nuevo se añade a ella.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda que ese remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Se considera desconocido a quien nunca hayas escrito. Un «Re:» solo cuenta como una conversación si has escrito en el hilo. Los correos que llegan a través de una dirección de grupo, como Google Group, cuentan como correos de quien los escribió, nunca del grupo.

No se volverá a preguntar por un remitente al que hayas marcado como **No es spam** en ese buzón. Si un remitente al que marcaste como spam, desde la tarea o desde tu buzón, vuelve a enviar correo a ese buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Los correos que llegan a través de un grupo o una lista de correo se evalúan de nuevo cada vez. Los correos que tú hayas movido a spam también ayudan a detectar otros parecidos.

No cambia nada hasta que lo confirmes en la tarea o respondas que sí en [Hablar](talk-live.md). Toca un remitente para leer primero el correo: seguirá sin leerse y no cambiará nada. Puedes leer un newsletter mientras se cargan sus imágenes. Desde Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que lo has abierto.

No se te volverá a preguntar por los remitentes sobre los que ya hayas decidido. Si un día no recibes newsletters ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indicará que está terminada y aparecerá **Marcar como hecho**.

**Resumen diario** selecciona una vez al día los pocos artículos de newsletters que merecen tu atención y los reúne en una tarea. Cada uno incluye una línea que explica por qué te puede interesar. Tócalo para leer el correo o pulsa **Abrir en tu correo**. Solo incluye newsletters, nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja, y tampoco incluye nada que ya hayas leído. Si no hay nada que destacar, no se crea ninguna tarea.

Aprende qué te interesa a partir de lo que abres, marcas con una estrella o archivas sin leer, y de lo que indicas con **Más como esto** y **Menos como esto** en cada selección. Los temas que selecciona aparecen en la tarjeta de la rutina, debajo de **Más de** y **Menos de**. Quita un tema con × o añade los tuyos. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que esté abierto y nunca envía notificaciones.

Solo lee el remitente, el asunto y el comienzo de cada newsletter nuevo, y hace a tu IA una pregunta breve al día sobre ellos, con un límite diario para que el coste sea bajo. **Cambiar cuándo** modifica la hora. Cuando cambias las instrucciones, se ejecuta como cualquier rutina con las instrucciones que hayas escrito.

**Cumpleaños** crea una tarea por cada persona cercana cuyo cumpleaños sea hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve, preparado en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o vuestro hilo de correo, y en su idioma. Solo se envía si lo envías tú. Si hoy no cumple años nadie, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños y el calendario Cumpleaños de Google, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autoalojada y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños en esas fuentes, el resultado muestra **Aún no hay información de cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños está activado, una tarea ofrece leer la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine abrirá la página en su navegador, bajará por ella hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te muestra cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellido. Si más de una persona tiene el mismo nombre, se omite y aparece en una lista.

Solo **Guardar** los añade, en la página de cada persona: el cumpleaños y la foto de perfil de Facebook, si todavía no tiene foto. Los cumpleaños y las fotos que añadas ahí se conservan, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

No se vuelve a leer por su cuenta: para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener la sesión iniciada en Facebook. Si no es así, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Cuando hayas iniciado sesión, la página se lee automáticamente. The Machine nunca inicia sesión por ti.

Se cuentan las amistades que no están en tu Graph y se muestran algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de pulsar Guardar: cada una con su nombre y cumpleaños, nunca compartidos con un Fleet de trabajo. Se omite a quien ya tenga una persona con el mismo nombre en tu Graph o haya eliminado permanentemente alguien que estuviera allí. Los recordatorios de cumpleaños siguen apareciendo solo para personas a las que escribes.

**Deshacer** en la tarea quita exactamente a esas personas, también después de pulsar **Importar de nuevo**.

**Suscripciones y pruebas** lee tus recibos, facturas y avisos de renovación una vez al mes y reúne tus suscripciones en una tarea: cuánto cuesta cada una, cuándo se cobrará la próxima vez y una indicación si termina una prueba o sube el precio. Solo se muestran las que se pueden identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por las que mantengas, salvo que cambie el precio. **Cancelar** te lleva a la página de cancelación o prepara un borrador para pedir la baja, que solo se envía si lo envías tú. Entre una ejecución y otra, comprueba cada día si una prueba o renovación se cobrará en los próximos 7 días y, si es así, crea una tarea.

Si quieres que haga algo en el sitio web de la empresa, como cambiarte a un plan gratuito, pídeselo en el chat de la tarea. Esa petición es tu visto bueno: The Machine lo hace en su navegador, pero cualquier cosa que vaya más allá de lo que has pedido espera a que la confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que contactes con alguien cercano, solo si hay un motivo real. En su tarjeta, elige quién forma parte de la rutina de una lista breve de personas con las que hablas tú, en ambas direcciones, a lo largo de varios meses. Quita a alguien con ×.

Solo recibirás un recordatorio si hace mucho más tiempo de lo habitual que no habláis y hay algo concreto que decir: una noticia que haya compartido, también del resumen de su página, una promesa pendiente o un mensaje que no hayas contestado.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de esa fecha, con sus mensajes más recientes. Se crea una tarea con el motivo y un mensaje breve preparado en el lugar donde sueles hablar con esa persona, en su idioma. Solo se envía si lo envías tú. Si no hay nada que decir, no se crea ninguna tarea.

Como máximo, envía dos recordatorios a la semana y uno al mes por persona. No se envía ninguno a alguien con quien hayas hablado hace poco. Si pulsas **No hace falta** en un recordatorio, la próxima vez esperará más antes de recordarte a esa persona. El tiempo de espera aumenta cada vez.

Nunca envía notificaciones y siempre es personal: nunca se comparte con un Fleet de trabajo, nunca se basa en el trabajo (lo que haya llegado a tus cuentas de trabajo o una promesa o un dato sobre el trabajo) y, si tienes una conversación fuera del trabajo, el borrador se prepara ahí.

**Hallazgos de segunda mano** sigue una búsqueda en un sitio de compraventa de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina distinta, así que vuelve a añadir la rutina para la siguiente búsqueda.

Cada 3 horas, abre la búsqueda en el navegador de The Machine y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y que no aparezcan las palabras que has excluido, con código sencillo.

Abre cada anuncio nuevo que cumpla los requisitos. Tu IA evalúa el estado a partir de la foto y la descripción, y al vendedor a partir de sus reseñas, valoración y antigüedad de la cuenta. Los mejores se añaden a una tarea con su foto, título, precio y una valoración breve. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea esté abierta, los nuevos hallazgos se añaden al principio, aumenta el recuento y se te vuelve a avisar, porque las buenas ofertas duran poco. Cuando marques la tarea como hecha, el siguiente hallazgo creará una tarea nueva. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina es prudente y económica: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA con una foto. En la primera ejecución comprueba los anuncios más recientes y da por vistos los demás, para que las siguientes solo incluyan novedades.

Si el sitio te pide iniciar sesión, muestra una comprobación para saber si eres un robot o impide la lectura, aparece una tarea que te lo indica, con **Abrir** para verlo en el navegador de The Machine. Inicia sesión o resuelve la comprobación tú. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite introducir otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas en línea que llegan a tu correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando parece que ha llegado el momento de comprarlo de nuevo, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y la misma cantidad, si The Machine puede confirmar que coinciden. Si no puede, abre la página del producto. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo producto a un ritmo regular. Por eso, una compra puntual o un intervalo inusual no crea ninguna tarea. De momento, lee las tiendas que usan Shopify. En cada ejecución, tu IA lee el correo de pedidos nuevo de esas tiendas con una sola pregunta breve. Estas tareas nunca envían notificaciones. Si vuelves a pedir el producto, se cierra la tarea que esté abierta.

**Atar cabos** compara tus conversaciones recientes una vez a la semana para buscar tareas que solo aparecen al relacionar conversaciones distintas. Por ejemplo, tres clientes notifican el mismo error y otra conversación contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una cita los mensajes que relaciona e incluye un borrador o un plan listo. Nunca mezcla trabajo y asuntos personales. Si la conexión entre los mensajes es débil, la fecha ya ha pasado o una tarea ya cubre el asunto, no crea ninguna tarea. Tampoco vuelve a relacionar conversaciones que ya ha unido. Si durante una semana no encuentra nada claro, muestra **Nada nuevo**.

Lee cada conversación una vez y solo vuelve a leerla si llega un mensaje nuevo. Por eso, cada semana solo hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** la inicia enseguida. **Pruébalo** en **Editar** muestra lo que crearía, sin crear tareas.

**Descubrimientos** busca en la web una vez a la semana algo que podría cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Se basa en tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es habitual que no encuentre nada. En ese caso, no se crea ninguna tarea.

El trabajo y los asuntos personales se revisan por separado. Cada hallazgo crea una tarea discreta en el área correspondiente, con una breve explicación y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. Si pulsas **No hace falta** y explicas el motivo, eso le sirve de guía. Si aparecen dos hallazgos sobre el mismo tema, deja de buscarlos. **Hazlo** en un hallazgo solo sirve para leer y preparar un borrador. Para registrarte o enviar algo, tendrá que esperar a que le des el visto bueno.

En las búsquedas solo se envían palabras corrientes en inglés, palabras de los temas de tu resumen y el año actual o el siguiente, como «subvención para innovación de una pequeña empresa de software». Se omite cualquier otra palabra: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Si cambias las instrucciones, orientas las búsquedas, pero la rutina sigue ejecutándose con su propio código y esos cambios nunca alteran lo que una búsqueda puede enviar.

Las búsquedas se hacen con el buscador web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de la IA, y se detiene al alcanzarlo.

Mientras la rutina de una plantilla conserve las instrucciones originales, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero busca en el código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno; Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado). Si le cambias el nombre, eso no cambia. Cuando cambias las instrucciones, se ejecuta como cualquier rutina con las instrucciones que hayas escrito.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción para cada correo. Si editas Cumpleaños, se muestra su resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla** en **Editar** restaura las instrucciones originales.

## Qué hace una rutina

A la hora programada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas que han encontrado en lo que leen o en una búsqueda, direcciones de páginas normales y sitios conocidos. Nunca abren una dirección inventada para incluir lo que han leído. Solo una plantilla puede cambiar el correo, y únicamente lo que confirmes en su tarea.

Si una rutina termina con una publicación o un mensaje, hace todo lo necesario hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, aparece como tarea para que lo apruebes. Una ejecución de prueba solo lo muestra.

El nombre indica de qué trata y dónde se publica. Debajo, **Desde tu rutina** abre la rutina. El botón indica el paso, como **Preparar publicación**: sirve para dejarla lista, no para publicarla. Puedes publicarla desde el resultado. Si The Machine no puede publicarla por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el área de la cuenta desde la que se enviará, como Trabajo para la cuenta de X de tu empresa, así que nunca te pide que la cambies de área.

Una ejecución puede seguir tus [habilidades](skills.md) activadas, seleccionadas según lo que haga la rutina. Solo se leen completas las que encajan. El resultado las indica debajo de **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Si un resultado es largo, se contrae y muestra una vista previa breve. **Mostrar más** o tocar el resultado lo abre.

Cada ejecución conoce el último resultado, así que puede indicar qué ha cambiado desde entonces.

Después de una buena ejecución, tu Machine puede crear una receta para las partes de la lectura que siempre son iguales, como qué correos o cambios de GitHub debe revisar. En las siguientes ejecuciones, esas partes se leen primero con código sencillo. Después, la IA solo selecciona lo que importa y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina vuelve a leer por su cuenta y la corrige. La encontrarás debajo de **Avanzado: pasos de script** en el menú ⋯.

## Días sin conexión

Si tu Machine estaba apagada u ocupada, las ejecuciones pendientes no se acumulan: solo se ejecuta una vez la más reciente. Cada fecha se procesa una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, como cualquier tarea en segundo plano. **Ejecutar ahora** la inicia enseguida, antes que las ejecuciones programadas. Cuando el resultado esté listo, aparecerá en la tarjeta. Si una ejecución se queda bloqueada o no puede iniciarse ese día, se indica que no funcionó y se vuelve a intentar en la siguiente ejecución.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** cambia el nombre y lo que hace. La hora de ejecución y los resultados anteriores se mantienen. **Cambiar cuándo** permite indicar otra frecuencia con tus propias palabras, como «cada día entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las instrucciones nuevas y muestra el resultado allí. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en su tarjeta. Las rutinas pausadas esperan debajo de tus rutinas, en **En pausa**. No se ejecuta después nada de lo que se haya pasado mientras estaban pausadas. **Detener** termina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si usas **Pedir cambios** en una tarea de la rutina o escribes en su chat, y tu nota se aplica a todas las ejecuciones, como «no uses nunca emojis», la tarea ofrece **Cambiar también la rutina**. La opción aparece en la tarea y en su chat, debajo de la respuesta. Se muestran los cambios que se harán en las instrucciones de la rutina, que solo cambiarán si pulsas **Cambiarla**. **Dejarla así** no cambia nada. Si solo corriges ese borrador, no se ofrece esta opción.

## Avanzado: pasos de script

No necesitas ningún script: describe con tus propias palabras lo que quieres que haga una rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes hacer que una rutina ejecute tus propios comandos en tu Machine. En el menú ⋯, elige **Avanzado: pasos de script**. **Editar** solo muestra los pasos cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando, en su carpeta (o en tu carpeta de inicio si no indicas ninguna), durante el tiempo máximo que especifiques en segundos. Lo que imprime se pasa a la ejecución para que trabaje con ello. Si no hay instrucciones, lo que imprime es el resultado.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y el mensaje de la comprobación. Si falla un comando de Consultar datos, se muestra lo mismo.

Cada comando debe ir en una sola línea y se ejecuta sin un shell: no se pueden usar tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las ejecuciones de prueba y **Pruébalo** también ejecutan Consultar datos y lo indican. Aun así, no envían ni guardan nada. Las rutinas nunca envían nada, así que los pasos de script solo deberían leer.

## Desde tus trabajos de OpenClaw

Si antes creaste tareas programadas en OpenClaw, tu Machine las lee (nunca las cambia) y ofrece las que encajan como rutinas debajo de **Sugerido**. Cada una se ejecutó una vez, así que puedes ver un resultado real.

Conserva las correcciones que hayas hecho en la tarea y omite lo que se haya enviado o publicado. Si una tarea ejecutaba un script o leía datos recopilados por un trabajo con script, lo incluye como Consultar datos. **Añadir** la convierte en rutina. **No, gracias** hace que no vuelva a preguntarte por esa tarea. Si una tarea te recordaba que hicieras algo, aparece como oferta de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes cambiarla como cualquier rutina con **Editar** y **Cambiar cuándo**, en su menú ⋯. **Ejecutar de nuevo** la ejecuta con las instrucciones actuales para ver resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el resultado nuevo sustituye al anterior.

Puede haber como máximo tres sugerencias a la vez. Después de una semana de buenas ejecuciones, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja ambos en ejecución.

## A partir de lo que haces

Tu Machine también detecta las tareas que haces con cierta frecuencia y las ofrece como rutinas debajo de **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de asistencia abiertos» cada lunes;
- un correo que envías con cierta frecuencia, como un informe semanal a tu equipo;
- newsletters y correos de actualizaciones que llegan todas las semanas;
- un canal de Slack con mucha actividad en el que otras personas escriben cada semana;
- correos que reenvías de uno en uno a la misma persona, como mensajes del colegio y del club a tu pareja: un resumen semanal evita que tengas que reenviarlos;
- la misma petición a la que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia explica qué ha detectado, por ejemplo, «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas». Además, ya se habrá ejecutado una vez para que veas un resultado real. Puede ser un resumen del equipo, un informe breve antes de una llamada semanal, un resumen de asistencia o desarrollo, un seguimiento de tus cifras o un resumen de los newsletters que recibes.

Solo sugiere cosas que sean específicas para ti y claramente útiles: un resumen de noticias basado solo en tus propios newsletters, nunca uno genérico. Si nada encaja, no hay ninguna sugerencia.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva a la semana, sin enviar notificaciones. **No, gracias** evita que vuelva a aparecer esa sugerencia. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que no se mezclan el trabajo y lo personal. Todo permanece en tu Machine. Una tarea que cierres con cierta frecuencia se ofrece como tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que tienes que hacer algo. Una rutina es una tarea que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades llevan tiempo sin moverse».

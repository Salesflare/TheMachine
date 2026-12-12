---
title: Rutinas
area: cards
summary: Trabajo que tu Machine hace por su cuenta con cierta frecuencia, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities
translated: 87fe1cee596fb9c3
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y escribe en una línea qué debe hacer y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, enumera los correos a los que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora se basa en el reloj de tu Machine. La primera vez que se ejecuta, recibe un nombre corto.

Al principio, **Añadir** hace una prueba para que veas el resultado antes de conservarla. No se envía ni se guarda nada. Después, **Añadir** la mantiene con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la elimina.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina prediseñada. Se ejecuta una vez en el momento y después cada mañana a las 7:30 (Limpieza de spam cada hora, Hallazgos de segunda mano cada 3 horas, Atar cabos una vez a la semana y Suscripciones y pruebas una vez al mes). Su tarjeta muestra las palabras que usa, como cualquier rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Cuando recibes muchos newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas que indica cuántos han llegado y qué haría la rutina, con las opciones **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma forma cuando has movido manualmente a spam 5 correos o más en una semana. **Activar** la añade como hace **Añadir** aquí. Si eliges **No, gracias**, no volverá a ofrecerse. Tampoco volverá a ofrecerse una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por ámbito (trabajo y personal) con los newsletters del último día. Cada uno tiene las opciones **Mantener** o **Darse de baja**. Para darte de baja, usa el enlace de un clic de la lista o envía un correo de baja desde tu dirección, si el envío está activado. Si no, The Machine se da de baja en la página de la lista desde su propio navegador. Si la página pide iniciar sesión, resolver un captcha o elegir opciones, tendrás que hacerlo tú. La fila indica el motivo y muestra **Abrir página de baja**.

Si solo quieres evitar que una lista genere tareas, pero seguir recibiendo sus correos, escribe «No hace falta crear tareas a partir de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos que llegan a través de una dirección de grupo, como un grupo de Google, aparecen bajo el nombre de quien los escribió y nunca te dan de baja del grupo. Si el remitente no tiene una opción para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por ámbito con correos de remitentes desconocidos que parecen spam. Cada uno incluye las opciones **Spam** y **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba cada hora, así que normalmente el spam ya estará ahí cuando llegues. Los nuevos correos de spam se añaden a la misma tarea mientras siga abierta.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** muestra un enlace para marcarlos en Gmail y The Machine recuerda que el remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en vez de **Añadir**.

Se considera desconocido a quien nunca hayas escrito. Un «Re:» solo cuenta como conversación en un hilo en el que hayas escrito. Los correos que llegan a través de una dirección de grupo, como un grupo de Google, cuentan bajo el nombre de quien los escribió, nunca bajo el del grupo.

No volverán a preguntarte por un remitente al que hayas marcado como **No es spam** en ese buzón. Si un remitente que marcaste como spam, en la tarea o en tu buzón, vuelve a llegar a ese buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Basta con un toque para confirmarlo.

**Spam** solo mueve ese correo, nunca el resto de la conversación. Los correos que llegan a través de un grupo o una lista de correo se revisan de nuevo cada vez. Los correos que tú hayas movido a spam también ayudan a detectar otros parecidos.

Nada cambia hasta que lo confirmes en la tarea o respondas que sí en [Hablar](talk-live.md). Toca un remitente para leer primero el correo: seguirá como no leído y no cambiará nada. Puedes leer un newsletter mientras se cargan sus imágenes. En Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que lo has abierto.

No volverán a preguntarte por los remitentes sobre los que ya hayas decidido. Si un día no hay newsletters ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido qué hacer con todos los remitentes, la tarea indicará que ha terminado y mostrará **Marcar como hecho**.

**Resumen diario** selecciona una vez al día, en una sola tarea, los pocos artículos de newsletters que merecen tu tiempo. Cada uno incluye una frase que explica por qué te interesa. Tócalo para leer el correo o usa **Abrir en tu correo**. Solo incluye newsletters, nunca correos de personas, recibos o remitentes de los que te hayas dado de baja, ni contenido que ya hayas leído. Si nada destaca, no se crea ninguna tarea.

Aprende qué te interesa según lo que abres, destacas o archivas sin leer, y según las opciones **Más como esto** y **Menos como esto** de cada selección. Los temas que elige aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Elimina un tema con × o añade uno propio. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que estaba abierto y nunca envía una notificación.

Solo lee el remitente, el asunto y el principio de cada newsletter nuevo, y hace a tu IA una pregunta breve sobre ellos, con un límite diario para que resulte económico. **Cambiar cuándo** permite fijar la hora. Si cambias las palabras de la rutina, se ejecutará como cualquier otra rutina con tus propias instrucciones.

**Cumpleaños** crea una tarea por cada persona cercana que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve, preparado en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando tú lo haces. Si nadie cumple años ese día, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine alojada por ti y de un campo de fecha llamado Birthday en una persona de Graph. Si ninguno contiene todavía un cumpleaños, el resultado muestra **Aún no hay información sobre cumpleaños** e indica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños está activado, una tarea ofrece leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine abre la página en su navegador, se desplaza hasta que se hayan cargado todos los meses y lee el nombre y el cumpleaños de cada amistad. Indica cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellido. Si hay más de una persona con el mismo nombre, se omite y se muestra en la lista.

Solo **Guardar** los añade, desde la página de cada persona: el cumpleaños y su foto de perfil de Facebook, si aún no tiene foto. Los cumpleaños y las fotos que añadas ahí se conservan, y nunca se sustituye una foto que ya tengan. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta: para hacerlo, toca **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no es así, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Una vez que hayas iniciado sesión, leerá la página automáticamente. The Machine nunca inicia sesión por ti.

También se cuenta a las amistades que no están en tu Graph, junto con algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de **Guardar**: con su nombre y cumpleaños, y nunca compartidas con un Fleet de trabajo. Se omite a quien ya tenga el mismo nombre que una persona de tu Graph o que lo tuviera una persona que eliminaste permanentemente. Los recordatorios de cumpleaños solo llegan para personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** lee una vez al mes tus recibos, facturas y avisos de renovación, y reúne tus suscripciones en una tarea: cuánto cuesta cada una, cuándo se cobra el siguiente pago y un aviso si termina una prueba o sube el precio. Solo incluye las que puede identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverán a preguntarte por las que conserves, a menos que cambie el precio. **Cancelar** muestra la página para cancelarla o un borrador para pedir la cancelación, que solo se envía cuando tú lo haces. Entre cada ejecución, comprueba las suscripciones a diario y crea una tarea cuando falten 7 días o menos para el cobro de una renovación o cuando termine una prueba.

Para hacer algo en la página de la suscripción, como cambiar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y cualquier acción que vaya más allá de lo que has pedido espera a que la confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo cuando haya un motivo de verdad. En su tarjeta, elige a quién incluir de una lista breve de personas con las que tú intercambias mensajes desde hace meses. Elimina a alguien con ×.

Solo recibirás un recordatorio cuando haya pasado mucho más tiempo de lo habitual desde que hablasteis y haya algo concreto que decir: noticias que haya compartido, incluidas las del resumen de su página, una promesa pendiente o un mensaje al que nunca respondiste.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de ese día, junto con sus mensajes más recientes. Se crea una sola tarea con el motivo y un mensaje breve, preparado en el lugar donde sueles hablar con esa persona y en su idioma. Solo se envía cuando tú lo haces. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana y uno por persona al mes, y ninguno a alguien con quien hayas hablado hace poco. **No hace falta** en un recordatorio hace que tarde más en volver a avisarte sobre esa persona, y cada vez esperará más.

Nunca envía notificaciones y siempre se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en información del trabajo (lo que llega a tus cuentas de trabajo o una promesa o un hecho sobre el trabajo) y, si tienes una conversación personal con esa persona, prepara el mensaje en ella.

**Hallazgos de segunda mano** supervisa una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca allí con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que vuelve a añadirla para hacer otra.

Cada 3 horas, abre la búsqueda en el navegador propio de The Machine y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y las palabras que hayas excluido, mediante código sencillo.

Abre cada anuncio nuevo que cumpla los filtros. Tu IA evalúa el estado a partir de la foto y la descripción, y al vendedor según sus reseñas, valoración y antigüedad de la cuenta. Los que parecen buena opción se reúnen en una tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea esté abierta, los nuevos hallazgos se añaden arriba, aumenta el número de resultados y vuelves a recibir una notificación, porque las buenas ofertas duran poco. Cuando la marques como hecha, el siguiente hallazgo iniciará otra tarea. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina es prudente y económica: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución, con una pausa entre ellos, y revisa como máximo 40 anuncios al día entre todas tus búsquedas. Cada revisión consiste en una pregunta breve a tu IA y una foto. En la primera ejecución revisa los anuncios más recientes y marca el resto como vistos, así que las siguientes solo mostrarán novedades.

Si el sitio te pide iniciar sesión, muestra una comprobación para robots o impide la lectura, una tarea te lo indicará y mostrará **Abrir** para verlo en el navegador de The Machine. Inicia sesión o resuelve la comprobación tú. En la siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca se pone en contacto con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite introducir otra dirección o cambiar los filtros. **Cambiar cuándo** permite establecer otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online que llegan a tu correo y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que pronto te hará falta otra vez, crea una tarea con el artículo, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [el pago de la tienda](shop.md) con el mismo artículo y la misma cantidad, si The Machine puede confirmar que coincide. Si no puede, abre la página del artículo. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo artículo con una frecuencia regular. Por eso, una compra puntual o un intervalo inusual no crea ninguna tarea. Por ahora, lee las tiendas que usan Shopify. Tu IA solo lee los correos nuevos de pedido de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones y, cuando vuelves a pedir el artículo, se cierra la tarea abierta.

**Atar cabos** lee una vez a la semana tus hilos recientes, uno junto a otro, para encontrar trabajo que solo se hace visible al combinar hilos separados. Por ejemplo, tres clientes informan del mismo error y otro hilo contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana, cada una con las citas de los mensajes que relaciona y un borrador o plan listo. Nunca mezcla el trabajo y lo personal. Si la relación es débil, la fecha ya ha pasado o una tarea ya cubre el tema, no crea ninguna. Tampoco vuelve a relacionar los hilos que ya haya combinado. Si no encuentra nada claro durante una semana, muestra **Nada nuevo**.

Lee cada hilo una vez y solo vuelve a leerlo cuando llega un mensaje nuevo, así que cada semana le hace unas pocas preguntas breves a tu IA. **Ejecutar ahora** inicia una ejecución en el momento. **Pruébalo** en **Editar** muestra lo que crearía sin crear tareas.

Mientras una rutina de plantilla conserve las palabras de la plantilla, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero enumera mediante código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno; Mantenerse en contacto solo pregunta por una o dos personas seleccionadas). Si le cambias el nombre, conserva ese funcionamiento. Si cambias las palabras, se ejecuta como cualquier rutina con tus propias instrucciones.

Limpieza de newsletters y Limpieza de spam siguen creando la misma tarea, con una opción por correo. Si editas Cumpleaños, muestra el resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla** en **Editar** restaura las palabras originales.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y pone el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (y explica por qué) o **No funcionó** (y explica por qué). Una ejecución que termina sin resultado cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren las páginas encontradas en lo que leen o en una búsqueda, direcciones de páginas normales y sitios conocidos. Nunca abren una dirección inventada para transmitir lo que han leído. Solo una plantilla modifica el correo, y solo lo que confirmes en su tarea.

Si una rutina termina con una publicación o un mensaje, hace todo hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, lo recibes como tarea para aprobarlo. Una ejecución de prueba solo lo muestra.

El nombre indica de qué trata y adónde va. **Desde tu rutina** debajo del nombre abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara la publicación, pero no publica nada. La publicas desde el resultado y, si The Machine no puede publicarla por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el ámbito de la cuenta desde la que se enviará, como Trabajo para la cuenta de X de tu empresa, así que nunca te pide que la cambies de ámbito.

Una ejecución puede seguir las [habilidades](skills.md) que tengas activadas, según lo que haga la rutina. Solo lee íntegramente las que sean pertinentes. El resultado las enumera bajo **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Los resultados largos se contraen en una vista previa breve. **Mostrar más** o tocar el resultado lo abre.

Cada ejecución conoce el resultado anterior, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir una receta para las lecturas que se repiten, como los correos o cambios de GitHub que debe revisar. En las siguientes ejecuciones, primero los lee mediante código sencillo. Después, la IA solo selecciona lo importante y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina lee por su cuenta y la corrige. La receta aparece en **Avanzado: pasos de script**, dentro del menú ⋯.

## Días sin ejecutar

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo se ejecuta una vez la más reciente. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, como el resto del trabajo en segundo plano. **Ejecutar ahora** inicia la rutina en el momento. El resultado aparece en la tarjeta cuando está listo.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace. La frecuencia y los resultados anteriores se mantienen. **Cambiar cuándo** permite indicar otra frecuencia con tus propias palabras, como «cada día entre semana a las 8». En ambos casos aparecen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas instrucciones y muestra el resultado allí. La rutina sigue igual hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en su tarjeta. Las rutinas en pausa aparecen debajo de tus rutinas, en **En pausa**, y no se ejecuta después nada de lo que se haya perdido durante la pausa. **Detener** elimina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si usas **Pedir cambios** en la tarea de una rutina o escribes en su chat algo que deba aplicarse a todas las ejecuciones, como «no uses nunca emojis», la tarea ofrece **Cambiar también la rutina**, tanto en la tarea como en el chat, debajo de la respuesta. Muestra qué cambiará en las instrucciones de la rutina, y la rutina solo cambia cuando pulsas **Cambiarla**. **Dejarla así** la mantiene como está. Si el cambio solo corrige ese borrador, no se ofrece esa opción.

## Avanzado: pasos de script

No necesitas un script: explica con tus propias palabras qué debe hacer una rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes hacer que una rutina ejecute tus propios comandos en tu Machine: abre el menú ⋯ y elige **Avanzado: pasos de script**. **Editar** muestra los pasos solo cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando en su carpeta (tu carpeta de inicio si no indicas ninguna), durante el tiempo máximo que especifiques en segundos. Lo que imprima se envía a la ejecución para que trabaje con ello. Si no hay más instrucciones, lo que imprima será el resultado.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** junto con el mensaje de la comprobación. Si falla un comando de Consultar datos, se muestra de la misma manera.

Cada comando debe ir en una sola línea y se ejecuta sin una shell: no se admiten tuberías ni variables. Tú eres responsable de los pasos de script, que solo se configuran en tu panel. Una ejecución de prueba y **Pruébalo** también ejecutan Consultar datos y te lo indican. Siguen sin enviar ni guardar nada. Una rutina nunca envía nada, así que los pasos de script solo deberían leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee, pero nunca los modifica, y ofrece como rutinas los que encajan en **Sugerido**. Cada uno se ha ejecutado una vez, así que puedes ver un resultado real.

Conserva las correcciones que hayas hecho al trabajo y excluye lo que haya enviado o publicado. Si el trabajo ejecutaba un script o leía datos recopilados por un trabajo de script, también lo incluye como Consultar datos. **Añadir** lo convierte en una rutina y **No, gracias** hace que no vuelva a preguntarte por ese trabajo. Si un trabajo te recordaba hacer algo, aparece en Tareas como una sugerencia de tarea periódica.

Antes de añadir una sugerencia, puedes usar **Editar** y **Cambiar cuándo** en su menú ⋯ para modificarla como cualquier rutina. **Ejecutar de nuevo** la ejecuta ahora con las instrucciones actuales para mostrar resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el nuevo resultado sustituye al anterior.

Puede haber como máximo tres sugerencias pendientes a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo lo desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja los dos en marcha.

## A partir de lo que haces

Tu Machine también detecta las tareas que haces con cierta frecuencia y te las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición, tres veces seguidas o más, como «resume las solicitudes de asistencia abiertas» todos los lunes;
- un correo que envías con cierta frecuencia, como un informe semanal a tu equipo;
- newsletters y correos de novedades que llegan todas las semanas;
- un canal de Slack muy activo donde otras personas escriben todas las semanas;
- correos que reenvías de uno en uno a la misma persona, como correos del colegio y de actividades extraescolares a tu pareja: un resumen semanal evita que tengas que reenviarlos;
- la misma solicitud a la que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia indica lo que ha detectado, como «Solicitud repetida 4 veces seguidas» o «Reenviaste 6 correos a Sam en 3 semanas», y se ha ejecutado una vez para que veas un resultado real. Puede servir para preparar un resumen del equipo, un informe antes de una llamada semanal, un resumen de asistencia o desarrollo, un seguimiento de tus cifras o un resumen de los newsletters que recibes.

Solo sugiere cosas concretas para ti que sean claramente útiles: por ejemplo, un resumen de noticias solo con tus propios newsletters, nunca uno genérico. Si nada encaja, no ofrece ninguna sugerencia.

Busca como máximo una vez al día y ofrece como máximo una sugerencia nueva a la semana, sin enviar notificaciones. **No, gracias** hace que esa sugerencia no vuelva a aparecer. Los correos reenviados y las respuestas se quedan en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si cierras una tarea con cierta frecuencia, aparecerá como sugerencia de tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que hagas algo. Una rutina es trabajo que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «dime todos los viernes qué oportunidades se han quedado paradas».

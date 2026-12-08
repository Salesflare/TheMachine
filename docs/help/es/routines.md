---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta y con cierta frecuencia, como un resumen de las oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: cd4980d1ae0b0c1e
---
## Crear una rutina

Abre **Rutinas** en la barra lateral y di en una frase qué debería hacer y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, enumera los correos que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora se basa en el reloj de tu Machine. La primera vez que se ejecuta, se le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa y con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la elimina.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina ya preparada. Se ejecuta una vez enseguida y, después, cada mañana a las 7:30 (Limpieza de spam cada hora, Hallazgos de segunda mano cada 3 horas, Suscripciones y pruebas una vez al mes). La tarjeta muestra sus instrucciones, como cualquier otra rutina, y **Editar** permite cambiarlas o cambiarle el nombre.

Si recibes muchos newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas que indica cuántos han llegado y qué haría la rutina, con las opciones **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma manera cuando has movido a mano 5 o más correos a spam en una semana. **Activar** la añade igual que **Añadir** aquí. Si eliges **No, gracias**, no volverá a ofrecerse; tampoco volverá a ofrecerse una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por área (trabajo y personal) con los newsletters del día anterior, cada uno con las opciones **Mantener** o **Darse de baja**. Para darte de baja, usa el enlace de un clic de la lista o envía un correo de baja desde tu dirección si el envío está activado. Si no, The Machine se da de baja desde la página de la lista en su propio navegador. Si hace falta iniciar sesión, resolver un captcha o elegir opciones en esa página, te lo indica en la fila con **Abrir página de baja**.

Si solo quieres evitar que se creen tareas a partir de una lista y seguir recibiendo sus correos, escribe «No hace falta crear tareas para nada de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos recibidos a través de una dirección de grupo, como un Google Group, aparecen bajo el nombre de quien los escribió y nunca te dan de baja del grupo. Si el remitente no tiene su propio método para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con correos de remitentes desconocidos que parecen spam, cada uno con las opciones **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina lo comprueba cada hora, así que normalmente el spam ya estará ahí cuando llegues. El spam nuevo se añade a la misma tarea mientras siga abierta.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda ese remitente como spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como conversación si has escrito en ese hilo. Los correos recibidos a través de una dirección de grupo, como un Google Group, cuentan como enviados por quien los escribió, nunca por el grupo.

No volverán a preguntarte por un remitente al que hayas marcado como **No es spam** en ese buzón. Si vuelve a llegar a ese buzón un correo de un remitente que marcaste como spam, ya sea en la tarea o en tu buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Basta con tocar una vez para confirmarlo.

**Spam** solo mueve ese correo, nunca el resto de la conversación. Los correos de grupos o listas de distribución se revisan desde cero cada vez. Lo que tú muevas a spam también ayuda a detectar correos parecidos.

Nada cambia hasta que confirmes la acción en la tarea o digas que sí en [Hablar](talk-live.md). Toca un remitente para leer primero el correo: seguirá como no leído y no cambiará nada. En Limpieza de spam no se cargan las imágenes de Internet, así que el remitente no puede saber que lo has abierto. No volverán a preguntarte por los remitentes sobre los que ya hayas decidido. Si en un día no recibes newsletters ni spam, no se crea ninguna tarea, y estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indica que ha terminado y muestra **Marcar como hecha**.

**Resumen diario** selecciona, una vez al día y en una sola tarea, los pocos artículos de newsletters que merecen la pena. Cada uno explica en una línea por qué te interesa. Tócalo para leer el correo o usa **Abrir en tu correo**. Solo incluye newsletters: nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja, y tampoco contenido que ya hayas leído. Si nada destaca, no se crea ninguna tarea.

Aprende qué te interesa según lo que abres, marcas con una estrella o archivas sin leer, y según lo que indiques con **Más como esto** y **Menos como esto** en cada selección. Los temas que tiene en cuenta aparecen en la tarjeta de la rutina, en **Más de** y **Menos de**. Elimina uno con × o añade los tuyos. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que siga abierto y nunca envía notificaciones.

Solo lee el remitente, el asunto y el principio de cada newsletter nuevo, y le hace a tu IA una pregunta breve sobre ellos, con un límite diario para que resulte barato. **Cambiar cuándo** permite ajustar la hora. Cuando cambias las instrucciones, se ejecuta como cualquier rutina siguiendo tus indicaciones.

**Cumpleaños** crea una tarea para cada contacto cercano que cumpla años hoy: personas a las que escribes tú, como amigos, familiares y contactos habituales. Cada tarea incluye un saludo breve, preparado donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando tú lo mandas. Si nadie cumple años ese día, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autoalojada y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños, el resultado indica **Aún no hay información sobre cumpleaños** y cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amigo. Te dirá cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellido. Si más de una persona tiene el mismo nombre, se omite y aparece en la lista.

Solo **Guardar** los añade, en la página de cada persona: el cumpleaños y su foto de perfil de Facebook, si todavía no tiene una foto. Los cumpleaños o las fotos que añadas allí se mantienen, y nunca se reemplaza una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta: para hacerlo, toca **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Una vez dentro, leerá la página automáticamente. The Machine nunca inicia sesión por ti.

También se cuentan los amigos que no están en tu Graph, junto con algunos nombres. **Añadir … como contactos personales** los añade todos de una vez, también después de Guardar: cada uno con su nombre y cumpleaños, y nunca compartido con un Fleet de trabajo. Se omite cualquier nombre que ya tenga alguien de tu Graph o que tuviera alguien que eliminaste definitivamente. Solo recibirás recordatorios de cumpleaños de personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** revisa una vez al mes tus recibos, facturas y avisos de renovación, y reúne tus suscripciones en una sola tarea: cuánto cuesta cada una, cuándo se cobrará la próxima vez y un aviso si termina una prueba o sube el precio. Solo aparecen las que puede identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** en cada una. No volverá a preguntarte por las que mantengas, salvo que cambie su precio. **Cancelar** te lleva a la página de cancelación o crea un borrador para pedir la cancelación, que solo se envía cuando tú lo mandas. Entre una ejecución y otra, comprueba cada día si una prueba o renovación se cobrará en los próximos 7 días y, en ese caso, crea una tarea.

Para que lo haga en la web del servicio, por ejemplo, para pasar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace desde su navegador y cualquier cosa que vaya más allá de lo que has pedido espera a que la confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo cuando haya un motivo real. En su tarjeta, elige quién quieres incluir en una lista breve de personas con las que intercambias mensajes directamente, en ambos sentidos y durante varios meses. Elimina a alguien con ×.

Solo recibirás un recordatorio si hace mucho más tiempo de lo habitual que no hablas con esa persona y tienes algo concreto que decirle: noticias que haya compartido, también las del resumen de su página, una promesa pendiente o un mensaje que nunca respondiste.

Si una noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a comprobar justo después de ese día, junto con los mensajes más recientes. Se crea una sola tarea con el motivo y un mensaje breve, redactado donde sueles hablar con esa persona y en su idioma. Solo se envía cuando tú lo mandas. Si no hay nada que decir, no se crea ninguna tarea.

Se envían como máximo dos recordatorios a la semana y uno por persona al mes. No se envían a alguien con quien hayas hablado hace poco. **No hace falta** en un recordatorio hace que espere más tiempo antes de volver a avisarte por esa persona, y cada vez esperará más.

Nunca envía notificaciones y se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en contenido laboral (lo que haya llegado a tus cuentas de trabajo o una promesa o un dato sobre el trabajo) y, si es posible, redacta el mensaje en una conversación ajena al trabajo.

**Hallazgos de segunda mano** sigue una búsqueda en una web de artículos de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz una búsqueda con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que vuelve a añadirla para crear otra.

Cada 3 horas abre la búsqueda en el navegador propio de The Machine y busca anuncios que no haya visto antes. Primero comprueba el precio, la distancia y las palabras que quieras excluir mediante código sencillo.

Abre cada anuncio nuevo que cumpla los criterios y tu IA evalúa su estado a partir de la foto y la descripción, y al vendedor a partir de sus reseñas, valoración y antigüedad de la cuenta. Los que parecen buenos aparecen en una sola tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea siga abierta, los nuevos hallazgos se añaden al principio, aumenta el número y se te vuelve a avisar, porque las buenas ofertas duran poco. Cuando la marques como hecha, el siguiente hallazgo iniciará una tarea nueva. Si en una ejecución no hay nada interesante, no cambia nada.

La rutina es prudente y económica: hace una sola lectura de la búsqueda por ejecución, abre como máximo 6 anuncios por ejecución, con una pausa entre uno y otro, y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA con una foto. En la primera ejecución comprueba los anuncios más recientes y marca el resto como vistos, así que en las siguientes solo aparecen los nuevos.

Si la web te pide iniciar sesión, muestra una comprobación para robots o impide la lectura, una tarea te lo indicará y te ofrecerá **Abrir** para verla en el navegador de The Machine. Inicia sesión o resuelve la comprobación allí. En la siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite introducir otra dirección o cambiar los filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas en línea que recibes por correo y detecta qué compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que toca volver a comprar algo, crea una tarea con el artículo, la tienda, el último precio y la fecha de la última compra. **Ver en la tienda** te lleva a la página del artículo para que lo compres tú. No compra nada por ti.

Necesita encontrar al menos tres pedidos del mismo artículo a intervalos regulares, así que una compra puntual o un intervalo inusual no generan una tarea. Por ahora, solo lee tiendas que usan Shopify. Tu IA solo lee los nuevos correos de pedido de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones, y volver a pedir el artículo cierra la tarea abierta.

Mientras una rutina de plantilla conserve sus instrucciones originales, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero enumera mediante código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si encuentra alguno; Mantenerse en contacto solo pregunta por una o dos personas seleccionadas). Si le cambias el nombre, esto no cambia. Cuando cambias sus instrucciones, se ejecuta como cualquier rutina siguiendo tus indicaciones.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción por correo. Si editas Cumpleaños, obtendrás el resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla**, en **Editar**, restaura sus instrucciones originales.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y muestra el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (y el motivo) o **No funcionó** (y el motivo). Una ejecución que termina sin resultado cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas encontradas en lo que leen o en una búsqueda, direcciones de páginas normales y sitios conocidos. Nunca abren una dirección inventada para incluir lo que han leído. Solo una plantilla cambia el correo, y únicamente lo que confirmes en su tarea.

Si el trabajo de una rutina termina con una publicación o un mensaje, hace todo hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, te lo muestra como una tarea para que lo apruebes; una ejecución de prueba solo lo muestra.

El nombre indica de qué trata y dónde se publicaría. **De tu rutina**, debajo del nombre, abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara el contenido, pero no publica nada. Publícalo desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea aparece primero en el área de la cuenta desde la que se enviará, por ejemplo, Trabajo si se trata de la cuenta de X de tu empresa, así que nunca te pedirá que la muevas.

Una ejecución puede seguir tus [habilidades](skills.md) activadas, seleccionadas según lo que haga la rutina: solo se leen enteras las que encajan. El resultado las enumera en **Usadas:**. Una habilidad nunca hace que una rutina envíe o cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Los resultados largos se contraen y muestran una vista previa breve. **Mostrar más**, o tocar el resultado, permite abrirlo.

Cada ejecución tiene en cuenta el último resultado para indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede crear por su cuenta una receta para las lecturas que se repiten, como qué correos o cambios de GitHub debe revisar. En las siguientes ejecuciones, primero los lee mediante código sencillo y la IA solo selecciona lo importante y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina vuelve a leer por su cuenta y la corrige. Aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin ejecutar

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta la más reciente, una vez. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, como cualquier tarea en segundo plano. **Ejecutar ahora** la inicia enseguida. El resultado aparece en la tarjeta cuando esté listo.

## Cambiar o detener una rutina

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace, pero mantiene la frecuencia y los resultados anteriores. **Cambiar cuándo** permite indicar una frecuencia nueva con tus propias palabras, como «cada día entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las instrucciones nuevas y muestra el resultado allí. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en su tarjeta. Las rutinas pausadas aparecen en **En pausa**, debajo de tus rutinas. No se ejecuta después nada de lo que se haya perdido mientras estaban pausadas. **Detener** termina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si usas **Pedir cambios** en la tarea de una rutina o escribes en su chat una nota pensada para todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrecerá **Cambiar también la rutina**, tanto en la tarea como en su chat, debajo de la respuesta. Te mostrará qué cambiará en las instrucciones de la rutina, y esta solo cambiará cuando pulses **Cambiarla**. **Dejarla así** la mantiene como está. Si el cambio solo afecta a ese borrador, no aparecerá ninguna opción.

## Avanzado: pasos de script

No hace falta escribir scripts: explica con tus propias palabras qué debería hacer una rutina y tu Machine se encarga del resto.

Si tienes experiencia, una rutina también puede ejecutar tus propios comandos en tu Machine. Elige **Avanzado: pasos de script** en el menú ⋯. **Editar** solo los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando, en su carpeta (la carpeta personal si no se indica ninguna) y durante el número de segundos especificado como máximo. Lo que imprima se entrega a la rutina para que trabaje con ello. Si no hay instrucciones, lo que imprima será el resultado.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** junto con el mensaje de la comprobación. Si falla un comando de Consultar datos, ocurre lo mismo.

Cada comando debe ir en una sola línea y se ejecuta sin una shell: no se pueden usar tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las ejecuciones de prueba y **Pruébalo** también ejecutan Consultar datos y lo indican; aun así, no envían ni guardan nada. Una rutina nunca envía nada, así que los pasos de script solo deberían leer.

## Desde tus tareas de OpenClaw

Si antes creaste tareas programadas en OpenClaw, tu Machine las lee (nunca las cambia) y propone como rutinas las que encajan, en **Sugerido**. Cada una se ejecutó una vez, así que puedes ver un resultado real.

Conserva las correcciones que hayas hecho a la tarea y omite lo que haya enviado o publicado. Si la tarea ejecutaba un script o leía datos recopilados por una tarea de script, los incluye como Consultar datos. **Añadir** la convierte en rutina; **No, gracias** hace que no vuelva a preguntarte por esa tarea. Si la tarea te recordaba que hicieras algo, aparece en Tareas como una sugerencia de tarea periódica.

Antes de añadir una sugerencia, puedes cambiarla como cualquier rutina con **Editar** y **Cambiar cuándo**, en su menú ⋯. **Ejecutar de nuevo** la ejecuta con las instrucciones actuales para que veas resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el nuevo resultado sustituye al anterior.

Puede haber un máximo de tres sugerencias pendientes a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja ambas tareas en ejecución.

## Según lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las propone como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de asistencia abiertos» todos los lunes;
- un correo que envías periódicamente, como un informe semanal a tu equipo;
- newsletters y correos de novedades que recibes cada semana;
- un canal activo de Slack en el que otras personas escriben todas las semanas;
- correos que reenvías de uno en uno a la misma persona, como correos del colegio o de actividades extraescolares a tu pareja: un resumen semanal le ahorra recibirlos por separado;
- la misma petición que respondes periódicamente, como una aprobación mensual para la misma persona.

Cada sugerencia indica lo que ha detectado, como «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas», y se ejecuta una vez para que veas un resultado real. Puedes pensar en un resumen del equipo, un informe breve antes de una llamada semanal, un resumen de asistencia o desarrollo, una actualización de tus cifras o un resumen de los newsletters que recibes.

Solo sugiere tareas específicas para ti y claramente útiles: un resumen de noticias solo incluiría tus propios newsletters, nunca uno genérico. Si nada encaja, no habrá sugerencias.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva a la semana, sin enviar notificaciones. **No, gracias** evita que vuelva a aparecer esa sugerencia. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo permanece en tu Machine. Si completas una tarea periódica, aparecerá en su lugar una sugerencia de tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que hagas algo. Una rutina es un trabajo que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades se han quedado paradas».

---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta y con cierta frecuencia, como resumir tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: 0b6363b7a7bc21a5
---
## Crea una rutina

Abre **Rutinas** en la barra lateral y escribe en una línea qué quieres que haga y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «todas las mañanas entre semana, enumera los correos que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora se basa en el reloj de tu Machine. La primera vez que se ejecuta, le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardar la rutina. No se envía ni se guarda nada. Después, **Añadir** la deja programada; **Cambiar** prueba otras palabras o un nombre nuevo, y **Cancelar** la descarta.

## Plantillas

En la parte inferior de Rutinas, **Añadir** activa una rutina lista para usar desde **Plantillas**. Se ejecuta una vez enseguida y, después, cada mañana a las 7:30. Limpieza de spam se ejecuta cada hora, Hallazgos de segunda mano cada 3 horas, y Suscripciones y pruebas una vez al mes. Su tarjeta muestra las instrucciones, como las de cualquier rutina. Con **Editar** puedes cambiarlas o cambiar el nombre.

Si recibes muchos correos de newsletters y Limpieza de newsletters está desactivada, una línea sobre tus tareas te indica cuántos han llegado y qué haría la rutina. Esto ocurre cuando recibes 25 o más en una semana de al menos 5 remitentes. La línea incluye **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma manera cuando has movido a mano 5 o más correos a spam durante una semana. **Activar** la añade igual que **Añadir** en esta sección. Si pulsas **No, gracias**, no volverá a ofrecerse, y tampoco se volverá a ofrecer una plantilla que ya habías usado.

**Limpieza de newsletters** crea una tarea por cada ámbito, el personal y el de trabajo, con las newsletters del último día. Cada una incluye **Mantener** o **Darse de baja**. Para darte de baja, se usa el enlace directo de la lista o, si el envío está activado, se manda un correo de baja desde tu dirección. Si no, The Machine se da de baja desde la página de la lista en su propio navegador. Si hace falta iniciar sesión, completar un captcha o elegir una opción, tendrás que hacerlo tú. La fila explica por qué e incluye **Abrir página de baja**.

Si solo quieres que una lista no genere tareas, pero quieres seguir recibiendo sus correos, escribe «No necesito ninguna tarea de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, pedidos y avisos de pago. Los correos que llegan a través de una dirección de grupo, como un Google Group, aparecen bajo el nombre de quien los escribió. La rutina nunca te da de baja del grupo. Si el remitente no tiene una opción propia para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por cada ámbito con correos de remitentes desconocidos que parecen spam. Cada uno incluye **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba el correo cada hora, así que el spam suele aparecer antes de que llegues a verlo. Los correos nuevos que parecen spam se añaden a la misma tarea mientras siga abierta.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** muestra un enlace para marcarlo en Gmail, y The Machine recuerda que ese remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como conversación en un hilo en el que hayas escrito. Los correos que llegan a través de una dirección de grupo, como un Google Group, se cuentan bajo el nombre de quien los escribió, nunca bajo el del grupo.

No volverás a recibir avisos sobre un remitente que hayas marcado como **No es spam** en ese buzón. Si vuelve a llegar a ese buzón un correo de un remitente que marcaste como spam en la tarea o en tu buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** mueve solo ese correo, nunca el resto de la conversación. Los correos que llegan a través de un grupo o una lista de distribución se evalúan desde cero cada vez. Los correos que tú mismo has movido a spam también ayudan a la rutina a detectar otros parecidos.

Nada cambia hasta que confirmas la acción en la tarea o dices que sí en [Hablar](talk-live.md). Toca el nombre del remitente para leer el correo primero: seguirá sin leerse y no cambiará nada. Puedes leer una newsletter mientras se cargan sus imágenes. Desde Limpieza de spam, no se cargan las imágenes de la web, así que el remitente no puede saber que la has abierto.

No volverás a recibir avisos sobre los remitentes sobre los que ya hayas decidido. Si un día no llegan newsletters o spam, no se crea ninguna tarea. Estas tareas nunca envían una notificación.

Cuando hayas decidido qué hacer con todos los remitentes, la tarea indicará que está terminada e incluirá **Marcar como hecho**.

**Resumen diario** elige, una vez al día y en una sola tarea, las pocas newsletters que merecen tu tiempo. Cada una explica en una línea por qué te interesa. Tócala para leer el correo o pulsa **Abrir en tu correo**. Solo incluye newsletters, nunca correos de personas, recibos o remitentes de los que te hayas dado de baja, y tampoco incluye nada que ya hayas leído. Si no hay nada destacable, no se crea ninguna tarea.

La rutina aprende qué te interesa según lo que abres, marcas con una estrella o archivas sin leer, y según lo que indicas con **Más como esto** y **Menos como esto** en cada sugerencia. Los temas que elige aparecen en la tarjeta de la rutina, bajo **Más de** y **Menos de**. Pulsa × para quitar un tema o añade uno propio. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que estaba abierto y nunca se envía una notificación.

Solo lee el remitente, el asunto y el principio de cada newsletter nueva, y hace una pregunta breve a tu IA sobre ellas, con un límite diario para que no resulte caro. Con **Cambiar cuándo** puedes cambiar la hora. Cuando cambias las instrucciones, se ejecuta como cualquier otra rutina y sigue lo que le hayas indicado.

**Cumpleaños** crea una tarea por cada persona cercana que cumpla años hoy: gente a la que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve preparado en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. El mensaje solo se envía cuando lo envías tú. Si hoy no cumple años nadie, no se crea ninguna tarea.

Los cumpleaños se consultan en tus calendarios: los eventos de cumpleaños y el calendario Cumpleaños de Google, que se leen cada mañana aunque no estén sincronizados; y el calendario Cumpleaños de Outlook. También se consultan tus contactos de Google si tu Machine está alojada por ti, y un campo de fecha llamado Birthday en una persona de Graph. Si aún no hay cumpleaños en ninguno de esos sitios, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños está activado, una tarea te ofrece leer la página de cumpleaños de Facebook. Pulsa **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te indica cuántos ha encontrado y quién coincide con personas de Graph por nombre y apellidos. Si más de una persona tiene el mismo nombre, se omite y aparece en una lista.

Solo **Guardar** los añade, en la página de cada persona: el cumpleaños y, si todavía no tiene foto, su foto de perfil de Facebook. Los cumpleaños y las fotos que hayas añadido se quedan como están, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

La rutina no vuelve a leer los cumpleaños por su cuenta. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, pulsa **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Cuando lo hayas hecho, la rutina leerá la página por su cuenta. The Machine nunca inicia sesión por ti.

La rutina cuenta las amistades que no están en Graph y muestra algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de pulsar Guardar. Se añade cada persona con su nombre y cumpleaños, y nunca se comparte con un Fleet de trabajo. Se omiten los nombres que ya tiene alguien en Graph o que pertenecían a alguien que eliminaste definitivamente. Los recordatorios de cumpleaños solo se envían sobre personas a las que escribes.

Al pulsar **Deshacer** en la tarea, se eliminan exactamente esas personas, también después de pulsar **Importar de nuevo**.

**Suscripciones y pruebas** revisa tus recibos, facturas y avisos de renovación una vez al mes, y reúne tus suscripciones en una sola tarea. Para cada una indica el precio, la fecha del próximo cobro y si se acerca el fin de una prueba o una subida de precio. Solo se muestran las que puede identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte sobre las que mantengas, a menos que cambie el precio. **Cancelar** te lleva a la página de cancelación o te muestra un borrador para pedir la baja. El mensaje solo se envía cuando lo envías tú. Entre una ejecución y otra, la rutina comprueba cada día si una prueba o renovación se cobrará en los próximos 7 días. En ese caso, crea una tarea.

Para que la rutina lo haga en la página del servicio, por ejemplo, cambiarte a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y espera a que confirmes cualquier acción que vaya más allá de lo que has pedido. Consulta [Hazlo](do-it.md).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, pero solo si hay un motivo real. En la tarjeta de la rutina, elige a quién incluir de una lista breve de personas con las que intercambias mensajes tú mismo desde hace meses. Pulsa × para quitar a alguien.

Solo recibirás un recordatorio cuando lleves mucho más tiempo sin hablar con alguien de lo habitual y haya algo concreto que decir: novedades que haya compartido, incluso las del resumen de su página, una promesa pendiente o un mensaje que no hayas respondido.

Si las novedades tienen una fecha futura, como una mudanza el mes que viene, la rutina las vuelve a revisar justo después de ese día, junto con sus mensajes más recientes. Crea una sola tarea con el motivo y un mensaje breve preparado en el lugar donde sueles hablar con esa persona, y en su idioma. El mensaje solo se envía cuando lo envías tú. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios por semana y uno por persona al mes. No envía ninguno a alguien con quien hayas hablado hace poco. **No hace falta** en un recordatorio hace que la rutina espere más antes de volver a avisarte sobre esa persona. Cada vez, espera un poco más.

Nunca envía notificaciones, y se mantiene en el ámbito personal: nunca se comparte con un Fleet de trabajo, nunca se basa en información laboral, como lo que llega a tus cuentas de trabajo o una promesa o un dato sobre el trabajo, y, si tienes una conversación fuera del trabajo, el borrador se prepara allí.

**Hallazgos de segunda mano** busca anuncios en una web de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz una búsqueda en esa web con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina distinta, así que vuelve a añadir la rutina para la siguiente.

Cada 3 horas, la rutina abre la búsqueda en el navegador propio de The Machine y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y las palabras que hayas excluido, con código sencillo.

Abre cada anuncio nuevo que cumpla los filtros. Tu IA evalúa su estado según las fotos y la descripción, y al vendedor según sus reseñas, valoración y antigüedad de la cuenta. Reúne los anuncios que merecen la pena en una sola tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca un anuncio para abrirlo en el navegador de The Machine.

Mientras la tarea siga abierta, los nuevos hallazgos se añaden al principio, aumenta el recuento y recibes otra notificación, porque las buenas ofertas duran poco. Cuando marques la tarea como hecha, el siguiente hallazgo iniciará otra. Si en una ejecución no hay nada interesante, no cambia nada.

La rutina es prudente y económica: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación es una pregunta breve a tu IA con una foto. En la primera ejecución comprueba los anuncios más recientes y considera el resto como ya vistos. Así, las siguientes ejecuciones solo muestran las novedades.

Si la web te pide iniciar sesión, muestra una comprobación para robots o impide la lectura, la tarea te lo indica e incluye **Abrir** para verla en el navegador de The Machine. Inicia sesión o completa la comprobación allí tú mismo. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

Con **Cambiar búsqueda** en la tarjeta de la rutina puedes añadir otra dirección o cambiar los filtros. Con **Cambiar cuándo** puedes cambiar la frecuencia, por ejemplo, a «cada 6 horas».

**Reordenaciones** lee las confirmaciones de pedidos de tiendas online que recibes por correo y detecta qué compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que toca volver a comprar algo, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y la misma cantidad, cuando The Machine puede confirmar que es el mismo. Si no puede confirmarlo, abre la página del producto. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

La rutina necesita al menos tres pedidos del mismo producto con una frecuencia regular, así que una compra puntual o un intervalo inusual no crea ninguna tarea. Por ahora, lee pedidos de tiendas que usan Shopify. Tu IA solo lee correos nuevos de pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones, y volver a pedir el producto cierra la tarea abierta.

Mientras una rutina de plantilla conserve las instrucciones de la plantilla, se ejecuta con su propio código, sin usar tu plan de IA. Limpieza de spam primero muestra en código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA si hay alguno. Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado. Si le pones otro nombre, lo conserva. Cuando cambias las instrucciones, se ejecuta como cualquier otra rutina y sigue lo que le hayas indicado.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción por correo. Si editas Cumpleaños, muestra el resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla** en **Editar** restablece sus instrucciones.

## Qué hace una rutina

A la hora programada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y publica el resultado en la página Rutinas. Cada resultado muestra **Para revisar**, **Nada nuevo** y el motivo, o **No funcionó** y el motivo. Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas que hayan encontrado en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos. Nunca abren direcciones inventadas para transmitir lo que han leído. Solo una plantilla cambia el correo, y solo lo que confirmes en su tarea.

Si una rutina termina con una publicación o un mensaje, hace todo lo necesario hasta ese paso y muestra el borrador, por ejemplo, **Se publicaría en X:**. Después de una ejecución real, aparece como tarea para que la apruebes. En una ejecución de prueba, solo se muestra.

El nombre indica de qué trata la tarea y dónde se publicará. **Desde tu rutina**, debajo del nombre, abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara el contenido, pero no publica nada. Lo publicas desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea se crea en el ámbito de la cuenta desde la que se publicará. Por ejemplo, si es la cuenta de X de tu empresa, se crea en Trabajo, así que nunca te pedirá que la muevas.

Una ejecución puede seguir tus [habilidades](skills.md) activadas que correspondan a lo que hace la rutina. Solo se leen enteras las que encajan. El resultado las indica bajo **Usadas:**. Una habilidad nunca hace que una rutina envíe o cambie nada.

Tus rutinas están bajo **Tus rutinas**, después de las sugerencias. Si un resultado es largo, se contrae y muestra una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución tiene en cuenta el último resultado, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir una receta para leer la información que se repite, como los correos o los cambios de GitHub que debe revisar. En las siguientes ejecuciones, primero lee esa información con código sencillo. Después, la IA elige lo importante y lo redacta, con menos tokens. La receta solo lee. Si deja de funcionar, la rutina vuelve a leer la información por su cuenta y la corrige. La receta aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin conexión

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones perdidas. Solo ejecuta una vez la más reciente. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan si queda poco uso en tu plan de IA, igual que el resto del trabajo en segundo plano. **Ejecutar ahora** la ejecuta enseguida. Cuando el resultado esté listo, aparecerá en la tarjeta.

## Cambiar o detener una rutina

Estas opciones están en el menú ⋯ de la rutina. **Editar** cambia el nombre y lo que hace. La programación y los resultados anteriores se mantienen. Con **Cambiar cuándo** puedes indicar otra frecuencia con tus propias palabras, como «todos los días entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas instrucciones y muestra el resultado allí. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas pausadas aparecen bajo **En pausa**, debajo de tus rutinas, y no se ejecuta después nada de lo que se haya perdido durante la pausa. **Detener** termina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si usas **Pedir cambios** en la tarea de una rutina o escribes en su chat, y tus indicaciones sirven para todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrecerá **Cambiar también la rutina**. La opción aparece en la tarea y en su chat, debajo de la respuesta. Verás qué cambiaría en las instrucciones de la rutina. La rutina solo cambia cuando pulsas **Cambiarla**. **Dejarla así** la mantiene como está. Si solo quieres corregir ese borrador, no se ofrece esta opción.

## Avanzado: pasos de script

No hace falta usar scripts: escribe con tus propias palabras qué quieres que haga una rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes ejecutar tus propios comandos en tu Machine desde una rutina. En el menú ⋯, elige **Avanzado: pasos de script**. **Editar** solo muestra los pasos cuando la rutina ya tiene alguno. **Consultar datos** ejecuta un comando primero, en su carpeta o, si no indicas ninguna, en tu carpeta personal, durante el tiempo máximo que especifiques en segundos. Lo que imprima se incluye en la ejecución para que la rutina lo procese. Si no hay instrucciones, lo que imprima será el resultado.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y lo que haya indicado la comprobación. Si falla un comando de Consultar datos, se muestra de la misma manera.

Cada comando debe ir en una sola línea y se ejecuta sin un shell: no se admiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las ejecuciones de prueba y las de **Pruébalo** también ejecutan Consultar datos y lo indican. Aun así, no envían ni guardan nada. Una rutina nunca envía nada, así que un paso de script solo debe leer.

## Desde tus trabajos de OpenClaw

Si antes habías creado trabajos programados en OpenClaw, tu Machine los lee, pero nunca los cambia, y ofrece como rutinas los que encajan, bajo **Sugerido**. Cada uno se ejecuta una vez para que veas un resultado real.

Conserva las correcciones que hayas hecho al trabajo y omite lo que haya enviado o publicado. Si un trabajo ejecutaba un script o leía información recopilada por uno, lo incluye como Consultar datos. **Añadir** lo convierte en rutina. **No, gracias** hace que no vuelva a preguntarte por ese trabajo. Si un trabajo te recordaba que hicieras algo, en su lugar aparece como una oferta de tarea recurrente en Tareas.

Antes de añadir una sugerencia, puedes cambiarla como cualquier otra rutina con **Editar** y **Cambiar cuándo**, en su menú ⋯. **Ejecutar de nuevo** la ejecuta con las instrucciones actuales para que veas resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el nuevo resultado sustituye al anterior.

Puede haber hasta tres sugerencias pendientes a la vez. Después de una semana de ejecuciones correctas, la rutina te pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja ambos en funcionamiento.

## Según lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y te las ofrece como rutinas bajo **Sugerido**, incluso si no usas OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume las incidencias de asistencia abiertas» todos los lunes;
- un correo que envías con cierta frecuencia, como un informe semanal para tu equipo;
- newsletters y correos de novedades que llegan todas las semanas;
- un canal de Slack activo en el que otras personas escriben todas las semanas;
- correos que reenvías uno a uno a la misma persona, como los correos del colegio y de las actividades extraescolares que reenvías a tu pareja. Un resumen semanal le evita recibirlos reenviados;
- la misma petición a la que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia explica qué ha detectado, por ejemplo, «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas». También se ejecuta una vez para que veas un resultado real. Puedes usarla para preparar un resumen del equipo, una breve puesta al día antes de una reunión semanal, un resumen de asistencia o desarrollo, un seguimiento de tus cifras o un resumen de las newsletters que recibes.

Solo sugiere rutinas que sean específicas para ti y claramente útiles, como un resumen basado únicamente en tus propias newsletters, nunca uno genérico. Si ninguna encaja, no hay sugerencias.

Busca como máximo una vez al día y añade como máximo una sugerencia nueva por semana, sin enviar notificaciones. Si pulsas **No, gracias**, no volverá a aparecer esa sugerencia. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si completas una tarea con cierta frecuencia, recibirás una oferta de tarea recurrente en su lugar.

## Rutinas y tareas recurrentes

Una [tarea recurrente](recurring.md) te recuerda que tienes que hacer algo. Una rutina es una tarea que tu Machine hace por su cuenta y te muestra. Usa una tarea recurrente para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades se han quedado paradas».

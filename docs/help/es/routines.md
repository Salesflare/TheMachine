---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta, con cierta frecuencia, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 14a9ab1cb7cf756e
---
## Crea una

Abre **Rutinas** en la barra lateral y di en una sola frase qué debe hacer y cuándo: «cada lunes a las 9, resume mis oportunidades abiertas» o «cada mañana laborable, haz una lista de los correos a los que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora corresponde al reloj de tu Machine. La primera vez que se ejecuta, se le asigna un nombre corto.

Al pulsar **Añadir** primero se hace una ejecución de prueba, para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la descarta.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina prediseñada. Se ejecuta una vez al momento y, después, cada mañana a las 7:30 (Limpieza de spam, cada hora; Hallazgos de segunda mano, cada 3 horas; Atar cabos y Descubrimientos, una vez a la semana; Suscripciones y pruebas, una vez al mes). Su tarjeta muestra las palabras que usa, como cualquier rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Cuando llegan muchos newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas que indica cuántos han llegado y qué haría, con las opciones **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma forma cuando has movido manualmente a spam 5 correos o más en una semana. **Activar** la añade igual que **Añadir** aquí. Si eliges **No, gracias**, no volverá a ofrecerse; tampoco se volverá a ofrecer una plantilla que ya hayas tenido.

**Limpieza de newsletters** crea una tarea por ámbito (trabajo y personal) con los newsletters del último día. Cada uno tiene las opciones **Mantener** o **Darse de baja**. Para darse de baja, se usa el enlace de baja en un clic de la lista o, si está activado el envío, se manda un correo de baja desde tu dirección. En los demás casos, The Machine se da de baja en la página de la lista desde su propio navegador. Si allí hace falta iniciar sesión, resolver un captcha o elegir opciones, te lo indica en la fila, con **Abrir página de baja**.

Si solo quieres que una lista no genere tareas, pero quieres seguir recibiendo sus correos, di «No hace falta crear tareas con los correos de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos que llegan a través de una dirección de grupo, como un Grupo de Google, aparecen bajo el nombre de quien los ha escrito y nunca te dan de baja del grupo. Si el remitente no tiene su propio método para darse de baja, en la fila aparece **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por ámbito con los correos de remitentes desconocidos que parecen spam. Cada uno tiene las opciones **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La comprobación se hace cada hora, así que normalmente el spam ya está ahí cuando llegas. El spam nuevo se añade a la misma tarea mientras siga abierta.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** muestra un enlace para marcarlo en Gmail y The Machine recuerda que ese remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como una conversación si has escrito en el hilo. Los correos que llegan a través de una dirección de grupo, como un Grupo de Google, cuentan bajo el nombre de quien los ha escrito, nunca bajo el del grupo.

No volverán a preguntarte por un remitente al que hayas marcado como **No es spam** en ese buzón. Si vuelve a llegar a ese buzón un correo de un remitente que marcaste como spam en la tarea o en tu buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** solo mueve ese correo, nunca el resto de la conversación. Los correos de grupos o listas de correo se revisan desde cero cada vez. Los correos que tú hayas movido a spam también ayudan a detectar otros parecidos.

Nada cambia hasta que lo confirmes en la tarea o digas que sí en [Hablar](talk-live.md). Toca un remitente para leer el correo primero: seguirá como no leído y nada cambiará. Puedes leer un newsletter mientras se cargan sus imágenes. Desde Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que lo has abierto.

No volverán a preguntarte por los remitentes sobre los que ya hayas decidido. Si un día no llega ningún newsletter ni spam, no se crea ninguna tarea; además, estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indicará que ha terminado y mostrará **Marcar como hecha**.

**Resumen diario** selecciona, una vez al día y en una sola tarea, unos pocos artículos de newsletters que merecen la pena. En una línea explica por qué te interesa cada uno. Tócalo para leer el correo o usa **Abrir en tu correo**. Solo incluye newsletters, nunca correos de personas, recibos o remitentes de los que te hayas dado de baja, ni nada que ya hayas leído. Si no destaca nada, no se crea ninguna tarea.

Aprende lo que te interesa a partir de lo que abres, marcas con una estrella o archivas sin leer, y de las opciones **Más como esto** y **Menos como esto** de cada selección. Los temas que utiliza para elegir aparecen en la tarjeta de la rutina, debajo de **Más de** y **Menos de**. Elimina un tema con × o añade uno. Los temas con línea discontinua los ha aprendido por su cuenta. Un resumen nuevo sustituye al que está abierto y nunca envía una notificación.

Solo lee el remitente, el asunto y el principio de cada newsletter nuevo, y hace a tu IA una pregunta breve sobre ellos, con un límite diario para que siga siendo económico. **Cambiar cuándo** permite ajustar la hora. Cuando cambias sus palabras, se ejecuta como cualquier rutina, usando tus palabras.

**Cumpleaños** crea una tarea por cada persona cercana cuyo cumpleaños sea hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Cada tarea incluye un saludo breve preparado donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, en su idioma. Solo se envía cuando lo envías tú. Si no hay cumpleaños ese día, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autoalojada y de un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay ningún cumpleaños en esas fuentes, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños está activado, una tarea te ofrece leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine la abre en su navegador, se desplaza hasta que se cargan todos los meses y lee el nombre y el cumpleaños de cada amistad. Muestra cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellidos. Si hay más de una persona con el mismo nombre, se omite y se incluye en la lista.

Solo **Guardar** los añade, en la página de cada persona: el cumpleaños y la foto de perfil de Facebook, si esa persona aún no tiene foto. El cumpleaños o la foto que hayas añadido allí se mantienen, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta: para hacerlo, toca **Importar de nuevo** en la tarea. El navegador tiene que haber iniciado sesión en Facebook. Si no es así, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Una vez dentro, leerá la página automáticamente. The Machine nunca inicia sesión por ti.

Se cuenta a las amistades que no estén en tu Graph y se muestran algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de pulsar Guardar: cada una con su nombre y cumpleaños, nunca compartida con un Fleet de trabajo. Se omiten los nombres que ya tenga alguien de tu Graph o que tuviera alguien que eliminaste definitivamente. Los recordatorios de cumpleaños solo llegan para las personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** lee tus recibos, facturas y avisos de renovación una vez al mes y reúne tus suscripciones en una sola tarea: cuánto cuesta cada una, cuándo se cobra la próxima vez y un aviso si termina una prueba o sube el precio. Solo se muestran las suscripciones que puede identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por una suscripción que mantengas, a menos que cambie el precio. **Cancelar** muestra la página para cancelarla o un borrador para pedir que la cancelen, que solo se envía cuando lo haces tú. Entre una ejecución y otra, comprueba cada día y crea una tarea si el cobro de una prueba o una renovación se acerca en los próximos 7 días.

Si quieres que lo haga en la página del servicio, por ejemplo, para pasar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y cualquier cosa que vaya más allá de lo que has pedido queda pendiente de tu confirmación (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo cuando hay un motivo real. En la tarjeta, elige quién debe formar parte de una lista breve de personas con las que te escribes tú, en ambos sentidos, desde hace meses. Elimina a alguien con ×.

Solo te lo recuerda cuando hace mucho más tiempo de lo habitual que no habláis y hay algo concreto que decir: una noticia que te ha contado, también a partir del resumen de su página, una promesa pendiente o un mensaje que nunca contestaste.

Si la noticia tiene una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de ese día junto con sus mensajes más recientes. Se crea una sola tarea con el motivo y un mensaje breve preparado donde sueles hablar con esa persona, en su idioma. Solo se envía cuando lo envías tú. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana y uno por persona al mes, y no envía ninguno a alguien con quien hayas hablado hace poco. Si eliges **No hace falta** en un recordatorio, esperará más tiempo antes de volver a recordártelo para esa persona, y cada vez esperará más.

Nunca envía notificaciones y es Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en el trabajo (lo que haya llegado a tus cuentas de trabajo, o una promesa o un dato sobre el trabajo) y, si tienes una conversación fuera del trabajo, el mensaje se prepara allí.

**Hallazgos de segunda mano** vigila una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz allí una búsqueda con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que tienes que volver a añadirla para la siguiente.

Cada 3 horas abre la búsqueda en el navegador propio de The Machine y busca anuncios que no haya visto. Primero comprueba el precio, la distancia y las palabras que has excluido, usando código sencillo.

Abre cada anuncio nuevo que cumpla los requisitos y tu IA valora su estado a partir de la foto y la descripción, y al vendedor a partir de sus reseñas, valoración y antigüedad de la cuenta. Los que parecen una buena opción se incluyen en una sola tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea esté abierta, los hallazgos nuevos se añaden al principio, aumenta el número y recibes otra notificación, porque las buenas ofertas vuelan. Cuando la marques como hecha, el siguiente hallazgo inicia una tarea nueva. Si una ejecución no encuentra nada bueno, no cambia nada.

Es cuidadosa y económica: una lectura de la búsqueda por ejecución, como máximo 6 anuncios abiertos en cada ejecución, con una pausa entre ellos, y como máximo 40 anuncios comprobados al día entre todas tus búsquedas. Cada comprobación es una pregunta breve a tu IA con una foto. En la primera ejecución comprueba los anuncios más recientes y marca el resto como vistos, así que las siguientes solo muestran lo nuevo.

Si el sitio te pide que inicies sesión, muestra una comprobación de robot o impide la lectura, una tarea te lo indica y ofrece **Abrir** para verlo en el navegador de The Machine. Inicia sesión o resuelve allí la comprobación tú mismo; en la siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve comprobaciones por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite usar una dirección o unos filtros nuevos; **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee en tu correo las confirmaciones de pedidos de tiendas online y detecta lo que compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que va a tocar comprarlo de nuevo, crea una tarea con el artículo, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo artículo y la misma cantidad, si The Machine puede confirmar que coincide. Si no puede, abre allí la página del artículo. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo artículo a intervalos regulares, así que una compra puntual o un intervalo inusual no crea ninguna tarea. De momento, lee las tiendas que funcionan con Shopify. Tu IA solo lee los nuevos correos de pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones, y volver a pedir el artículo cierra la tarea abierta.

**Atar cabos** lee tus hilos recientes uno al lado del otro una vez a la semana y busca tareas que solo se hacen visibles al conectar hilos independientes. Por ejemplo, tres clientes informan del mismo error y otro hilo contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una cita los mensajes que conecta e incluye un borrador o un plan listo. Nunca mezcla Trabajo y Personal. Si la conexión es débil, la fecha ya ha pasado o una tarea ya cubre el tema, no crea ninguna tarea. Tampoco vuelve a conectar los mismos hilos. Si en una semana no encuentra nada claro, muestra **Nada nuevo**.

Lee cada hilo una vez y solo vuelve a leerlo cuando llega un mensaje nuevo, así que una semana supone unas pocas preguntas breves a tu IA. **Ejecutar ahora** busca en el momento. **Pruébalo**, dentro de **Editar**, muestra lo que crearía sin crear tareas.

**Descubrimientos** busca en la web una vez a la semana cosas que podrían cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Se basa en tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es normal que no encuentre nada, en cuyo caso no crea ninguna tarea.

Trabajo y Personal se revisan por separado y cada hallazgo se convierte en una tarea discreta de ese ámbito, con una explicación breve y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. Si seleccionas **No hace falta** e indicas el motivo, ayudas a orientar las búsquedas; si hay dos hallazgos sobre un tema, deja de buscarlo. **Hazlo** en un hallazgo solo sirve para leer y preparar un borrador; para registrarte o enviar algo, primero necesita tu visto bueno.

Las búsquedas solo incluyen palabras sencillas en inglés, palabras de los temas de tu resumen y el año actual o el siguiente, como «small software firm innovation grant». Se excluyen todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Cambiar las palabras sirve para orientar lo que busca, pero se sigue ejecutando con su propio código y esas palabras nunca cambian lo que puede enviar una búsqueda.

Las búsquedas se hacen con la búsqueda web que tu Machine ya tiene. Cada ejecución tiene un límite de búsquedas y de uso de la IA, y se detiene al alcanzarlo.

Mientras la rutina de una plantilla conserve las palabras de la plantilla, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero muestra en código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA cuando los hay; Mantenerse en contacto solo pregunta por una o dos personas que haya seleccionado). Si le cambias el nombre, eso se mantiene. Cuando cambias sus palabras, se ejecuta como cualquier rutina, usando tus palabras.

Limpieza de newsletters y Limpieza de spam siguen creando una sola tarea con una opción por correo. Una rutina Cumpleaños editada muestra el resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla**, en **Editar**, restaura las palabras de la plantilla.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y añade el resultado a la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Una ejecución que termina sin resultado cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren las páginas que encuentran en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos, nunca una dirección inventada para transmitir lo que han leído. Solo una plantilla cambia el correo, y solo aquello que confirmes en su tarea.

Cuando una rutina termina con una publicación o un mensaje, hace todo lo que puede hasta ese paso y muestra el borrador, por ejemplo, **Publicaría en X:**. Después de una ejecución real, lo recibes como una tarea para aprobarlo; una ejecución de prueba solo lo muestra.

El nombre indica de qué trata y adónde va. **De tu rutina**, debajo del nombre, abre la rutina. El botón indica el paso, como **Preparar publicación**: lo deja listo, pero no publica nada. Lo publicas desde el resultado y, si The Machine no puede publicarlo por ti, el botón del resultado abre la página donde puedes hacerlo.

La tarea se crea en el ámbito de la cuenta desde la que se enviará, como Trabajo para la cuenta de X de tu empresa, así que nunca te pedirá que la muevas.

Una ejecución puede seguir tus [habilidades](skills.md) activadas, seleccionadas según lo que haga la rutina: solo se leen completas las que encajan. El resultado las indica debajo de **Usadas:**. Una habilidad nunca hace que una rutina envíe o cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias que haya. Los resultados largos se pliegan en una vista previa breve. **Mostrar más**, o tocar el resultado, lo abre.

Cada ejecución conoce el último resultado, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir una receta para la parte de lectura que siempre es igual, como qué correos o cambios de GitHub tiene que revisar. En las siguientes ejecuciones, primero los lee con código sencillo; luego la IA selecciona lo importante y lo redacta usando menos tokens. La receta solo lee; si deja de funcionar, la ejecución vuelve a leer por su cuenta y la corrige. Aparece debajo de **Avanzado: pasos de script**, en el menú ⋯.

## Días sin conexión

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo hace la más reciente, una vez. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan cuando queda poco uso en tu plan de IA, como todo el trabajo en segundo plano. **Ejecutar ahora** la ejecuta en el momento; el resultado aparece en la tarjeta cuando esté listo.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace; la frecuencia y los resultados anteriores se mantienen. **Cambiar cuándo** permite indicar otra frecuencia con tus propias palabras, como «cada día laborable a las 8». Ambas opciones tienen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las palabras nuevas y muestra el resultado allí. La rutina se mantiene como estaba hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en su tarjeta. Las rutinas en pausa esperan debajo de tus rutinas, en **En pausa**, y las ejecuciones que no se hicieron mientras estaba en pausa no se recuperan después. **Detener** elimina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las que están en pausa. Detén una para añadir otra.

Si usas **Pedir cambios** en una tarea de la rutina o escribes en su chat, y tu nota se aplica a todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrece **Cambiar también la rutina**, tanto en la tarea como en el chat, debajo de la respuesta. Muestra qué cambiaría en las palabras de la rutina, y la rutina solo cambia cuando tocas **Cambiarla**. **Dejarla así** la mantiene como está. Si solo quieres corregir ese borrador, no aparece ninguna opción.

## Avanzado: pasos de script

No necesitas un script: explica con tus propias palabras lo que debe hacer una rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes hacer que una rutina ejecute tus propios comandos en tu Machine: en el menú ⋯, selecciona **Avanzado: pasos de script**. **Editar** solo los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando, en su carpeta (tu carpeta personal si no se indica ninguna), durante el número de segundos indicado como máximo. Lo que imprima se pasa a la ejecución para que trabaje con ello. Si no hay texto, lo que imprima será el resultado.

**Comprobación** recibe el resultado como entrada al final de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y el mensaje de la comprobación. Si falla un comando de Consultar datos, se muestra de la misma manera.

Cada comando ocupa una línea y se ejecuta sin shell: no se pueden usar tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Las ejecuciones de prueba y las de **Pruébalo** también ejecutan Consultar datos y lo indican; aun así, no envían ni guardan nada. Una rutina nunca envía nada, así que los pasos de script solo deben leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee (nunca los cambia) y ofrece los que encajan como rutinas en **Sugerido**. Cada uno se ha ejecutado una vez, así que puedes ver un resultado real.

Conserva las correcciones que hayas hecho al trabajo y excluye lo que haya enviado o publicado. Si un trabajo ejecutaba un script o leía lo que había recopilado otro trabajo con un script, lo añade como Consultar datos. **Añadir** lo convierte en una rutina y **No, gracias** hace que no vuelva a preguntar por ese trabajo. Si un trabajo te recordaba que hicieras algo, aparece como una sugerencia de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes modificarla como cualquier rutina con **Editar** y **Cambiar cuándo**, en su menú ⋯. **Ejecutar de nuevo** la ejecuta ahora con las palabras que tiene, para ver resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y su nuevo resultado sustituye al anterior.

Puede haber como máximo tres sugerencias a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo se desactiva si tocas **Desactivar**; puedes volver a activarlo en OpenClaw. **Mantener** deja los dos en marcha.

## A partir de lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las ofrece como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca lo siguiente:

- la misma petición, tres veces seguidas o más, como «resume los tickets de asistencia abiertos» todos los lunes;
- un correo que envías con cierta frecuencia, como un informe semanal a tu equipo;
- newsletters y correos de novedades que llegan todas las semanas;
- un canal de Slack muy activo en el que otras personas escriben todas las semanas;
- correos que reenvías uno a uno a la misma persona, como los del colegio y las actividades extraescolares que reenvías a tu pareja: un resumen semanal le evitaría tener que reenviarlos;
- la misma petición que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia indica qué ha detectado, como «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas», y se ha ejecutado una vez para que puedas ver un resultado real. Piensa en un resumen del equipo, una preparación breve para una llamada semanal, un resumen de asistencia o desarrollo, un seguimiento de tus cifras o un resumen de los newsletters que recibes.

Solo sugiere cosas específicas para ti y que claramente te resulten útiles: un resumen de noticias solo sobre tus propios newsletters, nunca uno genérico. Si nada encaja, no habrá ninguna sugerencia.

Busca como máximo una vez al día y ofrece como máximo una sugerencia nueva a la semana, sin enviar notificaciones. Si eliges **No, gracias**, esa sugerencia no volverá a aparecer. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo permanece en tu Machine. Si completas una tarea con cierta frecuencia, aparecerá como sugerencia de tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que tienes que hacer algo. Una rutina es una tarea que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades se han quedado paradas».

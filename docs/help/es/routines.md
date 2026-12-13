---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta, con cierta frecuencia, como un resumen de tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 536b45578efd6bea
---
## Crear una

Abre **Rutinas** en la barra lateral y di en una línea qué debe hacer y cuándo: «cada lunes a las 9, resume mis oportunidades abiertas» o «cada mañana entre semana, enumera los correos a los que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecutará a las 8:00. La hora se basa en el reloj de tu Machine. La primera vez que se ejecuta, se le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de guardarla. No se envía ni se guarda nada. Después, **Añadir** la mantiene en marcha con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la elimina.

## Plantillas

En **Plantillas**, al final de Rutinas, **Añadir** activa una rutina lista para usar. Se ejecuta una vez enseguida y, después, cada mañana a las 7:30 (Limpieza de spam cada hora, Hallazgos de segunda mano cada 3 horas, Atar cabos y Descubrimientos una vez a la semana, Suscripciones y pruebas una vez al mes). Su tarjeta muestra las instrucciones, como en cualquier rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Cuando recibes muchos newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea sobre tus tareas con la cantidad que has recibido y lo que haría la rutina, junto con **Activar** y **No, gracias**.

Limpieza de spam se ofrece del mismo modo cuando has movido a spam 5 o más correos a mano en una semana. **Activar** la añade, igual que **Añadir** en este caso. Si eliges **No, gracias**, no volverá a ofrecerse. Tampoco se volverá a ofrecer una plantilla que ya habías tenido.

**Limpieza de newsletters** crea una tarea por área (trabajo y personal) con los newsletters del último día. Cada uno incluye las opciones **Mantener** o **Darse de baja**. Para darse de baja, usa el enlace de baja con un clic de la lista o, si está activado el envío, el correo de baja enviado desde tu dirección. Si no, The Machine se da de baja desde la página de la lista en su propio navegador. Si la página requiere iniciar sesión, resolver un captcha o elegir opciones, tendrás que hacerlo tú: la fila indica el motivo y muestra **Abrir página de baja**.

Si solo quieres evitar que una lista genere tareas y seguir recibiendo sus correos, escribe «Nada de esta lista necesita una tarea» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos recibidos a través de una dirección de grupo, como Google Group, se muestran con el nombre de quien los ha escrito. Además, nunca hacen que se te dé de baja del grupo. Si el remitente no tiene su propio enlace de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con los correos de remitentes desconocidos que parecen spam. Cada uno incluye las opciones **Spam** o **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina lo comprueba cada hora, así que normalmente el spam ya estará ahí cuando lo revises. El spam nuevo se añade a la misma tarea mientras siga abierta.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** incluye un enlace para marcarlo en Gmail y The Machine recuerda que el remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Un remitente es desconocido si nunca le has escrito. Un «Re:» solo cuenta como conversación en un hilo en el que hayas escrito. Los correos recibidos a través de una dirección de grupo, como Google Group, se cuentan con el nombre de quien los ha escrito, nunca con el del grupo.

No se te volverá a preguntar por un remitente al que hayas marcado como **No es spam** en ese buzón. Si un remitente que marcaste como spam, en la tarea o en tu buzón, vuelve a enviar un correo a ese buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** mueve únicamente ese correo, nunca el resto de la conversación. Los correos recibidos a través de un grupo o una lista de correo se revisan de nuevo cada vez. Los correos que hayas movido a spam también ayudan a la rutina a detectar otros parecidos.

Nada cambia hasta que confirmes la acción en la tarea o digas que sí en [Hablar](talk-live.md). Toca el remitente para leer el correo primero: seguirá como no leído y no cambiará nada. Puedes leer un newsletter mientras se cargan sus imágenes. Desde Limpieza de spam, las imágenes externas no se cargan, así que el remitente no puede saber que lo has abierto.

No se te volverá a preguntar por los remitentes que ya hayas decidido. Si un día no recibes newsletters o spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido qué hacer con todos los remitentes, la tarea indica que ha terminado y muestra **Marcar como hecha**.

**Resumen diario** selecciona, una vez al día y en una sola tarea, los pocos artículos de newsletters que merecen tu atención. Cada uno explica en una línea por qué te interesa. Tócalo para leer el correo o usa **Abrir en tu correo**. Solo incluye newsletters, nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja, y tampoco incluye nada que ya hayas leído. Si no encuentra nada destacable, no crea ninguna tarea.

La rutina aprende qué te interesa según lo que abres, destacas o archivas sin leer, y según lo que indiques con **Más como esto** y **Menos como esto** en cada selección. Los temas que tiene en cuenta aparecen en la tarjeta de la rutina, bajo **Más de** y **Menos de**. Elimina un tema con × o añade uno propio. Los temas con línea discontinua los ha aprendido la rutina. Un resumen nuevo sustituye al que está abierto y nunca envía una notificación.

Solo lee el remitente, el asunto y el principio de cada newsletter nuevo, y hace a tu IA una pregunta breve sobre ellos, con un límite diario para que el coste sea bajo. **Cambiar cuándo** permite cambiar la hora. Cuando cambias las instrucciones, funciona como cualquier otra rutina, con tus instrucciones.

**Cumpleaños** crea una tarea por cada persona cercana que cumple años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Incluye un saludo breve preparado en el lugar donde sueles hablar con esa persona, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando lo envías tú. Si nadie cumple años, no se crea ninguna tarea.

Los cumpleaños se consultan en tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), tus contactos de Google en una Machine alojada por ti y un campo de fecha llamado Birthday en una persona de Graph. Si todavía no hay cumpleaños en ninguno de esos sitios, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños está activado, una tarea ofrece leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine la abre en su navegador, se desplaza hasta que se hayan cargado todos los meses y lee el nombre y el cumpleaños de cada amistad. Indica cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellido. Si hay más de una persona con el mismo nombre, se omite y se incluye en la lista.

Solo **Guardar** los añade, en la página de cada persona: el cumpleaños y, si aún no tiene foto, su foto de perfil de Facebook. Los cumpleaños y las fotos que añadas ahí se conservan, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta: para hacerlo, toca **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión allí. Cuando hayas iniciado sesión, la rutina leerá la página por su cuenta. The Machine nunca inicia sesión por ti.

También se cuenta a las amistades que no están en tu Graph, junto con algunos nombres. **Añadir … como contactos personales** las añade todas a la vez, también después de Guardar: cada una con su nombre y cumpleaños, y nunca se comparte con un Fleet de trabajo. Se omiten los nombres que ya tenga alguien de tu Graph y los de personas que hayas eliminado definitivamente. Los recordatorios de cumpleaños siguen apareciendo solo para las personas a las que escribes.

**Deshacer** en la tarea elimina exactamente a esas personas, también después de **Importar de nuevo**.

**Suscripciones y pruebas** revisa tus recibos, facturas y avisos de renovación una vez al mes, y reúne tus suscripciones en una tarea: cuánto cuesta cada una, cuándo se cobrará de nuevo y si está a punto de terminar una prueba o de subir el precio. Solo se muestran las que identifica con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por una suscripción que mantengas, a menos que cambie su precio. **Cancelar** muestra la página para cancelarla o un borrador para pedir la cancelación, que solo se envía cuando lo haces tú. Entre una revisión y otra, comprueba cada día si hay una prueba o renovación que vaya a cobrarse en los próximos 7 días y, si la hay, crea una tarea.

Para que se encargue de hacerlo en la página del servicio, por ejemplo, pasar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo ahí, das tu visto bueno: The Machine lo hace en su navegador y cualquier acción que vaya más allá de lo que has pedido espera a que la confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, pero solo cuando hay un motivo concreto. En la tarjeta, elige a las personas de una lista breve de contactos con los que escribes por tu cuenta y en ambos sentidos desde hace meses. También puedes tocar **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Pulsa Intro para añadir el primer resultado y Esc para cerrar. Los contactos de trabajo y compañeros no aparecen. Para eliminar a alguien, toca ×.

Solo recibirás un recordatorio cuando lleves mucho más tiempo de lo habitual sin hablar con esa persona y haya algo concreto que decir: novedades que haya compartido, también las del resumen de su página, una promesa pendiente o un mensaje al que nunca respondiste.

Si las novedades tienen una fecha futura, como una mudanza el mes que viene, se vuelven a revisar justo después de esa fecha, junto con sus mensajes más recientes. Se crea una tarea con el motivo y un mensaje breve, preparado en el lugar donde sueles hablar con esa persona y en su idioma. Solo se envía cuando lo haces tú. Si no hay nada que decir, no se crea ninguna tarea.

Envía como máximo dos recordatorios a la semana, uno por persona al mes, y ninguno a alguien con quien hayas hablado hace poco. Si marcas un recordatorio como **No hace falta**, esperarás más tiempo antes de recibir otro para esa persona, y cada vez se esperará aún más.

Nunca envía notificaciones y se mantiene en el área Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en contenido de trabajo (lo que ha llegado a tus cuentas de trabajo, o una promesa o un dato sobre el trabajo) y, si tienes una conversación fuera del trabajo con esa persona, el borrador se prepara allí.

**Hallazgos de segunda mano** vigila las búsquedas en sitios de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Busca lo que quieras en el sitio con los filtros que prefieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que tendrás que añadirla de nuevo para la siguiente.

Cada 3 horas, abre la búsqueda en el navegador propio de The Machine y busca anuncios que aún no haya visto. Primero comprueba el precio, la distancia y las palabras que hayas excluido, con código sencillo.

Abre cada anuncio nuevo que cumpla los filtros y tu IA evalúa su estado a partir de la foto y la descripción, y al vendedor según sus reseñas, valoración y antigüedad de la cuenta. Los anuncios interesantes aparecen en una sola tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca uno para abrir el anuncio en el navegador de The Machine.

Mientras la tarea esté abierta, los nuevos hallazgos se añaden al principio, aumenta el recuento y vuelves a recibir una notificación, porque las buenas ofertas duran poco. Cuando la marques como hecha, el siguiente hallazgo iniciará una tarea nueva. Si una búsqueda no encuentra nada interesante, no cambia nada.

La rutina limita las consultas para ser respetuosa y mantener un coste bajo: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA y una foto. En la primera ejecución comprueba unos cuantos de los anuncios más recientes y considera vistos los demás, así que las siguientes solo muestran novedades.

Si el sitio te pide iniciar sesión, te muestra una prueba para detectar robots o impide la lectura, una tarea te lo indica y ofrece **Abrir** para verlo en el navegador de The Machine. Inicia sesión o resuelve la prueba allí. En la siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve pruebas por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite añadir una dirección o filtros nuevos; **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee en tu correo las confirmaciones de compra de tiendas online y detecta qué compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que toca reponer un producto, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y la misma cantidad, si The Machine puede confirmar que coinciden. Si no puede, abre la página del producto. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo producto con cierta regularidad, así que no crea tareas por compras puntuales ni por intervalos poco habituales. De momento, solo lee las tiendas que funcionan con Shopify. En cada ejecución, tu IA lee los correos nuevos de pedidos de esas tiendas con una sola pregunta breve. Estas tareas nunca envían notificaciones y un nuevo pedido del producto cierra la tarea abierta.

**Atar cabos** compara tus conversaciones recientes una vez a la semana para buscar temas de trabajo que solo aparecen al reunir conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otra conversación tiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una incluye los mensajes relacionados y un borrador o un plan listo. Nunca mezcla el trabajo y el área Personal. Si la relación entre los mensajes es débil, la fecha ya ha pasado o una tarea ya cubre el tema, no crea ninguna. Tampoco vuelve a relacionar conversaciones que ya haya reunido una vez. Si no encuentra nada claro en una semana, muestra **Nada nuevo**.

Lee cada conversación una vez y solo vuelve a hacerlo cuando llega un mensaje nuevo, así que cada semana tu IA recibe unas pocas preguntas breves. **Ejecutar ahora** la inicia enseguida. **Pruébalo**, en **Editar**, muestra lo que crearía sin llegar a crear tareas.

**Descubrimientos** busca en la web una vez a la semana cosas que podrían cambiar lo que haces: una subvención o un plazo que encaje con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Se basa en tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y los temas de tu resumen. Es habitual que no encuentre nada, en cuyo caso no crea ninguna tarea.

Revisa por separado el área de trabajo y el área Personal. Cada hallazgo aparece allí como una tarea discreta, con una breve explicación y enlaces a las fuentes. Nunca busca lo mismo dos veces en una semana ni te muestra dos veces la misma página. Si marcas un hallazgo como **No hace falta** e indicas un motivo, la rutina lo tiene en cuenta. Si hay dos hallazgos sobre un mismo tema, deja de buscarlo. **Hazlo** en un hallazgo solo lee y prepara un borrador: registrarte o enviar algo espera a que des tu visto bueno.

Las búsquedas solo envían palabras corrientes en inglés, palabras de los temas de tu resumen y este año o el siguiente, como «small software firm innovation grant». Se omiten todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Cambiar las instrucciones influye en lo que busca, pero la rutina sigue usando su propio código, que nunca cambia lo que se puede enviar en una búsqueda.

Las búsquedas se hacen con el buscador web que ya tenga tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras una rutina de plantilla conserve las instrucciones de la plantilla, se ejecuta con su propio código, sin usar tu plan de IA (Limpieza de spam primero enumera con código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA cuando encuentra alguno; Mantenerse en contacto solo pregunta por una o dos de las personas que ha seleccionado). Si le cambias el nombre, esto no cambia. Cuando cambias las instrucciones, funciona como cualquier otra rutina, con tus instrucciones.

Limpieza de newsletters y Limpieza de spam siguen terminando en la misma tarea, con una opción para cada correo. Si editas Cumpleaños, obtienes el resultado y, como máximo, un borrador, no una tarea por persona. **Volver a la plantilla**, en **Editar**, restaura las instrucciones originales.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y publica el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían, responden, publican ni cambian nada. Abren páginas que han encontrado en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos. Nunca abren una dirección inventada para incluir en ella lo que han leído. Solo una plantilla puede cambiar el correo, y únicamente lo que confirmes en su tarea.

Si una rutina termina con una publicación o un mensaje, hace todo lo necesario hasta ese paso y muestra el borrador, por ejemplo, **Publicaría en X:**. Después de una ejecución real, aparece como tarea para que la apruebes. Una ejecución de prueba solo muestra el resultado.

El nombre indica de qué trata y adónde va. **Desde tu rutina**, debajo del nombre, abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara el contenido, pero no publica nada. Publicas desde el resultado y, si The Machine no puede publicar por ti, el botón abre la página para que lo hagas tú.

La tarea aparece en el área de la cuenta desde la que se enviará, como Trabajo si se trata de la cuenta de X de tu empresa. Así nunca te pide que la muevas.

Una rutina puede seguir tus [habilidades](skills.md) activadas, según lo que haga: solo lee por completo las que sean pertinentes. El resultado las indica bajo **Usadas:**. Una habilidad nunca hace que una rutina envíe o cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Los resultados largos se contraen y muestran una vista previa breve. **Mostrar más** o tocar el resultado lo abre.

Cada ejecución recuerda el último resultado, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución correcta, tu Machine puede escribir una receta para leer lo mismo cada vez, por ejemplo, qué correos o cambios de GitHub revisar. En las siguientes ejecuciones, primero lo lee con código sencillo. Después, la IA elige lo importante y lo redacta, con menos tokens. Una receta solo lee. Si deja de funcionar, la rutina vuelve a leer por su cuenta y la corrige. Aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin ejecutar

Si tu Machine estaba apagada u ocupada, no acumula las ejecuciones pendientes: solo ejecuta la más reciente, una vez. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan cuando queda poco uso en tu plan de IA, como el resto del trabajo en segundo plano. **Ejecutar ahora** la inicia enseguida, antes de las ejecuciones programadas. Cuando esté lista, el resultado aparecerá en la tarjeta. Si una ejecución se queda atascada o no puede iniciarse ese día, aparece como fallida y se vuelve a intentar en la siguiente.

## Cambiarla o detenerla

Estas opciones están en el menú ⋯ de la rutina. **Editar** permite cambiar el nombre y lo que hace, pero conserva cuándo se ejecuta y los resultados anteriores. **Cambiar cuándo** permite indicar otra frecuencia con tus propias palabras, como «cada día entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas instrucciones y muestra el resultado allí. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas pausadas aparecen bajo **En pausa**, debajo de tus rutinas. Las ejecuciones que se pierdan mientras estén pausadas no se recuperan después. **Detener** termina una rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las pausadas. Detén una para añadir otra.

Si usas **Pedir cambios** en una tarea de la rutina o escribes en su chat y la indicación debe aplicarse a todas las ejecuciones, como «no uses emojis nunca», la tarea te ofrece **Cambiar también la rutina**, tanto en la tarea como en el chat, debajo de la respuesta. Muestra qué cambiaría en las instrucciones de la rutina y solo las cambia cuando tocas **Cambiarla**. **Dejarla así** no las cambia. Si solo quieres corregir ese borrador, no se ofrece esta opción.

## Avanzado: pasos de script

No necesitas scripts: explica con tus propias palabras lo que debe hacer una rutina y tu Machine se encarga del resto.

Si tienes experiencia, una rutina también puede ejecutar tus propios comandos en tu Machine. Elige **Avanzado: pasos de script** en el menú ⋯. **Editar** solo los muestra cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando, en su carpeta (tu carpeta de usuario si no se indica ninguna), durante el número de segundos especificado como máximo. El resultado del comando se pasa a la ejecución para que trabaje con él. Si no hay instrucciones, ese resultado será el resultado de la rutina.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** y lo que haya indicado la comprobación. Si falla el comando de Consultar datos, se muestra lo mismo.

Los comandos deben ir en una sola línea y se ejecutan sin shell: no se admiten tuberías ni variables. Los pasos de script son tuyos y solo se configuran en tu panel. Tanto una ejecución de prueba como **Pruébalo** ejecutan también Consultar datos y lo indican, pero no envían ni guardan nada. Una rutina nunca envía nada, así que los pasos de script solo deben leer.

## Desde tus trabajos de OpenClaw

Si antes creaste tareas programadas en OpenClaw, tu Machine las lee, pero nunca las cambia, y te propone como rutinas las que encajan, en **Sugerido**. Cada una se ha ejecutado una vez para que veas un resultado real.

Conserva las correcciones que hayas hecho a la tarea y omite lo que haya enviado o publicado. Si una tarea ejecutaba un script o leía lo que había recopilado una tarea de script, lo incluye como Consultar datos. **Añadir** la convierte en rutina; **No, gracias** hace que no vuelva a preguntarte por esa tarea. Si una tarea te recordaba que hicieras algo, aparece en Tareas como una sugerencia de tarea periódica.

Antes de añadir una sugerencia, puedes cambiarla desde **Editar** y **Cambiar cuándo**, en su menú ⋯, igual que cualquier rutina. **Ejecutar de nuevo** la inicia con las instrucciones actuales para ver resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el resultado nuevo sustituye al anterior.

Puede haber como máximo tres sugerencias pendientes a la vez. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo lo desactiva si tocas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja ambas tareas en marcha.

## A partir de lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y te las propone como rutinas en **Sugerido**, aunque no uses OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de soporte abiertos» todos los lunes;
- un correo que envías periódicamente, como un informe semanal a tu equipo;
- newsletters y correos de novedades que llegan cada semana;
- un canal de Slack activo en el que otras personas escriben cada semana;
- correos que reenvías uno por uno a la misma persona, como correos del colegio y de actividades extraescolares a tu pareja: un resumen semanal le ahorra los reenvíos;
- la misma solicitud que respondes periódicamente, como una aprobación mensual para la misma persona.

Cada sugerencia explica qué ha detectado, por ejemplo, «Se ha pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas», y se ejecuta una vez para que veas un resultado real. Piensa en un resumen del equipo, un informe breve antes de una llamada semanal, un resumen de soporte o desarrollo, un seguimiento de tus cifras o un resumen de los newsletters que recibes.

Solo sugiere tareas que sean específicas para ti y claramente útiles: un resumen de noticias solo incluye tus propios newsletters, nunca uno genérico. Si no encuentra nada adecuado, no hace ninguna sugerencia.

Busca como máximo una vez al día y presenta como máximo una sugerencia nueva a la semana, sin enviar notificaciones. **No, gracias** hace que esa sugerencia no vuelva a aparecer. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, así que Trabajo y Personal no se mezclan. Todo se queda en tu Machine. Si cierras una tarea periódicamente, se te ofrece como tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que tienes que hacer algo. Una rutina es una tarea que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «cada viernes, dime qué oportunidades llevan tiempo sin moverse».

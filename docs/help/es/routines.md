---
title: Rutinas
area: cards
summary: Tareas que tu Machine hace por su cuenta con cierta frecuencia, como resumir tus oportunidades abiertas cada lunes. Solo lee.
covers: tab:routines
code: routines.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 91889b84628bdffb
---
## Crea una rutina

Abre **Rutinas** en la barra lateral y di en una línea qué debe hacer y cuándo: «todos los lunes a las 9, resume mis oportunidades abiertas» o «todas las mañanas entre semana, haz una lista de los correos que aún tengo que responder». Después, pulsa **Añadir**.

Si no indicas una hora, se ejecuta a las 8:00. La hora depende del reloj de tu Machine. La primera vez que se ejecuta, se le asigna un nombre corto.

Al pulsar **Añadir**, primero se hace una prueba para que veas el resultado antes de conservarla. No se envía ni se guarda nada. Después, **Añadir** la deja activa con la frecuencia indicada, **Cambiar** prueba otras palabras o un nombre nuevo y **Cancelar** la descarta.

## Cuando ocurre algo

Una rutina también puede ejecutarse cuando llega un mensaje. Empieza con «cada vez que», indica qué ocurre, añade una coma y di qué debe hacer: «cada vez que un cliente informe de un error, busca informes existentes en GitHub y prepara un seguimiento». Añade una condición con «solo si»: «cada vez que llegue una factura, solo si supera los 1.000, añádela a mi hoja».

La prueba se llama **Probar con el historial**: muestra qué mensajes de los últimos 14 días la habrían activado, pero no ejecuta nada. Si recibes muchos mensajes, comprueba los últimos cientos y te indica hasta qué fecha ha llegado. Si tus mensajes empiezan más tarde, como ocurre con un buzón conectado recientemente, te indica desde cuándo hay mensajes. Al pulsar **Probar con el historial** en la tarjeta, se vuelve a hacer la prueba. La tarjeta muestra **Cuándo** y lo que ocurre, en lugar de una frecuencia.

Al pulsar **Pruébala con el más reciente.**, la rutina se ejecuta de verdad con el mensaje más reciente que haya encontrado y muestra el resultado, lo que ha leído y lo que ha dejado fuera. No envía ni guarda nada. **Pruébalo con el siguiente** usa otro mensaje.

Para ejecutar una habilidad de esta forma, elige **Ejecutar cuando…** en la habilidad, en Aprendizaje > Habilidades. La tarjeta indica el nombre de la habilidad.

La rutina revisa el correo y los chats, salvo que indiques un servicio («en Slack», «por correo») o reuniones («una invitación a una reunión»). Indica una dirección o un dominio («cualquiera de acme.com») para que revise solo esos mensajes. Indica una empresa, Trabajo o Personal para limitarla a esa área.

Solo revisa los mensajes que lleguen después de añadir la rutina o reanudarla. Nunca se ejecuta con el historial importado, lo primero que llega al conectar una cuenta nueva, tus propios mensajes ni nada que haya creado The Machine, como el borrador de una rutina.

Cada ejecución se mantiene en el área de los mensajes que la activaron: solo lee los mensajes de esa área y usa lo que The Machine haya aprendido allí. Sus borradores quedan en una tarea para que los revises, como los de cualquier rutina.

Primero se hacen comprobaciones sencillas: el tipo de mensaje, quién lo ha enviado y su área. Solo si tus indicaciones requieren interpretar el mensaje, como «informa de un error», un modelo pequeño de IA lee los mensajes nuevos por lotes y con un límite diario para reducir el coste.

Los mensajes de una conversación activan una sola ejecución, y una conversación que ya haya activado una no vuelve a activarla durante 12 horas. Un mensaje directo de Slack cuenta como una conversación; en un canal, cada hilo cuenta como una conversación. Una respuesta nueva del cliente en una conversación de Intercom cuenta como un mensaje nuevo, y el modelo pequeño la lee. Si una ejecución sigue en espera, incorpora los mensajes nuevos.

La tarjeta indica cuántas ejecuciones puede iniciar al día: hasta 50, salvo que elijas otro número. En **Cambiar cuándo** puedes elegir Ejecuciones al día: 20, 50, 100 o Sin límite. Cuando se agotan las ejecuciones del día, la tarjeta indica En pausa por hoy y cuenta los mensajes que ha dejado fuera. Al aumentar el límite, vuelve a ejecutarse de inmediato.

Aunque elijas Sin límite, siguen aplicándose el límite diario de mensajes que puede revisar el modelo pequeño y tu presupuesto de uso. También se aplica el presupuesto de uso diario de cada rutina: cuando se agota, la rutina queda en pausa hasta mañana.

**Cambiar cuándo** cambia entre una frecuencia y las indicaciones «cada vez que...». **Pausar** detiene la revisión. Al pulsar **Reanudar**, la rutina empieza con los mensajes que lleguen a partir de ese momento.

## Plantillas

En la parte inferior de Rutinas, **Añadir** activa una rutina prediseñada desde **Plantillas**. Se ejecuta una vez de inmediato y, después, cada mañana a las 7:30 (Limpieza de spam, cada hora; Hallazgos de segunda mano, cada 3 horas; Atar cabos, ¿Qué cambió? y Descubrimientos, una vez a la semana; Suscripciones y pruebas, una vez al mes). Su tarjeta muestra las indicaciones, como la de cualquier rutina, y **Editar** permite cambiarlas o cambiar el nombre.

Si llega mucho correo de newsletters y Limpieza de newsletters está desactivada (25 o más en una semana, de al menos 5 remitentes), aparece una línea encima de tus tareas que indica cuántos han llegado y qué haría la rutina, con las opciones **Activar** y **No, gracias**.

Limpieza de spam se ofrece de la misma forma cuando has movido a mano 5 o más correos a spam en una semana. **Activar** la añade como lo hace **Añadir** aquí. Si eliges **No, gracias**, no volverá a ofrecerse. Tampoco se vuelve a ofrecer una plantilla que ya tuvieras.

**Limpieza de newsletters** crea una tarea por área (Trabajo y Personal) con las newsletters del día anterior. Cada una tiene las opciones **Mantener** y **Darse de baja**. Para darte de baja, se usa el enlace de un solo clic de la lista o se envía un correo desde tu dirección, si el envío está activado. Si no, The Machine se da de baja en la página de la lista con su propio navegador. Si hace falta iniciar sesión, superar un captcha o elegir opciones, tendrás que hacerlo tú. La fila indica el motivo y muestra **Abrir página de baja**.

Si solo quieres que una lista no genere tareas y seguir recibiendo sus correos, di «No hace falta crear tareas para nada de esta lista» en el chat de uno de ellos.

Se excluyen los recibos, los pedidos y los avisos de pago. Los correos que llegan a través de una dirección de grupo, como un grupo de Google, aparecen bajo el nombre de quien los ha escrito y nunca te dan de baja del grupo. Si el remitente no tiene su propia opción para darse de baja, la fila muestra **Darse de baja a mano**.

**Limpieza de spam** crea una tarea por área con correos de remitentes desconocidos que parecen spam. Cada uno tiene las opciones **Spam** y **No es spam**. Outlook mueve el spam a Correo no deseado y Gmail lo marca como spam. La rutina comprueba cada hora, así que normalmente el spam ya está ahí cuando lo revisas. Mientras la tarea siga abierta, el spam nuevo se añade a ella.

Si Gmail está conectado en modo de solo lectura, como en una Machine alojada, no se pueden mover correos a spam. En ese caso, **Spam** muestra un enlace para marcarlo en Gmail y The Machine recuerda que el remitente es spam. Si no hay ninguna cuenta de correo conectada, la plantilla muestra **Conectar correo** en lugar de **Añadir**.

Se considera desconocido a alguien a quien nunca has escrito. Un «Re:» solo cuenta como conversación si se trata de un hilo en el que has escrito. Los correos que llegan a través de una dirección de grupo, como un grupo de Google, se cuentan bajo el nombre de quien los ha escrito, nunca bajo el del grupo.

No se te vuelve a preguntar por un remitente al que hayas marcado como **No es spam** en ese buzón. Si vuelve a llegar a ese buzón un mensaje de un remitente al que marcaste como spam, en la tarea o en tu buzón, aparecerá en la siguiente tarea como **Marcado como spam antes**, con **Spam** ya seleccionado. Solo tienes que confirmarlo con un toque.

**Spam** mueve únicamente ese correo, nunca el resto de la conversación. Los correos que llegan a través de un grupo o una lista de distribución se revisan desde cero cada vez. Los correos que hayas movido a spam también ayudan a detectar otros parecidos.

No cambia nada hasta que lo confirmes en la tarea o respondas que sí en [Hablar](talk-live.md). Toca el remitente para leer primero el correo: seguirá como no leído y no cambiará nada. Puedes leer una newsletter mientras se cargan sus imágenes. Desde Limpieza de spam, las imágenes de la web no se cargan, así que el remitente no puede saber que la has abierto.

No se te vuelve a preguntar por los remitentes sobre los que ya hayas decidido. Si un día no llegan newsletters ni spam, no se crea ninguna tarea. Estas tareas nunca envían notificaciones.

Cuando hayas decidido sobre todos los remitentes, la tarea indica que ha terminado y muestra **Marcar como hecho**.

**Resumen diario** elige, una vez al día y en una sola tarea, las pocas noticias de tus newsletters que merecen tu tiempo. Cada una incluye una línea que explica por qué te interesa. Tócala para leer el correo o usa **Abrir en tu correo**. Solo se incluyen newsletters, nunca correos de personas, recibos ni remitentes de los que te hayas dado de baja. Tampoco se incluyen correos que ya hayas leído. Si nada destaca, no se crea ninguna tarea.

La rutina aprende qué te interesa a partir de lo que abres, marcas con una estrella o archivas sin leer, y de las opciones **Más como esto** y **Menos como esto** de cada noticia seleccionada. Los temas que elige aparecen en la tarjeta de la rutina, bajo **Más de** y **Menos de**. Quita un tema con × o añade uno. Los temas discontinuos los ha aprendido la rutina por su cuenta. Un resumen nuevo sustituye al que esté abierto. Nunca envía notificaciones.

Solo lee el remitente, el asunto y el inicio de cada newsletter nueva, y hace a tu IA una pregunta breve sobre ellas, con un límite diario para reducir el coste. **Cambiar cuándo** permite ajustar la hora. Si cambias las indicaciones, se ejecuta como cualquier rutina según lo que le hayas indicado.

**Cumpleaños** crea una tarea por cada persona cercana que cumpla años hoy: personas a las que escribes tú, como amistades, familiares y contactos habituales. Para cada una prepara un saludo breve en el lugar donde sueles hablar con ella, como su chat de WhatsApp o el hilo de correo, y en su idioma. Solo se envía cuando lo envías tú. Si nadie cumple años ese día, no se crea ninguna tarea.

Los cumpleaños se obtienen de tus calendarios (los eventos de cumpleaños de Google y el calendario Cumpleaños, que se leen cada mañana aunque no estén sincronizados, y el calendario Cumpleaños de Outlook), de tus contactos de Google en una Machine autohospedada y de un campo de fecha llamado Birthday en una persona de Graph. Si ninguno contiene todavía un cumpleaños, el resultado indica **Aún no hay información sobre cumpleaños** y explica cómo añadirla.

**Importar cumpleaños de Facebook**: cuando Cumpleaños esté activado, una tarea te ofrecerá leer la página de cumpleaños de Facebook. Toca **Importar** y The Machine abrirá la página en su navegador, se desplazará hasta que se hayan cargado todos los meses y leerá el nombre y el cumpleaños de cada amistad. Te mostrará cuántos ha encontrado y quién coincide con personas de tu Graph por nombre y apellidos. Si más de una persona tiene el mismo nombre, se omitirá y aparecerá en la lista.

Solo se guardan al pulsar **Guardar**, en la página de cada persona: su cumpleaños y su foto de perfil de Facebook, si aún no tiene foto. Si añades un cumpleaños o una foto allí, se conservan, y nunca se sustituye una foto que ya tenga. No se escribe nada en Facebook.

No vuelve a leer la página por su cuenta. Para hacerlo, pulsa **Importar de nuevo** en la tarea. El navegador debe tener una sesión iniciada en Facebook. Si no la tiene, toca **Iniciar sesión en Facebook** en la tarea e inicia sesión. Cuando hayas iniciado sesión, la rutina leerá la página por su cuenta. The Machine nunca inicia sesión por ti.

Se cuentan las amistades que no están en tu Graph, junto con algunos nombres. **Añadir … como contactos personales** las añade todas de una vez, también después de guardar: cada una con su nombre y cumpleaños, y sin compartirlas nunca con un Fleet de trabajo. Se omite un nombre que ya tenga alguien de tu Graph o alguien que hayas eliminado de forma permanente. Los recordatorios de cumpleaños solo se reciben para las personas a las que escribes.

La opción **Deshacer** de la tarea elimina exactamente a esas personas, también después de pulsar **Importar de nuevo**.

**Suscripciones y pruebas** revisa una vez al mes los recibos, las facturas y los avisos de renovación, y reúne tus suscripciones en una sola tarea: el coste de cada una, la fecha del próximo cargo y un aviso si termina una prueba o sube el precio. Solo aparecen las que ha podido identificar con seguridad. Si no encuentra ninguna, no se crea ninguna tarea.

Elige **Mantener** o **Cancelar** para cada una. No volverá a preguntarte por las que mantengas, salvo que cambie su precio. Al pulsar **Cancelar**, se muestra la página de cancelación o se prepara un borrador para pedir la cancelación. Solo se envía si lo envías tú. Entre una ejecución y otra, la rutina comprueba cada día si una prueba o renovación va a cobrarse en los próximos 7 días y crea una tarea si es así.

Para cancelar en la propia página, por ejemplo, para cambiar a un plan gratuito, pídelo en el chat de la tarea. Al pedirlo, das tu visto bueno: The Machine lo hace en su navegador y cualquier cosa que vaya más allá de lo que has pedido espera a que la confirmes (consulta [Hazlo](do-it.md)).

**Mantenerse en contacto** te recuerda de vez en cuando que escribas a alguien cercano, solo cuando haya un motivo real. En la tarjeta, elige a quién incluir de una lista breve de personas con las que llevas meses hablando por tu cuenta en ambos sentidos, o toca **Alguien más** para buscar por nombre o dirección a cualquier otra persona de tu Graph. Pulsa Intro para añadir el primer resultado y Esc para cerrar. Ahí no aparecen contactos ni compañeros de trabajo. Para quitar a alguien, pulsa ×.

Solo recibirás un recordatorio cuando haya pasado mucho más tiempo del habitual desde la última conversación y tengas algo concreto que decir: novedades que te hayan contado, también las del resumen de su página, una promesa pendiente o un mensaje que nunca respondiste.

Si una novedad tiene una fecha futura, como una mudanza el mes que viene, se vuelve a revisar justo después de esa fecha con los mensajes más recientes. Se crea una tarea con el motivo y un mensaje breve preparado en el lugar donde sueles hablar con esa persona, en su idioma. Solo se envía cuando lo envías tú. Si no hay nada que decir, no se crea ninguna tarea.

Se envían como máximo dos recordatorios a la semana y uno por persona al mes. No se envían a alguien con quien hayas hablado hace poco. Si pulsas **No hace falta** en un recordatorio, se esperará más tiempo antes de volver a avisarte por esa persona, y cada vez se esperará más.

Nunca envía notificaciones y siempre se mantiene en Personal: nunca se comparte con un Fleet de trabajo, nunca se basa en información de trabajo (lo que ha llegado a tus cuentas de trabajo o una promesa o dato sobre el trabajo) y, si tienes una conversación fuera del trabajo con esa persona, el borrador se prepara ahí.

**Hallazgos de segunda mano** sigue una búsqueda en un sitio de segunda mano, como Marktplaats, Vinted, eBay o Facebook Marketplace. Haz allí una búsqueda con los filtros que quieras, copia la dirección de los resultados y pégala después de pulsar **Añadir**. Si quieres, añade filtros con tus propias palabras, como «menos de 300, a menos de 30 km, sin “para piezas”». Cada búsqueda es una rutina independiente, así que tendrás que volver a añadirla para la siguiente.

Cada 3 horas, la rutina abre la búsqueda en el navegador de The Machine y busca anuncios que no haya visto antes. Primero comprueba el precio, la distancia y las palabras que hayas excluido con código sencillo.

Abre cada anuncio nuevo que cumpla los criterios. Tu IA evalúa el estado a partir de la foto y la descripción, y al vendedor a partir de sus reseñas, valoración y antigüedad de la cuenta. Los anuncios interesantes se reúnen en una tarea, cada uno con su foto, título, precio y una valoración de una línea. Toca uno para abrirlo en el navegador de The Machine.

Mientras la tarea esté abierta, los nuevos hallazgos se añaden arriba, aumenta el recuento y se te vuelve a avisar, porque las buenas ofertas vuelan. Cuando la marques como hecha, el siguiente hallazgo empezará una tarea nueva. Si una ejecución no encuentra nada interesante, no cambia nada.

La rutina está diseñada para ser respetuosa y económica: lee la búsqueda una vez por ejecución, abre como máximo 6 anuncios por ejecución con una pausa entre ellos y comprueba como máximo 40 anuncios al día entre todas tus búsquedas. Cada comprobación consiste en una pregunta breve a tu IA con una foto. En la primera ejecución, comprueba los anuncios más recientes y considera vistos los demás para que las siguientes solo incluyan novedades.

Si el sitio te pide iniciar sesión, muestra una comprobación para robots o impide la lectura, una tarea te lo indica y muestra **Abrir** para verlo en el navegador de The Machine. Inicia sesión o supera la comprobación tú misma allí. La siguiente ejecución volverá a leer la página. The Machine nunca inicia sesión ni resuelve una comprobación por ti, y nunca contacta con vendedores, puja ni compra.

**Cambiar búsqueda** en la tarjeta de la rutina permite usar otra dirección o filtros. **Cambiar cuándo** permite elegir otra frecuencia, como «cada 6 horas».

**Reordenaciones** lee en tu correo las confirmaciones de pedidos de tiendas online y detecta qué compras una y otra vez, como café, comida para mascotas o vitaminas. Cuando cree que pronto vas a necesitar otro, crea una tarea con el producto, la tienda, el último precio y la fecha de la última compra.

**Paga en la tienda** abre [la página de pago de la tienda](shop.md) con el mismo producto y la misma cantidad, si The Machine puede confirmar que se trata del producto correcto. Si no puede, abre la página del producto. Revisa el pedido y paga en la página de la tienda. The Machine nunca compra nada por ti.

Necesita al menos tres pedidos del mismo producto con una frecuencia regular, así que una compra puntual o un intervalo inusual no genera ninguna tarea. Por ahora, lee los pedidos de tiendas que usan Shopify. Tu IA solo lee los nuevos correos de pedidos de esas tiendas, con una pregunta breve por ejecución. Estas tareas nunca envían notificaciones. Si vuelves a pedir el producto, se cierra la tarea abierta.

**Atar cabos** revisa una vez a la semana tus hilos recientes en paralelo para encontrar tareas que solo se detectan al unir conversaciones distintas. Por ejemplo, tres clientes informan del mismo error y otro hilo contiene la solución, o una fecha familiar coincide con una reserva.

Crea como máximo cuatro tareas a la semana. Cada una cita los mensajes relacionados y contiene un borrador o un plan listo. Nunca mezcla Trabajo y Personal. Si la relación entre los mensajes no está clara, la fecha ya ha pasado o una tarea ya cubre el tema, no se crea ninguna tarea. Los hilos que ya haya relacionado una vez no vuelven a relacionarse. Si no encuentra nada claro esa semana, indica **Nada nuevo**.

Lee cada hilo una vez y solo vuelve a leerlo cuando llega un mensaje nuevo, así que cada semana le hace a tu IA unas pocas preguntas breves. **Ejecutar ahora** la inicia de inmediato. **Pruébalo** en **Editar** muestra lo que crearía, sin crear tareas.

**¿Qué cambió?** compara cada semana los mensajes nuevos con los antiguos de tu correo y tus chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom y otros), también entre servicios. Por ejemplo, un mensaje de WhatsApp puede cambiar lo que decía un correo de hace meses. Nunca compara Trabajo con Personal. Todavía no está disponible para todo el mundo: solo aparece en Plantillas en las Machines donde se ha activado.

Una función que hayas lanzado podría responder a la objeción de un comprador, una recomendación podría servir para una necesidad nueva o una decisión que explicaste podría basarse en una suposición que ya no se cumple.

La tarea explica claramente qué ha cambiado y con respecto a qué, por ejemplo: «Acme dice ahora que la exportación ya está disponible; en su correo de marzo decía que faltaba» o «tu mensaje de WhatsApp de marzo». Incluye ambos mensajes y un borrador o una comparación.

No se envía nada automáticamente. Los mensajes para ponerse al día, los aniversarios, las newsletters y las noticias sin cambios no crean tareas. **No hace falta** descarta ese hilo anterior, aunque llegue otra novedad. La rutina revisa una muestra y crea como máximo cuatro tareas por semana, así que puede pasar por alto alguna coincidencia. **Detener** termina las comprobaciones.

**Descubrimientos** busca en la web una vez a la semana cosas que podrían cambiar lo que haces: una subvención o una fecha límite relacionada con tu trabajo, una norma que afecte a un proyecto o una herramienta mejor para un problema de tus tareas. Usa como referencia tus proyectos, las tareas que llevan días abiertas, lo que ha aprendido sobre ti y tus intereses del resumen. Es habitual que no encuentre nada. En ese caso, no se crea ninguna tarea.

Trabajo y Personal se revisan por separado, y cada hallazgo crea una tarea discreta en el área correspondiente, con una explicación breve y enlaces a las fuentes. Nunca busca dos veces lo mismo en una semana ni te muestra dos veces la misma página. Al marcar **No hace falta** y explicar el motivo, ayudas a orientar las búsquedas. Si hay dos hallazgos sobre un mismo tema, deja de buscarlo. **Hazlo** en un hallazgo solo lo lee y prepara un borrador. Registrarte o enviar algo requiere tu visto bueno.

Las búsquedas solo incluyen palabras sencillas en inglés, palabras de los temas de tu resumen y el año actual o el siguiente, como «small software firm innovation grant». Se omiten todas las demás palabras: nombres de personas, empresas, proyectos y lugares, dominios de correo, números y direcciones. Cambiar las indicaciones influye en lo que busca, pero la rutina sigue funcionando con su propio código y esas indicaciones nunca cambian lo que puede enviar en una búsqueda.

Las búsquedas se hacen con el buscador web que ya tiene tu Machine. Cada ejecución tiene un límite de búsquedas y de uso de IA, y se detiene al alcanzarlo.

Mientras la rutina de una plantilla conserve las indicaciones de la plantilla, funciona con su propio código, sin usar tu plan de IA. Por ejemplo, Limpieza de spam primero muestra en código los correos nuevos de remitentes desconocidos y solo hace una pregunta breve a tu IA cuando encuentra alguno. Mantenerse en contacto solo pregunta por una o dos personas seleccionadas. Si cambias las indicaciones, la rutina funciona como cualquier otra, según lo que le hayas indicado.

Limpieza de newsletters y Limpieza de spam siguen terminando en la misma tarea, con una opción por correo. Una rutina Cumpleaños editada muestra su resultado y como máximo un borrador, no una tarea por persona. **Volver a la plantilla**, en **Editar**, restaura las indicaciones de la plantilla.

## Qué hace una rutina

A la hora indicada, tu Machine lee lo que necesita, como tus mensajes, reuniones y Graph, y pone el resultado en la página Rutinas. Cada resultado indica **Para revisar**, **Nada nuevo** (con el motivo) o **No funcionó** (con el motivo). Si una ejecución termina sin resultado, cuenta como fallida, nunca como completada.

Las rutinas solo leen: tus mensajes, páginas web, GitHub y sitios como X en el navegador. No envían mensajes, responden, publican ni cambian nada. Abren páginas que han encontrado en lo que leen o en una búsqueda, direcciones de páginas sencillas y sitios conocidos. Nunca abren una dirección inventada para enviar lo que han leído. Solo las plantillas pueden cambiar el correo, y únicamente lo que confirmes en su tarea.

Cuando una rutina debe terminar publicando o enviando un mensaje, realiza todo lo anterior y muestra el borrador, como **Publicaría en X:**. Después de una ejecución real, aparece como una tarea para que la apruebes. Una prueba solo muestra el borrador.

El nombre indica de qué trata y adónde va. La opción **Desde tu rutina**, debajo del nombre, abre la rutina. El botón indica el paso, como **Preparar publicación**: prepara el contenido, pero no publica nada. Puedes publicarlo desde el resultado. Si The Machine no puede publicarlo por ti, el botón abre la página donde puedes hacerlo.

La tarea empieza en el área de la cuenta desde la que se enviará el mensaje, como Trabajo para la cuenta de X de tu empresa, así que nunca te pide que la cambies de área.

Una ejecución puede seguir tus [habilidades](skills.md) activadas, seleccionadas según lo que haga la rutina. Solo se leen completas las que correspondan. El resultado las indica en **Usadas:**. Una habilidad nunca hace que una rutina envíe ni cambie nada.

Tus rutinas aparecen en **Tus rutinas**, debajo de las sugerencias. Si un resultado es largo, se muestra una vista previa breve. Pulsa **Mostrar más** o toca el resultado para abrirlo.

Cada ejecución conoce el resultado anterior, así que puede indicar qué ha cambiado desde entonces.

Después de una ejecución satisfactoria, tu Machine puede escribir una receta para hacer la parte de lectura que siempre es igual, como decidir qué correos o cambios de GitHub revisar. Las siguientes ejecuciones la usan primero, con código sencillo, y la IA solo elige lo importante y lo redacta. Así se usan menos tokens. La receta solo lee. Si deja de funcionar, la ejecución lo detecta y la corrige por su cuenta. Aparece en **Avanzado: pasos de script**, en el menú ⋯.

## Días sin conexión

Si tu Machine estaba apagada u ocupada, no se acumulan las ejecuciones pendientes: solo se ejecuta una vez la más reciente. Cada fecha se ejecuta una sola vez, incluso después de reiniciar.

Las rutinas se ejecutan de una en una y esperan cuando el uso de tu plan de IA es bajo, como cualquier tarea en segundo plano. **Ejecutar ahora** la inicia de inmediato, antes que las ejecuciones programadas. El resultado aparece en la tarjeta cuando está listo. Si una ejecución se bloquea o no puede empezar ese día, aparece como fallida y se vuelve a intentar en la siguiente.

## Cambiar o detener una rutina

Estas opciones están en el menú ⋯ de la rutina. **Editar** cambia su nombre y lo que hace. La frecuencia y los resultados obtenidos hasta entonces se conservan. **Cambiar cuándo** permite elegir otra frecuencia con tus propias palabras, como «todos los días entre semana a las 8». Ambas opciones incluyen **Guardar** y **Cancelar**. En un ordenador, también puedes cancelar con Esc o haciendo clic fuera.

En **Editar**, **Pruébalo** ejecuta una vez las nuevas indicaciones y muestra el resultado. La rutina no cambia hasta que pulses **Guardar**.

**Pausar** detiene las ejecuciones hasta que pulses **Reanudar** en la tarjeta. Las rutinas en pausa aparecen bajo **En pausa**, debajo de tus rutinas. Lo que se haya perdido durante la pausa no se ejecuta después. **Detener** termina la rutina definitivamente.

Puedes tener hasta 20 rutinas, incluidas las que están en pausa. Detén una para añadir otra.

Si usas **Pedir cambios** en la tarea de una rutina o escribes en su chat, y la indicación sirve para todas las ejecuciones, como «no uses nunca emojis», la tarea te ofrece **Cambiar también la rutina**, tanto en la tarea como en el chat, debajo de la respuesta. Se muestra qué cambiaría en las indicaciones de la rutina. La rutina solo cambia cuando pulsas **Cambiarla**. **Dejarla así** conserva la rutina. Si el cambio solo sirve para ese borrador, no se ofrece esta opción.

## Avanzado: pasos de script

No necesitas escribir un script: explica con tus propias palabras qué debe hacer la rutina y tu Machine se encarga del resto.

Si tienes experiencia, también puedes ejecutar tus propios comandos en tu Machine: elige **Avanzado: pasos de script** en el menú ⋯. **Editar** solo muestra los pasos cuando la rutina ya tiene alguno. **Consultar datos** ejecuta primero un comando, en su carpeta (o en tu carpeta personal si no indicas ninguna), durante el máximo de segundos establecido. Lo que imprima se incorpora a la ejecución para que trabaje con ello. Si no indicas nada más, ese texto será el resultado.

Si dos ejecuciones seguidas fallan de la misma forma, tu Machine comprueba si hay una habilidad desactivada, falta un comando o una carpeta, no se puede acceder a ellos o falta una página de búsqueda. Si es así, te avisa una vez y espera. Abre la rutina para corregirlo. Las ejecuciones automáticas se reanudarán cuando vuelva a funcionar la configuración. Si habías pausado la rutina, seguirá en pausa.

Las interrupciones temporales, los límites de uso, los tiempos de espera del navegador y **Nada nuevo** no ponen la rutina en pausa. **Pruébalo** no cuenta como uno de los dos fallos.

**Comprobación** recibe el resultado como entrada después de la ejecución. Si termina con un error, la ejecución muestra **No funcionó** junto con el mensaje de la comprobación. Si falla un comando de Consultar datos, se muestra lo mismo.

Cada comando ocupa una sola línea y se ejecuta sin una shell: no se pueden usar tuberías ni variables. Los pasos de script son tuyos y se configuran únicamente en tu panel. Las pruebas y **Pruébalo** también ejecutan Consultar datos y lo indican, pero siguen sin enviar ni guardar nada. Las rutinas nunca envían nada, así que los pasos de script solo deberían leer.

## Desde tus trabajos de OpenClaw

Si antes creaste trabajos programados en OpenClaw, tu Machine los lee (nunca los cambia) y ofrece los que encajan como rutinas en **Sugerido**. Cada uno se ha ejecutado una vez, así que puedes ver un resultado real.

Conserva las correcciones que hayas hecho al trabajo y omite lo que este haya enviado o publicado. Si un trabajo ejecutaba un script o leía información obtenida por un trabajo con script, la incluye como un paso de Consultar datos. **Añadir** lo convierte en una rutina. Si eliges **No, gracias**, no volverá a preguntarte por ese trabajo. Si un trabajo te recordaba que hicieras algo, en su lugar aparecerá una oferta de tarea periódica en Tareas.

Antes de añadir una sugerencia, puedes cambiarla como cualquier otra rutina con **Editar** y **Cambiar cuándo**, en el menú ⋯. **Ejecutar de nuevo** la ejecuta ahora con las indicaciones actuales para mostrar resultados más recientes, por ejemplo, después de un fin de semana tranquilo. Solo lee, se ejecuta una vez por toque y el nuevo resultado sustituye al anterior.

Puede haber como máximo tres sugerencias en espera. Después de una semana de ejecuciones correctas, la rutina pregunta **¿Desactivar el antiguo trabajo de OpenClaw?**. Solo lo desactiva si pulsas **Desactivar**. Puedes volver a activarlo en OpenClaw. **Mantener** deja los dos en ejecución.

## A partir de lo que haces

Tu Machine también detecta tareas que haces con cierta frecuencia y las ofrece como rutinas en **Sugerido**, incluso si no usas OpenClaw. Busca:

- la misma petición tres veces seguidas o más, como «resume los tickets de soporte abiertos» todos los lunes;
- un correo que envías con cierta frecuencia, como un informe semanal para tu equipo;
- newsletters y correos de novedades que llegan todas las semanas;
- un canal de Slack activo en el que otras personas escriben todas las semanas;
- correos que reenvías uno a uno a la misma persona, como los del colegio y las actividades extraescolares a tu pareja. Un resumen semanal para esa persona te evita tener que reenviarlos;
- la misma solicitud que respondes con cierta frecuencia, como una aprobación mensual para la misma persona.

Cada sugerencia indica lo que ha detectado, como «Lo has pedido 4 veces seguidas» o «Has reenviado 6 correos a Sam en 3 semanas». También se ha ejecutado una vez para que veas un resultado real. Puede ser un resumen de equipo, un resumen antes de una llamada semanal, un resumen de soporte o desarrollo, una actualización de tus cifras o un resumen de las newsletters que recibes.

Solo sugiere rutinas concretas para ti y claramente útiles: un resumen de noticias solo debe incluir tus propias newsletters, nunca noticias genéricas. Si no hay ninguna que encaje, no se muestra ninguna sugerencia.

Busca como máximo una vez al día y ofrece como máximo una sugerencia nueva a la semana, sin enviar notificaciones. Si eliges **No, gracias**, no volverá a mostrarte esa sugerencia. Los reenvíos y las respuestas se mantienen en la cuenta desde la que se enviaron, para no mezclar Trabajo y Personal. Todo se queda en tu Machine. Una tarea que completes con cierta frecuencia se ofrecerá como tarea periódica.

## Rutinas y tareas periódicas

Una [tarea periódica](recurring.md) te recuerda que tienes que hacer algo. Una rutina es una tarea que tu Machine hace por su cuenta y te muestra. Usa una tarea periódica para «pagar el alquiler el día 1» y una rutina para «todos los viernes, dime qué oportunidades han dejado de avanzar».

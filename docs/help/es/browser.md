---
title: Historial de navegación
area: connections
summary: The Machine para Chrome permite que tu Machine navegue en tu Chrome y puede compartir como contexto las páginas que visitas.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 75277f64ce968e87
---
## Qué lee

El historial de navegación es opcional. Activa **Compartir el historial de navegación** en los ajustes de la extensión para compartirlo. Después, lee la dirección y el título de cada página que visitas, cuándo la visitaste y las palabras de tus búsquedas en Google. Nunca lee el contenido de las páginas.

Omite lo siguiente:

- Las ventanas de incógnito y privadas.
- Todo lo que va después de un `?` en una dirección, salvo las palabras de tus búsquedas en Google y algunos identificadores, como el de un vídeo de YouTube.
- Las partes de una dirección que parecen una clave, un código o un identificador aleatorio largo, y todo lo que va después.
- Las direcciones con un nombre de usuario o una contraseña, las páginas de inicio de sesión, contraseñas, invitaciones, restablecimiento de contraseñas, bancos y pagos, y las direcciones locales.
- Las páginas de facturación, facturas, pagos y confirmación de compra de cualquier sitio: solo se guarda el sitio, sin título.
- Los títulos que contienen un código de un solo uso.
- Las páginas de tu propia Machine.
- Los sitios que excluyes y todo lo que visitas mientras está en pausa.

Estos filtros hacen todo lo posible, pero podrían no detectar algo privado. Si ocurre, excluye el sitio o quita la página.

También se incluyen las visitas que tu navegador sincroniza desde otros dispositivos, como Chrome en tu móvil. Desactiva **Incluir las visitas de mis otros dispositivos que sincroniza este navegador** en los ajustes de la extensión para enviar solo las visitas de este navegador. Si dos de tus navegadores envían la misma visita, solo se incluye una vez.

Cuando lo activas, primero se envían los últimos 7 días y, después, las visitas nuevas cada pocos minutos. Si lo desactivas, la extensión deja de tener acceso a tu historial. Nunca se envía nada de los periodos en que estuvo desactivado.

## Qué hace con las visitas

Las visitas y las búsquedas nunca crean tareas ni se incluyen en las revisiones.

Se guardan cifradas en tu Machine hasta que las quites: pulsa **Quitar** en la extensión o elimínalas del historial de tu navegador (más abajo encontrarás más información). Si tienes una Machine alojada, pasan por nuestros servidores en la UE.

Si una actualización cambia la forma en que tu Machine limpia las direcciones, tendrás que volver a conectar los navegadores y cada uno enviará lo que aún conserve, hasta 90 días. No se pueden recuperar las visitas que tu navegador ya no guarda.

Tu Machine utiliza el historial compartido con el proveedor de IA que hayas elegido cuando buscas, preguntas o hablas. Cuando aceptes el aviso de privacidad actualizado en la extensión del navegador, también podrá usar el historial relacionado para preparar tareas en segundo plano. Si omites el aviso, el historial se seguirá compartiendo.

La preparación con el historial está activada de forma predeterminada cuando aceptas y compartes el historial. Para desactivarla, abre Historial de navegación en **Conexiones** y desactiva **Usarlo para preparar tareas**. El cambio se aplica en el siguiente intento, incluso a las tareas que ya estén esperando o se estén reintentando.

Solo pueden ayudar a preparar una tarea las páginas y búsquedas relacionadas de los últimos 30 días que estén en el área de esa tarea. No se incluyen en las revisiones ni en los borradores. Si quitas una página o eliminas el historial compartido, dejará de incluirse en el siguiente intento.

El historial compartido no se incluye en el Graph compartido de tu equipo, los Fleets de trabajo ni lo que compartes con familiares y amigos. Tampoco se incluye en la exportación de conocimientos. Cuando tu Machine navega para realizar una tarea, lo que lee en las páginas se envía a la IA que la realiza.

Si te pasas a una Machine nueva, las visitas y búsquedas guardadas y las conexiones con los navegadores se quedan en la anterior. Tus conversaciones y transcripciones se trasladan contigo y pueden contener rastros de navegaciones anteriores. Conecta la extensión a tu nueva Machine.

El historial de navegación es Personal. Si navegas por trabajo, cambia la categoría a Trabajo en su tarjeta.

## Qué puede hacer

Tu Machine puede navegar en tu Chrome para realizar una tarea, con tu sesión iniciada. Consulta **Navegación para tu Machine** más abajo. El historial de navegación en sí solo lee.

## Conectarla

1. Añade [The Machine para Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) desde Chrome Web Store. Edge, Brave y Arc también la instalan desde allí. Aún no está en los complementos de Firefox. En la primera página se explica cómo funciona. No se inicia nada hasta que aceptas.
2. En el panel, abre **Conexiones**, luego **Otras** y elige Historial de navegación. Aparecerán la dirección de tu Machine y un código.
3. En la extensión, introduce la dirección y el código. El código funciona durante 10 minutos y solo se puede usar una vez.
4. Si también quieres compartir el historial, activa **Compartir el historial de navegación** en los ajustes de la extensión. Entonces, el navegador te pedirá acceso al historial.

¿Ya habías compartido el historial antes de que la extensión se llamara The Machine para Chrome? La actualización te pedirá una vez que aceptes el nuevo permiso para navegar. Hasta que lo aceptes en la página de extensiones de Chrome, Chrome mantendrá la extensión desactivada. No se pierde nada: cuando vuelva a estar activada, enviará las visitas de ese periodo.

Para que tu Machine también pueda navegar aquí, pulsa **Revisar** en el botón de la extensión y acepta. ¿La habías conectado antes solo para compartir el historial? Introduce un código nuevo de **Conexiones** en los ajustes de la extensión. La navegación tiene su propia clave, la del historial no la activa.

Antes de conectarte, la extensión muestra a qué Machine se enviará el historial. Un navegador solo puede enviar datos a una Machine. Para cambiarla, desconéctala primero.

Una Machine en tu propio ordenador necesita una dirección `https`. La extensión te pedirá permiso para acceder a esa dirección cuando te conectes.

¿La cargaste manualmente desde un archivo zip antes de que estuviera en la tienda? Quita esa copia e instala la de la tienda: solo esa se actualiza automáticamente. Después, vuelve a conectarla.

## En la extensión

El botón de la extensión muestra las páginas más recientes que ha enviado. **Quitar** elimina una página de tu Machine. **Excluir sitio** deja de compartir datos de ese sitio y sus subdominios, y elimina todas las visitas y búsquedas que ya se habían compartido, incluso las que ya no aparecen en la lista.

**Pausar** deja de leer hasta que vuelvas a activarlo. Nunca se envían las visitas realizadas durante la pausa. Mientras está conectada, la extensión guarda las eliminaciones que necesitan que se actualice la Machine.

Si te desconectas o retiras el permiso antes de que una Machine antigua pueda eliminar un sitio excluido, el navegador se desconecta igualmente. La extensión te avisará si aún podría quedar historial anterior. Para eliminarlo, abre Historial de navegación en **Conexiones** y elige **Eliminar el historial compartido**. Se eliminará todo el historial compartido.

Cuando eliminas una página del historial de tu navegador, también se elimina de tu Machine y no vuelve a aparecer, ni siquiera cuando vuelves a conectarte. Si visitas la página más adelante, volverá a incluirse. Si borras todo el historial, también se elimina de tu Machine. Si borras el historial de un periodo concreto, no se elimina por completo de tu Machine: Chrome solo informa de las páginas que ya no tienen ninguna visita. Después, usa **Eliminar el historial compartido**.

Esto funciona mientras **Compartir el historial de navegación** esté activado: si eliminas historial mientras está desactivado, no se elimina de tu Machine. Elimínalo allí: abre Historial de navegación en **Conexiones** y selecciona **Eliminar el historial compartido**. Se eliminará todo lo que hayan compartido tus navegadores hasta ese momento y no se podrá recuperar. Las visitas posteriores sí se incluirán.

## Navegación para tu Machine

Cuando tu Machine necesite un sitio web para realizar una tarea, puede usar tu Chrome con tu sesión iniciada:

- Tu Machine puede leer las páginas de las pestañas que abre y realizar acciones en ellas.
- Abre sus propias pestañas en una ventana y un grupo de pestañas llamados **Tu Machine está usando Chrome**. Solo usa esas pestañas, nunca las demás. Si arrastras una pestaña fuera del grupo, volverá a ser tuya.
- Si Chrome no puede preparar una de esas pestañas para una navegación segura, la cierra.
- Las páginas que abre no se comparten como parte de tu historial. Si el historial está compartido, también se eliminan del historial de Chrome, a menos que tú también las hayas visitado.
- Lo que ve en sus pestañas, como el texto de una página, títulos, mensajes y capturas de pantalla, se envía a tu Machine para realizar la tarea y, desde allí, al proveedor de IA configurado para esa tarea, también cuando el historial no se comparte. Las direcciones web de los datos del navegador se acortan. Estos datos pueden incluir cualquier cosa que muestren tus cuentas, como mensajes o información de salud o financiera.
- En sus pestañas, los sitios conservan los permisos que ya les hayas concedido en Chrome, como abrir archivos o acceder a tu cámara o ubicación. No puede usar el almacén de cookies de Chrome, elegir archivos de tu ordenador ni cambiar los ajustes de Chrome. Sus reglas de aprobación son las mismas que en su propio navegador.
- Tu Machine nunca abre páginas de tu ordenador ni de tu red doméstica.
- Una solicitud a un nombre público aún puede llegar a un dispositivo de tu red antes de que Chrome compruebe la dirección. También se pueden leer o usar los datos guardados por un sitio y los procesos en segundo plano de Chrome. Las pestañas de tu Machine no abren conexiones WebSockets ni WebTransport.
- En Chrome, el acceso de la extensión a los sitios debe estar configurado como **En todos los sitios**. Si lo limitas, la navegación se desactiva de inmediato y sus pestañas se cierran hasta que vuelvas a cambiar el ajuste.
- No puede leer ni cambiar el portapapeles, ni siquiera en un sitio al que le hayas dado permiso.
- Mientras usa una pestaña, Chrome muestra una barra que dice que The Machine para Chrome ha empezado a depurar este navegador. Es normal. Si cierras la barra, detendrás tu Machine.
- El distintivo de la extensión muestra ON. **Detener** en su botón detiene la navegación de inmediato: sus pestañas se cierran y la tarea continúa en el navegador propio de tu Machine. **Permitir que navegue aquí** vuelve a permitirla. Al desconectarla o retirar el permiso también se cierran sus pestañas. Cuando Chrome reinicia la extensión, sus pestañas se cierran y la tarea continúa en una ventana nueva.
- Su ventana solo contiene sus propias pestañas. Cualquier otra pestaña que se abra allí se cierra de inmediato. Si arrastras una pestaña fuera de esa ventana, se conservará: tu Machine no volverá a usarla.
- **Navegar con** en la extensión o en la tarjeta: **Prefiero este ordenador** usa tu Chrome siempre que esté abierto. **Prefiero mi Machine** usa el navegador propio de tu Machine y recurre a Chrome solo cuando se lo pides. Si Google rechaza el inicio de sesión de tu Machine, el cuadro de inicio de sesión te ofrecerá probarlo en Chrome. Mientras tu Machine use Chrome para esa tarea, cualquier chat que navegue al mismo tiempo también lo usará.
- Los pasos de una tarea indican cuándo pasa de un navegador a otro.

Funciona en Chrome, Edge, Brave y Arc, pero no en Firefox.

## Quitar un navegador

En el panel: abre Historial de navegación en **Conexiones** y pulsa **Quitar** junto al navegador. Dejará de enviar datos de inmediato. Lo que ya haya enviado se conserva.

En la extensión, **Desconectar** hace lo mismo desde el navegador. Si no se puede acceder a tu Machine, la extensión te lo indica y vuelve a intentarlo automáticamente. Si desconectas Historial de navegación desde su tarjeta, se desconectarán todos los navegadores. También se desconectan al restaurar tu Machine desde una copia de seguridad: tendrás que volver a conectar cada navegador.

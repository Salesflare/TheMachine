---
title: Historial de navegación
area: connections
summary: The Machine para Chrome permite que tu Machine navegue por Chrome y comparta las páginas que visitas como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 12ab71386ae6aa78
---
## Qué lee

El historial de navegación es opcional. Activa **Compartir el historial de navegación** en los ajustes de la extensión para compartirlo. Entonces, la extensión lee la dirección y el título de cada página que visitas, cuándo la has visitado y las palabras de tus búsquedas en Google. Nunca lee el contenido de las páginas.

No incluye:

- Ventanas de incógnito y privadas.
- Todo lo que aparece después de `?` en una dirección, excepto las palabras de tus búsquedas en Google y algunos identificadores, como el de un vídeo de YouTube.
- Partes de una dirección que parecen una clave, un código o un identificador largo y aleatorio, y todo lo que aparece después.
- Direcciones con un nombre de usuario o una contraseña, páginas de inicio de sesión, contraseñas, invitaciones, restablecimiento de contraseñas, bancos y pagos, y direcciones locales.
- Páginas de facturación, facturas, pagos y pago de cualquier sitio: solo se incluye el sitio, sin título.
- Títulos que contienen un código de un solo uso.
- Páginas de tu Machine.
- Sitios que excluyas y todo lo que ocurra mientras el historial esté en pausa.

Estos filtros funcionan lo mejor posible, pero puede que se les escape algo privado. Si ocurre, excluye el sitio o quita la página.

También se incluyen las visitas que tu navegador sincroniza desde tus otros dispositivos, como Chrome en tu móvil. Para enviar solo las visitas de este navegador, desactiva **Incluir las visitas de mis otros dispositivos que sincroniza este navegador** en los ajustes de la extensión. Si dos de tus navegadores envían la misma visita, solo se incluye una vez.

Al activarlo, primero se envían las visitas de los últimos 7 días y, después, las nuevas visitas cada pocos minutos. Al desactivarlo, la extensión deja de tener acceso a tu historial. Nunca se envía nada de lo que hagas mientras esté desactivado.

## Qué hace con el historial

Las visitas y las búsquedas sirven como contexto: aparecen en las búsquedas, en Preguntar y en Hablar, y en ningún otro sitio. Nunca crean una tarea ni una revisión, y ningún proceso en segundo plano las lee.

Se guardan cifradas en tu Machine hasta que las quites: **Quitar** en la extensión o eliminarlas del historial de tu navegador (consulta más abajo). Si tienes una Machine alojada, pasan por nuestros servidores de la UE.

Si una actualización cambia la forma en que tu Machine limpia las direcciones, tendrás que volver a conectar tus navegadores. Cada uno volverá a enviar lo que aún conserve, hasta un máximo de 90 días. No se pueden recuperar las visitas que tu navegador ya no guarda.

Tu Machine solo las usa con el proveedor de IA que hayas elegido cuando buscas, preguntas o hablas.

El historial que compartes se queda en tu Machine. Cuando tu Machine navega para realizar una tarea, el contenido que lee en las páginas se envía a la IA que ejecuta esa tarea. El historial nunca se comparte con la Graph compartida de tu equipo, un Fleet de trabajo, tu familia ni tus amistades. Tampoco se incluye en la exportación de Knowledge ni al cambiarte a otra Machine: conecta la extensión a la nueva Machine.

El historial de navegación es Personal. Si navegas para trabajar, cambia la categoría a Trabajo en su tarjeta.

## Qué puede hacer

Tu Machine puede navegar por Chrome para realizar una tarea, con tu sesión iniciada. Consulta **Navegar con tu Machine** más abajo. El historial de navegación solo permite leer.

## Cómo conectarlo

1. Añade [The Machine para Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) desde Chrome Web Store. También puedes instalarlo desde allí en Edge, Brave y Arc. Todavía no está en los complementos de Firefox. En su primera página se explica cómo funciona. No empieza a funcionar hasta que aceptas.
2. En el panel, abre **Conexiones**, luego **Otras** y selecciona Historial de navegación. Aparecerán la dirección de tu Machine y un código.
3. En la extensión, introduce la dirección y el código. El código dura 10 minutos y solo se puede usar una vez.
4. Para compartir también tu historial, activa **Compartir el historial de navegación** en los ajustes de la extensión. Entonces, el navegador te pedirá permiso para acceder al historial.

¿Ya compartías tu historial antes de que la extensión se llamara The Machine para Chrome? La actualización te pedirá una vez que aceptes el nuevo permiso para navegar. Hasta que lo aceptes en la página de extensiones de Chrome, Chrome mantendrá la extensión desactivada. No se pierde nada: cuando vuelva a estar activa, enviará las visitas que se hayan producido mientras estaba desactivada.

Para que tu Machine también pueda navegar aquí, pulsa **Revisar** en el botón de la extensión y acepta. Si antes la conectaste solo para compartir el historial, introduce un código nuevo de **Conexiones** en los ajustes de la extensión. La navegación tiene su propia clave; la clave del historial no la puede activar.

Antes de conectarse, la extensión muestra a qué Machine se enviará el historial. Un navegador solo puede enviar información a una Machine. Para cambiarla, desconecta primero.

Una Machine en tu propio ordenador necesita una dirección `https`. Al conectarla, la extensión te pedirá permiso para acceder a esa dirección.

¿La instalaste manualmente desde un archivo zip antes de que estuviera en la tienda? Elimina esa copia e instala la versión de la tienda: solo esa versión se actualiza automáticamente. Después, vuelve a vincularla.

## En la extensión

El botón de la extensión muestra las últimas páginas que ha enviado. **Quitar** elimina una página de tu Machine. **Excluir sitio** impide que se incluya ese sitio a partir de ahora. **Pausar** detiene la lectura hasta que vuelvas a activarla. Nunca se envían las visitas que se producen mientras está en pausa. Si tu Machine es demasiado antigua para eliminar visitas, en los ajustes aparecerá «Tu Machine necesita una actualización». Se eliminarán cuando se actualice.

Si eliminas una página del historial de tu navegador, también se elimina de tu Machine y no vuelve a aparecer, ni siquiera después de volver a conectar. Si más adelante vuelves a visitar la página, sí se incluirá. Si borras todo el historial, también se borrará de tu Machine. Si borras el historial de un periodo concreto, no se elimina todo de tu Machine: Chrome solo informa de las páginas que ya no tienen ninguna visita. Después, usa **Eliminar el historial compartido**.

Esto funciona mientras esté activado **Compartir el historial de navegación**. Si eliminas visitas mientras está desactivado, no se eliminarán de tu Machine. Elimínalas allí: abre Historial de navegación en **Conexiones** y selecciona **Eliminar el historial compartido**. Se eliminará todo lo que hayan compartido tus navegadores hasta ese momento y no se podrá recuperar. Las visitas posteriores se seguirán incluyendo.

## Navegar con tu Machine

Cuando tu Machine necesita un sitio web para realizar una tarea, puede usar Chrome con tu sesión iniciada:

- Tu Machine puede leer e interactuar con las páginas de las pestañas que abre.
- Abre sus propias pestañas en una ventana y un grupo de pestañas llamados **Tu Machine está usando Chrome**. Solo usa esas pestañas, nunca las demás. Si arrastras una pestaña fuera del grupo, vuelve a ser tuya.
- Lo que ve en sus pestañas, como el texto de una página, títulos, mensajes y capturas de pantalla, se envía a tu Machine para la tarea y, desde allí, al proveedor de IA configurado para esa tarea. Esto también ocurre si el uso compartido del historial está desactivado. Las direcciones web de los datos del navegador se acortan. Esos datos pueden incluir cualquier cosa que aparezca en tus cuentas, como mensajes, información de salud o datos financieros.
- En sus pestañas, los sitios conservan los permisos que ya les hayas dado en Chrome, como el acceso a archivos que un sitio pueda abrir, a tu cámara o a tu ubicación. No puede usar el almacén de cookies de Chrome, seleccionar archivos de tu ordenador ni cambiar los ajustes de Chrome. Las reglas de aprobación son las mismas que en su propio navegador.
- No puede abrir páginas de este ordenador ni de tu red local, como la del router o una impresora. Activa **Sitios privados** en los ajustes de la extensión para permitirlo. Aun así, puede llegar a dispositivos de tu red mediante nombres públicos, y también se pueden leer o usar los datos guardados por los sitios y los procesos en segundo plano de Chrome. Si Sitios privados está desactivado, sus pestañas no abren WebSockets.
- El acceso a sitios de la extensión debe estar configurado como **En todos los sitios** en Chrome. Si lo limitas, la navegación se desactivará enseguida y las pestañas se cerrarán hasta que restablezcas el acceso.
- No puede leer ni cambiar el portapapeles, ni siquiera en los sitios a los que le hayas dado permiso.
- Mientras usa una pestaña, Chrome muestra una barra que dice que The Machine para Chrome ha empezado a depurar este navegador. Es normal. Si cierras la barra, detendrás tu Machine.
- El icono de la extensión muestra ON. **Detener** en el botón de la extensión la detiene enseguida: sus pestañas se cierran y la tarea continúa en el navegador propio de tu Machine. **Permitir que navegue aquí** vuelve a permitirlo. Al desconectar o retirar el permiso, también se cierran las pestañas. Si Chrome reinicia la extensión, sus pestañas se cierran y la tarea continúa en una ventana nueva.
- La ventana solo contiene las pestañas que ha abierto tu Machine. Cualquier otra pestaña que haya allí se cierra enseguida. Si arrastras una pestaña fuera de la ventana para conservarla, tu Machine no volverá a usarla.
- **Navegar con** en la extensión o en la tarjeta: **Prefiero este ordenador** usa Chrome siempre que esté abierto. **Prefiero mi Machine** usa el navegador propio de tu Machine y solo usa Chrome cuando se lo pides. Si Google rechaza el inicio de sesión de tu Machine, el cuadro de diálogo de inicio de sesión te permite intentarlo en Chrome. Mientras toma prestado Chrome para esa tarea, cualquier chat que navegue al mismo tiempo también lo usa.
- Los pasos de una tarea indican cuándo ha cambiado de un navegador al otro.

Funciona en Chrome, Edge, Brave y Arc, pero no en Firefox.

## Quitar un navegador

En el panel, abre Historial de navegación en **Conexiones** y selecciona **Quitar** junto al navegador. Dejará de enviar información enseguida. Lo que ya haya compartido se conservará.

En la extensión, **Desconectar** hace lo mismo desde el navegador. Si no se puede conectar con tu Machine, la extensión te lo indicará y volverá a intentarlo automáticamente. Si desconectas el Historial de navegación en su tarjeta, se desconectarán todos los navegadores. Lo mismo ocurre si restauras tu Machine desde una copia de seguridad: tendrás que volver a conectar cada navegador.

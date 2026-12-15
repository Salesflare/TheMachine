---
title: Historial del navegador
area: connections
summary: The Machine para Chrome permite que tu Machine navegue por Chrome y comparta las páginas que visitas como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 94cd1becaf24d4f1
---
## Qué lee

El historial del navegador es opcional. Activa **Compartir el historial del navegador** en los ajustes de la extensión para compartirlo. Después, la extensión lee la dirección y el título de cada página que visitas, cuándo la visitaste y las palabras de tus búsquedas en Google. Nunca lee el contenido de las páginas.

No incluye:

- Ventanas de incógnito y privadas.
- Todo lo que aparece después de un `?` en una dirección, salvo las palabras de búsqueda de Google y algunos identificadores, como el de un vídeo de YouTube.
- Partes de una dirección que parecen una clave, un código o un identificador aleatorio largo, ni nada de lo que aparece después.
- Direcciones con nombre de usuario o contraseña, páginas de inicio de sesión, contraseñas, invitaciones, restablecimiento de contraseñas, bancos y pagos, ni direcciones locales.
- Páginas de facturación, facturas, pagos y pago final de cualquier sitio: solo se guarda el sitio, sin título.
- Títulos que contienen un código de un solo uso.
- Las páginas de tu Machine.
- Los sitios que excluyas y todo lo que ocurra mientras el historial esté pausado.

Estos filtros hacen todo lo posible, pero podrían dejar pasar algo privado. Si ocurre, excluye el sitio o quita la página.

También se incluyen las visitas que tu navegador sincroniza desde otros dispositivos, como Chrome en tu móvil. Desactiva **Incluir las visitas de mis otros dispositivos que sincroniza este navegador** en los ajustes de la extensión para enviar solo las visitas de este navegador. Si dos de tus navegadores envían la misma visita, solo se incluye una vez.

Al activarlo, primero se envían los últimos 7 días y, después, las visitas nuevas cada pocos minutos. Al desactivarlo, la extensión deja de tener acceso a tu historial. Nunca se envía nada de mientras estuvo desactivado.

## Qué hace con esos datos

Las visitas y las búsquedas nunca generan tareas ni se incluyen en las revisiones.

Se guardan cifradas en tu Machine hasta que las quites: pulsa **Quitar** en la extensión o elimínalas del historial del navegador (más abajo encontrarás cómo). Si tienes una Machine alojada, los datos pasan por nuestros servidores en la UE.

Si una actualización cambia la forma en que tu Machine limpia las direcciones, tendrás que volver a conectar los navegadores y cada uno enviará de nuevo lo que aún conserve, hasta 90 días. No se pueden recuperar las páginas que el navegador ya no guarda.

Tu Machine usa el historial compartido con el proveedor de IA que elegiste cuando buscas, preguntas o hablas. Si aceptas el aviso de privacidad actualizado en la extensión, también puede usar el historial relacionado para preparar tareas en segundo plano. Si omites el aviso, el historial se sigue compartiendo.

La preparación con el historial se activa de forma predeterminada cuando aceptas y compartes el historial. Para desactivarla, abre Historial del navegador en **Conexiones** y desactiva **Usarlo para preparar tareas**. El cambio se aplica en el siguiente intento, incluso a las tareas en espera o que se vuelven a intentar.

Solo se usan páginas y búsquedas relacionadas de los últimos 30 días y de la misma área. No aparecen en revisiones ni borradores. Las páginas o el historial que elimines dejan de usarse en el siguiente intento.

El historial no se comparte con el Graph de tu equipo, con un Fleet de trabajo ni con tu familia o tus amistades. Tampoco se incluye en la exportación de Knowledge. Cuando tu Machine navega para una tarea, envía lo que lee a la IA que la ejecuta.

Si te mudas a otra Machine, las visitas y búsquedas guardadas y las conexiones de los navegadores se quedan atrás. Las conversaciones y transcripciones se trasladan y pueden contener rastros de navegación anterior. Conecta la extensión a la nueva Machine.

El historial del navegador es Personal. Si navegas por trabajo, cambia la categoría a Trabajo en su tarjeta.

## Qué puede hacer

Tu Machine puede navegar por Chrome para realizar una tarea, con tu sesión iniciada. Consulta **Navegación para tu Machine** más abajo. El historial del navegador solo lee.

## Cómo conectarlo

1. Añade [The Machine para Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) desde Chrome Web Store. Edge, Brave y Arc también permiten instalarla desde allí. Todavía no está disponible en Firefox Add-ons. En la primera página se explica cómo funciona. No se activa nada hasta que des tu consentimiento.
2. En el panel, abre **Conexiones**, luego **Otras** y elige Historial del navegador. Verás la dirección de tu Machine y un código.
3. En la extensión, introduce la dirección y el código. El código sirve una sola vez y caduca a los 10 minutos.
4. Para compartir también tu historial, activa **Compartir el historial del navegador** en los ajustes de la extensión. Entonces, el navegador te pedirá permiso para acceder a tu historial.

¿Ya habías compartido tu historial antes de que la extensión se llamara The Machine para Chrome? La actualización te pedirá una vez que aceptes el nuevo permiso para navegar. Hasta que lo aceptes en la página de extensiones de Chrome, Chrome mantendrá la extensión desactivada. No se pierde nada: cuando vuelva a activarse, enviará las visitas que se hicieron mientras estaba desactivada.

Para que tu Machine también pueda navegar aquí, pulsa **Revisar** en el botón de la extensión y acepta. Si ya la habías conectado solo para compartir el historial, introduce un código nuevo de **Conexiones** en los ajustes de la extensión. La navegación tiene su propia clave; la clave del historial no la activa.

Antes de conectarse, la extensión muestra a qué Machine se enviará tu historial. Un navegador solo envía datos a una Machine. Para cambiarla, desconecta primero.

Una Machine en tu propio ordenador necesita una dirección `https`. Al conectarla, la extensión te pedirá permiso para acceder a esa dirección.

¿La cargaste manualmente desde un archivo zip antes de que estuviera en la tienda? Elimina esa copia e instala la de la tienda: solo la de la tienda se actualiza automáticamente. Después, vuelve a emparejarla.

## En la extensión

El botón de la extensión muestra las últimas páginas enviadas. **Quitar** elimina una página de tu Machine. **Excluir sitio** deja de compartir datos del sitio y sus subdominios y elimina todas las visitas y búsquedas compartidas con anterioridad, incluso si ya no figuran en la lista.

**Pausar** deja de leer hasta que lo vuelvas a activar. Las visitas hechas durante la pausa no se envían. Si tu Machine no admite una eliminación, la extensión la conserva hasta que actualices la Machine.

Cuando eliminas una página del historial del navegador, también se elimina de tu Machine y no vuelve a aparecer, ni siquiera después de volver a conectar. Si visitas la página más adelante, esa visita sí se incluye. Si borras todo el historial, también se borra de tu Machine. Borrar un intervalo de tiempo no elimina todo de tu Machine: Chrome solo informa de las páginas que ya no tienen ninguna visita. Después, usa **Eliminar el historial compartido**.

Esto funciona mientras esté activado **Compartir el historial del navegador**. Si eliminas historial mientras está desactivado, los cambios no llegan a tu Machine. Elimínalo desde allí: abre **Conexiones**, elige Historial del navegador y pulsa **Eliminar el historial compartido**. Se eliminará todo lo que hayan compartido tus navegadores hasta ese momento y no se podrá recuperar. Las visitas posteriores sí se incluirán.

## Navegación para tu Machine

Cuando tu Machine necesita un sitio web para realizar una tarea, puede usar tu Chrome con tu sesión iniciada:

- Tu Machine puede leer y realizar acciones en las páginas de las pestañas que abre.
- Abre sus propias pestañas en una ventana y un grupo de pestañas llamados **Tu Machine está usando Chrome**. Solo usa esas pestañas, nunca las demás. Si arrastras una pestaña fuera del grupo, vuelve a ser tuya.
- Si Chrome no puede preparar una de esas pestañas para navegar de forma segura, la cierra.
- Las páginas que abre no se comparten como parte de tu historial. Si compartir el historial está activado, también se eliminan del historial de Chrome, a menos que tú también las hayas visitado.
- Lo que ve en sus pestañas, como el texto de una página, títulos, mensajes y capturas de pantalla, se envía a tu Machine para la tarea y, desde allí, al proveedor de IA configurado para esa tarea, aunque compartir el historial esté desactivado. Las direcciones web de los datos del navegador se acortan. Esos datos pueden incluir cualquier cosa que aparezca en tus cuentas, como mensajes, información de salud o datos financieros.
- En sus pestañas, los sitios conservan los permisos que ya les hayas dado en Chrome, como abrir archivos, usar tu cámara o consultar tu ubicación. No puede usar el almacén de cookies de Chrome, elegir archivos de tu ordenador ni cambiar los ajustes de Chrome. Sus reglas de aprobación son las mismas que las de su propio navegador.
- Tu Machine nunca abre páginas de tu ordenador ni de tu red doméstica.
- Una solicitud a un nombre público aún puede llegar a un dispositivo de tu red antes de que Chrome compruebe la dirección. También se pueden leer o usar los datos guardados por el propio sitio y los procesos en segundo plano de Chrome. Las pestañas de tu Machine no abren conexiones WebSockets ni WebTransport.
- En Chrome, el acceso a sitios de la extensión debe estar configurado como **En todos los sitios**. Si lo limitas, la navegación se desactiva al instante y sus pestañas se cierran hasta que vuelvas a configurarlo.
- No puede leer ni cambiar el portapapeles, ni siquiera en un sitio al que le hayas dado permiso.
- Mientras usa una pestaña, Chrome muestra una barra que dice que The Machine para Chrome ha empezado a depurar este navegador. Es normal. Si cierras la barra, tu Machine se detiene.
- El icono de la extensión muestra ON. **Detener**, en el botón de la extensión, la detiene al instante: sus pestañas se cierran y la tarea continúa en el navegador propio de tu Machine. **Permitir que navegue aquí** vuelve a permitirlo. Al desconectarla o retirar el permiso también se cierran sus pestañas. Cuando Chrome reinicia la extensión, sus pestañas se cierran y la tarea continúa en una ventana nueva.
- Su ventana solo contiene sus propias pestañas. Cualquier otra pestaña que abras allí se cierra al instante. Si arrastras una pestaña fuera de esa ventana, podrás conservarla: tu Machine no volverá a usarla.
- **Navegar con**, en la extensión o en la tarjeta: **Prefiero este ordenador** usa tu Chrome siempre que esté abierto. **Prefiero mi Machine** usa el navegador propio de tu Machine y recurre a Chrome solo cuando se lo pides. Si Google rechaza el inicio de sesión de tu Machine, el cuadro de inicio de sesión te permitirá probar con Chrome. Mientras use Chrome para esa tarea, cualquier chat que navegue al mismo tiempo también usará tu Chrome.
- Los pasos de una tarea indican cuándo pasa de un navegador a otro.

Funciona en Chrome, Edge, Brave y Arc, pero no en Firefox.

## Quitar un navegador

En el panel, abre **Conexiones**, elige Historial del navegador y pulsa **Quitar** junto al navegador. Dejará de enviar datos al momento. Lo que ya haya enviado se conserva.

En la extensión, **Desconectar** hace lo mismo desde el navegador. Si no se puede conectar con tu Machine, la extensión te lo indicará y volverá a intentarlo automáticamente. Si desconectas el Historial del navegador desde su tarjeta, se desconectarán todos los navegadores. También se desconectan al restaurar tu Machine desde una copia de seguridad: vuelve a conectar cada navegador.

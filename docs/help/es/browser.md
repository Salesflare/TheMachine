---
title: Historial de navegación
area: connections
summary: Las páginas que visitas y lo que buscas en Google mediante la extensión de navegador de The Machine. Solo como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: fd2806f76ccce09e
---
## Qué lee

La dirección y el título de cada página que visitas en un navegador con la extensión de The Machine, cuándo la visitaste y las palabras que buscas en Google. Nunca lee el contenido de las páginas.

No incluye:

- Ventanas de incógnito y privadas.
- Todo lo que aparece después de un `?` en una dirección, excepto las palabras que buscas en Google y algunos identificadores, como el de un vídeo de YouTube.
- Partes de una dirección que parecen una clave, un código o un identificador aleatorio largo, y todo lo que aparece después.
- Direcciones con nombre de usuario o contraseña, páginas de inicio de sesión, contraseñas, invitaciones, restablecimiento de contraseñas, bancos y pagos, y direcciones locales.
- Páginas de facturación, facturas, pagos y finalización de compra de cualquier sitio: solo se incluye el sitio, sin título.
- Títulos que incluyen un código de un solo uso.
- Las páginas de tu Machine.
- Los sitios que excluyes y todo lo que ocurre mientras está en pausa.

Estos filtros hacen todo lo posible, pero pueden dejar pasar algo privado. Si ocurre, excluye el sitio o quita la página.

También se incluyen las visitas que el navegador sincroniza desde tus otros dispositivos, como las de Chrome en tu móvil. Desactiva **Incluir las visitas de mis otros dispositivos que sincroniza este navegador** en los ajustes de la extensión para enviar solo las de este navegador. Si dos de tus navegadores envían la misma visita, solo se incluye una vez.

Al conectarla, primero se incluyen los últimos 7 días y, después, las visitas nuevas cada pocos minutos.

## Qué hace con ellas

Las visitas y las búsquedas sirven de contexto: aparecen al buscar, preguntar y hablar, y en ningún otro sitio. Nunca crean una tarea ni una revisión, y ningún proceso en segundo plano las lee.

Se guardan selladas en tu Machine hasta que las quites: con **Quitar** en la extensión o borrándolas del historial del navegador (consulta más abajo). Si tienes una Machine alojada, pasan por nuestros servidores de la UE.

Tu Machine solo las usa con el proveedor de IA que hayas elegido cuando buscas, preguntas o hablas. Nunca van al Graph compartido de tu equipo ni a un Fleet de trabajo, a tu familia o amistades, ni a una IA conectada. No se incluyen en la exportación de conocimientos ni al cambiar a otra Machine: conecta la extensión a la nueva Machine.

El historial de navegación es Personal. Si navegas por trabajo, cámbialo a Trabajo en su tarjeta.

## Qué puede hacer

Nada en tu navegador. Solo lee tu historial.

## Cómo conectarla

1. Añade [The Machine: Historial de navegación](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) desde Chrome Web Store. Edge, Brave y Arc también la instalan desde allí. Todavía no está en Firefox Add-ons. La primera página explica qué lee. No lee nada hasta que aceptas y solo entonces pide permiso a tu navegador para acceder al historial.
2. En el panel, abre **Conexiones**, luego **Otras** y elige **Historial de navegación**. Aparecerán la dirección de tu Machine y un código.
3. En la extensión, introduce la dirección y el código. El código sirve durante 10 minutos y solo se puede usar una vez.

Antes de conectarte, la extensión te muestra a qué Machine se enviará el historial. Un navegador solo puede enviar datos a una Machine. Para cambiarla, desconéctala primero.

Una Machine en tu propio ordenador necesita una dirección `https`. Al conectarte, la extensión te pedirá permiso para acceder a esa dirección.

¿La instalaste manualmente desde un archivo ZIP antes de que estuviera en la tienda? Quita esa copia e instala la de la tienda: solo esa se actualiza automáticamente. Después, vuelve a vincularla.

## En la extensión

El botón de la extensión muestra las últimas páginas que ha enviado. **Quitar** elimina una de tu Machine. **Excluir sitio** impide que se incluyan las visitas a ese sitio a partir de ese momento. **Pausar** deja de leer el historial hasta que reanudes la actividad. Las visitas durante la pausa nunca se envían.

Al borrar el historial en el navegador, esas mismas páginas también se borran de tu Machine y no vuelven, ni siquiera si te conectas otra vez. Las visitas posteriores a esas páginas sí se incluyen. Si borras todo el historial, también se borra de tu Machine.

## Quitar un navegador

En el panel, abre **Conexiones**, entra en Historial de navegación y selecciona **Quitar** junto al navegador. Dejará de enviar datos al instante. Lo que ya había enviado se conserva.

En la extensión, **Desconectar** hace lo mismo desde el navegador. Si no puede acceder a tu Machine, la extensión te avisa e intenta conectarse de nuevo automáticamente. Si desconectas Historial de navegación en su tarjeta, se desconectan todos los navegadores. Restaurar tu Machine desde una copia de seguridad también los desconecta: vuelve a conectar cada navegador.

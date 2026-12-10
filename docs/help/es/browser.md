---
title: Historial de navegación
area: connections
summary: Las páginas que visitas y lo que buscas en Google, a través de la extensión de navegador de The Machine. Solo como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e6667a69321ac2a6
---
## Qué lee

La dirección y el título de cada página que visitas en un navegador con la extensión de The Machine, cuándo la visitaste y las palabras que buscaste en Google. Nunca lee el contenido de las páginas.

No incluye:

- Las ventanas de incógnito y privadas.
- Todo lo que aparece después de `?` en una dirección, salvo las palabras que buscas en Google y algunos identificadores, como el de un vídeo de YouTube.
- Las partes de una dirección que parecen una clave, un código o un identificador largo y aleatorio, y todo lo que aparece después.
- Direcciones que contienen un nombre de usuario o una contraseña, o que llevan a páginas de inicio de sesión, contraseñas, invitaciones, restablecimiento, bancos o pagos, así como direcciones locales.
- Páginas de facturación, facturas, pagos y pago final de cualquier sitio: solo se incluye el sitio, sin título.
- Títulos que contienen un código de un solo uso.
- Las páginas de tu Machine.
- Los sitios que excluyes y todo lo que ocurre mientras está en pausa.

Estos filtros son los mejores que podemos ofrecer, pero podrían dejar pasar algo privado. Si ocurre, excluye el sitio o elimina la página.

También se incluyen las visitas que tu navegador sincroniza desde otros dispositivos, como Chrome en tu móvil. Desactiva **Incluir las visitas de mis otros dispositivos que sincroniza este navegador** en los ajustes de la extensión para enviar solo las de este navegador. Si dos de tus navegadores envían la misma visita, solo se incluye una vez.

Al conectarte, se envían primero los últimos 7 días y, después, las visitas nuevas cada pocos minutos.

## Qué hace con ellas

Las visitas y las búsquedas sirven de contexto: aparecen en las búsquedas, al hacer preguntas y al hablar, y en ningún otro sitio. Nunca crean una tarea ni una revisión, y ningún proceso en segundo plano las lee.

Se guardan selladas en tu Machine hasta que las elimines: pulsa **Quitar** en la extensión o elimínalas del historial de tu navegador (consulta más abajo). Si tienes una Machine alojada, pasan por nuestros servidores de la UE antes de llegar.

Si una actualización cambia la forma en que tu Machine limpia las direcciones, tendrás que volver a conectar los navegadores. Cada uno volverá a enviar lo que aún conserve, hasta 90 días. El historial que tu navegador ya no guarda no se puede recuperar.

Tu Machine solo las usa con el proveedor de IA que hayas elegido cuando buscas, haces preguntas o hablas.

El historial que compartes permanece en tu Machine. Cuando tu Machine navega para realizar una tarea, lo que lee en las páginas se envía a la IA que lleva a cabo esa tarea. Nunca se envía al Graph compartido de tu equipo, a un Fleet de trabajo ni a tu familia o amistades. No se incluye en la exportación de Knowledge ni al trasladarlo a otra Machine: conecta la extensión a la nueva Machine.

El historial de navegación es Personal. Si navegas por trabajo, cámbialo a Trabajo en su tarjeta.

## Qué puede hacer

No hace nada en tu navegador. Solo lee tu historial.

## Cómo conectarlo

1. Añade [The Machine: Historial de navegación](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) desde Chrome Web Store. Edge, Brave y Arc también permiten instalarla desde allí. Todavía no está disponible en Firefox Add-ons. La primera pantalla explica qué lee. No lee nada hasta que das tu permiso y, solo entonces, solicita acceso al historial de tu navegador.
2. En el panel, abre **Conexiones** y luego **Otras**. Elige Historial de navegación. Verás la dirección de tu Machine y un código.
3. En la extensión, introduce la dirección y el código. El código solo funciona una vez y durante 10 minutos.

Antes de conectarte, la extensión muestra a qué Machine se enviará tu historial. Cada navegador solo puede enviar datos a una Machine. Para cambiarla, desconéctala primero.

Una Machine en tu propio ordenador necesita una dirección `https`. Al conectarte, la extensión solicita acceso a esa dirección.

¿La cargaste manualmente desde un ZIP antes de que estuviera en la tienda? Quita esa copia e instala la de la tienda: solo esa versión se actualiza automáticamente. Después, vuelve a vincularla.

## En la extensión

El botón de la extensión muestra las últimas páginas que ha enviado. **Quitar** elimina una página de tu Machine. **Excluir sitio** impide que se incluya ese sitio a partir de ese momento. **Pausar** detiene la lectura hasta que la reanudes. Las visitas mientras está en pausa nunca se envían.

Cuando eliminas el historial en tu navegador, esas mismas páginas también se eliminan de tu Machine y no se recuperan, ni siquiera cuando vuelvas a conectarte. Si visitas la página más adelante, esa visita sí se incluirá. Si borras todo el historial, también se borra todo en tu Machine.

## Quitar un navegador

En el panel, abre **Conexiones** y luego Historial de navegación. Pulsa **Quitar** junto al navegador. Dejará de enviar datos de inmediato. Lo que ya haya enviado se conserva.

En la extensión, **Desconectar** hace lo mismo desde el navegador. Si no se puede acceder a tu Machine, la extensión te lo indica y vuelve a intentarlo automáticamente. Si desconectas Historial de navegación desde su tarjeta, se desconectan todos los navegadores. Lo mismo ocurre si restauras tu Machine desde una copia de seguridad: vuelve a conectar cada navegador.

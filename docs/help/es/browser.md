---
title: Historial del navegador
area: connections
summary: Las páginas que visitas y lo que buscas en Google con la extensión de navegador de The Machine. Solo sirve como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 213d6c607baab4f3
---
## Qué lee

La dirección y el título de cada página que visitas en un navegador con la extensión de The Machine, cuándo la visitaste y las palabras de tus búsquedas en Google. Nunca lee el contenido de las páginas.

No incluye:

- Ventanas de incógnito y privadas.
- Todo lo que aparece después de un `?` en una dirección, salvo las palabras de tus búsquedas en Google y algunos identificadores, como el de un vídeo de YouTube.
- Partes de una dirección que parecen una clave, un código o un identificador largo y aleatorio, y todo lo que aparece después.
- Direcciones con nombre de usuario o contraseña, páginas para iniciar sesión, de contraseñas, invitaciones, restablecimiento de contraseñas, bancos y pagos, y direcciones locales.
- Páginas de facturación, facturas, pagos y pago final de cualquier sitio: solo se guarda el sitio, sin título.
- Títulos que contienen un código de un solo uso.
- Las páginas de tu Machine.
- Los sitios que excluyes y todo lo que visitas mientras está en pausa.

Estos filtros funcionan lo mejor posible, pero puede que no detecten algo privado. Si eso ocurre, excluye el sitio o quita la página.

También se incluyen las visitas que tu navegador sincroniza desde otros dispositivos, como Chrome en tu móvil. Desactiva **Incluir visitas de mis otros dispositivos que sincroniza este navegador** en los ajustes de la extensión para enviar solo las visitas de este navegador. Si dos de tus navegadores envían la misma visita, solo se incluye una vez.

Al conectarte, primero se envían los últimos 7 días y, después, las visitas nuevas cada pocos minutos.

## Qué hace con ellas

Las visitas y búsquedas sirven de contexto: aparecen en las búsquedas, al Preguntar y al Hablar, y en ningún otro sitio. Nunca crean una tarea ni una revisión, y ningún proceso en segundo plano las lee.

Se guardan cifradas en tu Machine durante un año. Si tienes una Machine alojada, pasan por nuestros servidores en la UE durante el proceso.

Tu Machine solo las usa con el proveedor de IA que hayas elegido cuando haces búsquedas, Preguntas o Hablas. Nunca se envían al Graph compartido de tu equipo, a un Fleet de trabajo, a tu familia o amistades, ni a una IA conectada. No se incluyen en la exportación de Conocimientos ni al trasladarte a otra Machine. En su lugar, conecta la extensión a la nueva Machine.

El historial del navegador es Personal. Si navegas por trabajo, cámbialo a Trabajo en su tarjeta.

## Qué puede hacer

Nada en tu navegador. Solo lee tu historial.

## Conéctalo

1. Instala la extensión de navegador de The Machine en Chrome, Edge o Firefox. En la primera página se indica qué lee. No lee nada hasta que aceptes. Solo entonces pide acceso al historial de tu navegador.
2. En el panel, abre **Conexiones**, luego **Otras** y elige Historial del navegador. Verás la dirección de tu Machine y un código.
3. En la extensión, introduce la dirección y el código. El código funciona una vez y durante 10 minutos.

Antes de conectarte, la extensión muestra a qué Machine se enviará tu historial. Cada navegador envía los datos a una sola Machine. Para cambiarla, desconéctala primero.

Una Machine instalada en tu propio ordenador necesita una dirección `https`. Al conectarte, la extensión pide acceso a esa dirección.

## En la extensión

El botón de la extensión muestra las páginas más recientes que ha enviado. **Quitar** elimina una página de tu Machine. **Excluir sitio** impide que se envíen más visitas de ese sitio. **Pausar** detiene la lectura hasta que la reanudes. Las visitas mientras está en pausa nunca se envían.

Cuando borras el historial en tu navegador, esas mismas páginas también se eliminan de tu Machine y no vuelven, ni siquiera si te conectas de nuevo. Si vuelves a visitar una página más adelante, esa visita sí se incluye. Si borras todo el historial, también se borra de tu Machine.

## Quitar un navegador

En el panel, abre **Conexiones**, selecciona Historial del navegador y pulsa **Quitar** junto al navegador. Dejará de enviar visitas de inmediato. Lo que ya haya enviado se conserva.

En la extensión, **Desconectar** hace lo mismo desde el navegador. Si no se puede acceder a tu Machine, la extensión te lo indica y vuelve a intentarlo automáticamente. Si desconectas el historial del navegador desde su tarjeta, se desconectan todos los navegadores. También ocurre al restaurar tu Machine desde una copia de seguridad: tendrás que conectar de nuevo cada navegador.

---
title: La conexión de casa del navegador
area: troubleshooting
summary: Haz que el navegador de tu Machine alojada se conecte a internet desde tu casa con Tailscale para que los sitios acepten sus inicios de sesión.
code: machine/setup/browser_login.py
site: Tailscale, Sign in to Tailscale, Use this exit node, Open it in Tailscale, Test it, Sign in again, Stop using it, Sign it out of Tailscale too
keywords: tailscale, exit node, home internet, ip address, cloudflare, linkedin
order: 4
translated: edc4c314a1a9e72f
---
Algunos sitios, como LinkedIn, X y los que usan una comprobación de Cloudflare, rechazan los inicios de sesión desde navegadores en la nube. En la página de configuración puedes hacer que el navegador de tu Machine alojada se conecte a internet desde tu casa con Tailscale. Es gratis, se tarda unos 10 minutos y casi todo se configura automáticamente.

## Configuración

1. En la página de configuración, debajo del navegador de tu Machine, elige **Tailscale** y pulsa **Iniciar sesión en Tailscale**. Inicia sesión o crea una cuenta gratuita.
2. Instala Tailscale en un ordenador de casa que esté siempre encendido e inicia sesión con la misma cuenta. No uses un móvil, porque entra en reposo.
3. Configura ese ordenador como nodo de salida. La página de configuración muestra el menú correspondiente a su sistema. En Linux, ejecuta `sudo tailscale set --advertise-exit-node`.
4. Pulsa **Abrir en Tailscale** y autoriza el acceso: Ajustes de Machine, Editar ajustes de rutas, Usar como nodo de salida, Guardar. En el mismo menú, selecciona Desactivar la caducidad de la clave.

La página de configuración marca cada paso automáticamente. Si tienes un solo nodo de salida, el navegador empezará a usarlo enseguida. Si tienes varios, elige uno y pulsa **Usar este nodo de salida**.

## Comprueba la conexión

Pulsa **Pruébala**. La página muestra desde dónde se ve tu navegador en internet: la ciudad y el proveedor de internet.

## Si el ordenador de casa está apagado

El navegador se conectará directamente desde tu Machine y volverá a hacerlo desde tu casa cuando el ordenador esté encendido. ¿Has cerrado sesión en Tailscale? Pulsa **Volver a iniciar sesión**. Tailscale cierra la sesión de los dispositivos al cabo de 6 meses, a menos que desactives la caducidad de la clave. La página de configuración muestra la fecha.

## Deja de usarlo

Pulsa **Dejar de usarlo** para volver a conectarte directamente. **Cerrar también la sesión de Tailscale** también cierra la sesión de Tailscale en el navegador de tu Machine. La consola de administración de Tailscale lo mostrará como caducado, y podrás quitarlo desde allí.

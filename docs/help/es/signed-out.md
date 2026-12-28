---
title: Se cerró la sesión de un sitio
area: troubleshooting
summary: LinkedIn o X han cerrado la sesión de tu Machine. Vuelve a iniciarla, una vez o para siempre.
covers:
code: machine/setup/browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 2ba766b04ed62988
---
Los sitios como LinkedIn y X se abren en el navegador propio de tu Machine. A veces, un sitio cierra la sesión.

## Vuelve a iniciar sesión

En **Conexiones** y en la parte superior de tus tareas aparece que se ha cerrado la sesión. Pulsa **Inicia sesión aquí** e inicia sesión en una ventana pequeña del panel.

Marca **Guardar para la próxima vez** para volver a iniciar sesión con un solo toque si vuelve a ocurrir. La contraseña se guarda cifrada en tu Machine y la IA nunca la ve. Si tienes varias cuentas en un sitio, **Guardar como** te permite ponerle un nombre a esta cuenta (Trabajo, Personal). Si la tarea no especifica cuál usar, el cuadro de diálogo te lo pregunta.

## Contraseñas y códigos

Escribe tú las contraseñas. También tienes que introducir los códigos de verificación en dos pasos.

Los inicios de sesión guardados están en **Conexiones**, **Inicios de sesión**. **Olvidar** elimina uno. **Importar** los trae desde un gestor de contraseñas, mediante su propia página de exportación en el navegador de tu Machine o con un archivo de exportación.

## Si el sitio no te deja iniciar sesión o pide una comprobación para robots

LinkedIn, X y los sitios que usan una comprobación de Cloudflare suelen rechazar los inicios de sesión desde un navegador en la nube. En una Machine alojada, al iniciar sesión aparece **Inicia sesión desde tu conexión de casa**. Esta opción abre la página de configuración, donde el navegador de tu Machine puede conectarse a internet a través de tu conexión de casa con Tailscale o mediante tu propio proxy. Después, vuelve a iniciar sesión.

En tu propio ordenador no hace falta: su navegador ya está en casa.

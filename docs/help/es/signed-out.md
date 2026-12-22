---
title: Sesión cerrada en un sitio
area: troubleshooting
summary: LinkedIn o X han cerrado la sesión de tu Machine. Vuelve a iniciarla, una vez o para siempre.
covers:
code: browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 3b7fe95c562e7017
---
Los sitios como LinkedIn y X se consultan desde el navegador propio de tu Machine. A veces, un sitio cierra la sesión.

## Vuelve a iniciar sesión

**Conexiones** y la parte superior de tus tareas indican que la sesión está cerrada. Pulsa **Inicia sesión aquí** e inicia sesión en una ventana pequeña del panel.

Marca **Guardar para la próxima vez** para volver a iniciar sesión con un toque si vuelve a pasar. La contraseña se guarda cifrada en tu Machine y la IA nunca la ve. Si tienes varias cuentas en un mismo sitio, **Guardar como** le pone un nombre a esta cuenta (Trabajo, Personal), y el cuadro de diálogo te pregunta cuál usar cuando la tarea no lo indique.

## Contraseñas y códigos

Escribe tú las contraseñas. También tienes que introducir tú los códigos de verificación en dos pasos.

Los inicios de sesión guardados están en **Conexiones**, **Inicios de sesión**. **Olvidar** elimina uno. **Importar** permite traerlos desde un gestor de contraseñas, ya sea desde su página de exportación en el navegador de tu Machine o desde un archivo de exportación.

## Si el sitio no acepta el inicio de sesión o te pide comprobar que no eres un robot

LinkedIn, X y los sitios protegidos por una comprobación de Cloudflare a menudo no aceptan inicios de sesión desde un navegador en la nube. Si tu Machine está alojada, el inicio de sesión muestra **Inicia sesión desde tu conexión de casa**. Se abre la página de configuración, donde el navegador de tu Machine puede conectarse a internet a través de tu conexión de casa con Tailscale o de tu propio proxy. Después, vuelve a iniciar sesión.

En tu propio ordenador no hace falta: su navegador ya está en casa.

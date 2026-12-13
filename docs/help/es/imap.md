---
title: Otro correo (IMAP)
area: connections
summary: Correo de cualquier proveedor con IMAP, como iCloud, Yahoo, Fastmail, Telenet o tu propio dominio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f1b7e47f23568b5a
---
## Qué lee

Tu bandeja de entrada y la carpeta Enviados: los últimos 7 días al conectar la cuenta y, después, todos los mensajes nuevos. El correo nuevo llega a tu Machine en segundos si tu proveedor lo permite (la mayoría lo permite); si no, en un máximo de 5 minutos. También cuenta el correo que envías, así aprende cómo escribes y qué prometiste. No lee otras carpetas.

No cambia nada en tu buzón, salvo que guarda una copia de lo que envía The Machine en la carpeta Enviados. Los correos no se marcan como leídos.

También conserva el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, como conocimiento, nunca como tarea. Consulta [Archivos en tu correo](gmail.md#files-in-your-email).

## Qué puede hacer

Envía correos solo cuando pulsas **Enviar**, a través del servidor de correo de tu proveedor (SMTP) y con la misma contraseña. Guarda una copia en la carpeta Enviados. Las respuestas conservan el hilo y usa la firma de Ajustes o, si no hay ninguna, la que aparece al final de los correos que envías.

En los correos de Gmail puede aparecer una reacción con emoji. IMAP no puede enviar reacciones a correos.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Correo** y selecciona **Otro correo**.
2. Escribe tu dirección de correo y tu contraseña.
3. Pulsa **Conectar**.

Muchos proveedores requieren una contraseña de aplicación para las apps de correo, no tu contraseña habitual. Créala en los ajustes de tu cuenta:

- iCloud: una contraseña específica para apps en account.apple.com.
- Yahoo: Seguridad de la cuenta, Generar contraseña de aplicación.
- Fastmail: Ajustes, Privacidad y seguridad, Contraseñas de aplicación.
- Telenet: tu contraseña habitual de correo de Telenet.
- Zoho Mail con autenticación en dos pasos: una contraseña específica para aplicaciones en tu cuenta de Zoho, en Seguridad.
- Proton Mail: ejecuta Proton Mail Bridge en el mismo ordenador y usa la contraseña que muestra Bridge. Solo funciona con The Machine en ese mismo ordenador. The Machine muestra la huella digital del certificado de Bridge y solo confía en ese certificado.

Los ajustes del servidor se completan automáticamente para la mayoría de los proveedores. ¿No aparece el tuyo? Abre **Ajustes del servidor** e introduce los datos que proporciona tu proveedor para las apps de correo: los servidores IMAP y SMTP, sus puertos y el tipo de seguridad (SSL/TLS o STARTTLS). The Machine nunca se conecta sin TLS.

¿Usas el correo de Gmail o Microsoft, también con tu propio dominio? Selecciona **Gmail** o **Outlook**. Puedes iniciar sesión sin contraseña. Si escribes sus servidores en Ajustes del servidor, también se configurarán ahí: Microsoft ya no permite que las apps de correo usen contraseñas.

¿Has escrito una dirección de Microsoft 365? El formulario lo detecta y muestra **Iniciar sesión con Microsoft** en lugar del campo de contraseña. Se abre la página de inicio de sesión de Outlook. Si no la detecta en unos segundos, el formulario de contraseña seguirá disponible.

## Si deja de funcionar

- **El servidor de correo rechazó la contraseña**: la has cambiado o se ha eliminado la contraseña de aplicación. Vuelve a conectar la cuenta con la contraseña nueva.
- **El servidor de correo rechazó la contraseña para enviar**: no se ha enviado nada. Vuelve a conectar la cuenta. Si sigue rechazando la contraseña, comprueba el servidor SMTP en Ajustes del servidor. Hasta entonces, solo leerá el correo.
- **No se pudo llegar al servidor de correo**: lo intentará de nuevo automáticamente. Si sigue fallando, comprueba el nombre del servidor en Ajustes del servidor.
- **El certificado del servidor de correo es para** otro nombre: los servicios de alojamiento compartido suelen responder con el nombre de su propio servidor. Escribe el nombre que aparece en Ajustes del servidor. The Machine nunca omite la comprobación del certificado.

## Quitar la cuenta

**Conexiones**, abre la cuenta, **Detalles** y luego **Desconectar**. Dejará de leer el correo y conservará lo que ya había importado. Elimina también la contraseña de aplicación en la cuenta de tu proveedor.

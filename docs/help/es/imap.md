---
title: Otro correo (IMAP)
area: connections
summary: Correo de cualquier proveedor con IMAP, como iCloud, Yahoo, Fastmail, Telenet o tu propio dominio.
covers: connector:imap
code: machine/sources/imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 317aed59bd1697b4
---
## Qué lee

Tu bandeja de entrada y la carpeta Enviados: los últimos 7 días al conectar y, después, todo el correo nuevo. El correo nuevo llega a tu Machine en unos segundos si tu proveedor lo permite (la mayoría lo hacen); si no, tarda hasta 5 minutos. También cuenta el correo que envías, para que aprenda cómo escribes y qué has prometido. No lee otras carpetas.

No cambia nada en tu buzón, salvo que guarda una copia de lo que envía The Machine en la carpeta Enviados. El correo no se marca como leído.

También guarda el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos como conocimiento, nunca como una tarea. Consulta [Archivos en tu correo](gmail.md#files-in-your-email).

## Qué puede hacer

Envía correos solo con tu visto bueno, a través del servidor de correo de tu proveedor (SMTP) y con la misma contraseña. Guarda una copia en la carpeta Enviados. Las respuestas mantienen el hilo y usa la firma de Ajustes o, si no tienes ninguna, la que aparece al final de los correos que envías.

En los correos de Gmail puede aparecer una reacción con emoji. IMAP no permite enviar reacciones a los correos.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Correo** y elige **Otro correo**.
2. Introduce tu dirección de correo y contraseña.
3. Pulsa **Conectar**.

Muchos proveedores requieren una contraseña de aplicación para las apps de correo, no tu contraseña habitual. Créala en los ajustes de tu cuenta:

- iCloud: una contraseña específica para apps en account.apple.com.
- Yahoo: Seguridad de la cuenta, Generar contraseña de aplicación.
- Fastmail: Ajustes, Privacidad y seguridad, Contraseñas de aplicación.
- Telenet: tu contraseña habitual de correo de Telenet.
- Zoho Mail con autenticación en dos pasos: una contraseña específica para aplicaciones en Seguridad, dentro de tu cuenta de Zoho.
- Proton Mail: ejecuta Proton Mail Bridge en el mismo ordenador y usa la contraseña que muestra Bridge. Solo funciona con The Machine en ese mismo ordenador. The Machine muestra la huella digital del certificado de Bridge y solo confía en ese certificado.

La mayoría de los proveedores tienen los ajustes del servidor ya completados. ¿No aparece el tuyo? Abre **Ajustes del servidor** e introduce los datos que tu proveedor indica para las apps de correo: los servidores IMAP y SMTP, sus puertos y el tipo de seguridad (SSL/TLS o STARTTLS). The Machine nunca se conecta sin TLS.

¿Usas Gmail o el correo de Microsoft, también con tu propio dominio? Elige **Gmail** o **Outlook**. No requieren contraseña para iniciar sesión. Si introduces sus servidores en Ajustes del servidor, también te llevará a ese inicio de sesión: Microsoft ya no acepta contraseñas de las apps de correo.

¿Has introducido una dirección de Microsoft 365? El formulario lo detecta y muestra **Iniciar sesión con Microsoft** en lugar del campo de contraseña. Se abre la pantalla de inicio de sesión de Outlook. Si no lo detecta en unos segundos, el formulario de contraseña seguirá disponible.

## Si deja de funcionar

- **El servidor de correo rechazó la contraseña**: la has cambiado o se ha eliminado la contraseña de aplicación. Vuelve a conectarlo con la nueva contraseña.
- **El servidor de correo rechazó la contraseña para enviar**: no se ha enviado nada. Vuelve a conectarlo. Si sigue rechazando la contraseña, comprueba el servidor SMTP en Ajustes del servidor. Mientras tanto, solo lee el correo.
- Si un envío falla y muestra una dirección, significa que tu servidor de correo la ha rechazado. No se ha enviado nada a nadie. Corrige o elimina esa dirección y vuelve a enviar el correo.
- **El servidor de correo no puede aceptar el correo ahora**: lo ha intentado durante una hora, pero no ha enviado nada. Pulsa **Volver a enviar** más tarde.
- **No se pudo llegar al servidor de correo**: volverá a intentarlo automáticamente. Si sigue fallando, comprueba el nombre del servidor en Ajustes del servidor.
- **El certificado del servidor de correo es para** otro nombre: en los alojamientos compartidos, a menudo el servidor responde con su propio nombre. Introduce el nombre que aparece en Ajustes del servidor. The Machine nunca omite la comprobación del certificado.

## Eliminarlo

Abre **Conexiones**, selecciona la cuenta y pulsa **Detalles** y luego **Desconectar**. Dejará de leer el correo, pero conservará lo que ya había importado. Elimina también la contraseña de aplicación en la configuración de tu proveedor.

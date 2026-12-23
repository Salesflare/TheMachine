---
title: Otro correo (IMAP)
area: connections
summary: Correo de cualquier proveedor con IMAP, como iCloud, Yahoo, Fastmail, Telenet o tu propio dominio.
covers: connector:imap
code: imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 66c4ef3e3147267a
---
## Qué lee

Tu bandeja de entrada y la carpeta Enviados: los últimos 7 días cuando lo conectas y, después, todo el correo nuevo. El correo nuevo llega a tu Machine en unos segundos si tu proveedor lo permite, como hacen la mayoría; si no, llega en un máximo de 5 minutos. También cuenta el correo que envías, así aprende cómo escribes y qué prometiste. No lee las demás carpetas.

No cambia nada en tu buzón, salvo que guarda una copia de lo que envía The Machine en la carpeta Enviados. El correo no se marca como leído.

También conserva el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos como conocimiento, nunca como una tarea. Consulta [Archivos en tu correo](gmail.md#files-in-your-email).

## Qué puede hacer

Solo envía correo con tu visto bueno, a través del servidor de correo de tu proveedor (SMTP) y con la misma contraseña. Guarda una copia en la carpeta Enviados. Las respuestas mantienen el hilo y usa la firma de Ajustes o, si no tienes una, la que aparece al final de tus correos enviados.

Las reacciones con emojis de Gmail pueden aparecer en el correo. IMAP no permite enviar reacciones.

## Conectarlo

1. En el panel de control, abre **Conexiones**, luego **Correo** y elige **Otro correo**.
2. Escribe tu dirección de correo y tu contraseña.
3. Pulsa **Conectar**.

Muchos proveedores requieren una contraseña de aplicación para las apps de correo, no tu contraseña habitual. Créala en los ajustes de tu cuenta:

- iCloud: crea una contraseña específica para apps en account.apple.com.
- Yahoo: ve a Account security y selecciona Generate app password.
- Fastmail: ve a Settings, Privacy and security y App passwords.
- Telenet: usa tu contraseña habitual de correo de Telenet.
- Zoho Mail con la autenticación en dos pasos: crea una contraseña específica para aplicaciones en Security, dentro de tu cuenta de Zoho.
- Proton Mail: ejecuta Proton Mail Bridge en el mismo ordenador y usa la contraseña que muestra Bridge. Solo funciona con The Machine en ese mismo ordenador. The Machine muestra la huella digital del certificado de Bridge y solo confía en ese certificado.

La mayoría de los proveedores ya tienen configurados los ajustes del servidor. ¿No encuentras el tuyo? Abre **Ajustes del servidor** y escribe los datos que tu proveedor indica para las apps de correo: los servidores IMAP y SMTP, sus puertos y el tipo de seguridad (SSL/TLS o STARTTLS). The Machine nunca se conecta sin TLS.

¿Usas Gmail o el correo de Microsoft, también con tu propio dominio? Elige **Gmail** o **Outlook**. Puedes iniciar sesión sin contraseña. Si escribes sus servidores en Ajustes del servidor, se usarán igualmente: Microsoft ya no acepta contraseñas de las apps de correo.

¿Has escrito una dirección de Microsoft 365? El formulario te lo indicará y mostrará **Iniciar sesión con Microsoft** en lugar del campo de contraseña. Se abrirá la pantalla de inicio de sesión de Outlook. ¿No la encuentra en unos segundos? El formulario de contraseña seguirá disponible.

## Si deja de funcionar

- **El servidor de correo rechazó la contraseña**: la has cambiado o se ha eliminado la contraseña de aplicación. Vuelve a conectarlo con la nueva contraseña.
- **El servidor de correo rechazó la contraseña para enviar**: no se ha enviado nada. Vuelve a conectarlo. Si la sigue rechazando, comprueba el servidor SMTP en Ajustes del servidor. Hasta entonces, solo leerá el correo.
- Si un envío falla y aparece una dirección, significa que tu servidor de correo la ha rechazado. No se ha enviado nada a nadie. Corrige o elimina esa dirección y vuelve a enviar el mensaje.
- **El servidor de correo no acepta el envío ahora mismo**: lo ha intentado durante una hora y no se ha enviado nada. Pulsa **Volver a enviar** más tarde.
- **No se pudo llegar al servidor de correo**: lo volverá a intentar automáticamente. Si sigue fallando, comprueba el nombre del servidor en Ajustes del servidor.
- **El certificado del servidor de correo es para** otro nombre: los servicios de alojamiento compartido suelen responder con el nombre de su propio servidor. Escribe el nombre que aparece en Ajustes del servidor. The Machine nunca omite la comprobación del certificado.

## Desconectarlo

Abre **Conexiones**, selecciona la cuenta, pulsa **Detalles** y luego **Desconectar**. Dejará de leer el correo, pero conservará lo que ya haya importado. Elimina también la contraseña de aplicación en la cuenta de tu proveedor.

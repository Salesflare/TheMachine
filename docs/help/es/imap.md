---
title: Otro correo (IMAP)
area: connections
summary: Correo de cualquier proveedor con IMAP, como iCloud, Yahoo, Fastmail, Telenet o tu propio dominio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f2c704a3ee11c221
---
## Qué lee

Tu bandeja de entrada y la carpeta Enviados: los últimos 7 días al conectar y, después, todo el correo nuevo. El correo nuevo llega a tu Machine en unos segundos si tu proveedor lo permite, como hacen la mayoría, o en un máximo de 5 minutos. También cuenta el correo que envías, para que aprenda cómo escribes y qué prometiste. No lee otras carpetas.

No cambia nada en tu buzón, salvo que guarda una copia de lo que envía The Machine en la carpeta Enviados. El correo no se marca como leído.

También guarda como conocimiento el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos, nunca como tareas. Consulta [Archivos en tu correo](gmail.md#files-in-your-email).

## Qué puede hacer

Envía correos solo con tu visto bueno, a través del servidor de correo de tu proveedor (SMTP) y con la misma contraseña. Guarda una copia en la carpeta Enviados. Las respuestas mantienen el hilo y usa la firma de Ajustes o, si no tienes una, la que aparece al final de tus correos enviados.

Puede mostrar una reacción con emoji de Gmail en el correo. IMAP no permite enviar reacciones a correos.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Correo** y elige **Otro correo**.
2. Escribe tu dirección de correo y tu contraseña.
3. Pulsa **Conectar**.

Muchos proveedores requieren una contraseña de aplicación para las apps de correo, en lugar de tu contraseña habitual. Créala en los ajustes de tu cuenta del proveedor:

- iCloud: una contraseña específica para apps en account.apple.com.
- Yahoo: Seguridad de la cuenta, Generar contraseña de aplicación.
- Fastmail: Ajustes, Privacidad y seguridad, Contraseñas de aplicación.
- Telenet: tu contraseña habitual de correo de Telenet.
- Zoho Mail con autenticación en dos pasos: una contraseña específica para aplicaciones en tu cuenta de Zoho, en Seguridad.
- Proton Mail: ejecuta Proton Mail Bridge en el mismo ordenador y usa la contraseña que muestra Bridge. Solo funciona si The Machine está en ese mismo ordenador. The Machine muestra la huella digital del certificado de Bridge y solo confía en ese certificado.

Los ajustes del servidor ya están completados para la mayoría de los proveedores. ¿No encuentras el tuyo? Abre **Ajustes del servidor** y escribe los datos que proporciona tu proveedor para las apps de correo: los servidores IMAP y SMTP, sus puertos y el tipo de seguridad (SSL/TLS o STARTTLS). The Machine nunca se conecta sin TLS.

¿Usas Gmail o el correo de Microsoft, también con tu propio dominio? Elige **Gmail** o **Outlook**. Puedes iniciar sesión sin contraseña. Si escribes los servidores en Ajustes del servidor, también aparecerán ahí: Microsoft ya no acepta contraseñas de las apps de correo.

¿Has escrito una dirección de Microsoft 365? El formulario te lo indica y muestra **Iniciar sesión con Microsoft** en lugar del campo de contraseña. Se abrirá el inicio de sesión de Outlook. Si no lo detecta en unos segundos, seguirá apareciendo el formulario de contraseña.

## Si deja de funcionar

- **El servidor de correo rechazó la contraseña**: la has cambiado o se ha eliminado la contraseña de aplicación. Vuelve a conectar la cuenta con la nueva contraseña.
- **El servidor de correo rechazó la contraseña al enviar**: no se ha enviado nada. Vuelve a conectar la cuenta; si sigue rechazando la contraseña, comprueba el servidor SMTP en Ajustes del servidor. Hasta entonces, solo lee el correo.
- **No se pudo llegar al servidor de correo**: vuelve a intentarlo automáticamente. Si sigue fallando, comprueba el nombre del servidor en Ajustes del servidor.
- **El certificado del servidor de correo corresponde a** otro nombre: los servicios de alojamiento compartido suelen responder con el nombre de su propio servidor. Escribe el nombre que aparece en Ajustes del servidor. The Machine nunca omite la comprobación del certificado.

## Desconectarlo

**Conexiones**, abre la cuenta, **Detalles** y luego **Desconectar**. Dejará de leer el correo y conservará lo que ya ha recibido. Elimina también la contraseña de aplicación en la cuenta de tu proveedor.

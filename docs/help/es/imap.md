---
title: Otro correo (IMAP)
area: connections
summary: Correo de cualquier proveedor con IMAP, como iCloud, Yahoo, Fastmail, Telenet o tu propio dominio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 94d50e5b6f908354
---
## Qué lee

Tu bandeja de entrada y la carpeta Enviados: los últimos 7 días al conectarla y, después, todos los correos nuevos. Los correos nuevos llegan a tu Machine en unos segundos si tu proveedor lo permite (la mayoría sí); si no, en un máximo de 5 minutos. También cuenta el correo que envías, para que aprenda cómo escribes y qué prometiste. No lee otras carpetas.

No cambia nada en tu buzón, salvo que guarda una copia de lo que envía The Machine en la carpeta Enviados. El correo no se marca como leído.

## Qué puede hacer

Solo envía correo cuando pulsas **Enviar**, a través del servidor de correo de tu proveedor (SMTP) y con la misma contraseña. Guarda una copia en la carpeta Enviados. Las respuestas mantienen el hilo y usa la firma de **Ajustes** o, si no tienes ninguna, la que aparece al final de los correos que envías.

Las reacciones con emojis de Gmail pueden aparecer en sus correos. IMAP no puede enviar reacciones por correo.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Correo** y elige **Otro correo**.
2. Escribe tu dirección de correo y tu contraseña.
3. Pulsa **Conectar**.

Muchos proveedores exigen una contraseña de aplicación para las apps de correo, en lugar de tu contraseña habitual. Créala en los ajustes de tu cuenta:

- iCloud: una contraseña específica para apps en account.apple.com.
- Yahoo: Account security, Generate app password.
- Fastmail: Settings, Privacy and security, App passwords.
- Telenet: tu contraseña habitual de correo de Telenet.
- Zoho Mail con la verificación en dos pasos: una contraseña específica para aplicaciones en Security, dentro de tu cuenta de Zoho.
- Proton Mail: ejecuta Proton Mail Bridge en el mismo ordenador y usa la contraseña que muestra Bridge. Solo funciona si The Machine está en ese mismo ordenador. The Machine muestra la huella digital del certificado de Bridge y solo confía en ese certificado.

La mayoría de los proveedores ya tienen configurados los ajustes del servidor. ¿No encuentras el tuyo? Abre **Ajustes del servidor** e introduce los datos que proporciona tu proveedor para las apps de correo: los servidores IMAP y SMTP, sus puertos y el tipo de seguridad (SSL/TLS o STARTTLS). The Machine nunca se conecta sin TLS.

¿Usas Gmail o el correo de Microsoft, también en tu propio dominio? Elige **Gmail** o **Outlook**. Puedes iniciar sesión sin contraseña. Los servidores que hayas escrito en **Ajustes del servidor** también se usan allí: Microsoft ya no acepta contraseñas de las apps de correo.

Si escribes una dirección de Microsoft 365, el formulario te lo indica y muestra **Iniciar sesión con Microsoft** en lugar del campo de contraseña. Se abrirá el inicio de sesión de Outlook. Si no se encuentra en unos segundos, el formulario de contraseña seguirá disponible.

## Si deja de funcionar

- **El servidor de correo rechazó la contraseña**: la has cambiado o se ha eliminado la contraseña de aplicación. Vuelve a conectarlo con la nueva contraseña.
- **El servidor de correo rechazó la contraseña para enviar correos**: no se ha enviado nada. Vuelve a conectarlo; si sigue rechazándola, comprueba el servidor SMTP en **Ajustes del servidor**. Hasta entonces, solo lee el correo.
- **No se pudo llegar al servidor de correo**: lo intenta de nuevo automáticamente. Si sigue fallando, comprueba el nombre del servidor en **Ajustes del servidor**.
- **El certificado del servidor de correo es para** otro nombre: en los alojamientos compartidos, el servidor suele responder con su propio nombre. Escribe el nombre que aparece en **Ajustes del servidor**. The Machine nunca omite la comprobación del certificado.

## Desconectarlo

Abre **Conexiones**, selecciona la cuenta y pulsa **Detalles** y luego **Desconectar**. Dejará de leer el correo y conservará lo que ya haya importado. Elimina también la contraseña de aplicación desde tu proveedor.

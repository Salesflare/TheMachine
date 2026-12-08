---
title: Otro correo (IMAP)
area: connections
summary: Correo de cualquier proveedor con IMAP, como iCloud, Yahoo, Fastmail, Telenet o tu propio dominio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: c79df568c98adee5
---
## Qué lee

Tu bandeja de entrada y la carpeta Enviados: los últimos 7 días cuando lo conectas y, después, todo el correo nuevo. El correo nuevo llega a tu Machine en unos segundos si tu proveedor lo permite (la mayoría lo permiten); si no, en un máximo de 5 minutos. El correo que envías también cuenta, para que aprenda cómo escribes y qué has prometido. No lee otras carpetas.

No se modifica nada en tu buzón, salvo que se guarda una copia de lo que envía The Machine en la carpeta Enviados. El correo no se marca como leído.

## Qué puede hacer

Solo envía correo cuando pulsas Enviar, a través del servidor de correo de tu proveedor (SMTP) y con la misma contraseña. Se guarda una copia en la carpeta Enviados. Las respuestas se mantienen en el mismo hilo y tu firma será la de Ajustes o, si no tienes una, la que aparece al final del correo que envías.

## Conectarlo

1. En el panel, abre **Conexiones**, luego **Correo** y elige **Otro correo**.
2. Escribe tu dirección de correo y tu contraseña.
3. Pulsa **Conectar**.

Muchos proveedores exigen una contraseña de aplicación para las apps de correo, en lugar de tu contraseña habitual. Créala en los ajustes de cuenta de tu proveedor:

- iCloud: una contraseña específica para apps en account.apple.com.
- Yahoo: Seguridad de la cuenta, Generar contraseña de aplicación.
- Fastmail: Ajustes, Privacidad y seguridad, Contraseñas de aplicación.
- Telenet: tu contraseña habitual de correo de Telenet.
- Zoho Mail con la autenticación en dos pasos: una contraseña específica para aplicaciones en tu cuenta de Zoho, en Seguridad.
- Proton Mail: ejecuta Proton Mail Bridge en el mismo ordenador y usa la contraseña que muestra Bridge. Solo funciona con The Machine en ese mismo ordenador. The Machine muestra la huella digital del certificado de Bridge y solo confía en ese certificado.

Los ajustes del servidor se completan automáticamente para la mayoría de los proveedores. ¿No encuentras el tuyo? Abre **Ajustes del servidor** e introduce los datos que tu proveedor indica para las apps de correo: los servidores IMAP y SMTP, sus puertos y la seguridad (SSL/TLS o STARTTLS). The Machine nunca se conecta sin TLS.

¿Usas Gmail o el correo de Microsoft, incluso con tu propio dominio? Elige **Gmail** o **Outlook**. Puedes iniciar sesión sin contraseña. Si introduces los servidores en Ajustes del servidor, también se aplican ahí: Microsoft ya no acepta contraseñas de apps de correo.

¿Has escrito una dirección de Microsoft 365? El formulario te lo indica y muestra **Iniciar sesión con Microsoft** en lugar del campo de contraseña. Se abre la página de inicio de sesión de Outlook. Si no lo detecta en unos segundos, el formulario de contraseña seguirá disponible.

## Si deja de funcionar

- **El servidor de correo rechazó la contraseña**: la has cambiado o se ha eliminado la contraseña de aplicación. Vuelve a conectarlo con la nueva contraseña.
- **El servidor de correo rechazó la contraseña** al enviar: no se ha enviado nada. Vuelve a conectarlo; si sigue rechazándola, comprueba el servidor SMTP en Ajustes del servidor. Hasta entonces, solo leerá el correo.
- **No se pudo llegar al servidor de correo**: lo vuelve a intentar automáticamente. Si sigue fallando, comprueba el nombre del servidor en Ajustes del servidor.
- **El certificado del servidor de correo es para** otro nombre: los alojamientos compartidos suelen responder con el nombre de su propio servidor. Escribe el nombre que aparece en Ajustes del servidor. The Machine nunca omite la comprobación del certificado.

## Quitar la conexión

**Conexiones**, abre la cuenta, **Detalles** y luego **Desconectar**. Dejará de leer el correo y conservará lo que ya haya recibido. Elimina también la contraseña de aplicación en tu proveedor.

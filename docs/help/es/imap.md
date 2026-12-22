---
title: Otro correo (IMAP)
area: connections
summary: Correo de cualquier proveedor con IMAP, como iCloud, Yahoo, Fastmail, Telenet o tu propio dominio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 6236ae213c0f5607
---
## Qué lee

Tu bandeja de entrada y la carpeta Enviados: los últimos 7 días cuando la conectas y, después, todos los mensajes nuevos. El correo nuevo llega a tu Machine en unos segundos si tu proveedor lo permite (la mayoría lo hacen); si no, en un máximo de 5 minutos. También cuenta el correo que envías, así aprende cómo escribes y qué prometiste. No lee otras carpetas.

No cambia nada en tu buzón, salvo que guarda una copia de lo que envía The Machine en la carpeta Enviados. El correo no se marca como leído.

También conserva el texto de los archivos PDF, Word, Excel y PowerPoint adjuntos a tus correos como conocimiento, nunca como una tarea. Consulta [Archivos en tu correo](gmail.md#files-in-your-email).

## Qué puede hacer

Envía correos solo con tu visto bueno, a través del servidor de correo de tu proveedor (SMTP) y con la misma contraseña. Guarda una copia en la carpeta Enviados. Las respuestas conservan el hilo y tu firma es la de Ajustes o, si no has configurado ninguna, la que aparece al final de los correos que envías.

Puede mostrar en el correo una reacción con emoji de Gmail. IMAP no puede enviar reacciones a los correos.

## Cómo conectarlo

1. En el panel, abre **Conexiones**, luego **Correo** y elige **Otro correo**.
2. Escribe tu dirección de correo y tu contraseña.
3. Pulsa **Conectar**.

Muchos proveedores requieren una contraseña de aplicación para las aplicaciones de correo, no tu contraseña habitual. Créala en los ajustes de tu cuenta:

- iCloud: una contraseña específica para apps en account.apple.com.
- Yahoo: Seguridad de la cuenta, Generar contraseña de aplicación.
- Fastmail: Ajustes, Privacidad y seguridad, Contraseñas de aplicaciones.
- Telenet: tu contraseña habitual de correo de Telenet.
- Zoho Mail con la autenticación en dos pasos: una contraseña específica para aplicaciones en tu cuenta de Zoho, en Seguridad.
- Proton Mail: ejecuta Proton Mail Bridge en el mismo ordenador y usa la contraseña que muestra Bridge. Solo funciona con The Machine en ese mismo ordenador. The Machine muestra la huella digital del certificado de Bridge y solo confía en ese certificado.

La configuración del servidor ya está completada para la mayoría de los proveedores. ¿No encuentras el tuyo? Abre **Ajustes del servidor** e introduce los datos que tu proveedor indica para las aplicaciones de correo: los servidores IMAP y SMTP, sus puertos y el tipo de seguridad (SSL/TLS o STARTTLS). The Machine nunca se conecta sin TLS.

¿Usas Gmail o el correo de Microsoft, también con tu propio dominio? Elige **Gmail** o **Outlook**. Puedes iniciar sesión sin contraseña. Si escribes sus servidores en Ajustes del servidor, también se usarán esas opciones: Microsoft ya no acepta contraseñas de aplicaciones de correo.

¿Has escrito una dirección de Microsoft 365? El formulario lo detecta y muestra **Iniciar sesión con Microsoft** en lugar del campo de contraseña. Se abrirá la página de inicio de sesión de Outlook. ¿No se detecta en unos segundos? El formulario de contraseña seguirá disponible.

## Si deja de funcionar

- **El servidor de correo rechazó la contraseña**: la has cambiado o se ha eliminado la contraseña de aplicación. Vuelve a conectarlo con la nueva contraseña.
- **El servidor de correo rechazó la contraseña para enviar**: no se ha enviado nada. Vuelve a conectarlo; si sigue rechazándola, comprueba el servidor SMTP en Ajustes del servidor. Hasta entonces, solo lee el correo.
- Si un envío falla y aparece una dirección, significa que el servidor de correo la ha rechazado. No se ha enviado nada a nadie. Corrige o elimina esa dirección y vuelve a enviar el correo.
- **El servidor de correo no acepta el envío en este momento**: lo ha intentado durante una hora y no se ha enviado nada. Pulsa **Volver a enviar** más tarde.
- **No se pudo llegar al servidor de correo**: lo vuelve a intentar automáticamente. Si sigue fallando, comprueba el nombre del servidor en Ajustes del servidor.
- **El certificado del servidor de correo es para** otro nombre: con el alojamiento compartido, a menudo el servidor responde con su propio nombre. Escribe el nombre que aparece en Ajustes del servidor. The Machine nunca omite la comprobación del certificado.

## Cómo desconectarlo

Abre **Conexiones**, selecciona la cuenta y pulsa **Detalles** y luego **Desconectar**. Dejará de leer el correo, pero conservará lo que ya había importado. Elimina también la contraseña de aplicación en la página de tu proveedor.

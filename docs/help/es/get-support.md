---
title: Contactar con soporte
area: troubleshooting
summary: Informa de un error desde el panel, escríbenos o deja que nuestro equipo revise tu Machine durante un día.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: f1bd4eb2de1b8794
---
## Escríbenos

Escribe a support@themachine.computer. Te responderá una persona.

En una Machine alojada, en el pie del panel aparece «¿Algo va mal?». Al seleccionarlo, se abre el formulario **Informar de un problema** de tu cuenta.

## Informar de un error

Abre **Ayuda** y selecciona **Informar de un error**. También encontrarás un botón **Informar de un error** en los mensajes de error.

1. Explica qué ha pasado.
2. Añade una captura si te ayuda: **Hacer una captura** del panel o **Adjuntar una imagen**.
3. Si puedes, deja activada la opción **Incluir un informe de soporte**. Añade versiones, comprobaciones y errores recientes, pero no mensajes, claves ni direcciones. También permite que nuestro equipo lea los registros y los ajustes de tu Machine durante 24 horas. Consulta [Acceso de soporte](get-support.md#support-access). Si no la marcas, solo se enviarán lo que hayas escrito y la captura.
4. Toca **Enviar**. El formulario se cierra al momento y el informe de soporte se envía automáticamente.

A partir de ahí, nos encargamos. Una Machine autohospedada puede enviar un informe cuando está en la Network. Si no, escríbenos.

También puedes contarle en el chat a tu Machine que algo va mal. Abrirá **Informar de un error** por ti, con tus palabras y un breve resumen ya escritos. No se envía nada hasta que toques **Enviar**.

Cuando arreglemos un error que hayas informado y tu Machine aplique la solución, te avisaremos una sola vez: con una breve notificación en el panel y un correo corto. Una Machine autohospedada recibirá el aviso cuando esté en la Network. En ese caso, recibirás el correo en cuanto esté disponible la versión con la solución. Te indicaremos cómo actualizarla ahora y si tu Machine se actualizará esta noche. La notificación del panel aparecerá cuando aplique la solución.

La notificación te pregunta si ya funciona. Toca **Ya funciona** o **Aún no está bien** para contarnos qué sigue fallando. Si te ayuda, puedes adjuntar una imagen. Se enviará como un informe nuevo, vinculado al primero. Toca **×** para cerrar la notificación sin responder.

¿No tienes conexión o has enviado varios informes seguidos? No se perderán. Tu Machine los guardará y los enviará más tarde automáticamente. Hasta entonces, aparecerán en **Esperando para salir**.

## Acceso de soporte

Nuestro equipo puede revisar tu Machine, pero solo si se lo permites. Si informas de un error con **Incluir un informe de soporte** activado, el acceso se activa al tocar **Enviar**. Si usas tu propio ordenador, tu Machine debe estar [vinculada a tu cuenta](friends.md).

- Solo lectura: registros, ajustes, versiones, cómo se sincroniza cada conexión y errores recientes, con los datos sensibles eliminados igual que en el informe de soporte. Nunca tus mensajes, claves, contraseñas ni quiénes son tus contactos.
- El acceso solo se activa cuando tu cuenta lo confirma y se desactiva de inmediato en tu Machine. Finaliza automáticamente al cabo de 24 horas. Mientras esté activo, aparece en **Ajustes**, **Seguridad**. Toca **Desactivar** para terminarlo ahora.
- Cada acceso queda registrado en Ajustes, **Actividad**, con la hora. Consulta [Actividad](activity.md).

## Desde tu propio ordenador

Ejecuta `assistant support-bundle`. Se guardará un archivo con las versiones, las comprobaciones de `assistant doctor`, los registros recientes y tus ajustes, sin claves, tokens, contraseñas ni direcciones. Revísalo y envíaselo a quien te esté ayudando.

Si el error está en la aplicación de código abierto, abre una incidencia en [GitHub](https://github.com/Salesflare/TheMachine/issues) y usa solo datos inventados.

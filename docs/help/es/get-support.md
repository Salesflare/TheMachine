---
title: Contactar con soporte
area: troubleshooting
summary: Informa de un error desde el panel, escríbenos o deja que nuestro equipo revise tu Machine durante un día.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 3ecee5046f94d791
---
## Escríbenos

Escribe a support@themachine.computer. Te responderá una persona.

## Informa de un error

Abre **Ayuda** y luego **Informar de un error**. También puedes pulsar **Informar de un error** en un mensaje de error.

1. Explica qué ha pasado.
2. Añade una captura de pantalla si te ayuda: **Hacer una captura** del panel o **Adjuntar una imagen**.
3. Si puedes, deja activada la opción **Incluir un informe de soporte**. Añade las versiones, comprobaciones y errores recientes, pero no los mensajes, las claves ni las direcciones, y permite que nuestro equipo lea los registros y ajustes de tu Machine durante 24 horas. Consulta [Acceso al soporte](get-support.md#support-access). Si desmarcas la opción, solo se envían lo que has escrito y la captura.
4. Pulsa **Enviar**. El formulario se cierra enseguida y el informe de soporte se envía automáticamente después.

Nos ocupamos del resto. Una Machine autoalojada puede enviar un informe cuando está conectada a la Network; si no, escríbenos.

También puedes contarle a tu Machine por el chat que algo va mal. Abrirá **Informar de un error** por ti, con tus palabras y un breve resumen ya escritos. No se envía nada hasta que pulses **Enviar**.

Cuando corrijamos un error que hayas notificado y tu Machine aplique la solución, te avisaremos una sola vez: con un mensaje breve en el panel y un correo breve. Una Machine autoalojada recibirá el aviso cuando se conecte a la Network. En ese caso, el correo llegará en cuanto esté disponible la versión con la solución, e incluirá cómo actualizar ahora y si tu Machine se actualizará sola esta noche. El mensaje del panel aparecerá cuando aplique la solución.

El mensaje te pregunta si ya funciona. Pulsa **Ya funciona** o **Aún no está bien** para contarnos qué sigue sin funcionar. Si te ayuda, puedes adjuntar una imagen. Se nos enviará como un informe nuevo, vinculado al primero. **×** cierra el mensaje sin enviar una respuesta.

¿No tienes conexión o has enviado varios informes seguidos? No se perderán. Tu Machine los guarda y los envía automáticamente más tarde. Mientras tanto, aparecen en **Esperando para salir**.

## Acceso al soporte

Nuestro equipo puede revisar tu Machine por ti, pero solo si se lo permites. Al informar de un error con **Incluir un informe de soporte** activado, el acceso se activa cuando pulsas **Enviar**. En tu propio ordenador, tu Machine debe estar [vinculada a tu cuenta](friends.md).

- Solo lectura: registros, ajustes, versiones, cómo se sincroniza cada conexión y errores recientes, anonimizados como en el informe de soporte. Nunca tus mensajes, claves, contraseñas ni quiénes son tus contactos.
- Solo se activa cuando tu cuenta lo confirma y se desactiva enseguida en tu Machine. Finaliza automáticamente al cabo de 24 horas. Mientras esté activado, puedes verlo en **Ajustes**, **Seguridad**: pulsa **Desactivar** para terminar el acceso ahora.
- Cada acceso aparece en **Ajustes**, **Actividad**, junto con la hora. Consulta [Actividad](activity.md).

## Desde tu propio ordenador

Ejecuta `assistant support-bundle`. Se guardará un archivo con las versiones, las comprobaciones de `assistant doctor`, los registros recientes y tus ajustes, sin claves, tokens, contraseñas ni direcciones. Revísalo y envíaselo a quien te esté ayudando.

Si has encontrado un error en la aplicación de código abierto, abre una incidencia en [GitHub](https://github.com/Salesflare/TheMachine/issues) y usa solo datos ficticios.

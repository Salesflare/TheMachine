---
title: Contactar con soporte
area: troubleshooting
summary: Informa de un error desde el panel, escríbenos o deja que nuestro equipo revise tu Machine durante un día.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
order: 9
translated: a044791932ae3291
---
## Escríbenos

Escribe a support@themachine.computer. Te responderá una persona.

## Informar de un error

Abre **Ayuda** y luego **Informar de un error**. También aparece un botón **Informar de un error** en los mensajes de error.

1. Cuéntanos qué ha fallado.
2. Añade una captura si ayuda: haz una **Hacer una captura** del panel o **Adjuntar una imagen**.
3. Si puedes, deja activada la opción **Incluir un informe de soporte**. Añade versiones, comprobaciones y errores recientes, pero no mensajes, claves ni direcciones, y permite que nuestro equipo lea los registros y ajustes de tu Machine durante 24 horas. Consulta [Acceso de soporte](get-support.md#support-access). Si no la marcas, solo se enviarán lo que escribas y la captura.
4. Pulsa **Enviar**. El formulario se cierra enseguida y el informe de soporte se envía automáticamente después.

Nos encargamos a partir de ahí. Una Machine autohospedada puede enviar un informe cuando está conectada a la Network; si no, escríbenos.

También puedes decirle a tu Machine en el chat que algo va mal. Abrirá **Informar de un error** por ti, con tus palabras y un breve resumen ya escritos. No se envía nada hasta que pulses **Enviar**.

Cuando corregimos un error que has notificado y tu Machine aplica la corrección, te avisamos una sola vez: con un mensaje breve en el panel y un correo breve. Una Machine autohospedada se entera cuando está conectada a la Network. En ese caso, recibirás el correo en cuanto se publique la versión con la corrección, con instrucciones para actualizarla ahora y detalles sobre si tu Machine se actualizará sola esta noche. El mensaje del panel aparece cuando aplica la corrección.

El mensaje te pregunta si ya funciona. Pulsa **Ya funciona** o **Aún no está bien** para contarnos qué sigue fallando, y añade una imagen si ayuda. Nos llegará como un informe nuevo vinculado al primero. **×** cierra el mensaje sin responder.

¿Estás sin conexión o has enviado muchos informes seguidos? No se pierde ninguno. Tu Machine los guarda y los envía automáticamente más tarde. Mientras tanto, aparecerán en **Esperando para salir**.

## Acceso de soporte

Nuestro equipo puede revisar tu Machine, pero solo si lo autorizas. Cuando notificas un error con **Incluir un informe de soporte** activado, el acceso se activa al pulsar **Enviar**. En tu propio ordenador, tu Machine debe estar [vinculada a tu cuenta](friends.md).

- Solo lectura: registros, ajustes, versiones, cómo se sincroniza cada conexión y errores recientes, depurados igual que el informe de soporte. Nunca incluye tus mensajes, claves, contraseñas ni quiénes son tus contactos.
- Solo se activa cuando tu cuenta lo confirma y se desactiva de inmediato en tu Machine. Finaliza automáticamente al cabo de 24 horas. Mientras esté activo, aparece en **Ajustes**, **Seguridad**: pulsa **Desactivar** para finalizarlo ahora.
- Cada acceso aparece en Ajustes, **Actividad**, junto con la hora. Consulta [Actividad](activity.md).

## Desde tu propio ordenador

Ejecuta `assistant support-bundle`. Se guardará un archivo con las versiones, las comprobaciones de `assistant doctor`, los registros recientes y tus ajustes, sin claves, tokens, contraseñas ni direcciones. Revísalo y envíaselo a quien te esté ayudando.

Si encuentras un error en la app de código abierto, abre una incidencia en [GitHub](https://github.com/Salesflare/TheMachine/issues), usando solo datos inventados.

---
title: Pedir ayuda
area: troubleshooting
summary: Informa de un error desde el panel, escríbenos o deja que nuestro equipo revise tu Machine durante un día.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 8cb27bcdaf480788
---
## Escríbenos

Escribe a support@themachine.computer. Te responderá una persona.

## Informar de un error

Abre **Ayuda** y luego **Informar de un error**. Los mensajes de error también incluyen un botón **Informar de un error**.

1. Cuenta qué ha pasado.
2. Añade una captura si sirve: usa **Hacer una captura** en el panel o **Adjuntar una imagen**.
3. Deja activado **Incluir un informe de soporte** si puedes. Añade versiones, comprobaciones y errores recientes, sin mensajes, claves ni direcciones, y permite que nuestro equipo lea los registros y ajustes de tu Machine durante 24 horas. Consulta [Acceso de soporte](get-support.md#support-access). Si no lo marcas, solo se envían lo que has escrito y la captura.
4. Pulsa **Enviar**. El formulario se cierra enseguida y el informe de soporte se envía automáticamente.

A partir de ahí, nos encargamos. Una Machine autoalojada puede enviar un informe cuando está en la Network; si no, escríbenos.

También puedes decirle a tu Machine por chat que algo no va bien. Abrirá **Informar de un error** por ti, con tus palabras y un breve resumen ya escritos. No se envía nada hasta que pulses **Enviar**.

Cuando solucionemos un error que hayas notificado y tu Machine aplique la solución, te avisaremos una sola vez: con un breve aviso en el panel y un correo breve. Una Machine autoalojada se enterará cuando esté en la Network. En ese caso, el correo llegará en cuanto esté disponible la versión con la solución, e indicará cómo actualizarla ahora y si tu Machine se actualizará sola esta noche. El aviso del panel aparecerá cuando aplique la solución.

El aviso te pregunta si ya funciona. Pulsa **Ya funciona** o **Aún no está bien** para contarnos qué sigue sin funcionar. Puedes adjuntar una imagen si sirve. Lo recibiremos como un informe nuevo, vinculado al primero. **×** cierra el aviso sin responder.

¿No tienes conexión o has enviado muchos informes seguidos? No se perderá ninguno. Tu Machine los guarda y los envía automáticamente más tarde. Hasta entonces, aparecen en **Esperando para salir**.

## Acceso de soporte

Nuestro equipo puede revisar tu Machine, pero solo si lo autorizas. Si notificas un error con **Incluir un informe de soporte** activado, el acceso se activa al pulsar **Enviar**. Si usas tu propio ordenador, tu Machine debe estar [vinculada a tu cuenta](friends.md).

- Solo lectura: registros, ajustes, versiones, cómo se sincroniza cada conexión y errores recientes, depurados igual que en el informe de soporte. Nunca incluye tus mensajes, claves, contraseñas ni quiénes son tus contactos.
- Solo se activa cuando tu cuenta lo confirma y se desactiva al instante en tu Machine. Finaliza automáticamente al cabo de 24 horas. Mientras está activo, aparece en **Ajustes**, **Seguridad**: pulsa **Desactivar** para finalizarlo ahora.
- Cada acceso queda registrado en **Ajustes**, **Actividad**, con la hora. Consulta [Actividad](activity.md).

## Desde tu propio ordenador

Ejecuta `assistant support-bundle`. Se guardará un archivo con las versiones, las comprobaciones de `assistant doctor`, los registros recientes y tus ajustes, sin claves, tokens, contraseñas ni direcciones. Revísalo y envíaselo a quien te esté ayudando.

Si encuentras un error en la app de código abierto, abre una incidencia en [GitHub](https://github.com/Salesflare/TheMachine/issues), solo con datos inventados.

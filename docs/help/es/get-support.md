---
title: Contactar con soporte
area: troubleshooting
summary: Informa de un error desde el panel, escríbenos o deja que nuestro equipo revise tu Machine durante un día.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: 7b7407ccd97daf31
---
## Escríbenos

Escribe a support@themachine.computer. Te responderá una persona.

En una Machine alojada, el pie del panel incluye «¿Algo va mal?», que abre el formulario **Informar de un problema** de tu cuenta.

## Informar de un error

Abre **Ayuda** y luego **Informar de un error**. Los mensajes de error también incluyen un botón **Informar de un error**.

1. Cuéntanos qué ha fallado.
2. Añade una captura si ayuda: **Hacer una captura** del panel o **Adjuntar una imagen**.
3. Si puedes, deja activada la opción **Incluir un informe de soporte**. Añade versiones, comprobaciones y errores recientes, pero no mensajes, claves ni direcciones, y permite que nuestro equipo lea los registros y ajustes de tu Machine durante 24 horas. Consulta [Acceso de soporte](get-support.md#support-access). Si no la marcas, solo se envían lo que has escrito y la captura.
4. Toca **Enviar**. El formulario se cierra de inmediato y el informe de soporte se envía automáticamente.

A partir de ahí nos encargamos. Una Machine autoalojada puede enviar un informe cuando está en la Network. Si no, escríbenos.

También puedes decirle a tu Machine en el chat que algo va mal. Abrirá **Informar de un error** por ti, con tus palabras y un breve resumen ya escritos. No se envía nada hasta que toques **Enviar**.

Cuando corrijamos un error que hayas comunicado y tu Machine aplique la corrección, te avisaremos una sola vez: con un aviso breve en el panel y un correo breve. Una Machine autoalojada se enterará cuando esté en la Network.

El aviso pregunta si ya funciona. Toca **Ya funciona** o **Aún no está bien** para contarnos qué sigue fallando. Si ayuda, puedes adjuntar una imagen. Nos llegará como un nuevo informe, vinculado al primero. **×** cierra el aviso sin responder.

¿No tienes conexión o has enviado muchos informes seguidos? No se perderán. Tu Machine los guarda y los envía más tarde automáticamente. Hasta entonces, aparecen en **Esperando para salir**.

## Acceso de soporte

Nuestro equipo puede revisar tu Machine por ti, pero solo si lo permites. Cuando informas de un error con **Incluir un informe de soporte** activado, el acceso se activa al tocar **Enviar**. Si usas tu propio ordenador, tu Machine debe estar [vinculada a tu cuenta](friends.md).

- Solo lectura: registros, ajustes, versiones, cómo se sincroniza cada conexión y errores recientes, depurados igual que en el informe de soporte. Nunca incluye tus mensajes, claves, contraseñas ni quiénes son tus contactos.
- Solo se activa cuando tu cuenta lo confirma y se desactiva de inmediato en tu Machine. Caduca automáticamente al cabo de 24 horas. Mientras está activo, puedes verlo en **Ajustes**, **Seguridad**. Toca **Desactivar** para terminar el acceso de inmediato.
- Cada consulta queda registrada en **Ajustes**, **Actividad**, junto con la hora. Consulta [Actividad](activity.md).

## Desde tu propio ordenador

Ejecuta `assistant support-bundle`. Se guardará un archivo con las versiones, las comprobaciones de `assistant doctor`, los registros recientes y tus ajustes, sin claves, tokens, contraseñas ni direcciones. Revísalo y envíaselo a quien te ayude.

Si encuentras un error en la app de código abierto, abre una incidencia en [GitHub](https://github.com/Salesflare/TheMachine/issues) y usa solo datos ficticios.

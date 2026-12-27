---
title: Contactar con soporte
area: troubleshooting
summary: Informa de un error desde el panel, escríbenos o permite que nuestro equipo revise tu Machine durante un día.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 06b58e830789e37b
---
## Escríbenos

Escribe a support@themachine.computer. Te responderá una persona.

## Informar de un error

Abre **Ayuda** y luego **Informar de un error**. También hay un botón **Informar de un error** en los mensajes de error.

1. Cuéntanos qué ha fallado.
2. Añade una captura si ayuda: **Hacer una captura** del panel o **Adjuntar una imagen**.
3. Si puedes, deja activada la opción **Incluir un informe de soporte**. Añade las versiones, las comprobaciones y los errores recientes, pero no los mensajes, las claves ni las direcciones. Además, permite que nuestro equipo lea los registros y los ajustes de tu Machine durante 24 horas. Consulta [Acceso de soporte](get-support.md#support-access). Si no la marcas, solo se envían lo que has escrito y la captura.
4. Pulsa **Enviar**. El formulario se cierra enseguida y el informe de soporte se envía automáticamente después.

Nos ocupamos de lo demás. Una Machine autohospedada puede enviar el informe cuando está en la Network. Si no, el formulario te lo indica y **Escribe un correo** abre un correo para nosotros con lo que has escrito.

También puedes decirle a tu Machine en el chat que algo va mal. Abrirá **Informar de un error** por ti, con tus palabras y un breve resumen ya escritos. No se envía nada hasta que pulses **Enviar**.

Cuando solucionemos un error que hayas informado y tu Machine aplique la solución, te avisaremos una sola vez: con un breve aviso en el panel y un correo corto. Una Machine autohospedada recibirá el aviso cuando esté en la Network. En ese caso, el correo llega en cuanto esté lista la versión con la solución. Te indicará cómo actualizar ahora y si tu Machine se actualizará esta noche por su cuenta. El aviso del panel aparecerá cuando aplique la solución.

El aviso te pregunta si ya funciona. Pulsa **Ya funciona** o **Aún no está bien** para contarnos qué sigue fallando. Puedes añadir una imagen si ayuda. Se enviará como un nuevo informe, vinculado al primero. **×** cierra el aviso sin responder.

¿No tienes conexión o has enviado varios informes seguidos? No se pierde ninguno. Tu Machine los guarda y los envía automáticamente más tarde. Mientras tanto, aparecen en **Esperando para salir**.

## Acceso de soporte

Nuestro equipo puede revisar tu Machine por ti, pero solo si se lo permites. Si informas de un error con **Incluir un informe de soporte** activado, el acceso se habilita al pulsar **Enviar**. En tu propio ordenador, tu Machine debe estar [vinculada a tu cuenta](friends.md).

- Solo lectura: registros, ajustes, versiones, cómo se sincroniza cada conexión y errores recientes, depurados igual que en el informe de soporte. Nunca tus mensajes, claves, contraseñas ni quiénes son tus contactos.
- El acceso solo se activa cuando tu cuenta lo confirma y se desactiva inmediatamente en tu Machine. Finaliza automáticamente después de 24 horas. Mientras esté activo, puedes verlo en **Ajustes**, **Seguridad**. Pulsa **Desactivar** para finalizarlo ahora.
- Cada acceso aparece en **Ajustes**, **Actividad**, junto con la hora. Consulta [Actividad](activity.md).

## Desde tu propio ordenador

Ejecuta `assistant support-bundle`. Se guardará un archivo con las versiones, las comprobaciones de `assistant doctor`, los registros recientes y tus ajustes, sin claves, tokens, contraseñas ni direcciones. Revísalo y envíaselo a quien te esté ayudando.

Si encuentras un error en la app de código abierto, abre un informe en [GitHub](https://github.com/Salesflare/TheMachine/issues) y usa solo datos inventados.

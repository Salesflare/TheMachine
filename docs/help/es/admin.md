---
title: Papeleo
area: graph
summary: Lo que has pedido, lo que aún puedes devolver, tus suscripciones y contratos, y todas tus compras, a partir de tu correo.
covers: tab:admin
code: machine/admin/whose.py, machine/admin/pace.py, machine/admin/cost.py, machine/admin/currencies.py, machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/payers.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/payments.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: df2dc22d5b7c25f7
---
**Papeleo** aparece en la barra lateral cuando conectas un buzón. Es privado: no se comparte nada con un equipo ni con un Fleet.

Tu Machine encuentra los pedidos, las facturas, los recibos, los paquetes y las garantías en tu correo, y agrupa en una misma línea lo que corresponde a cada compra. No tienes que rellenar nada.

Un pedido aparece en una sola línea, sin importar quién escriba: la plataforma, la tienda que vende en ella, el servicio de pago o la empresa de paquetería. La línea muestra primero la plataforma y después la tienda.

Una empresa de paquetería suele indicar solo la tienda. El paquete se agrupa con el pedido cuyo número aparece junto al suyo en uno de tus correos, o con el único pedido de esa tienda al que puede corresponder. Si podría corresponder a dos pedidos, queda aparte. Cuando ya ha llegado o hace tiempo que nadie ha escrito sobre él, solo puedes encontrarlo por su número o por la empresa de paquetería.

## Qué aparece en la página

Cada tipo tiene su propia pestaña. Si no hay nada en una pestaña, no aparece. El buscador de arriba busca entre todas tus compras.

- **En camino**: paquetes que aún no han llegado, con los que tienes que recoger arriba, la fecha indicada por la tienda y un enlace para seguir el paquete, si la empresa de transporte lo ofrece. Los que ya deberían haber llegado aparecen aparte, en **Ya debería haber llegado**.
- **Devoluciones**: lo que ha llegado y aún puedes devolver, hasta qué día y, arriba, lo que vence antes. Lo que ya has devuelto o te han reembolsado no aparece. Si un correo solo indica «30 días desde la entrega», se calcula la fecha y se muestra en la línea.
La garantía que se menciona en un correo aparece al abrir la compra.
- **Suscripciones**: lo que pagas de forma periódica, con el próximo cobro y el precio. Arriba aparece lo que requiere tu atención antes: una prueba que termina, el último día para cancelar o una subida de precio.
- **Justificantes**: también revisiones y certificados. Tarjetas regalo y saldo en tienda con su valor, la próxima revisión del coche o de la caldera, permisos y certificados, con lo que antes caduca arriba. Pulsa **Lo he usado** cuando gastes un justificante. No aparecen los códigos promocionales.
- **Todo**: todas tus compras, de la más reciente a la más antigua. Busca por producto, tienda, número de pedido o número de serie.

Pulsa una línea para ver qué se sabe de esa compra y qué correo lo indica. Desde ahí también puedes abrir sus archivos.

Cuando una actualización le enseña algo nuevo, como justificantes o revisiones, vuelve a revisar una vez los correos que ya había leído, solo para eso y mientras no la estés usando.

Al principio, tu Machine lee poco a poco el correo del último año, empezando por los dos últimos meses. Empieza después de que tengas tus primeras tareas. Con IA incluida o con tu propio plan de ChatGPT, tarda uno o dos días. Con un plan de Claude o una clave de API, hasta dos semanas. La página indica hasta dónde ha llegado y cuándo estará todo listo.

Solo lee mientras no hayas usado más de la mitad de la IA incluida del mes. Después, solo lee el correo nuevo. El resto lo lee cuando empieza el mes siguiente.

Con tu propia clave de API, lee el correo con un modelo pequeño y económico, por un coste total de aproximadamente un dólar. Si tu proveedor no tiene un modelo suficientemente bueno, no lee nada hasta que pulses **Empezar a leer**. La página indica primero cuánto cuesta leer el último año y, después, el correo nuevo. Si cambias a otro modelo principal, vuelve a preguntarte.

Aquí no aparecen los pedidos que tus clientes hacen a tu empresa. Tampoco las facturas de clientes a quienes llevas la contabilidad: una factura de una empresa que no conoces solo cuenta como tuya si hay pocas empresas de ese tipo.

## Cuando llega un paquete

Tu Machine marca un paquete como recibido cuando lo indica la tienda o la empresa de paquetería, o cuando empiezas a devolverlo. Muchos nunca lo indican, así que pulsa la casilla de la línea: **Ha llegado**. La fecha que cuenta es la prevista, y desde entonces empiezan los plazos de devolución o garantía que se cuentan a partir de la entrega. **Marcar todo como recibido** lo hace con todo lo que ya debería haber llegado.

Una semana después de la fecha prevista, si nadie ha escrito sobre algún problema, el paquete pasa a **Probablemente ya ha llegado**, más abajo en la misma pestaña, durante un mes. Pulsa la casilla si ha llegado o **Sigue de camino** si no: volverá arriba durante otro mes. Si llega un correo nuevo sobre el paquete, también volverá arriba. Si el paquete está dañado, se ha perdido o se ha devuelto a la tienda, permanece en la lista hasta que envíen otro o te devuelvan el dinero, durante un máximo de cuatro meses.

## Lo que añades tú

**Añadir una compra**, junto al buscador, sirve para lo que no aparece en ningún correo: una tienda de barrio o un recibo en papel. Escribe los datos o selecciona una foto o un PDF del recibo. Tu Machine lo lee y rellena el formulario. Revísalo y guárdalo. El recibo queda adjunto a la compra.

Abre algo que hayas comprado para añadir lo que no aparece en ningún correo:

- **Añadir garantía o número de serie**: el último día de garantía, el número de serie y la garantía o el recibo en PDF o en una foto. El archivo queda adjunto a la compra.
- **Añadir a una compra**: un paquete o una garantía que aparezca por separado se añade a lo que compraste por esas fechas.
- **Separar**: un correo que trata de otra cosa pasa a tener su propia línea.
- **¿Es el mismo pedido?**: si la plataforma y una tienda podrían haber escrito sobre el mismo pedido, pero nada lo confirma, la línea te lo pregunta. Ábrela para ver el otro y responder que sí o que no.

**Deshacer** revierte cualquiera de estas acciones.

## Manuales

Abre algo que hayas comprado y pulsa **Buscar el manual**. Tu Machine hace una búsqueda en Internet con solo el nombre del producto y enlaza el manual si lo encuentra en la web del fabricante. El enlace queda adjunto a la compra. Si no está segura, te lo indica. Nunca busca manuales por su cuenta y solo ofrece esta opción para productos cuyo modelo aparece en el correo.

## Suscripciones

La lista incluye lo que tu Machine ha leído en el correo y lo que ha encontrado la rutina **Suscripciones y pruebas**, una sola vez cada cosa y con el nombre por el que se conoce. Para que aparezca una línea, debe haber pruebas de que el pago se repite: el correo lo indica o los pagos se hacen con regularidad. Una factura suelta aparece en **Otras facturas**; una recarga o un paquete de datos para un viaje, en **Todo**.

Lo que no se puede cancelar también aparece en **Otras facturas**: impuestos, la Seguridad Social o la aportación obligatoria por ley a una mutua. También aparece lo que un servicio de pago retiene de los pagos de tus clientes y una factura anual que solo indica el nombre de la empresa. Un pago que recibes no es un gasto y no aparece en la página.

Un producto que aparece con dos nombres, el de la marca y el de la empresa que está detrás, aparece en una sola línea. Lo mismo ocurre con un producto cuyo servicio de pago envía recibos junto a los suyos: lo que pulses o cambies en uno se aplica a ambos. Algo que pagas a través de una tienda de aplicaciones aparece con su propio nombre, no con el de la tienda.

Después de una actualización que vuelve a ordenar todo, aparece **Ordenando tus suscripciones de nuevo** en la página. Los totales pueden cambiar hasta que desaparezca.

Los pagos solo se atribuyen a la empresa que indica el correo, no al portal o la gestoría que lo envió. Si un pago es muy superior al coste habitual de una línea, no se suma a esa línea: aparece en **Todo** como **No está claro**.

Si el importe solo aparece en un PDF adjunto, se añade cuando se lee el PDF. **No se encontró el importe** significa que no hay ningún dato legible que lo indique: abre el correo para verlo. Si se conoce una factura de 0.00, no aparece en las listas hasta que haya un importe.

Una línea sin pagos en los últimos 13 meses se queda solo si tiene algo próximo, como el fin de una prueba o una renovación, mientras siga vigente un contrato o mientras la empresa siga enviando facturas. Si no se da ninguno de esos casos, aparece en **Todo** y vuelve por sí sola cuando llega el siguiente pago. Una línea en la que hayas pulsado **Mantener** o que hayas cambiado se queda.

Se excluyen los correos de Spam o de la Papelera, y los correos cuyo remitente no puede ser la empresa que mencionan. También aparecen los contratos de luz, agua, internet y móvil, junto con tu consumo cuando la factura anual lo indica.

Si un correo solo indica las condiciones, como «12 meses, con dos meses de preaviso», se calculan la fecha de finalización y el último día para cancelar, y se indican en la línea. En los seguros y otros contratos que se renuevan automáticamente, las fechas pasan al siguiente periodo.

Abre una suscripción y pulsa **Mantener**, **Dar de baja** o **Ya cancelada**. Es la misma decisión que la tarea de la rutina **Suscripciones y pruebas**: lo que mantengas aquí no se te preguntará allí hasta que cambie el precio.

Al pulsar **Dar de baja**, se abre la página para cancelar o se prepara un borrador para pedir la cancelación. El borrador solo se envía si lo envías tú. Pulsa **Ya cancelada** cuando se haya hecho.

**Ya cancelada** elimina el próximo cobro y, desde entonces, excluye la línea de los totales. Se queda en **Suscripciones** hasta el último día que has pagado, como «Termina el 4 de enero», y después pasa a **Todo**. **Deshacer** en la línea la restablece. Una tarea pendiente sobre ella se cierra.

Si después te cobran, la línea vuelve arriba: **Se te cobró después de cancelar**, con el pago. La última factura del periodo que todavía usaste no cuenta como tal.

Si tienes una o varias empresas, la lista se divide según quién paga: cada empresa y **Personal**. Se usa el nombre que aparece en la factura o, si no aparece, el buzón al que llegó. Abre una línea y selecciona otra opción en **Pagado por** para cambiarla. A partir de entonces, ese proveedor se queda en esa opción.

Cada grupo indica cuánto cuesta aproximadamente al mes y al año, en la moneda en la que más compras. Si hay un gráfico, muestra lo que has pagado: la media de los meses completos desde el primer pago y el total del último año.

Las facturas cuyo importe varía se cuentan según su media. Si una empresa envía varias al mes, se muestra el total del último mes completo; si tienes dos números de cliente, aparecen dos líneas. **Antes** indica cuánto costaba una línea antes de la subida de precio. Se muestra en color si la subida fue del 5 % o más.

Las demás monedas se convierten con los tipos de cambio diarios del Banco Central Europeo. Las líneas cuyo periodo, precio o moneda se desconoce no se incluyen en el total. Las facturas que envías a tus clientes no aparecen en la lista. Una factura que una de tus empresas envía a otra se cuenta como gasto de esta última.

**Pagado cada mes** muestra cuánto costó cada uno de los últimos doce meses. Cada factura y su recibo se cuentan una sola vez. Una factura que pagas semanas después se cuenta en el mes de la factura, no en el mes del pago. Pulsa una barra para ver el importe. El mes en curso aparece con una barra discontinua. Los grupos con pagos en menos de seis meses no muestran gráfico.

Una suscripción que ha terminado desaparece de la lista automáticamente, igual que una que no haya generado ningún cobro durante un periodo y medio.

## Otras facturas

Facturas de empresas que no son suscripciones, como las de una gestoría, impuestos, la Seguridad Social, un profesional autónomo o un colegio. Aparece una línea por empresa, según quién pague, con el total de sus facturas del último año, cuántas hay y la fecha de la última. Pulsa una línea para ver las facturas. Las facturas de una empresa que aparece en Suscripciones están en la línea correspondiente, al abrirla.

Si tienes una empresa, selecciona otra en **Pagado por** en una línea abierta para trasladarla junto con todas sus facturas. Las facturas futuras también aparecerán allí.

El total de un grupo solo incluye los importes que conoce tu Machine, en tu moneda, e indica cuántas facturas no se han contado. Lo que compras una sola vez, como una estancia en un hotel, un trayecto en taxi o algo en una tienda, aparece en **Todo**. Un pago que recibes, un pago rechazado o un extracto no son facturas. No tienes que mantener esta lista al día: tu Machine no puede consultar tu banco, así que no indica qué queda por pagar.

## Si algo no está bien

Si el nombre, el importe, la fecha o quién paga, **Trabajo** o **Personal**, no son correctos, abre la línea y pulsa **…** y luego **Editar**. Los datos que introduzcas se conservan, aunque lleguen más correos.

Pulsa ✕ en una línea o ábrela y pulsa **…** y luego **Quitar**. En las demás pestañas, solo la quita de esa lista. En **Todo**, quita la compra entera. No vuelve a aparecer, aunque lleguen más correos. **Deshacer** la restablece.

**No está claro** te indica qué puedes resolver por tu cuenta. Abre la línea:

- Si ningún correo indica que ha llegado: introduce la fecha límite para devolverlo.
- Si solo hay una factura y el remitente nunca te ha enviado nada más, pulsa **Esto es mío** o **…** y luego **Quitar**.
- Si un pago es muy superior a lo habitual de esa empresa: haz lo mismo.

Si no queda clara la moneda de un importe, se conserva el símbolo del correo, como $24.00, y se cuenta en dólares estadounidenses. La excepción es que los otros pedidos de la tienda indiquen de qué dólar se trata o que la tienda esté en tu país.

Solo se cuentan importes en monedas de otros países cuando el correo indica la moneda junto al importe. Si no se indica ninguna moneda, el importe se muestra como un número y no se incluye en los totales, a menos que lo aclaren la dirección de la tienda, la cuenta bancaria para pagar o sus otros correos.

## Paquetes con retraso

Si un paquete lleva tres días o más de retraso respecto a la fecha indicada por la tienda y esta no te ha escrito desde entonces, recibirás una tarea para preguntar dónde está. Se cierra sola cuando llega el paquete o la tienda te escribe.

Una factura nunca aparece como pagada sin un recibo u otra prueba. Si eliminas un correo, también desaparece lo que procedía de él.

También puedes preguntarle a **Preguntar** cosas como «¿Dónde compré el móvil y cuánto me costó?». Lo mismo ocurre con Claude, ChatGPT y otras IA que hayas conectado con **Mensajes** activado. Consulta [Conecta otras IA](ai-connections.md).

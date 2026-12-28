---
title: Papeleo
area: graph
summary: Lo que has pedido, lo que aún puedes devolver, lo que está en garantía, tus suscripciones y contratos y todas tus compras, a partir de tu correo.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/payers.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/near.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: f7fa58c381e90dcb
---
**Papeleo** es una función experimental. Cuando está activada en tu Machine, aparece en la barra lateral. Es privada: no se comparte nada con un equipo ni con un Fleet.

Tu Machine encuentra los pedidos, las facturas, los recibos, los paquetes y las garantías en tu correo, y agrupa en una misma línea lo que corresponde a cada compra. No tienes que rellenar nada.

Un pedido aparece en una sola línea, sin importar quién escriba: la plataforma, la tienda que vende en ella, el servicio de pago o la empresa de paquetería. La línea muestra primero la plataforma y después la tienda.

## Qué aparece en la página

Cada tipo tiene su propia pestaña. Si no hay nada en una pestaña, no aparece. El buscador de arriba busca entre todas tus compras.

- **En camino**: paquetes que aún no han llegado, con los que tienes que recoger arriba, la fecha indicada por la tienda y un enlace para seguir el paquete, si la empresa de transporte lo ofrece. Los que ya deberían haber llegado aparecen aparte, en **Ya debería haber llegado**.
- **Devoluciones y garantía**: hasta qué día se puede devolver cada compra, con la que tenga la fecha más próxima arriba. Si un correo solo dice «30 días desde la entrega», se calcula la fecha y se indica en la línea.
Debajo, lo que está en garantía y hasta cuándo, con la garantía y la factura a un toque.
- **Suscripciones**: lo que pagas de forma periódica, con el próximo cobro y el precio. Arriba aparece lo que requiere tu atención antes: una prueba que termina, el último día para cancelar o una subida de precio.
- **Justificantes**: también revisiones y certificados. Tarjetas regalo y saldo en tienda con su valor, la próxima revisión del coche o de la caldera, permisos y certificados, con lo que antes caduca arriba. Pulsa **Lo he usado** cuando gastes un justificante. No aparecen los códigos promocionales.
- **Todo**: todas tus compras, de la más reciente a la más antigua. Busca por producto, tienda, número de pedido o número de serie.

Pulsa una línea para ver qué se sabe de esa compra y qué correo lo indica. Desde ahí también puedes abrir sus archivos.

Cuando una actualización le enseña algo nuevo, como justificantes o revisiones, vuelve a revisar una vez los correos que ya había leído, solo para eso y mientras no la estés usando.

Al principio, tu Machine lee poco a poco el último año de correo, empezando por los dos últimos meses. Con tu propio plan de ChatGPT tarda uno o dos días; con Included AI, unas semanas. En la página se indica hasta dónde ha llegado y cuándo estará listo el resto.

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

La lista incluye lo que tu Machine ha encontrado en tu correo y lo que ha encontrado la rutina **Suscripciones y pruebas**, una sola vez cada elemento. También incluye los contratos de luz, agua, internet y teléfono, con el consumo si aparece en la factura anual.

Si un correo solo indica las condiciones, como «12 meses, con dos meses de preaviso», se calculan la fecha de finalización y el último día para cancelar, y se indican en la línea. En los seguros y otros contratos que se renuevan automáticamente, las fechas pasan al siguiente periodo.

Abre una suscripción y pulsa **Mantener** o **Cancelar**. Es una sola decisión, también para la tarea de la rutina: si la mantienes aquí, no te preguntará allí, salvo que cambie el precio. **Cancelar** te lleva a la página para cancelarla o crea un borrador para pedir la cancelación. No se envía hasta que lo envíes tú.

Si tienes una o varias empresas, la lista se divide según quién paga: cada empresa y **Personal**. Se usa el nombre que aparece en la factura o, si no aparece, el buzón al que llegó. Abre una línea y selecciona otra opción en **Pagado por** para cambiarla. A partir de entonces, ese proveedor se queda en esa opción.

Cada grupo muestra un coste anual aproximado. Solo se tienen en cuenta los pagos periódicos con un precio conocido. Se excluyen las facturas cuyo importe cambia cada vez y las líneas cuyo periodo o precio no está claro; el total indica cuántas hay. Las facturas que envías a tus clientes no aparecen en la lista.

Las suscripciones que terminan o dejan de cobrarte desaparecen de la lista por sí solas.

## Lo que se acerca

Encima de tus tareas, aparece una línea discreta con lo que vence pronto: el último día para devolver algo (tres días antes), un justificante o el último día para cancelar (dos semanas antes), o una revisión (un mes antes). La fecha de fin de una garantía solo aparece mientras haya una tarea abierta sobre ese producto. Aparecen como máximo dos líneas al día, una sola vez cada una. No son tareas y nunca envían notificaciones. Pulsa una para abrirla aquí o ✕ para cerrarla.

## Si algo no está bien

Si el nombre, el importe, la fecha o el área de Trabajo o Personal son incorrectos, abre la línea y pulsa **Corregir**. Los cambios que hagas se conservan, aunque lleguen más correos.

Pulsa ✕ en una línea o ábrela y pulsa **No es correcto**. En las demás pestañas, esto solo la quita de esa lista. En **Todo**, quita la compra entera. No volverá a aparecer, aunque lleguen más correos. **Deshacer** la recupera.

**No está claro** te indica qué puedes resolver por tu cuenta. Abre la línea:

- Si ningún correo indica que ha llegado: introduce la fecha límite para devolverlo.
- Si solo hay una factura de un remitente que nunca te ha enviado nada más, pulsa **Esto es mío** o **No es correcto**.

Si no se sabe con claridad cuál es la moneda, se conserva el símbolo del correo, como en $24.00, salvo que los otros pedidos de la tienda o el país indiquen a qué dólar se refiere.

## Paquetes con retraso

Si un paquete lleva tres días o más de retraso respecto a la fecha indicada por la tienda y esta no te ha escrito desde entonces, recibirás una tarea para preguntar dónde está. Se cierra sola cuando llega el paquete o la tienda te escribe.

Una factura nunca aparece como pagada sin un recibo u otra prueba. Si eliminas un correo, también desaparece lo que procedía de él.

Ask también puede responder preguntas sobre tus compras, como «¿dónde compré el móvil y cuánto me costó?».

---
title: Papeleo
area: graph
summary: Lo que has pedido, lo que aún puedes devolver, lo que está en garantía, tus suscripciones y contratos y todas tus compras, a partir de tu correo.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: e7044095bec12566
---
**Papeleo** es una función experimental. Cuando está activada en tu Machine, aparece en la barra lateral. Es privada: no se comparte nada con un equipo ni con un Fleet.

Tu Machine encuentra los pedidos, las facturas, los recibos, los paquetes y las garantías en tu correo, y agrupa en una misma línea lo que corresponde a cada compra. No tienes que rellenar nada.

## Qué aparece en la página

- **En camino**: paquetes que aún no han llegado. Los que tienes que recoger aparecen primero. También verás la fecha indicada por la tienda y un enlace para seguir el paquete, si la empresa de transporte ofrece uno. Un paquete sobre el que nadie ha escrito durante un mes desaparece de esta lista.
- **Se puede devolver**: hasta qué día puedes devolver una compra. Primero aparece la que vence antes. Si un correo solo dice «30 días desde la entrega», se calcula la fecha y se indica en la línea.
- **En garantía**: hasta cuándo, con la garantía y la factura a un toque.
- **Suscripciones y contratos**: lo que pagas periódicamente, con el próximo cargo, el precio y el coste anual total. Primero aparece lo que requiere tu atención antes: una prueba que termina, el último día para cancelar o una subida de precio.
- **Todas las compras**: de la más reciente a la más antigua. Busca por producto, tienda, número de pedido o número de serie.

Pulsa una línea para ver qué se sabe de esa compra y qué correo lo indica. Desde ahí también puedes abrir sus archivos.

Al principio, tu Machine lee poco a poco el último año de correo, empezando por los dos últimos meses. Con tu propio plan de ChatGPT tarda uno o dos días; con Included AI, unas semanas. En la página se indica hasta dónde ha llegado y cuándo estará listo el resto.

## Suscripciones

La lista incluye lo que tu Machine ha encontrado en tu correo y lo que ha encontrado la rutina **Suscripciones y pruebas**, una sola vez cada elemento. También incluye los contratos de luz, agua, internet y teléfono, con el consumo si aparece en la factura anual.

Abre una suscripción y pulsa **Mantener** o **Cancelar**. Es una sola decisión, también para la tarea de la rutina: si la mantienes aquí, no te preguntará allí, salvo que cambie el precio. **Cancelar** te lleva a la página para cancelarla o crea un borrador para pedir la cancelación. No se envía hasta que lo envíes tú.

Las suscripciones que terminan o dejan de cobrarte desaparecen de la lista por sí solas.

## Si algo no está bien

Pulsa ✕ en una línea o ábrela y pulsa **No es correcto**. En las listas anteriores a **Todas las compras**, solo desaparece de esa lista. En **Todas las compras**, desaparece la compra entera. No vuelve a aparecer, aunque lleguen más correos sobre ella. Pulsa **Deshacer** para recuperarla.

**No está claro** te indica qué puedes resolver por tu cuenta. Abre la línea:

- Si ningún correo indica que ha llegado: introduce la fecha límite para devolverlo.
- Si solo hay una factura de un remitente que nunca te ha enviado nada más, pulsa **Esto es mío** o **No es correcto**.

Si no se sabe con claridad cuál es la moneda, se conserva el símbolo del correo, como en $24.00, salvo que los otros pedidos de la tienda o el país indiquen a qué dólar se refiere.

## Paquetes con retraso

Si un paquete lleva tres días o más de retraso respecto a la fecha indicada por la tienda y esta no te ha escrito desde entonces, recibirás una tarea para preguntar dónde está. Se cierra sola cuando llega el paquete o la tienda te escribe.

Una factura nunca aparece como pagada sin un recibo u otra prueba. Si eliminas un correo, también desaparece lo que procedía de él.

Ask también puede responder preguntas sobre tus compras, como «¿dónde compré el móvil y cuánto me costó?».

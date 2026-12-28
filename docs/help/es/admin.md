---
title: Administración
area: graph
summary: Qué has pedido, qué puedes devolver todavía y hasta cuándo, qué está en garantía y todas tus compras, desde tu correo.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: 3d5a9fae82eca10d
---
**Administración** es una función experimental. Cuando está activada en tu Machine, aparece en la barra lateral. Es privada: no se comparte nada con un equipo ni con un Fleet.

Tu Machine encuentra los pedidos, las facturas, los recibos, los paquetes y las garantías en tu correo, y agrupa en una misma línea lo que corresponde a cada compra. No tienes que rellenar nada.

## Qué aparece en la página

- **En camino**: paquetes que aún no han llegado. Los que tienes que recoger aparecen primero. También verás la fecha indicada por la tienda y un enlace para seguir el paquete, si la empresa de transporte ofrece uno. Un paquete sobre el que nadie ha escrito durante un mes desaparece de esta lista.
- **Se puede volver atrás**: hasta qué día puedes devolver cada compra, con las fechas más próximas primero. Si un correo solo dice «30 días desde la entrega», se calcula la fecha y se indica en la línea.
- **En garantía**: hasta cuándo, con la garantía y la factura a un toque.
- **Todas las compras**: de la más reciente a la más antigua. Busca por producto, tienda, número de pedido o número de serie.

Pulsa una línea para ver qué se sabe de esa compra y qué correo lo indica. Desde ahí también puedes abrir sus archivos.

Al principio, tu Machine revisa el último año poco a poco, empezando por los dos últimos meses. Tarda unas semanas, y la página indica hasta dónde ha llegado.

## Si algo no está bien

Pulsa ✕ en una línea o ábrela y pulsa **No es correcto**. En las tres primeras listas, solo la quita de esa lista. En **Todas las compras**, quita la compra entera. No volverá a aparecer, aunque lleguen más correos. **Deshacer** la recupera.

**No está claro** te indica qué puedes resolver por tu cuenta. Abre la línea:

- Si ningún correo confirma que el paquete ha llegado, indica el último día en que puedes devolverlo.
- Si solo hay una factura de un remitente que nunca te ha enviado nada más, pulsa **Esto es mío** o **No es correcto**.

Si no se sabe con claridad cuál es la moneda, se conserva el símbolo del correo, como en $24.00, salvo que los otros pedidos de la tienda o el país indiquen a qué dólar se refiere.

## Paquetes con retraso

Si un paquete lleva tres días o más de retraso respecto a la fecha indicada por la tienda y esta no te ha escrito desde entonces, recibirás una tarea para preguntar dónde está. Se cierra sola cuando llega el paquete o la tienda te escribe.

Una factura nunca aparece como pagada sin un recibo u otra prueba. Si eliminas un correo, también desaparece lo que procedía de él.

Ask también puede responder preguntas sobre tus compras, como «¿dónde compré el móvil y cuánto me costó?».

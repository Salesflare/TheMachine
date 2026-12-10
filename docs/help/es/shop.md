---
title: Comprar desde una tarea
area: cards
summary: Busca productos o vuelve a pedir algo que ya compraste y, después, revisa el pedido y paga en la tienda.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, reorder_app.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 74a0f0e536d75b47
---
## Elegir un producto

Toca **Hazlo** en una tarea para comprar algo. The Machine busca en Shop usando los datos del producto, tus preferencias, tu presupuesto y el país de envío que conoce. Si encuentra al menos dos opciones adecuadas, muestra una lista breve con fotos, tiendas y precios. Si no encuentra ninguna, te lo indica y deja la lista vacía.

Toca **Elegir** en un producto para abrir el proceso de compra. Comprueba allí el precio final y la entrega. La lista no garantiza que el artículo llegue en una fecha concreta. El producto que elijas conserva un enlace **Finalizar compra** para volver a él.

## Volver a pedir algo

En una tarea de [Volver a pedir](routines.md#templates), toca **Paga en la tienda**. The Machine busca el mismo producto y las mismas opciones en la misma tienda. Si el precio actual se acerca al que pagaste la última vez, abre el proceso de compra de la tienda con la misma cantidad. No necesitas iniciar sesión en Shop.

La tienda muestra el precio final, la entrega y las opciones de pago. Revísalo todo y paga allí. The Machine no realiza el pago ni ve los datos de tu tarjeta.

Si no hay una coincidencia exacta o no se puede finalizar la compra, el botón cambia a **Ver en la tienda**, un enlace a la página del artículo en la tienda.

Shop solo ve las palabras relacionadas con el producto. The Machine omite nombres, direcciones, teléfonos y números de pedido, y el texto de los propios productos nunca llega a la asistente que prepara la tarea.

## Iniciar sesión con Shop

La búsqueda funciona sin iniciar sesión. Si **Inicia sesión en Tienda** está disponible y conectado, el proceso de compra se abre con tu sesión de Shop. Tú eliges la dirección de entrega y apruebas cualquier pago con Shop Pay en el proceso de compra.

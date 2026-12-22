---
title: Compra desde una tarea
area: cards
summary: Busca productos o vuelve a pedir algo que ya compraste y, después, revisa y paga en la tienda.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, machine/routines/reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 9855fee079a9b26d
---
## Elige un producto

Toca **Hazlo** en una tarea para comprar algo. The Machine busca en Tienda con los detalles del producto, tus preferencias, el presupuesto y el país de envío que conoce. Si encuentra al menos dos buenas opciones, muestra una lista breve con imágenes, tiendas y precios. Si no, te lo indica y deja la lista vacía.

Toca **Elegir** en un producto para abrir el proceso de compra. Allí puedes comprobar el precio final y la entrega. La lista no confirma que el artículo vaya a llegar en una fecha determinada. La tarea del producto que elegiste conserva un enlace a **Finalizar compra** para que puedas volver a él.

## Vuelve a pedir algo

En una tarea de [Repetir pedidos](routines.md#templates), toca **Paga en la tienda**. The Machine busca el mismo producto y las mismas opciones en la misma tienda. Si el precio actual es parecido al que pagaste la última vez, abre el proceso de compra de la tienda con la misma cantidad. No necesitas iniciar sesión en Tienda.

La tienda muestra el precio final, la entrega y las opciones de pago. Revísalo todo y paga allí. The Machine no realiza el pago ni ve los datos de tu tarjeta.

Si no encuentra una coincidencia exacta o no se puede finalizar la compra, el botón pasa a ser **Ver en la tienda**, un enlace a la página del artículo en la tienda.

Tienda solo ve las palabras relacionadas con el producto. The Machine omite nombres, direcciones, teléfonos y números de pedido. El texto de los productos nunca llega a la asistente que prepara la tarea.

## Inicia sesión en Tienda

Puedes buscar sin iniciar sesión. Si **Inicia sesión en Tienda** está disponible y conectado, el proceso de compra se abre con tu sesión de Tienda. Tú eliges la dirección de entrega y das el visto bueno a cualquier pago con Shop Pay durante el proceso.

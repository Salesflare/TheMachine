---
title: Compra desde una tarea
area: cards
summary: Busca productos o vuelve a pedir algo que ya compraste y, después, revisa el pedido y paga en la tienda.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: f5df62ed8ce9fca1
---
## Elige un producto

Pulsa **Hazlo** en una tarea para comprar algo. The Machine busca en Shop usando los datos del producto, tus preferencias, tu presupuesto y el país de envío que conoce. Si encuentra al menos dos opciones que encajan, muestra una lista breve con imágenes, tiendas y precios. Si no encuentra ninguna, te lo dice y deja la lista vacía.

Pulsa **Elegir** en un producto para abrir la página de pago. Comprueba allí el precio final y la entrega. La lista no garantiza que el producto llegue para una fecha concreta. El producto que elijas conserva un enlace de **Finalizar compra** para volver a él.

## Vuelve a pedir algo

En una tarea de [Repetir pedidos](routines.md#templates), pulsa **Paga en la tienda**. The Machine busca el mismo producto y las mismas opciones en la misma tienda. Si el precio actual se parece al que pagaste la última vez, abre la página de pago de la tienda con la misma cantidad. No necesitas iniciar sesión en Shop.

La tienda muestra el precio final, la entrega y las opciones de pago. Revísalos y paga allí. The Machine no realiza el pago ni ve los datos de tu tarjeta.

Si no encuentra una coincidencia exacta o no se puede pagar desde allí, el botón se convierte en **Ver en la tienda**, un enlace a la página del producto en la tienda.

Shop solo ve las palabras del producto. The Machine omite nombres, direcciones, teléfonos y números de pedido. Además, el texto de los productos nunca llega a la asistente que prepara la tarea.

## Inicia sesión con Shop

Puedes buscar sin iniciar sesión. Si la opción **Inicia sesión en Tienda** está disponible y conectada, la página de pago se abre con tu sesión de Shop. Tú eliges la dirección de entrega y das el visto bueno a cualquier pago con Shop Pay durante el proceso de pago.

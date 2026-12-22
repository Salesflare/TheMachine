---
title: Shop from a to-do
area: cards
summary: Find products or reorder something you bought before, then review and pay at the store.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, machine/routines/reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
---
## Choose a product

Tap **Do it** on a to-do to buy something. The Machine searches Shop using the product details, preferences, budget and shipping country it knows. If it finds at least two good matches, it shows a short list with pictures, stores and prices. If it doesn't, it says so and leaves the list empty.

Tap **Choose** on a product to open its checkout. Check the final price and delivery there. The list doesn't confirm that an item will arrive by a certain date. The product you chose keeps a **Checkout** link, to go back to it.

## Buy something again

On a to-do from [Reorders](routines.md#templates), tap **Check out at the store**. The Machine looks for the same product and options at the same store. When the current price is close to what you paid last time, it opens the store's checkout with the same quantity. You don't need a Shop sign-in.

The store shows the final price, delivery and payment options. Review and pay there. The Machine doesn't submit payment or see your card details.

If there isn't an exact match, or checkout isn't available, the button turns into **Open at the store**, a link to the item's page at the store.

Shop sees only product words. The Machine leaves out names, addresses, phone and order numbers, and the products' own text never reaches the agent that prepares the to-do.

## Sign in with Shop

Search works without signing in. If **Sign in with Shop** is available and connected, checkout opens with your Shop sign-in. You choose the delivery address and approve any Shop Pay payment in checkout yourself.

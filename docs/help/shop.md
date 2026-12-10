---
title: Reorder with Shop
area: cards
summary: Open a checkout for something you bought before, then review it and pay at the store.
covers: connector:shop
code: connectors/shop.py, reorder_checkout.py, reorder_app.py, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again
---
## Open checkout

On a to-do from [Reorders](routines.md#templates), tap **Do it**. The Machine looks for the same product and options at the same store. When the current price is close to what you paid last time, it opens the store's checkout with the same quantity. You don't need a Shop sign-in.

The store shows the final price, delivery and payment options. Review and pay there. The Machine doesn't submit payment or see your card details.

If there isn't an exact match, or checkout isn't available, the original store link opens. **Open at the store** also takes you there directly.

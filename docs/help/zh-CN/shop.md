---
title: 从待办中购买商品
area: cards
summary: 搜索商品或重新购买之前买过的商品，然后在商店查看并付款。
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, reorder_app.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 74a0f0e536d75b47
---
## 选择商品

在待办上点击**执行**即可购买商品。The Machine会根据已知的商品详情、偏好、预算和配送国家/地区，在Shop中搜索。如果找到至少两个合适的商品，就会显示一份简短列表，包含图片、商店和价格。如果没有找到，就会告知你，并显示空列表。

点击商品上的**选择**即可打开结账页面。在那里确认最终价格和配送信息。列表不会保证商品会在某个日期前送达。你选择的商品会保留一个**结账**链接，方便你再次打开。

## 再次购买

在[重新订购](routines.md#templates)中的待办上，点击**在商店结账**。The Machine会在同一家商店查找相同的商品和选项。如果当前价格与你上次支付的价格相近，就会以相同数量打开商店的结账页面。无需登录Shop。

商店会显示最终价格、配送信息和付款选项。请在商店查看并付款。The Machine不会提交付款，也看不到你的银行卡详情。

如果找不到完全匹配的商品，或无法结账，按钮会变为**在商店中打开**，链接到该商品在商店的页面。

Shop只能看到商品相关文字。The Machine会省略姓名、地址、电话号码和订单号，商品本身的文字也不会传给负责准备待办的智能体。

## 使用Shop登录

无需登录即可搜索。如果**登录商店**可用且已连接，结账页面会以你的Shop登录状态打开。你可以自行选择配送地址，并在结账时批准任何Shop Pay付款。

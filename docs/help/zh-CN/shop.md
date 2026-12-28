---
title: 从待办中购买商品
area: cards
summary: 查找商品或再次购买之前买过的商品，然后前往商店查看并付款。
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, machine/routines/reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 9855fee079a9b26d
---
## 选择商品

点击待办中的**执行**来购买商品。The Machine会根据已知的商品详情、偏好、预算和配送国家/地区，在Shop中搜索。如果找到至少两个合适的商品，就会显示一份简短列表，其中包含图片、商店和价格。如果没有找到，The Machine会告知你，并显示空列表。

点击商品旁的**选择**，即可打开结账页面。在那里查看最终价格和配送信息。商品列表不会确认商品一定会在某个日期前送达。所选商品会保留一个**结账**链接，方便你返回结账页面。

## 再次购买

在[再次购买](routines.md#templates)中的待办里，点击**在商店结账**。The Machine会在同一家商店查找相同的商品和选项。如果当前价格与你上次支付的价格接近，就会打开商店的结账页面，并保留相同的数量。你无需登录Shop。

商店会显示最终价格、配送信息和付款选项。请在那里查看并付款。The Machine不会提交付款，也看不到你的银行卡详情。

如果没有完全匹配的商品，或无法结账，按钮会变为**在商店中打开**，链接到该商品在商店中的页面。

Shop只能看到商品相关的文字。The Machine会省略姓名、地址、电话号码和订单号，商品本身的文字也不会传给负责准备待办的助手。

## 登录Shop

无需登录即可搜索。如果**使用Shop登录**可用且已连接，结账页面会使用你的Shop登录状态打开。你需要在结账时自行选择配送地址，并批准任何Shop Pay付款。

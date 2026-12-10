---
title: 할 일에서 상품 구매하기
area: cards
summary: 상품을 찾거나 이전에 구매한 상품을 다시 주문한 다음, 스토어에서 확인하고 결제해요.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, reorder_app.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 74a0f0e536d75b47
---
## 상품 선택하기

상품을 구매하려면 할 일에서 **실행**을 탭해요. The Machine은 알고 있는 상품 정보, 선호 사항, 예산, 배송 국가를 바탕으로 Shop에서 상품을 검색해요. 조건에 맞는 상품이 두 개 이상 있으면 사진, 스토어, 가격이 포함된 짧은 목록을 보여줘요. 찾지 못하면 그 사실을 알리고 목록을 비워 둬요.

상품에서 **선택**을 탭하면 결제 페이지가 열려요. 여기서 최종 가격과 배송 정보를 확인해요. 목록에는 특정 날짜까지 상품이 도착한다고 표시되지 않아요. 선택한 상품에는 다시 열 수 있는 **결제** 링크가 남아요.

## 상품 다시 구매하기

[다시 주문](routines.md#templates)의 할 일에서 **매장에서 결제하기**를 탭해요. The Machine은 같은 스토어에서 같은 상품과 옵션을 찾아요. 현재 가격이 지난번에 지불한 가격과 비슷하면 같은 수량으로 스토어의 결제 페이지를 열어요. Shop에 로그인하지 않아도 돼요.

스토어에서 최종 가격, 배송 정보, 결제 옵션을 보여줘요. 그곳에서 확인하고 결제해요. The Machine은 결제를 제출하지 않으며 카드 정보도 볼 수 없어요.

정확히 일치하는 상품이 없거나 결제를 진행할 수 없으면 버튼이 **스토어에서 열기**로 바뀌고, 스토어의 상품 페이지로 연결돼요.

Shop에는 상품과 관련된 단어만 전송돼요. The Machine은 이름, 주소, 전화번호, 주문 번호를 제외하고, 상품 자체에 포함된 텍스트도 할 일을 준비하는 에이전트에 전달하지 않아요.

## Shop으로 로그인하기

로그인하지 않아도 검색할 수 있어요. **쇼핑으로 로그인하기**를 사용할 수 있고 연결되어 있으면, Shop 로그인 상태로 결제 페이지가 열려요. 배송 주소를 선택하고 Shop Pay 결제는 직접 승인해요.

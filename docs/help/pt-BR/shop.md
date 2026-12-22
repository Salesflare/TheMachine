---
title: Comprar a partir de uma tarefa
area: cards
summary: Encontre produtos ou compre de novo algo que já comprou. Depois, confira e pague na loja.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: f5df62ed8ce9fca1
---
## Escolher um produto

Toque em **Fazer** em uma tarefa para comprar algo. A Machine pesquisa na Shop usando os detalhes do produto, suas preferências, seu orçamento e o país de entrega que conhece. Se encontrar pelo menos duas boas opções, ela mostra uma lista curta com fotos, lojas e preços. Se não encontrar, avisa e deixa a lista vazia.

Toque em **Escolher** em um produto para abrir a página de finalização da compra. Confira o preço final e a entrega por lá. A lista não garante que o item chegue até uma determinada data. O produto escolhido mantém um link de **Finalizar compra** para você voltar a ele.

## Comprar de novo

Em uma tarefa de [Recompras](routines.md#templates), toque em **Finalize a compra na loja**. A Machine procura o mesmo produto e as mesmas opções na mesma loja. Se o preço atual estiver próximo do que você pagou da última vez, ela abre a página de finalização da compra da loja com a mesma quantidade. Você não precisa entrar na Shop.

A loja mostra o preço final, as opções de entrega e de pagamento. Confira e pague por lá. A Machine não envia o pagamento nem vê os dados do seu cartão.

Se não houver uma correspondência exata ou se não for possível finalizar a compra, o botão muda para **Abrir na loja**, um link para a página do item na loja.

A Shop só vê os termos dos produtos. A Machine não envia nomes, endereços, números de telefone ou números de pedido, e o texto dos próprios produtos nunca chega à assistente que prepara a tarefa.

## Entrar na Shop

A pesquisa funciona sem entrar na Shop. Se **Entrar na loja** estiver disponível e conectado, a página de finalização da compra será aberta com sua conta da Shop. Você escolhe o endereço de entrega e aprova qualquer pagamento com Shop Pay por conta própria, na página de finalização da compra.

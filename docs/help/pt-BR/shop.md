---
title: Comprar pela tarefa
area: cards
summary: Encontre produtos ou compre de novo algo que já comprou. Depois, confira e pague na loja.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, machine/routines/reorder_checkout.py, machine/app/reorder.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 9855fee079a9b26d
---
## Escolher um produto

Toque em **Fazer** em uma tarefa para comprar algo. A Machine pesquisa na Shop usando os detalhes do produto, suas preferências, seu orçamento e o país de entrega que conhece. Se encontrar pelo menos duas boas opções, mostra uma lista curta com fotos, lojas e preços. Caso contrário, informa isso e deixa a lista vazia.

Toque em **Escolher** em um produto para abrir a finalização da compra. Confira o preço final e a entrega por lá. A lista não garante que o item chegará até uma determinada data. O produto escolhido mantém um link **Finalizar compra** para você voltar a ele.

## Comprar de novo

Em uma tarefa de [Recompras](routines.md#templates), toque em **Finalize a compra na loja**. A Machine procura o mesmo produto e as mesmas opções na mesma loja. Se o preço atual estiver próximo do que você pagou da última vez, ela abre a finalização da compra da loja com a mesma quantidade. Não é preciso entrar na Shop.

A loja mostra o preço final, a entrega e as opções de pagamento. Confira e pague por lá. A Machine não envia o pagamento nem vê os dados do seu cartão.

Se não houver uma correspondência exata ou a finalização da compra não estiver disponível, o botão muda para **Abrir na loja**, um link para a página do item na loja.

A Shop só vê os termos do produto. A Machine não inclui nomes, endereços, números de telefone nem números de pedido, e o texto dos próprios produtos nunca chega à assistente que prepara a tarefa.

## Entrar na Shop

A busca funciona sem você entrar. Se **Entrar com o Shop** estiver disponível e conectada, a finalização da compra abre com sua sessão da Shop. Você escolhe o endereço de entrega e aprova qualquer pagamento com Shop Pay na finalização da compra.

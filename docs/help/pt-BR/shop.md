---
title: Compre a partir de uma tarefa
area: cards
summary: Encontre produtos ou compre novamente algo que já comprou. Depois, confira e pague na loja.
covers: connector:shop
code: connectors/shop.py, machine/app/shop_todos.py, reorder_checkout.py, reorder_app.py, dashboard/todos-shop.js, dashboard/todos-reorder.js
order: 11
keywords: shop, shop pay, shopify, checkout, reorder, buy again, gift
translated: 74a0f0e536d75b47
---
## Escolha um produto

Toque em **Fazer** em uma tarefa para comprar algo. A Machine pesquisa na Shop usando as informações do produto, suas preferências, seu orçamento e o país de entrega que conhece. Se encontrar pelo menos duas boas opções, ela mostra uma lista curta com imagens, lojas e preços. Caso contrário, avisa e deixa a lista vazia.

Toque em **Escolher** em um produto para abrir a página de finalização da compra. Confira o preço final e a entrega por lá. A lista não confirma que um item chegará até uma determinada data. O produto escolhido continua com um link **Finalizar compra** para você voltar a ele.

## Compre novamente

Em uma tarefa de [Recompras](routines.md#templates), toque em **Finalize a compra na loja**. A Machine procura o mesmo produto e as mesmas opções na mesma loja. Se o preço atual estiver próximo do que você pagou da última vez, ela abre a página de finalização da compra da loja com a mesma quantidade. Não é necessário entrar na Shop.

A loja mostra o preço final, as opções de entrega e de pagamento. Confira e pague por lá. A Machine não envia o pagamento nem vê os dados do seu cartão.

Se não houver uma correspondência exata ou não for possível finalizar a compra, o botão muda para **Abrir na loja**, um link para a página do item na loja.

A Shop vê apenas os termos do produto. A Machine não envia nomes, endereços, telefones nem números de pedido, e o texto dos próprios produtos nunca chega à assistente que prepara a tarefa.

## Entre com a Shop

A pesquisa funciona sem entrar na conta. Se **Entrar na loja** estiver disponível e conectado, a página de finalização da compra será aberta com sua sessão da Shop. Você escolhe o endereço de entrega e aprova qualquer pagamento com Shop Pay diretamente na página de finalização da compra.

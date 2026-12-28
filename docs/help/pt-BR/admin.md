---
title: Administração
area: graph
summary: O que você pediu, o que ainda pode ser devolvido e até quando, o que está na garantia e todas as compras, direto do seu e-mail.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: 3d5a9fae82eca10d
---
**Administração** é um experimento. Quando está ativada na sua Machine, aparece na barra lateral. Ela é privada: nada nela é compartilhado com uma equipe ou com um Fleet.

Sua Machine encontra pedidos, faturas, recibos, encomendas e garantias no seu e-mail e reúne o que está relacionado em uma única linha. Você não precisa preencher nada.

## O que aparece na página

- **A caminho**: encomendas que ainda não chegaram, com as retiradas no topo, a data informada pela loja e um link para acompanhar a encomenda, quando a transportadora oferece esse recurso. Uma encomenda sobre a qual ninguém escreveu por um mês sai desta lista.
- **Pode voltar**: até que dia uma compra pode ser devolvida, com as que vencem primeiro no topo. Quando um e-mail diz apenas "30 dias após a entrega", a data é calculada e isso aparece na linha.
- **Na garantia**: até quando a garantia vale, com a garantia e a fatura a um toque de distância.
- **Todas as compras**: das mais recentes para as mais antigas. Pesquise por produto, loja, número do pedido ou número de série.

Toque em uma linha para ver o que se sabe sobre ela e qual e-mail traz essas informações. Os arquivos também podem ser abertos por ali.

No início, sua Machine lê aos poucos os e-mails do último ano, começando pelos dos últimos dois meses. Isso leva algumas semanas, e a página mostra até onde ela chegou.

## Quando algo não está certo

Toque em ✕ em uma linha ou abra a linha e toque em **Não está certo**. Nas três primeiras listas, isso remove o item apenas daquela lista. Em **Todas as compras**, remove a compra inteira. Ela não aparece mais, mesmo quando chegam novos e-mails. **Desfazer** traz a compra de volta.

**Não tenho certeza** mostra o que você pode resolver por conta própria. Abra a linha:

- Nenhum e-mail informa que a encomenda chegou: preencha o último dia em que ela pode ser devolvida.
- Há apenas uma fatura, de um remetente que nunca enviou mais nada: toque em **Este é meu** ou em **Não está certo**.

Um valor sem indicação clara de moeda mantém o símbolo que aparece no e-mail, como $24.00, a menos que outros pedidos da loja ou o país dela indiquem de qual dólar se trata.

## Encomendas atrasadas

Quando uma encomenda está três dias ou mais atrasada em relação à data informada pela loja, e a loja não envia notícias desde então, você recebe uma tarefa para perguntar onde ela está. A tarefa é encerrada automaticamente quando a encomenda chega ou a loja escreve.

Uma fatura nunca aparece como paga sem um recibo ou outra comprovação. Quando você exclui um e-mail, as informações que vieram dele também são excluídas.

A assistente também responde a perguntas com essas informações, como "onde comprei meu celular e quanto ele custou?"

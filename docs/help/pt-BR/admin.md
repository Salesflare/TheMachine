---
title: Papelada
area: graph
summary: O que você pediu, o que ainda dá para devolver, o que está na garantia, suas assinaturas e contratos e todas as compras, no seu e-mail.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: e7044095bec12566
---
**Papelada** é um experimento. Quando está ativada na sua Machine, aparece na barra lateral. Ela é privada: nada nela é compartilhado com uma equipe ou com um Fleet.

Sua Machine encontra pedidos, faturas, recibos, encomendas e garantias no seu e-mail e reúne o que está relacionado em uma única linha. Você não precisa preencher nada.

## O que aparece na página

- **A caminho**: encomendas que ainda não chegaram, com as retiradas no topo, a data informada pela loja e um link para acompanhar a encomenda, quando a transportadora oferece esse recurso. Uma encomenda sobre a qual ninguém escreveu por um mês sai desta lista.
- **Dá para devolver**: até que dia dá para devolver uma compra, com a que vence primeiro no topo. Quando um e-mail diz apenas "30 days from delivery", o dia é calculado, e a linha avisa.
- **Na garantia**: até quando a garantia vale, com a garantia e a fatura a um toque de distância.
- **Assinaturas e contratos**: o que você paga de forma recorrente, com a próxima cobrança, o preço e o custo total por ano. O que exige sua atenção primeiro fica no topo: um teste que acaba, o último dia para cancelar ou um aumento de preço.
- **Todas as compras**: das mais recentes para as mais antigas. Pesquise por produto, loja, número do pedido ou número de série.

Toque em uma linha para ver o que se sabe sobre ela e qual e-mail traz essas informações. Os arquivos também podem ser abertos por ali.

No começo, sua Machine lê o último ano aos poucos, começando pelos últimos dois meses. No seu próprio plano do ChatGPT, isso leva um ou dois dias; no Included AI, algumas semanas. A página mostra até onde chegou e quando o restante estará disponível.

## Assinaturas

A lista reúne o que sua Machine leu no seu e-mail e o que a rotina **Assinaturas e testes** encontrou, sem duplicatas. Ela também inclui contratos de energia, água, internet e telefone, com o consumo quando a fatura anual informa esse dado.

Abra uma assinatura e toque em **Manter** ou **Cancelar**. Essa é uma única decisão, junto com a tarefa da rotina: o que você mantém aqui não será perguntado lá, até que o preço mude. **Cancelar** leva à página de cancelamento da empresa ou cria um rascunho pedindo o cancelamento, que só é enviado se você enviar.

Uma assinatura que terminou ou parou de gerar cobranças sai da lista automaticamente.

## Quando algo não está certo

Toque em ✕ em uma linha ou abra a linha e toque em **Não está certo**. Nas listas acima de **Todas as compras**, isso remove a compra apenas daquela lista. Em **Todas as compras**, remove a compra inteira. Ela continua removida, mesmo quando chegam novos e-mails. **Desfazer** restaura a compra.

**Não tenho certeza** mostra o que você pode resolver por conta própria. Abra a linha:

- Nenhum e-mail diz que chegou: informe até que dia dá para devolver.
- Há apenas uma fatura, de um remetente que nunca enviou mais nada: toque em **Isso é meu** ou em **Não está certo**.

Um valor sem indicação clara de moeda mantém o símbolo que aparece no e-mail, como $24.00, a menos que outros pedidos da loja ou o país dela indiquem de qual dólar se trata.

## Encomendas atrasadas

Quando uma encomenda está três dias ou mais atrasada em relação à data informada pela loja, e a loja não envia notícias desde então, você recebe uma tarefa para perguntar onde ela está. A tarefa é encerrada automaticamente quando a encomenda chega ou a loja escreve.

Uma fatura nunca aparece como paga sem um recibo ou outra comprovação. Quando você exclui um e-mail, as informações que vieram dele também são excluídas.

A assistente também responde a perguntas com essas informações, como "onde comprei meu celular e quanto ele custou?"

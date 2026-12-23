---
title: Tarefas recorrentes
area: cards
summary: Tarefas que voltam em uma frequência, como a folha de pagamento na primeira segunda-feira. Só uma fica aberta por vez.
covers: recurring
code: recurring.py, machine/app/recurring.py, dashboard/todos-repeat.js, dashboard/todos-repeat-pick.js
order: 9
keywords: repeat, recurring, every week, every month, workday, business day, routine
translated: f2d81361ec4bb1b0
---
## Criar uma tarefa recorrente

Em **Nova tarefa**, escolha **Repete** e uma frequência: **Diário**, **Dias úteis**, semanalmente, mensalmente em uma data ou em um dia da semana, como na primeira segunda-feira, ou anualmente. **Personalizado…** permite descrever a frequência com suas próprias palavras, no seu idioma, como a cada 2 semanas ou toda última sexta-feira.

Ou é só dizer: “pagar a folha na primeira segunda-feira de cada mês” em Nova tarefa ou no Talk para criar uma tarefa recorrente.

Dias úteis também contam: “enviar faturas no segundo dia útil de cada mês” ou “fechar os livros no último dia útil do mês”. Um dia útil vai de segunda a sexta, sem considerar os feriados nacionais do seu país.

Se não ficar claro o que as palavras significam, como em “todo segundo dia útil” (o dia 2 do mês ou dia sim, dia não?), a tarefa mantém todas as palavras e não se repete. Escolha **Repete** para definir a frequência.

Em uma tarefa que já existe, escolha **Repetir…** em **…** ou diga “preciso fazer isso toda semana” no chat dela. Se quem faz o trabalho toda vez é a The Machine, pedir isso cria uma [rotina](routines.md).

## Como funciona

A tarefa mostra uma linha curta, como “Repete semanalmente às segundas-feiras”, ou apenas “Semanalmente” ao lado do prazo. **Detalhes** mostra a frequência completa. Só uma tarefa fica aberta por vez: a próxima aparece na data prevista quando a atual é concluída ou marcada como não precisa.

Uma tarefa que passou do prazo não se acumula. Ela continua aberta e mostra quantas datas passaram. Quando você a conclui, a próxima aparece na próxima data prevista a partir de hoje.

Adiar muda apenas esta tarefa. A frequência continua igual.

Concluiu antes da data? Ela conta para o que vence agora, e a tarefa daquela data ainda aparece no período seguinte.

Cada tarefa é preparada como qualquer outra, levando em conta como foi a anterior.

Ela também mantém o jeito de fazer: as etapas que definiu e o que você corrigiu, para que a próxima não precise passar por isso de novo. No chat dela, aparece **Salvo como fazer isso da próxima vez**, com **Editar** e **Desfazer**. Ela nunca envia nada por conta própria.

## Alterar ou parar

No chat da tarefa, você também pode definir um último dia: “até o dia 15”. Toque na linha **Repete** da tarefa para escolher outra frequência, **Pular esta** (isso fecha a tarefa atual e traz a próxima na data prevista) ou **Parar de repetir**. Dizer “parar de repetir” no chat também funciona. Ao parar, a tarefa aberta continua, mas as próximas não aparecem.

## Sugestões

Quando sua Machine percebe que você faz algo com frequência ou vê a mesma tarefa ser concluída regularmente, ela pergunta uma vez: **Transformar em tarefa recorrente?** Escolha **Tornar recorrente** ou **Não, obrigado**. Condições de um acordo, uma cobrança ou assinatura que se renova automaticamente e tarefas feitas por outra pessoa nunca são sugeridas. Ela nunca cria uma tarefa recorrente por conta própria, e nada é enviado por conta própria.

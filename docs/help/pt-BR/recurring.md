---
title: Tarefas recorrentes
area: cards
summary: Tarefas que se repetem em uma frequência, como fazer a folha de pagamento na primeira segunda-feira. Só uma fica aberta por vez.
covers: recurring
code: machine/todos/recurring.py, machine/app/recurring.py, dashboard/todos-repeat.js, dashboard/todos-repeat-pick.js
order: 9
keywords: repeat, recurring, every week, every month, workday, business day, routine
translated: 430e3aaeaf04fea6
---
## Criar uma

Em **Nova tarefa**, escolha **Repete** e uma frequência: **Diário**, **Dias úteis**, semanalmente, mensalmente em uma data ou dia da semana, como na primeira segunda-feira, ou anualmente. **Personalizado…** permite usar suas próprias palavras, no seu idioma, como a cada 2 semanas ou em toda última sexta-feira.

Ou simplesmente diga: "faça a folha de pagamento na primeira segunda-feira do mês" em Nova tarefa ou em Falar para criar uma tarefa recorrente.

“Todo mês no dia 31” continua no dia 31. Nos meses sem dia 31, usa-se o último dia do mês.

Dias úteis também são considerados: "envie as faturas no segundo dia útil do mês" ou "feche os livros no último dia útil do mês". Um dia útil é de segunda a sexta, sem contar os feriados nacionais do seu país.

Quando a frase não está clara, como "a cada 2º dia útil" (o segundo dia do mês ou dia sim, dia não?), a tarefa mantém todas as suas palavras e não se repete. Escolha **Repete** para definir a frequência.

Para uma tarefa que você já tem, escolha **Repetir…** em **…** ou diga "preciso fazer isso toda semana" no chat dela. Se for a sua Machine que faz o trabalho toda vez, pedir isso cria uma [rotina](routines.md).

## Como funciona

A tarefa mostra uma linha curta, como "Repete semanalmente às segundas-feiras", ou apenas "Semanalmente" ao lado do prazo. **Detalhes** mostra a frequência completa. Só uma fica aberta por vez: a próxima aparece na data prevista depois que a atual for concluída ou marcada como não necessária.

Uma ocorrência que passou da data não se acumula. Ela continua aberta e mostra quantas datas perdeu. Quando você a conclui, a próxima aparece na próxima data prevista a partir de hoje.

Adiar muda apenas esta ocorrência. A frequência continua igual.

Concluiu antes da data? Ela conta como a ocorrência atual, e a ocorrência daquela data ainda aparece no período seguinte.

Cada ocorrência é preparada como qualquer tarefa, considerando como foi a anterior.

Ela também guarda como fazer a tarefa: as etapas que descobriu e o que você corrigiu, para que a próxima ocorrência não precise delas novamente. O chat mostra **Salvo como fazer isso da próxima vez**, com as opções **Editar** e **Desfazer**. Ela nunca envia nada por conta própria.

## Alterar ou parar

No chat, você também pode definir uma data final: "até o dia 15". Toque na linha **Repete** da tarefa e escolha outra frequência, **Pular esta** (a ocorrência atual é encerrada e a próxima aparece na data prevista) ou **Parar de repetir**. Você também pode dizer "pare de repetir" no chat. Ao parar, a tarefa que está aberta continua. Só as próximas deixam de aparecer.

## Sugestões

Quando sua Machine aprende que você faz algo por conta própria com certa frequência, ou vê a mesma tarefa ser concluída regularmente, ela pergunta uma vez: **Transformar em tarefa recorrente?** **Tornar recorrente** ou **Não, obrigado**.

Ela só pergunta sobre uma tarefa que você poderia esquecer e marcar como feita, como **Pagar a faxineira**. Um hábito, um trajeto, um compromisso ou uma aula não são tarefas recorrentes. O mesmo vale para os termos de um acordo, uma cobrança ou uma assinatura que se renova automaticamente, ou algo que outra pessoa faz. Ela nunca cria uma tarefa recorrente por conta própria, e nada é enviado automaticamente.

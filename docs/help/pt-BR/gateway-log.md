---
title: Saúde da sua Machine
area: connections
summary: O registro da sua Machine, para que ela detecte os próprios problemas. Ela só lê.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: fedb39372df30011
---
## O que ela lê

O próprio registro da sua Machine: execuções que falharam, repasses recusados, mensagens do Telegram que não foram enviadas e erros da própria The Machine. Uma tarefa avisa quando algo precisa ser corrigido.

Uma tarefa pode aparecer quando os registros locais confirmam que sua mensagem no chat privado do bot do Telegram ficou sem resposta. A The Machine pode ter parado antes de enviar uma resposta, ou o Telegram pode não ter conseguido entregá-la. A tarefa informa a data e a hora em que você escreveu. Abra o chat e responda à sua mensagem original. O texto da solicitação não entra na análise.

Enquanto ainda for possível tentar enviar uma resposta novamente ou houver dúvida sobre a entrega, o alerta continua em Saúde da sua Machine. Se a resposta for confirmada mais tarde, a tarefa é encerrada automaticamente.

No seu próprio computador, Saúde da sua Machine também pode mostrar **Terminar de instalar a última atualização**: uma parte de uma atualização precisa de uma reinicialização rápida à noite, mas isso não foi possível por algumas noites. Peça no chat e a The Machine termina a instalação. A tarefa é encerrada automaticamente quando essa parte é instalada.

Se a atualização noturna falhar ou sua Machine estiver desatualizada há mais de uma semana (o computador fica desligado ou suspenso todas as noites, algo é executado todas as noites ou a atualização está desativada), você recebe uma tarefa, **A atualização precisa ser verificada**, com o motivo. Ela é encerrada automaticamente quando a atualização é instalada.

A maioria das atualizações que falham não exige nenhuma ação sua: uma nova tentativa é feita na noite seguinte. Se houver algo que você possa fazer, como atualizar o Node.js ou reiniciar o computador, a tarefa avisa. Você também pode perguntar no chat, e a The Machine vai investigar.

## Correções deixadas de lado por uma atualização

Quando a The Machine é atualizada e uma das correções que ela mesma fez deixa de funcionar na nova versão, a atualização deixa essa correção de lado e continua, para que sua Machine nunca fique em uma versão antiga. Uma tarefa, **Refazer uma correção que a atualização deixou de lado**, informa qual é a correção.

Com **Refazer**, sua Machine cria a correção novamente na nova versão, como em qualquer correção feita por ela: você vê a alteração e toca em **Mesclar correção**. Depois que ela é mesclada, a cópia antiga é descartada. Ou encerre a tarefa.

## Seus arquivos que uma atualização manteve

Quando uma nova versão inclui um arquivo com o mesmo nome de um arquivo que você adicionou, a atualização renomeia o seu em vez de substituí-lo e continua. Uma tarefa informa quantos arquivos foram mantidos e lista os nomes antigos e novos. Encerre-a depois de conferir os arquivos.

## O que ela pode fazer

Ela verifica os registros locais. Não reenvia mensagens.

## Conectar

- Em uma Machine hospedada, ela fica na página de configuração, em **Mais fontes**, como Saúde da sua Machine. Uma por Machine.
- No seu próprio computador: **Conexões**, **Outras**, Saúde da sua Machine. Ou execute `assistant connect gateway`.

## Remover

- No painel: **Conexões**, abra Saúde da sua Machine, toque em **Detalhes** e depois em **Desconectar**.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado dela na página de configuração.

Não é preciso desinstalar nada em outro lugar.

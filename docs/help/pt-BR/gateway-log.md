---
title: Saúde da Machine
area: connections
summary: O registro da sua Machine, para ela identificar os próprios problemas. Só leitura.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: b4accfe20895b234
---
## O que ela lê

O registro da sua Machine: execuções com falha, repasses recusados, mensagens do Telegram que não foram enviadas e erros da própria The Machine. Uma tarefa avisa quando algo precisa ser corrigido.

Uma tarefa pode aparecer quando os registros locais confirmam que sua mensagem no chat privado do bot do Telegram ficou sem resposta. A The Machine pode ter parado antes de enviar uma resposta, ou o Telegram pode não ter conseguido entregá-la. A tarefa informa a data e a hora em que você escreveu. Abra o chat e responda à sua mensagem original. O texto do pedido não entra na análise.

Enquanto ainda for possível tentar enviar uma resposta novamente ou houver dúvida sobre a entrega, o alerta fica em Saúde da Machine. Se a resposta for confirmada depois, a tarefa é encerrada automaticamente.

No seu próprio computador, Saúde da Machine também pode mostrar a tarefa **Terminar de instalar a última atualização**: uma parte da atualização precisa de uma reinicialização rápida à noite, mas isso não foi possível em algumas noites. Peça isso no chat dela e a The Machine conclui a instalação. A tarefa é encerrada automaticamente quando essa parte é instalada.

Se a atualização noturna falhar ou sua Machine ficar sem atualizar por mais de uma semana (o computador fica desligado ou em suspensão todas as noites, algo é executado todas as noites ou a atualização está desativada), você recebe uma tarefa, **A atualização precisa ser verificada**, com o motivo. Sua versão continua funcionando. Peça isso no chat dela e a The Machine verifica o problema. A tarefa é encerrada automaticamente quando a atualização é instalada.

## Correções deixadas de lado por uma atualização

Quando a The Machine é atualizada e uma correção própria deixa de ser compatível com a nova versão, a atualização deixa essa correção de lado e continua, para sua Machine nunca ficar em uma versão antiga. Uma tarefa, **Refazer uma correção que a atualização deixou de lado**, informa qual é a correção.

Com **Refazer**, sua Machine cria a correção novamente na nova versão, como faz com qualquer correção própria: você vê a alteração e toca em **Mesclar correção**. Depois de mesclada, a cópia antiga é descartada. Ou encerre a tarefa.

## Seus arquivos mantidos por uma atualização

Quando uma nova versão traz um arquivo com o mesmo nome de um arquivo que você adicionou, a atualização renomeia o seu em vez de substituí-lo e continua. Uma tarefa informa quantos arquivos foram mantidos e lista cada nome antigo e novo. Encerre a tarefa depois de verificar os nomes.

## O que ela pode fazer

Ela verifica os registros locais. Não reenvia mensagens.

## Conectar

- Em uma Machine hospedada, fica na página de configuração, em **Mais fontes**, como Saúde da Machine. Uma por Machine.
- No seu próprio computador: **Conexões**, **Outras**, Saúde da Machine. Ou execute `assistant connect gateway`.

## Remover

- No painel: **Conexões**, abra a conexão, **Detalhes** e depois **Desconectar**.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado dela na página de configuração.

Não há nada para desinstalar em nenhum outro lugar.

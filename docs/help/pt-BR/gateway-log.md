---
title: Saúde da Machine
area: connections
summary: O registro da sua Machine, para que ela detecte os próprios problemas. Só leitura.
covers: connector:gateway
code: onboarding.py
site: More sources, Remove
translated: c75c98082e880fb9
---
## O que ela lê

O registro da sua Machine: execuções com falha, repasses recusados, mensagens do Telegram que não foram enviadas e erros da própria The Machine. Uma tarefa avisa quando algo precisa ser corrigido.

Uma tarefa pode aparecer quando os registros locais confirmam que sua mensagem no chat privado do bot do Telegram ficou sem resposta. A The Machine pode ter parado antes de enviar uma resposta, ou o Telegram pode não ter conseguido entregá-la. A tarefa mostra a data e a hora em que você escreveu. Abra o chat e responda à sua mensagem original. O texto da solicitação não aparece na análise.

Enquanto ainda for possível tentar enviar uma resposta novamente ou houver dúvida sobre a entrega, o alerta permanece em Saúde da Machine. Se a resposta for confirmada depois, a tarefa é encerrada automaticamente.

No seu próprio computador, Saúde da Machine também pode mostrar **Terminar de instalar a última atualização**: uma parte da atualização precisa de uma reinicialização rápida durante a noite, mas isso não foi possível por algumas noites. Peça no chat dela, e a The Machine termina a instalação. A tarefa é encerrada automaticamente quando essa parte é instalada.

## Correções deixadas de lado por uma atualização

Quando a The Machine é atualizada e uma correção própria deixa de funcionar com a nova versão, a atualização deixa essa correção de lado e continua, para que sua Machine nunca fique em uma versão antiga. Uma tarefa, **Refazer uma correção que a atualização deixou de lado**, informa qual é a correção.

Com **Refazer**, sua Machine cria a correção novamente na nova versão, como faz com qualquer correção própria: você vê a alteração e toca em **Mesclar correção**. Depois que ela é mesclada, a cópia antiga é descartada. Você também pode encerrar a tarefa.

## Seus próprios arquivos mantidos por uma atualização

Quando uma nova versão traz um arquivo com o mesmo nome de um arquivo que você adicionou, a atualização renomeia o seu em vez de substituí-lo e continua. Uma tarefa informa quantos arquivos foram mantidos e lista os nomes antigos e novos. Encerre a tarefa depois de conferir os nomes.

## O que ela pode fazer

Ela verifica os registros locais. Não envia mensagens novamente.

## Conectar

- Em uma Machine hospedada, ela fica na página de configuração, em **Mais fontes**, como Saúde da Machine. Há uma por Machine.
- No seu próprio computador: **Conexões**, **Outras**, Saúde da Machine. Ou execute `assistant connect gateway`.

## Remover

- No painel: **Conexões**, abra Saúde da Machine, toque em **Detalhes** e depois em **Desconectar**.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado dela na página de configuração.

Não é preciso desinstalar nada em outro lugar.

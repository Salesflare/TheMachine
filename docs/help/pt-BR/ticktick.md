---
title: TickTick
area: connections
summary: Traga suas tarefas do TickTick e mantenha tudo em sincronia com suas tarefas.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: 5be66ce5c5184b25
---
## Conectar ao TickTick

Em **Conexões**, escolha **+ Adicionar** e depois **TickTick**. Se estiver disponível, escolha **Entrar com TickTick**. Ou abra **Configurações** do TickTick, depois **Conta** e **API Token**. Copie o token e cole na The Machine. Escolha **Adicionar outro** para conectar uma conta diferente. A The Machine recusa um login que reconhece como já conectado.

Quando o TickTick define uma data de expiração para seu login, a conexão pede que você faça login novamente uma semana antes do vencimento. Faça login novamente com a mesma conta do TickTick. Se a The Machine não conseguir confirmar que é a mesma conta, ela mantém o login antigo e pede que você adicione outra conta.

Se a The Machine assumiu sua conexão do TickTick configurada por conta própria, ela ainda só lê tarefas. Ative **Adicionar e concluir tarefas** ou conecte novamente para sincronizar as alterações.

Ao desconectar o TickTick, a The Machine apaga o login salvo e pede ao TickTick que revogue o acesso. Um token de API que você colou continua válido no TickTick até que você o substitua lá.

## O que é importado

A The Machine lê tarefas abertas nos seus próprios projetos e na caixa de entrada, inclusive tarefas sem data. Projetos compartilhados, tarefas atribuídas a outras pessoas e notas não são importados. As cópias da The Machine não voltam como novas tarefas.

Uma tarefa com vencimento hoje ou nos últimos 14 dias vira uma tarefa. O mesmo acontece com uma tarefa identificada pela primeira vez após a verificação inicial.

Marcar uma tarefa como concluída no TickTick geralmente conclui a tarefa vinculada na The Machine em um ou dois minutos, inclusive no caso de tarefas recorrentes. Alterar ou pular a data de uma tarefa recorrente sem marcá-la como concluída apenas muda a data.

## O que é sincronizado de volta

Com **Adicionar e concluir tarefas** ativado, suas outras tarefas ganham cópias em **Trabalho - The Machine** ou **Pessoal - The Machine**. Cada cópia inclui o título, a data e, quando disponível, um link de volta. A The Machine nunca apaga nada no TickTick.

Feito, Não precisa e reabrir são sincronizados quando o TickTick oferece suporte. Alterar o título ou a data no TickTick atualiza a tarefa na The Machine. Adiar uma cópia muda a data de vencimento, mas mantém a data de início, o fuso horário e a configuração de dia inteiro. Quando a tarefa volta, a data de vencimento anterior também volta, a menos que você a tenha alterado no TickTick.

Excluir sua própria tarefa no TickTick mantém a tarefa aqui e encerra o vínculo. Excluir uma cópia pode marcar a tarefa como Não precisa quando a The Machine consegue confirmar a exclusão. Se não conseguir saber se uma tarefa foi excluída ou apenas saiu da visualização, ela não altera a tarefa.

Quando uma tarefa é movida para outro projeto privado, ela mantém o vínculo se a The Machine detectar a mudança. Arquivar um projeto pausa os vínculos até que você o desarquive. A The Machine deixa de acompanhar tarefas em projetos que se tornam compartilhados.

## O que a The Machine não pode fazer no TickTick

A The Machine pode ordenar cópias em um projeto, mas o TickTick não permite colocá-las em seções. As verificações completas acontecem a cada cinco minutos, aproximadamente. Se uma verificação não conseguir confirmar o que aconteceu com uma tarefa, a The Machine não altera a tarefa.

No caso de uma tarefa recorrente, a The Machine espera até que não seja mais possível desfazer Feito antes de concluir aquela ocorrência no TickTick. Ela não encerra a série. O TickTick não permite que a The Machine desfaça uma ocorrência concluída. Se uma ocorrência concluída puder pertencer a mais de uma série, a The Machine não altera a tarefa, a menos que a data de vencimento anterior esclareça a qual série ela pertence.

A extensão de navegador Tasks da The Machine não adiciona botões ao TickTick.

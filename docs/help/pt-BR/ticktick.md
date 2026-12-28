---
title: TickTick
area: connections
summary: Importe suas tarefas do TickTick e mantenha-as sincronizadas com suas tarefas.
covers: connector:ticktick
code: connectors/ticktick.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: 09ba3d17b03bb4af
---
## Conectar ao TickTick

Em **Conexões**, abra **Projetos e tarefas** e depois **TickTick**. Se estiver disponível, selecione **Entrar com TickTick**. Outra opção é abrir **Configurações** do TickTick, depois **Conta** e **Token da API**. Copie o token e cole na The Machine. Para usar outra conta, selecione **Adicionar outro**. A The Machine recusa uma tentativa de login que reconhece como já conectada.

Quando o TickTick define uma data de expiração para seu login, a conexão pede que você reconecte uma semana antes de ela expirar. Reconecte com a mesma conta do TickTick. Se a The Machine não conseguir confirmar que é a mesma conta, ela mantém o login antigo e pede que você adicione outra conta.

Se a The Machine assumiu sua conexão personalizada com o TickTick, ela ainda só lê tarefas. Ative **Adicionar e concluir tarefas** ou reconecte para sincronizar as alterações de volta.

Ao desconectar o TickTick, a The Machine exclui o login salvo e pede ao TickTick que o revogue. Um token da API que você colou continua válido no TickTick até que você o substitua lá.

## O que é importado

A The Machine lê tarefas abertas nos seus próprios projetos e na Caixa de entrada, inclusive tarefas sem data. Projetos compartilhados, tarefas atribuídas a outra pessoa e notas não são importados. As cópias da The Machine não voltam como novas tarefas.

Uma tarefa com vencimento para hoje ou em qualquer dia das últimas duas semanas vira uma tarefa. O mesmo vale para uma tarefa identificada pela primeira vez depois da verificação inicial.

Quando você conclui uma tarefa no TickTick, a tarefa vinculada costuma ser concluída em um ou dois minutos, inclusive no caso de tarefas recorrentes. Se você mudar ou pular a data de uma tarefa recorrente sem concluí-la, somente a data será alterada.

## O que é sincronizado de volta

Com **Adicionar e concluir tarefas** ativado, suas outras tarefas ganham cópias em **Work - The Machine** ou **Personal - The Machine**. A cópia inclui o título, a data e, quando disponível, um link para a tarefa original. A The Machine nunca exclui nada no TickTick.

Os status Feito e Não precisa, além da reabertura de tarefas, são sincronizados quando o TickTick oferece suporte. Alterações no título ou na data no TickTick também aparecem na tarefa. Adiar uma cópia muda o prazo, mas não altera a data de início, o fuso horário nem a configuração de dia inteiro. Quando a tarefa volta, ela recupera o prazo anterior, a menos que você o tenha alterado no TickTick.

Se você excluir sua própria tarefa no TickTick, ela continuará aqui, mas o vínculo será encerrado. Excluir uma cópia pode marcar a tarefa como Não precisa quando a The Machine consegue confirmar a exclusão. Se não for possível saber se uma tarefa foi excluída ou apenas saiu da visualização, a The Machine não altera a tarefa.

Uma tarefa que passa para outro projeto privado mantém o vínculo quando a The Machine detecta a mudança. Arquivar um projeto pausa os vínculos até que você o desarquive. A The Machine deixa de acompanhar tarefas em projetos que se tornam compartilhados.

## O que a The Machine não pode fazer no TickTick

A The Machine pode ordenar cópias em um projeto, mas o TickTick não permite colocá-las em seções. As verificações completas acontecem a cada cinco minutos, aproximadamente. Se uma verificação não conseguir confirmar o que aconteceu com uma tarefa, a The Machine não altera a tarefa.

No caso de uma tarefa recorrente, a The Machine espera até que não seja mais possível desfazer a ação Feito para concluir aquela ocorrência no TickTick. Ela não encerra a série. O TickTick não permite que a The Machine desfaça uma ocorrência concluída. Se uma ocorrência concluída puder pertencer a mais de uma série, a The Machine não altera a tarefa, a menos que o prazo anterior esclareça a qual série ela pertence.

A extensão de navegador The Machine: Tasks não adiciona botões ao TickTick.

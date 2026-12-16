---
title: TickTick
area: connections
summary: Traga suas tarefas do TickTick e mantenha tudo em sincronia com suas tarefas.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: b35692075fbbf8bc
---
## Conectar ao TickTick

Em **Conexões**, escolha **+ Adicionar** e depois **TickTick**. Se estiver disponível, escolha **Entrar com TickTick**. Ou abra **Configurações** no TickTick, escolha **Conta** e depois **Token de API**. Copie o token e cole na The Machine. Para conectar outra conta, escolha **Adicionar outro**. A The Machine recusa logins que reconhece como já conectados.

Quando o TickTick define uma data de expiração para seu login, a conexão pede que você faça login novamente uma semana antes de ele expirar. Conecte-se com a mesma conta do TickTick. Se a The Machine não conseguir confirmar que é a mesma conta, ela mantém o login antigo e pede que você adicione outra conta.

Se a The Machine assumiu sua conexão personalizada com o TickTick, ela ainda só lê as tarefas. Ative **Adicionar e concluir tarefas** ou conecte-se novamente para sincronizar as alterações de volta.

Ao desconectar o TickTick, a The Machine apaga o login salvo e pede ao TickTick que o revogue. Um token de API que você colou continua válido no TickTick até que você o substitua lá.

## O que é importado

A The Machine lê tarefas abertas nos seus projetos e na Caixa de entrada, inclusive tarefas sem data. Projetos compartilhados, tarefas atribuídas a outra pessoa e notas não são incluídos. As cópias da The Machine não voltam como novas tarefas.

Uma tarefa com vencimento hoje ou nos últimos 14 dias vira uma tarefa. O mesmo acontece com uma tarefa detectada pela primeira vez depois da primeira verificação. O TickTick não informa à The Machine quando uma tarefa foi criada, então ela não consegue saber quais tarefas sem data eram novas antes de você conectar a conta.

## O que é sincronizado de volta

Com **Adicionar e concluir tarefas** ativado, suas outras tarefas ganham cópias em **Trabalho - The Machine** ou **Pessoal - The Machine**. A cópia inclui o título, a data e, quando disponível, um link para a tarefa original. A The Machine nunca apaga nada no TickTick.

Feito, Não precisa e reabrir são sincronizados quando o TickTick oferece suporte a essas ações. Renomear uma tarefa ou alterar sua data no TickTick atualiza a tarefa aqui. Adiar uma cópia altera a data de vencimento, mas não mexe na data de início, no fuso horário nem na configuração de dia inteiro. Quando ela volta, a data de vencimento anterior também volta, a menos que você a tenha alterado no TickTick.

Se você apagar sua própria tarefa no TickTick, ela continua aqui, mas o vínculo é encerrado. Apagar uma cópia pode marcar a tarefa como Não precisa quando a The Machine consegue confirmar que ela foi excluída. Se não conseguir saber se uma tarefa foi excluída ou saiu da visualização, a The Machine não altera a tarefa.

Quando uma tarefa é movida para outro projeto privado, ela mantém o vínculo se a The Machine detectar a mudança. Arquivar um projeto pausa os vínculos até que você o desarquive. A The Machine deixa de acompanhar as tarefas de um projeto que se torna compartilhado.

## O que a The Machine não pode fazer no TickTick

A The Machine pode organizar as cópias em um projeto, mas o TickTick não permite colocá-las em seções. As verificações são feitas a cada cinco minutos, aproximadamente. Quando uma verificação retorna apenas parte do histórico, a The Machine não tenta adivinhar quais tarefas foram concluídas ou excluídas.

Em tarefas recorrentes, a The Machine espera até que não seja mais possível desfazer a ação Feito para concluir aquela ocorrência no TickTick. Ela não encerra a série. O TickTick não permite que a The Machine desfaça uma ocorrência concluída nem que sempre a associe à próxima ocorrência.

A extensão de navegador The Machine: Tasks não adiciona botões ao TickTick.

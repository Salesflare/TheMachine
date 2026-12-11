---
title: Intercom
area: connections
summary: Conversas com clientes no seu espaço de trabalho do Intercom. Ela só responde depois que você envia, como você.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 5d948a157a78c1b0
---
## O que ela lê

Conversas com clientes no seu espaço de trabalho do Intercom: as dos últimos 7 dias quando você conecta a conta e, depois, as novas que chegam. Ela também lê a qual espaço de trabalho e colega de equipe o login pertence. Se sua equipe iniciou uma conversa, ela identifica o único cliente com quem foi iniciada para mostrar o nome dele.

A caixa de entrada e o visualizador de mensagens mantêm um espaço entre os parágrafos de cada balão, inclusive em uma conexão somente para leitura compartilhada com você. Quebras de linha únicas continuam únicas. Conversas mais antigas recuperam o espaçamento quando passam por uma sincronização normal.

## O que ela pode fazer

Com seu próprio **Login com Intercom**, ela pode responder a uma conversa como você, mas só depois que você pressiona **Enviar** naquele texto específico. Ela nunca atribui, encerra, marca nem adiciona notas. Compartilhar seu próprio Intercom com seu Fleet mantém suas respostas. Um Intercom compartilhado com você pelo seu Fleet permite apenas leitura.

## Tarefas do Intercom

Uma tarefa do Intercom mostra o cliente, e **Ler mensagem** abre a conversa, com **Abrir no Intercom** no menu **⋮**. Cada mensagem aparece identificada por quem a escreveu: o cliente de um lado, sua equipe e o bot dela do outro. Isso também vale quando um colega de equipe ou uma campanha iniciou a conversa. A resposta é enviada nessa conversa, a menos que você peça para enviar um e-mail.

Só as conversas atribuídas a você ou a ninguém ainda viram tarefas. Quando um colega de equipe assume uma conversa no Intercom, a tarefa dela é encerrada automaticamente, com **Desfazer**. Em um Intercom compartilhado com você, suas conversas são as atribuídas ao colega de equipe com o qual você escreve.

Uma tarefa do Intercom também é encerrada automaticamente quando alguém da equipe encerra a conversa no Intercom ou responde e o cliente não envia outra mensagem, se a tarefa só pedia uma resposta. Isso também vale quando você respondeu pouco antes de a tarefa chegar, antes de The Machine ler sua resposta. Uma nota, uma tarefa adiada ou uma resposta do bot não contam.

Quando sua Machine não pode responder no Intercom (porque o acesso compartilhado permite apenas leitura, as respostas não estão ativadas ou a conta não está conectada), o rascunho é enviado por e-mail. A tarefa explica o motivo e pergunta **Enviar por e-mail em vez disso?** Para responder no Intercom, toque em **Conecte seu próprio Intercom** na tarefa e faça login. A tarefa é então criada novamente como uma resposta no Intercom. Nada é enviado antes de você enviar.

Seu próprio Intercom e um Intercom compartilhado com você para o mesmo espaço de trabalho não leem as conversas ao mesmo tempo: o compartilhado fica inativo, e as conversas passam para o seu, uma única vez cada.

## Conectar

1. No painel: **Conexões**, **Clientes**, Intercom. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Intercom. No seu próprio computador, primeiro emparelhe a Machine com sua conta.
2. Pressione **Entrar com o Intercom**.
3. Autorize The Machine (criada pela Salesflare) no Intercom. Você volta para onde começou.

Ao fazer login em outro espaço de trabalho, você adiciona uma segunda conta do Intercom.

Conectou antes de dezembro de 2026? Talvez o Intercom ainda não permita que The Machine leia contatos. Nesse caso, uma conversa iniciada pela sua equipe mostra Remetente desconhecido. Se isso acontecer, uma tarefa pede para você **Reconectar** uma vez. Depois, as conversas que ela já importou também recebem o nome do cliente, algumas por vez.

Continua aparecendo depois que você reconecta? Então você não pode autorizar apps nesse espaço de trabalho. Peça a um administrador do Intercom que possa instalar apps para fazer login.

O Intercom sempre é considerado trabalho, para a empresa indicada no nome do espaço de trabalho.

## Compartilhar com seu Fleet de Trabalho

Em **Fleet**, abra seu Fleet de Trabalho, acesse **Conexões compartilhadas** e escolha **Compartilhar Intercom**. Confira os nomes e endereços de e-mail para escolher quem terá acesso. Pressione **Faça login para compartilhar**, faça login no mesmo espaço de trabalho e autorize **The Machine (Somente leitura)**. Cada colega de equipe recebe um login separado, que permite apenas leitura. Sua própria conexão continua podendo responder. Se o login somente para leitura ainda não estiver disponível, o compartilhamento aguardará.

Já está compartilhando seu próprio login? Em **Conexões**, abra o Intercom e escolha **Mudar para somente leitura**. Os colegas de equipe podem continuar lendo enquanto você faz login. As Machines deles substituem a cópia antiga na próxima sincronização. Para revogar qualquer cópia antiga fora da The Machine, desinstale **The Machine** no Intercom e reconecte sua própria conta para reativar as respostas.

Quando alguém sair ou você deixar de compartilhar, a Machine dessa pessoa excluirá a cópia compartilhada. Para revogar um login somente para leitura no Intercom, acesse **Configurações**, **Apps**, **Apps instalados** e desinstale **The Machine (Somente leitura)**. Suas respostas continuam funcionando. Se você ainda estiver compartilhando, faça login novamente para que os colegas de equipe possam continuar lendo.

Se você compartilhou um token colado na CLI, quando alguém sair, substitua-o por um token de um app dedicado somente para leitura. Revogue o token antigo no Intercom.

## Remover

- No painel: **Conexões**, abra o Intercom, **Detalhes** e depois **Desconectar**. A leitura é interrompida. O que ela já importou continua lá.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado dela na página de configuração.

## Desinstalar no Intercom

No Intercom, abra Configurações, Apps, Apps instalados e remova The Machine.

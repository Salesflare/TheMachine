---
title: Intercom
area: connections
summary: Conversas com clientes no seu espaço de trabalho do Intercom. Ela só responde depois que você envia, em seu nome.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 9a2a6697452ff12d
---
## O que ela lê

Conversas com clientes no seu espaço de trabalho do Intercom: as dos últimos 7 dias quando você conecta, e as novas conforme chegam. Ela também lê a qual espaço de trabalho e colega de equipe o login pertence e, no caso de uma conversa iniciada pela sua equipe, para qual cliente ela foi enviada, para mostrar o nome dele.

## O que ela pode fazer

Com seu próprio **Entrar com Intercom**, ela pode responder em uma conversa em seu nome, mas só depois que você toca em **Enviar** naquele texto. Ela nunca atribui, encerra ou marca conversas, nem escreve notas. Compartilhar seu próprio Intercom com o Fleet mantém suas respostas. Um Intercom compartilhado com você pelo Fleet só permite leitura.

## Tarefas do Intercom

Uma tarefa do Intercom mostra o cliente, e **Ler mensagem** abre a conversa, com **Abrir no Intercom** no menu **⋮**. Cada mensagem aparece identificada por quem a escreveu: o cliente de um lado, sua equipe e o bot dela do outro, inclusive quando um colega de equipe ou uma campanha iniciou a conversa. A resposta é enviada nessa conversa, a menos que você peça para enviá-la por e-mail.

Só as conversas atribuídas a você ou ainda sem ninguém atribuído viram tarefas. Quando um colega de equipe assume uma conversa no Intercom, a tarefa é encerrada automaticamente, com a opção **Desfazer**. Em um Intercom compartilhado com você, suas conversas são aquelas atribuídas ao colega de equipe em cujo nome você escreve.

Uma tarefa do Intercom também é encerrada automaticamente quando alguém da equipe encerra a conversa no Intercom ou responde, desde que o cliente não tenha escrito novamente e a tarefa pedisse apenas uma resposta. Isso também vale quando você respondeu pouco antes da tarefa chegar, antes que a The Machine lesse sua resposta. Uma nota, um adiamento ou uma resposta do bot nunca contam.

Quando sua Machine não pode responder no Intercom (porque ele foi compartilhado com você apenas para leitura, as respostas não estão ativadas ou não está conectado), o rascunho segue por e-mail. A tarefa explica o motivo e pergunta **Enviar por e-mail em vez disso?** Para responder no Intercom, toque em **Conecte seu próprio Intercom** na tarefa e entre na sua conta. A tarefa é então criada novamente como uma resposta no Intercom. Nada é enviado antes de você enviar.

Seu próprio Intercom e outro compartilhado com você para o mesmo espaço de trabalho não leem as conversas ao mesmo tempo: o compartilhado fica em espera, e as conversas passam para o seu, uma única vez cada.

## Conectar

1. No painel: **Conexões**, **Clientes**, Intercom. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Intercom. No seu próprio computador, primeiro emparelhe-a com sua conta.
2. Toque em **Entrar com Intercom**.
3. Autorize a The Machine (criada pela Salesflare) no Intercom. Você voltará para onde estava.

Ao entrar em outro espaço de trabalho, uma segunda conta do Intercom será adicionada.

Conectou antes de dezembro de 2026? Talvez o Intercom ainda não permita que a The Machine leia os contatos, então uma conversa iniciada pela sua equipe mostrará Remetente desconhecido. Nesse caso, uma tarefa avisa você e pede para **Reconectar** uma vez, inclusive quando você compartilha a conexão com sua equipe. Depois disso, as conversas que ela já trouxe também recebem o nome do cliente, algumas por vez.

A mensagem continua aparecendo depois que você reconecta? Então você não pode autorizar apps nesse espaço de trabalho. Peça para um administrador do Intercom que possa instalar apps entrar na conta.

O Intercom sempre conta como trabalho, para a empresa indicada pelo nome do espaço de trabalho.

## Remover

- No painel: **Conexões**, abra o Intercom, **Detalhes** e depois **Desconectar**. Ela para de ler. O que já trouxe continua disponível.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado dela na página de configuração.

## Desinstalar no Intercom

No Intercom, abra Configurações, Apps, Apps instalados e remova a The Machine.

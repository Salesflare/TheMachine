---
title: Intercom
area: connections
summary: Conversas com clientes no seu espaço de trabalho do Intercom. Ela só responde depois que você envia, como se fosse você.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 1d52ea0388eb30f0
---
## O que ela lê

As conversas com clientes no seu espaço de trabalho do Intercom: as dos últimos 7 dias quando você conecta, e depois as novas, assim que chegam. Ela também lê a qual espaço de trabalho e colega a conta usada para entrar está vinculada. Nas conversas iniciadas pela sua equipe, ela identifica o cliente para mostrar o nome dele.

## O que ela pode fazer

Com seu próprio **Entrar com o Intercom**, ela pode responder em uma conversa como se fosse você, mas só depois que você clicar em **Enviar** naquele texto. Ela nunca atribui, encerra ou marca conversas, nem escreve notas. Um Intercom compartilhado com você pelo seu Fleet permite apenas leitura.

## Tarefas do Intercom

Uma tarefa do Intercom mostra o cliente, e **Ler mensagem** abre a conversa com um link para ela no Intercom. Cada mensagem aparece abaixo do nome de quem escreveu: o cliente de um lado, sua equipe e o bot dela do outro. Isso também vale quando um colega ou uma campanha iniciou a conversa. A resposta é enviada nessa conversa, a menos que você peça para enviá-la por e-mail.

Só viram tarefas as conversas atribuídas a você ou ainda sem responsável. Quando um colega assume uma conversa no Intercom, a tarefa é encerrada automaticamente, e você pode usar **Desfazer**. Em um Intercom compartilhado com você, suas conversas são as atribuídas ao colega com quem você escreve.

Uma tarefa do Intercom também é encerrada automaticamente quando alguém da equipe encerra a conversa no Intercom ou responde e o cliente não escreve mais, caso a tarefa só pedisse uma resposta. Isso também vale quando você respondeu pouco antes de a tarefa chegar, antes de The Machine ler sua resposta. Uma nota, um adiamento ou uma resposta do bot nunca contam.

Quando sua Machine não pode responder no Intercom (porque o acesso compartilhado permite apenas leitura, as respostas não estão ativadas ou ela não está conectada), o rascunho segue por e-mail. A tarefa explica o motivo e pergunta **Enviar por e-mail em vez disso?** Para responder no Intercom, toque em **Conecte seu próprio Intercom** na tarefa e entre na sua conta. A tarefa é então criada novamente como uma resposta no Intercom. Nada é enviado antes de você confirmar.

Seu próprio Intercom e outro compartilhado com você para o mesmo espaço de trabalho não leem as conversas ao mesmo tempo: o compartilhado fica inativo, e as conversas dele passam para o seu, uma única vez cada.

## Conectar

1. No painel: **Conexões**, **Clientes**, Intercom. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Intercom. No seu próprio computador, primeiro emparelhe a Machine com sua conta.
2. Toque em **Entrar com o Intercom**.
3. Autorize The Machine (criada pela Salesflare) no Intercom. Você voltará ao ponto de partida.

Se você entrar em outro espaço de trabalho, uma segunda conta do Intercom será adicionada.

Conectou antes de dezembro de 2026? Talvez o Intercom ainda não permita que The Machine leia os contatos. Nesse caso, as conversas iniciadas pela sua equipe aparecem como remetente desconhecido. A tarefa avisa e pede que você **Reconectar** uma vez, inclusive quando você compartilha a conexão com sua equipe. Depois disso, The Machine também adiciona o nome do cliente às conversas que já trouxe, algumas de cada vez.

Isso ainda acontece depois que você reconecta? Então você não pode autorizar apps nesse espaço de trabalho. Peça para um administrador do Intercom que possa instalar apps entrar na conta.

O Intercom é sempre considerado trabalho, para a empresa indicada pelo nome do espaço de trabalho.

## Remover

- No painel: **Conexões**, abra o Intercom, toque em **Detalhes** e depois em **Desconectar**. A leitura será interrompida. O que ela já trouxe continua lá.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do Intercom na página de configuração.

## Desinstalar no Intercom

No Intercom, abra Configurações, Apps, Apps instalados e remova The Machine.

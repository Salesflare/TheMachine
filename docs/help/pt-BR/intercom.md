---
title: Intercom
area: connections
summary: Conversas com clientes no seu espaço de trabalho do Intercom. Ela só responde depois que você envia, em seu nome.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 8b1935d7768bf2cc
---
## O que ela lê

As conversas com clientes no seu espaço de trabalho do Intercom: as dos últimos 7 dias quando você conecta a conta e, depois, as novas que chegam. Ela também lê a qual espaço de trabalho e colega de equipe o login pertence. Se a conversa foi iniciada pela sua equipe, ela também lê com qual cliente foi iniciada, para mostrar o nome dele.

## O que ela pode fazer

Quando você conecta sua própria conta pelo **Entrar com Intercom**, ela pode responder em uma conversa em seu nome, mas só depois que você pressiona **Enviar** naquele texto. Ela nunca atribui, encerra ou marca conversas nem adiciona anotações. Uma conta do Intercom compartilhada com você pelo Fleet só permite leitura.

## Tarefas do Intercom

Uma tarefa do Intercom mostra o cliente, e **Ler mensagem** abre a conversa com um link para ela no Intercom. As mensagens aparecem agrupadas por quem as escreveu: as do cliente de um lado e as da sua equipe e do bot dela do outro. Isso também acontece quando um colega de equipe ou uma campanha iniciou a conversa. A resposta é enviada nessa conversa, a menos que você peça para enviá-la por e-mail.

Só as conversas atribuídas a você ou ainda sem responsável viram tarefas. Quando um colega de equipe assume uma conversa no Intercom, a tarefa é encerrada automaticamente e você pode usar **Desfazer**. Em uma conta do Intercom compartilhada com você, suas conversas são as atribuídas ao colega de equipe com quem você escreve.

Uma tarefa do Intercom também é encerrada automaticamente quando alguém da equipe encerra a conversa no Intercom ou responde e o cliente não escreve mais, se a tarefa só pedia uma resposta. Isso também vale se você respondeu pouco antes de a tarefa chegar, antes da leitura da sua resposta pela The Machine. Uma anotação, um adiamento ou uma resposta do bot nunca contam.

Quando sua Machine não pode responder no Intercom (porque a conta é compartilhada apenas para leitura, as respostas não estão ativadas ou a conta não está conectada), o rascunho segue por e-mail. A tarefa explica o motivo e pergunta **Enviar por e-mail em vez disso?** Para responder no Intercom, toque em **Conecte seu próprio Intercom** na tarefa e entre na sua conta. A tarefa então é criada novamente como uma resposta no Intercom. Nada é enviado antes de você enviar.

Sua própria conta do Intercom e uma conta compartilhada com você para o mesmo espaço de trabalho não leem as conversas ao mesmo tempo: a conta compartilhada fica em espera, e as conversas passam para a sua, uma única vez cada.

## Conectar

1. No painel: **Conexões**, **Clientes**, Intercom. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Intercom. No seu computador, primeiro pareie a Machine com sua conta.
2. Pressione **Entrar com Intercom**.
3. Autorize The Machine (criada pela Salesflare) no Intercom. Você volta para onde estava.

Ao entrar em outro espaço de trabalho, você adiciona uma segunda conta do Intercom.

Conectou a conta antes de dezembro de 2026? Uma conversa iniciada pela sua equipe pode aparecer sem o nome do cliente até você entrar de novo. Nesse caso, uma tarefa pede para você **Reconectar** uma vez. Depois disso, as conversas que ela já trouxe também recebem o nome do cliente, algumas de cada vez.

O Intercom sempre é considerado trabalho, para a empresa indicada pelo nome do espaço de trabalho.

## Remover

- No painel: **Conexões**, abra o Intercom, toque em **Detalhes** e depois em **Desconectar**. A conta para de ler as conversas. O que ela já trouxe continua.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do Intercom na página de configuração.

## Desinstalar no Intercom

No Intercom, abra Configurações, Aplicativos, Aplicativos instalados e remova The Machine.

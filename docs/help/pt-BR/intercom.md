---
title: Intercom
area: connections
summary: Conversas com clientes no seu espaço de trabalho do Intercom. Sua Machine só responde em seu nome depois que você envia a resposta.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f9a54fc30297158e
---
## O que ela lê

As conversas com clientes no seu espaço de trabalho do Intercom: as dos últimos 7 dias quando você conecta e, depois, as novas conforme chegam. Ela também lê a qual espaço de trabalho e colega o login pertence. Se a conversa foi iniciada pela sua equipe, ela identifica o cliente para mostrar o nome dele.

## O que ela pode fazer

Com seu próprio **Entrar com Intercom**, ela pode responder em uma conversa em seu nome, mas só depois que você toca em **Enviar** para enviar aquele texto exato. Ela nunca atribui, fecha ou marca conversas, nem escreve notas. Um Intercom compartilhado com você pelo seu Fleet permite apenas a leitura.

## Tarefas do Intercom

Uma tarefa do Intercom mostra o cliente. **Ler mensagem** abre a conversa e inclui um link para ela no Intercom. Cada mensagem aparece identificada por quem a escreveu: o cliente de um lado, e sua equipe e o bot dela do outro, inclusive quando um colega ou uma campanha iniciou a conversa. A resposta é enviada nessa conversa, a menos que você peça para enviá-la por e-mail.

Só as conversas atribuídas a você ou ainda sem responsável viram tarefas. Quando um colega assume uma conversa no Intercom, a tarefa correspondente é fechada automaticamente, e você pode tocar em **Desfazer**. Em um Intercom compartilhado com você, suas conversas são as atribuídas ao colega em cujo nome você escreve.

Uma tarefa do Intercom também é fechada automaticamente quando alguém da equipe fecha a conversa no Intercom ou responde e o cliente não envia outra mensagem, se a tarefa só pedia uma resposta. Isso também vale se você respondeu pouco antes de a tarefa aparecer, antes de The Machine ler sua resposta. Uma nota, uma conversa adiada ou uma resposta do bot nunca contam.

Quando sua Machine não pode responder no Intercom (porque ele é compartilhado com você apenas para leitura, as respostas não estão ativadas ou ele não está conectado), o rascunho é enviado por e-mail. A tarefa explica o motivo e pergunta **Enviar por e-mail em vez disso?** Para responder no Intercom, toque em **Conecte seu próprio Intercom** na tarefa e entre na sua conta. A tarefa é então criada novamente como resposta no Intercom. Nada é enviado antes de você tocar em enviar.

Seu próprio Intercom e um Intercom compartilhado com você para o mesmo espaço de trabalho não leem as conversas ao mesmo tempo: o compartilhado fica pausado, e as conversas passam para o seu, sem duplicatas.

## Conectar

1. No painel: **Conexões**, **Clientes**, Intercom. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Intercom. No seu próprio computador, primeiro pareie sua Machine com sua conta.
2. Toque em **Entrar com Intercom**.
3. Autorize The Machine (criada pela Salesflare) no Intercom. Você voltará à página de onde começou.

Ao entrar em outro espaço de trabalho, você adiciona uma segunda conta do Intercom.

Conectou antes de dezembro de 2026? Uma conversa iniciada pela sua equipe pode aparecer sem o nome do cliente até você entrar novamente. Nesse caso, uma tarefa pede que você toque em **Reconectar** uma vez.

O Intercom sempre conta como trabalho, para a empresa indicada no nome do espaço de trabalho.

## Remover

- No painel: **Conexões**, abra o Intercom e toque em **Detalhes** e depois em **Desconectar**. Ele para de ler as conversas. O que já foi importado permanece.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do Intercom na página de configuração.

## Desinstalar no Intercom

No Intercom, abra Configurações, Aplicativos, Aplicativos instalados e remova The Machine.

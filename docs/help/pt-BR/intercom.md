---
title: Intercom
area: connections
summary: Conversas com clientes no seu espaço de trabalho do Intercom. A resposta só é enviada depois que você autoriza, em seu nome.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 964a0a9b33dd3561
---
## O que ela lê

As conversas com clientes no seu espaço de trabalho do Intercom: as dos últimos 7 dias quando você se conecta e, depois, as novas que chegam. Ela também lê a qual espaço de trabalho e colega de equipe o login pertence. Se uma conversa foi iniciada pela sua equipe, ela identifica o cliente para quem foi enviada e mostra o nome dele.

## O que ela pode fazer

Com seu próprio **Entrar com o Intercom**, ela pode responder em uma conversa em seu nome, mas só depois que você clicar em **Enviar** para aquele texto exato. Ela nunca atribui conversas, encerra, adiciona tags ou escreve notas. Uma conexão do Intercom compartilhada com você pela sua Fleet só permite leitura.

## Tarefas do Intercom

Uma tarefa do Intercom mostra o cliente. **Ler mensagem** abre a conversa, com **Abrir no Intercom** no menu **⋮**. Cada mensagem aparece abaixo do nome de quem a escreveu: o cliente de um lado, sua equipe e o bot dela do outro, inclusive quando um colega de equipe ou uma campanha iniciou a conversa. A resposta é enviada nessa conversa, a menos que você peça para enviá-la por e-mail.

Só as conversas atribuídas a você ou ainda sem responsável viram tarefas. Quando um colega de equipe assume uma conversa no Intercom, a tarefa correspondente é concluída automaticamente, com a opção **Desfazer**. Em uma conexão do Intercom compartilhada com você, suas conversas são as atribuídas ao colega de equipe em cujo nome você escreve.

Uma tarefa do Intercom também é concluída automaticamente quando alguém da equipe encerra a conversa no Intercom ou responde e o cliente não escreve mais, se a tarefa só pedia uma resposta. Isso também vale quando você respondeu pouco antes de a tarefa chegar, antes que The Machine lesse sua resposta. Uma nota, uma tarefa adiada ou uma resposta do bot não contam.

Quando sua Machine não pode responder no Intercom (a conexão é compartilhada com você apenas para leitura, as respostas não estão ativadas ou ela não está conectada), o rascunho da resposta é enviado por e-mail. A tarefa explica o motivo e pergunta **Enviar por e-mail em vez disso?** Para responder no Intercom, toque em **Conecte seu próprio Intercom** na tarefa e faça login. A tarefa é então criada novamente como uma resposta no Intercom. Nada é enviado antes de você autorizar.

Sua conexão própria do Intercom e uma compartilhada com você para o mesmo espaço de trabalho não fazem a leitura em duplicidade: a compartilhada fica inativa e as conversas passam para a sua, uma única vez cada.

## Conectar

1. No painel: **Conexões**, **Clientes**, Intercom. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Intercom. No seu próprio computador, primeiro pareie sua Machine com sua conta.
2. Clique em **Entrar com o Intercom**.
3. Autorize The Machine (criada pela Salesflare) no Intercom. Você voltará para onde estava.

Ao fazer login em outro espaço de trabalho, você adiciona uma segunda conta do Intercom.

Conectou antes de dezembro de 2026? Talvez o Intercom ainda não permita que The Machine leia os contatos. Nesse caso, as conversas iniciadas pela sua equipe mostram Remetente desconhecido. Se isso acontecer, uma tarefa avisa e pede que você **Reconectar** uma vez, inclusive quando você compartilha a conexão com sua equipe. Depois disso, as conversas que já chegaram também passam a mostrar o nome do cliente, aos poucos.

Isso ainda acontece depois de reconectar? Então você não pode autorizar apps nesse espaço de trabalho. Peça a um administrador do Intercom que possa instalar apps para fazer login.

O Intercom sempre é considerado trabalho, para a empresa indicada pelo nome do espaço de trabalho.

## Remover

- No painel: **Conexões**, abra o Intercom, selecione **Detalhes** e depois **Desconectar**. A conexão deixa de ler. O que ela já trouxe permanece.
- Em uma Machine hospedada, você também pode selecionar **Remover** ao lado do Intercom na página de configuração.

## Desinstalar no Intercom

No Intercom, abra Configurações, Apps, Apps instalados e remova The Machine.

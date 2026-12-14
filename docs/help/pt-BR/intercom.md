---
title: Intercom
area: connections
summary: Conversas com clientes no seu workspace do Intercom. As respostas só são enviadas depois que você autoriza, em seu nome.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 32c0d9170bd3d466
---
## O que ela lê

Conversas com clientes no seu workspace do Intercom: as dos últimos 7 dias quando você conecta a conta e, depois, as novas que chegam. Ela também lê a qual workspace e colega de equipe o login pertence. Se a conversa foi iniciada pela sua equipe, ela identifica o único cliente para quem foi enviada e mostra o nome dele.

A Caixa de entrada e o visualizador de mensagens mantêm espaços entre os parágrafos de cada balão, inclusive em uma conexão somente leitura compartilhada com você. Quebras de linha únicas continuam únicas. Conversas mais antigas voltam a ter o espaçamento quando passam por uma sincronização normal.

## O que ela pode fazer

Com seu próprio **Entrar com o Intercom**, ela pode responder em uma conversa em seu nome, mas só depois que você clicar em **Enviar** para aquele texto exato. Ela nunca atribui conversas, fecha, marca com tags nem escreve notas. Ao compartilhar seu próprio Intercom com seu Fleet, suas respostas são mantidas. Um Intercom compartilhado com você pelo seu Fleet permite apenas leitura.

Essa conexão não é compatível com reações a mensagens.

## Tarefas do Intercom

Uma tarefa do Intercom mostra o cliente. **Ler mensagem** abre a conversa, com **Abrir no Intercom** no menu **⋮**. Cada mensagem aparece abaixo do nome de quem a escreveu: o cliente de um lado, sua equipe e o bot dela do outro. Isso também vale quando um colega de equipe ou uma campanha iniciou a conversa. A resposta é enviada nessa conversa, a menos que você peça para responder por e-mail.

Uma conversa em uma caixa de entrada de suporte compartilhada fica com a equipe, a menos que seja atribuída a você, peça por você ou um colega de equipe a encaminhe para você. Quando um colega assume uma conversa no Intercom, a tarefa é fechada automaticamente, com **Desfazer**. Em um Intercom compartilhado com você, suas conversas são as atribuídas ao colega de equipe em cujo nome você escreve.

Uma tarefa do Intercom também é fechada automaticamente quando alguém da equipe fecha a conversa no Intercom ou responde a ela e o cliente não escreve mais nada, se a tarefa só pedia uma resposta. Isso também vale quando você respondeu pouco antes de a tarefa chegar, antes de The Machine ler sua resposta. Uma nota, uma mensagem adiada ou a resposta de um bot nunca contam.

Quando sua Machine não pode responder no Intercom (porque foi compartilhada com você somente para leitura, porque as respostas não estão ativadas ou porque não está conectada), o rascunho segue por e-mail. A tarefa explica o motivo e pergunta **Enviar por e-mail em vez disso?** Para responder no Intercom, toque em **Conecte seu próprio Intercom** na tarefa e faça login. A tarefa é então criada novamente como uma resposta no Intercom. Nada é enviado antes de você autorizar.

Seu próprio Intercom e um compartilhado com você para o mesmo workspace não leem as conversas ao mesmo tempo: o compartilhado fica inativo, e as conversas passam para o seu, uma vez cada.

## Conectar

1. No painel: **Conexões**, **Clientes**, Intercom. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Intercom. No seu próprio computador, primeiro emparelhe a Machine com sua conta.
2. Toque em **Entrar com o Intercom**.
3. Autorize The Machine (criada pela Salesflare) no Intercom. Você volta ao lugar de onde começou.

Ao fazer login em outro workspace, você adiciona uma segunda conta do Intercom.

Conectou antes de dezembro de 2026? Talvez o Intercom ainda não permita que The Machine leia os contatos. Nesse caso, uma conversa iniciada pela sua equipe aparece como remetente desconhecido. Se isso acontecer, uma tarefa pedirá que você **Reconectar** uma vez. Depois disso, as conversas que ela já importou também recebem o nome do cliente, aos poucos.

Ainda aparece depois que você reconecta? Então você não pode autorizar apps nesse workspace. Peça para um administrador do Intercom com permissão para instalar apps fazer login.

O Intercom sempre é considerado trabalho, para a empresa indicada pelo nome do workspace.

## Compartilhar com seu Fleet de Trabalho

Em **Fleet**, abra seu Fleet de Trabalho, acesse **Conexões compartilhadas** e escolha **Compartilhar Intercom**. Confira os nomes e endereços de e-mail para escolher quem terá acesso. Toque em **Faça login para compartilhar**, faça login no mesmo workspace e autorize **The Machine (Read Only)**. Cada colega de equipe recebe um login separado, que permite apenas leitura. Sua própria conexão continua permitindo respostas. Se o login somente leitura ainda não estiver disponível, o compartilhamento fica pendente.

Já está compartilhando seu próprio login? Em **Conexões**, abra o Intercom e escolha **Mudar para somente leitura**. Seus colegas de equipe podem continuar lendo enquanto você faz login. As Machines deles substituem a cópia antiga na próxima sincronização. Para revogar qualquer cópia antiga fora da The Machine, desinstale **The Machine** no Intercom e reconecte sua própria conexão para voltar a responder.

Quando alguém sai ou você para de compartilhar, a Machine dessa pessoa exclui a cópia compartilhada. Para revogar um login somente leitura no Intercom, acesse **Configurações**, **Apps**, **Installed apps** e desinstale **The Machine (Read Only)**. Suas próprias respostas continuam funcionando. Se ainda estiver compartilhando, faça login de novo para que seus colegas de equipe continuem lendo.

Se você compartilhou um token colado na CLI, substitua-o por um token de um app dedicado somente leitura quando alguém sair. Revogue o token antigo no Intercom.

## Remover

- No painel: **Conexões**, abra o Intercom, **Detalhes** e depois **Desconectar**. A leitura será interrompida. O que já foi importado continuará lá.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado dela na página de configuração.

## Desinstalar no Intercom

No Intercom, acesse Settings, Apps, Installed apps e remova The Machine.

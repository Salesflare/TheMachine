---
title: Intercom
area: connections
summary: Conversas com clientes no seu espaço de trabalho do Intercom. Ela só responde depois que você envia, em seu nome.
covers: connector:intercom
code: connectors/intercom.py, machine/sending/intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 38d3034b60dcf990
---
## O que ela lê

Conversas com clientes no seu espaço de trabalho do Intercom: as dos últimos 7 dias quando você conecta, e as novas conforme chegam. Ela também lê a qual espaço de trabalho e colega de equipe o login pertence e, quando sua equipe iniciou uma conversa, para qual cliente ela foi enviada, para mostrar o nome dele.

A Caixa de entrada e o visualizador de mensagens deixam espaço entre os parágrafos de cada balão, inclusive em uma conexão somente para leitura compartilhada com você. Quebras de linha únicas continuam únicas. Conversas mais antigas recuperam o espaçamento quando chegam por uma sincronização regular.

## O que ela pode fazer

Com seu próprio **Entrar com o Intercom**, ela pode responder em uma conversa em seu nome, mas só depois que você tocar em **Enviar** naquele texto específico. Ela nunca atribui, encerra, adiciona tags nem escreve notas. Ao compartilhar seu próprio Intercom com seu Fleet, você continua podendo responder. Um Intercom compartilhado com você pelo seu Fleet só permite leitura.

Os arquivos do rascunho acompanham a resposta, na mesma conversa: até 10 arquivos, com 18 MB no total. Abra-os na tarefa antes de enviar. Se o Intercom recusar um arquivo, a tarefa avisa e nada é enviado.

Esta conexão não oferece suporte a reações a mensagens.

## Tarefas do Intercom

Uma tarefa do Intercom mostra o cliente, e **Ler mensagem** abre a conversa, com **Abrir no Intercom** no menu **⋮**. Cada mensagem aparece abaixo de quem a escreveu: o cliente de um lado, sua equipe e o bot dela do outro, inclusive quando um colega de equipe ou uma campanha iniciou a conversa. A resposta é enviada nessa conversa, com os arquivos, a menos que você peça claramente outro canal.

Uma conversa em uma caixa de entrada de suporte compartilhada continua com a equipe, a menos que seja atribuída a você, o cliente peça para falar com você ou um colega de equipe a encaminhe para você. Quando um colega de equipe assume uma conversa no Intercom, a tarefa correspondente se fecha sozinha, com **Desfazer**. Em um Intercom compartilhado com você, suas conversas são as atribuídas ao colega de equipe em cujo nome você escreve.

Uma tarefa do Intercom também se fecha sozinha quando alguém da equipe encerra a conversa no Intercom ou responde e o cliente não escreve mais, se a tarefa pedia apenas uma resposta. Isso também vale quando você respondeu pouco antes de a tarefa chegar, antes de a The Machine ler sua resposta. Uma nota, uma ação de adiar ou a resposta de um bot nunca contam.

Quando sua Machine não consegue responder no Intercom (porque o acesso compartilhado é somente para leitura, as respostas não estão ativadas ou a conexão não está ativa), o rascunho vira um e-mail. A tarefa explica o motivo e pergunta **Enviar por e-mail em vez disso?** Para responder no Intercom, toque em **Conecte seu próprio Intercom** na tarefa e faça login. A tarefa é então criada novamente como uma resposta no Intercom. Nada é enviado antes de você enviar.

Seu próprio Intercom e um Intercom compartilhado com você para o mesmo espaço de trabalho não leem as mesmas conversas: o compartilhado fica inativo, e as conversas passam para o seu, uma vez cada.

## Conectar

1. No painel: **Conexões**, **Clientes**, Intercom. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Intercom. No seu próprio computador, primeiro pareie sua Machine com sua conta.
2. Toque em **Entrar com o Intercom**.
3. Autorize The Machine (criada pela Salesflare) no Intercom. Você volta para onde começou.

Ao entrar em outro espaço de trabalho, você adiciona uma segunda conta do Intercom.

Conectou antes de dezembro de 2026? Talvez o Intercom ainda não permita que a The Machine leia contatos. Nesse caso, uma conversa iniciada pela sua equipe aparece como Remetente desconhecido. Se isso acontecer, uma tarefa pede que você toque em **Reconectar** uma vez. Depois disso, as conversas que ela já importou também recebem o nome do cliente, algumas de cada vez.

Ainda aparece como remetente desconhecido depois que você reconecta? Então você não pode autorizar apps nesse espaço de trabalho. Peça a um administrador do Intercom que possa instalar apps para entrar.

O Intercom sempre conta como trabalho, para a empresa indicada pelo nome do espaço de trabalho.

## Compartilhar com seu Fleet de Trabalho

Em **Fleet**, abra seu Fleet de Trabalho, acesse **Conexões compartilhadas** e escolha **Compartilhar Intercom**. Confira os nomes e endereços de e-mail para escolher quem terá acesso. Toque em **Faça login para compartilhar**, entre no mesmo espaço de trabalho e autorize **The Machine (Read Only)**. Cada colega de equipe recebe um login separado, que só permite leitura. Sua própria conexão continua permitindo respostas. Se o login somente para leitura ainda não estiver disponível, o compartilhamento fica pendente.

Já está compartilhando seu próprio login? Em **Conexões**, abra o Intercom e escolha **Mudar para somente leitura**. Seus colegas de equipe podem continuar lendo enquanto você faz login. As Machines deles substituem a cópia antiga na próxima sincronização. Para revogar qualquer cópia antiga fora da The Machine, desinstale **The Machine** no Intercom e reconecte sua própria conexão para restaurar as respostas.

Quando alguém sai ou você deixa de compartilhar, a Machine dessa pessoa apaga a cópia compartilhada. Para revogar um login somente para leitura no Intercom, acesse **Configurações**, **Apps**, **Installed apps** e desinstale **The Machine (Read Only)**. Suas respostas continuam funcionando. Se você ainda estiver compartilhando, entre novamente para que seus colegas de equipe continuem lendo.

Se você compartilhou um token colado na CLI, substitua-o por um token de um app dedicado somente para leitura quando alguém sair. Revogue o token antigo no Intercom.

## Remover

- No painel: **Conexões**, abra o Intercom, **Detalhes** e toque em **Desconectar**. Ela para de ler. O que já foi importado permanece.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado dela na página de configuração.

## Desinstalar no Intercom

No Intercom, abra Settings, Apps, Installed apps e remova The Machine.

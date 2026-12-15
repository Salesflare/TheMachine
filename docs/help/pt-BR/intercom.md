---
title: Intercom
area: connections
summary: Conversas com clientes no seu workspace do Intercom. Ela só responde depois que você envia, em seu nome.
covers: connector:intercom
code: connectors/intercom.py, intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f20834e97e4f9f49
---
## O que ela lê

Conversas com clientes no seu workspace do Intercom: as dos últimos 7 dias quando você conecta a conta e, depois, as novas que chegam. Ela também lê a qual workspace e colega de equipe o login pertence. Se sua equipe iniciou uma conversa, ela identifica o único cliente para quem a mensagem foi enviada e mostra o nome dele.

A caixa de entrada e o visualizador de mensagens mantêm um espaço entre os parágrafos de cada balão, inclusive em uma conexão compartilhada com você que seja somente para leitura. Quebras de linha simples continuam simples. Conversas mais antigas recuperam o espaçamento quando passam por uma sincronização normal.

## O que ela pode fazer

Com seu próprio **Login com o Intercom**, ela pode responder em uma conversa em seu nome, mas só depois que você clicar em **Enviar** para aquele texto específico. Ela nunca atribui, encerra, marca nem adiciona notas. Compartilhar sua própria conta do Intercom com o seu Fleet mantém o recurso de resposta. Uma conexão do Intercom compartilhada com você pelo seu Fleet só permite leitura.

Os arquivos anexados ao rascunho vão junto com a resposta, na mesma conversa: até 10 arquivos, com no máximo 18 MB no total. Abra os arquivos na tarefa antes de enviar. Se o Intercom recusar um arquivo, a tarefa avisa e nada é enviado.

Esta conexão não é compatível com reações a mensagens.

## Tarefas do Intercom

Uma tarefa do Intercom mostra o cliente. **Ler mensagem** abre a conversa, e **Abrir no Intercom** fica no menu **⋮**. Cada mensagem aparece sob o nome de quem a escreveu: o cliente de um lado, sua equipe e o bot dela do outro, inclusive quando um colega de equipe ou uma campanha iniciou a conversa. A resposta é enviada nessa conversa, com os arquivos, a menos que você peça claramente outro canal.

Uma conversa em uma caixa de entrada de suporte compartilhada fica com a equipe, a menos que seja atribuída a você, peça por você ou um colega de equipe a encaminhe para você. Quando um colega de equipe assume uma conversa no Intercom, a tarefa é encerrada automaticamente e você pode usar **Desfazer**. Em uma conta do Intercom compartilhada com você, suas conversas são as atribuídas ao colega de equipe em cujo nome você escreve.

Uma tarefa do Intercom também é encerrada automaticamente quando alguém da equipe encerra a conversa no Intercom ou responde e o cliente não escreve mais, se a tarefa pedia apenas uma resposta. Isso também vale quando você respondeu pouco antes de a tarefa chegar, antes de The Machine ler sua resposta. Uma nota, um adiamento ou a resposta de um bot nunca contam.

Quando sua Machine não pode responder no Intercom, porque a conexão compartilhada com você permite apenas leitura, as respostas não estão ativadas ou a conta não está conectada, o rascunho é enviado por e-mail. A tarefa explica o motivo e pergunta **Enviar por e-mail em vez disso?** Para responder no Intercom, toque em **Conecte seu próprio Intercom** na tarefa e faça login. A tarefa é então criada novamente como uma resposta no Intercom. Nada é enviado antes de você confirmar.

Sua própria conta do Intercom e uma conta compartilhada com você para o mesmo workspace não leem ao mesmo tempo: a compartilhada fica inativa e as conversas passam para a sua, uma vez cada.

## Conectar

1. No painel: **Conexões**, **Clientes**, Intercom. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Intercom. No seu próprio computador, primeiro pareie a Machine com sua conta.
2. Clique em **Login com o Intercom**.
3. Autorize The Machine, desenvolvido pela Salesflare, no Intercom. Você voltará à página de onde começou.

Ao entrar em outro workspace, você adiciona uma segunda conta do Intercom.

Conectou antes de dezembro de 2026? Talvez o Intercom ainda não permita que The Machine leia contatos, então uma conversa iniciada pela sua equipe aparece como remetente desconhecido. Nesse caso, uma tarefa pede que você **Reconectar** uma vez. Depois disso, The Machine também identifica os clientes nas conversas que já importou, aos poucos.

Ainda aparece assim depois de reconectar? Então você não pode autorizar apps nesse workspace. Peça a um administrador do Intercom que possa instalar apps para entrar.

O Intercom sempre é considerado trabalho, para a empresa indicada pelo nome do workspace.

## Compartilhar com seu Fleet de Trabalho

Em **Fleet**, abra seu Fleet de Trabalho, acesse **Conexões compartilhadas** e escolha **Compartilhar Intercom**. Confira os nomes e endereços de e-mail para selecionar quem terá acesso. Clique em **Faça login para compartilhar**, entre no mesmo workspace e autorize **The Machine (Somente leitura)**. Cada colega de equipe terá um login separado, que só permite leitura. Sua própria conexão continua permitindo respostas. Se o login somente para leitura ainda não estiver disponível, o compartilhamento fica pendente.

Já está compartilhando seu próprio login? Em **Conexões**, abra o Intercom e escolha **Mudar para somente leitura**. Seus colegas de equipe podem continuar lendo enquanto você entra. As Machines deles substituem a cópia antiga na próxima sincronização. Para revogar qualquer cópia antiga fora da The Machine, desinstale **The Machine** no Intercom e reconecte sua própria conta para restaurar o recurso de resposta.

Quando alguém sai ou você deixa de compartilhar, a Machine dessa pessoa exclui a cópia compartilhada. Para revogar um login somente para leitura no Intercom, acesse **Configurações**, **Apps**, **Apps instalados** e desinstale **The Machine (Somente leitura)**. Suas próprias respostas continuam funcionando. Se você ainda estiver compartilhando, entre novamente para que seus colegas de equipe possam continuar lendo.

Se você compartilhou um token colado na CLI, substitua-o por um token de um app dedicado somente para leitura quando alguém sair. Revogue o token antigo no Intercom.

## Remover

- No painel: **Conexões**, abra o Intercom, **Detalhes** e clique em **Desconectar**. A conta para de ler. O que ela já importou continua disponível.
- Em uma Machine hospedada, você também pode clicar em **Remover** ao lado dela na página de configuração.

## Desinstalar no Intercom

No Intercom, acesse **Configurações**, **Apps**, **Apps instalados** e desinstale The Machine.

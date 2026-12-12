---
title: Intercom
area: connections
summary: Conversas com clientes no seu espaço de trabalho do Intercom. Ela só responde depois que você envia, como se fosse você.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: c7f4718f3633acbf
---
## O que ela lê

Conversas com clientes no seu espaço de trabalho do Intercom: as dos últimos 7 dias quando você conecta, e depois as novas que chegam. Ela também lê a qual espaço de trabalho e colega de equipe o login pertence e, no caso de uma conversa iniciada pela sua equipe, para qual cliente ela foi enviada, para mostrar o nome dele.

A Caixa de entrada e o visualizador de mensagens mantêm um espaço entre os parágrafos em cada balão, inclusive em uma conexão somente para leitura compartilhada com você. Quebras de linha simples continuam simples. Conversas mais antigas recuperam o espaçamento quando são sincronizadas normalmente.

## O que ela pode fazer

Com seu próprio **Login com Intercom**, ela pode responder em uma conversa como você, mas só depois que você pressiona **Enviar** para enviar aquele texto. Ela nunca atribui, encerra ou marca conversas, nem escreve notas. Ao compartilhar seu próprio Intercom com seu Fleet, suas respostas continuam funcionando. Uma conexão com o Intercom compartilhada com você pelo seu Fleet só permite leitura.

Esta conexão não aceita reações a mensagens.

## Tarefas do Intercom

Uma tarefa do Intercom mostra o cliente, e **Ler mensagem** abre a conversa, com **Abrir no Intercom** no menu **⋮**. Cada mensagem aparece sob o nome de quem a escreveu: o cliente de um lado, sua equipe e o bot dela do outro, inclusive quando um colega de equipe ou uma campanha iniciou a conversa. A resposta é enviada nessa conversa, a menos que você peça para enviá-la por e-mail.

Só as conversas atribuídas a você ou ainda sem responsável viram tarefas. Quando um colega de equipe assume uma conversa no Intercom, a tarefa é encerrada automaticamente, com a opção **Desfazer**. Em uma conexão com o Intercom compartilhada com você, suas conversas são as atribuídas ao colega de equipe com quem você escreve.

Uma tarefa do Intercom também é encerrada automaticamente quando alguém da equipe encerra a conversa no Intercom ou responde a ela e o cliente não escreve mais nada, se a tarefa pedia apenas uma resposta. Isso também vale quando você respondeu pouco antes de a tarefa chegar, antes de The Machine ler sua resposta. Uma nota, uma mensagem adiada ou a resposta de um bot nunca contam.

Quando sua Machine não pode responder no Intercom (porque a conexão compartilhada com você é somente para leitura, as respostas não estão ativadas ou ela não está conectada), o rascunho é enviado por e-mail. A tarefa explica o motivo e pergunta **Enviar por e-mail em vez disso?** Para responder no Intercom, toque em **Conecte seu próprio Intercom** na tarefa e faça login. A tarefa é então criada novamente como uma resposta no Intercom. Nada é enviado antes de você enviar.

Sua conexão própria com o Intercom e uma conexão compartilhada com você para o mesmo espaço de trabalho não leem as conversas ao mesmo tempo: a conexão compartilhada fica inativa, e as conversas passam para a sua, uma vez cada.

## Conectar

1. No painel: **Conexões**, **Clientes**, Intercom. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Intercom. No seu próprio computador, primeiro pareie a Machine com sua conta.
2. Pressione **Entrar com Intercom**.
3. Autorize The Machine (criada pela Salesflare) no Intercom. Você voltará ao ponto de partida.

Ao fazer login em outro espaço de trabalho, você adiciona uma segunda conta do Intercom.

Conectou antes de dezembro de 2026? Talvez o Intercom ainda não permita que The Machine leia contatos, então uma conversa iniciada pela sua equipe aparece como Remetente desconhecido. Nesse caso, uma tarefa pede que você **Reconectar** uma vez. Depois disso, o nome do cliente também aparece nas conversas que ela já trouxe, aos poucos.

Continua aparecendo? Então você não pode autorizar apps nesse espaço de trabalho. Peça a um administrador do Intercom que possa instalar apps para fazer login.

O Intercom sempre é considerado trabalho, para a empresa indicada pelo nome do espaço de trabalho.

## Compartilhar com seu Fleet de Trabalho

Em **Fleet**, abra seu Fleet de Trabalho, acesse **Conexões compartilhadas** e escolha **Compartilhar Intercom**. Confira os nomes e endereços de e-mail para escolher quem terá acesso. Pressione **Faça login para compartilhar**, entre no mesmo espaço de trabalho e autorize **The Machine (somente leitura)**. Seus colegas de equipe terão um login separado, que só permite leitura. Sua própria conexão continuará podendo responder. Se o login somente para leitura ainda não estiver disponível, o compartilhamento ficará aguardando.

Já está compartilhando seu próprio login? Em **Conexões**, abra o Intercom e escolha **Mudar para somente leitura**. Seus colegas de equipe poderão continuar lendo enquanto você faz login. As Machines deles substituirão a cópia antiga na próxima sincronização. Para revogar qualquer cópia antiga fora de The Machine, desinstale **The Machine** no Intercom e reconecte sua própria conexão para restaurar as respostas.

Quando alguém sair ou você parar de compartilhar, a Machine dessa pessoa excluirá a cópia compartilhada. Para revogar um login somente para leitura no Intercom, acesse **Configurações**, **Apps**, **Apps instalados** e desinstale **The Machine (somente leitura)**. Suas próprias respostas continuarão funcionando. Se você ainda estiver compartilhando, faça login novamente para que seus colegas de equipe continuem lendo.

Se você compartilhou um token colado na CLI, substitua-o por um token de um app dedicado somente para leitura quando alguém sair. Revogue o token antigo no Intercom.

## Remover

- No painel: **Conexões**, abra o Intercom, **Detalhes** e **Desconectar**. A conexão para de ler. O que ela já trouxe continua lá.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado dela na página de configuração.

## Desinstalar no Intercom

No Intercom, abra Configurações, Apps, Apps instalados e remova The Machine.

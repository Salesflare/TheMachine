---
title: Intercom
area: connections
summary: Conversas com clientes no seu espaço de trabalho do Intercom. Ela só responde depois que você envia, como se fosse você.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 820cee3d0cd1a5e6
---
## O que ela lê

As conversas com clientes no seu espaço de trabalho do Intercom: as dos últimos 7 dias quando você conecta, e depois as novas que chegam. Ela também lê a qual espaço de trabalho e colega de equipe o login pertence. Nas conversas iniciadas pela sua equipe, ela identifica o único cliente para quem a conversa foi direcionada e mostra o nome dele.

## O que ela pode fazer

Com sua própria conexão do Intercom, ela pode responder em uma conversa como se fosse você, mas só depois que você clicar em **Enviar** naquele texto. Ela nunca atribui, encerra ou marca conversas, nem escreve notas. Ao compartilhar sua própria conexão do Intercom com seu Fleet, você continua podendo responder. Uma conexão do Intercom compartilhada com você pelo seu Fleet permite apenas leitura.

## Tarefas do Intercom

Uma tarefa do Intercom mostra o cliente. **Ler mensagem** abre a conversa, e **Abrir no Intercom** aparece no menu **⋮**. Cada mensagem aparece identificada por quem a escreveu: o cliente de um lado, sua equipe e o bot dela do outro. Isso também vale quando um colega de equipe ou uma campanha iniciou a conversa. A resposta é enviada nessa conversa, a menos que você peça para enviá-la por e-mail.

Só viram tarefas as conversas atribuídas a você ou que ainda não têm responsável. Quando um colega de equipe assume uma conversa no Intercom, a tarefa é encerrada automaticamente, e você pode usar **Desfazer**. Em uma conexão do Intercom compartilhada com você, suas conversas são as atribuídas ao colega de equipe com quem você escreve.

Uma tarefa do Intercom também é encerrada automaticamente quando alguém da equipe encerra a conversa no Intercom ou responde e o cliente não escreve mais, se a tarefa pedia apenas uma resposta. Isso também vale quando você respondeu pouco antes de a tarefa chegar, antes de The Machine ler sua resposta. Uma nota, uma tarefa adiada ou uma resposta do bot nunca contam.

Quando sua Machine não pode responder no Intercom, porque a conexão compartilhada permite apenas leitura, as respostas não estão ativadas ou ela não está conectada, o rascunho é enviado por e-mail. A tarefa explica o motivo e pergunta **Enviar por e-mail em vez disso?** Para responder no Intercom, toque em **Conecte seu próprio Intercom** na tarefa e faça login. A tarefa então é recriada como uma resposta no Intercom. Nada é enviado antes de você enviar.

Sua própria conexão do Intercom e uma conexão compartilhada com você para o mesmo espaço de trabalho não leem as conversas ao mesmo tempo. A conexão compartilhada fica inativa, e as conversas passam para a sua, uma única vez cada.

## Conectar

1. No painel: **Conexões**, **Clientes**, Intercom. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Intercom. No seu próprio computador, primeiro pareie a Machine com sua conta.
2. Clique em **Entrar com Intercom**.
3. Autorize The Machine (criada pela Salesflare) no Intercom. Você voltará à página de onde começou.

Ao fazer login em outro espaço de trabalho, você adiciona uma segunda conta do Intercom.

Conectou antes de dezembro de 2026? Talvez o Intercom ainda não permita que The Machine leia contatos. Nesse caso, uma conversa iniciada pela sua equipe aparece como Remetente desconhecido. Se isso acontecer, uma tarefa pedirá que você **Reconectar** uma vez. Depois disso, o nome do cliente também será adicionado às conversas que já chegaram, algumas de cada vez.

Ainda aparece depois que você reconecta? Então você não pode autorizar apps nesse espaço de trabalho. Peça a um administrador do Intercom que possa instalar apps para fazer login.

O Intercom sempre é considerado trabalho, associado à empresa indicada no nome do espaço de trabalho.

## Compartilhar com seu Fleet de Trabalho

Em **Fleet**, abra seu Fleet de Trabalho, acesse **Conexões compartilhadas** e escolha **Compartilhar Intercom**. Confira os nomes e endereços de e-mail para escolher quem terá acesso. Clique em **Faça login para compartilhar**, entre no mesmo espaço de trabalho e autorize **The Machine (somente leitura)**. Cada colega de equipe terá um login separado, que permite apenas leitura. Sua própria conexão continuará permitindo respostas. Se o login somente para leitura ainda não estiver disponível, o compartilhamento ficará pendente.

Já está compartilhando seu próprio login? Em **Conexões**, abra o Intercom e escolha **Mudar para somente leitura**. Os colegas de equipe poderão continuar lendo enquanto você faz login. As Machines deles substituirão a cópia antiga na próxima sincronização. Para revogar qualquer cópia antiga fora de The Machine, desinstale **The Machine** no Intercom e reconecte sua própria conexão para voltar a responder.

Quando alguém sair ou você parar de compartilhar, a Machine dessa pessoa excluirá a cópia compartilhada. Para revogar um login somente para leitura no Intercom, acesse **Configurações**, **Apps**, **Apps instalados** e desinstale **The Machine (somente leitura)**. Suas respostas continuarão funcionando. Se você ainda estiver compartilhando, faça login novamente para que os colegas de equipe possam continuar lendo.

Se você compartilhou um token colado na CLI, quando alguém sair, substitua-o por um token de um app dedicado somente para leitura. Revogue o token antigo no Intercom.

## Remover

- No painel: **Conexões**, abra o Intercom, **Detalhes** e depois **Desconectar**. A conexão para de ler, mas o que ela já trouxe continua lá.
- Em uma Machine hospedada, você também pode clicar em **Remover** ao lado dela na página de configuração.

## Desinstalar no Intercom

No Intercom, acesse **Configurações**, **Apps**, **Apps instalados** e remova The Machine.

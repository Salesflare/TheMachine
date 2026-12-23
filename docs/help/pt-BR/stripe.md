---
title: Stripe
area: connections
summary: Pagamentos recusados, contestações, cancelamentos e novas assinaturas de alto valor. A integração só lê dados.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 60538f290ede889c
---
## O que ela lê

Eventos da sua conta Stripe que podem exigir sua atenção: pagamentos recusados, contestações, cancelamentos e novas assinaturas de alto valor, junto com o cliente relacionado a cada evento. O e-mail do cliente conecta o evento à pessoa e à organização dela no [Graph](graph.md).

Um pagamento recusado informa a que se refere (um primeiro pagamento, uma renovação) e quando o Stripe tentará novamente. Ele não informa por que o cartão foi recusado: o Stripe não inclui esse dado no evento. Para saber o motivo, abra o evento no Stripe.

Na conta Stripe que você conectou, um pagamento recusado vira uma tarefa quando o Stripe não vai tentar novamente, e uma contestação vira uma tarefa quando precisa de resposta. Vários valores pequenos podem aparecer em uma única tarefa. Enquanto o Stripe ainda estiver tentando novamente ou alguém da equipe já estiver cuidando do caso, nenhuma tarefa deve aparecer. Um pagamento recusado ou uma contestação nunca marca uma tarefa como feita. Em uma conta que alguém da equipe compartilhou com você, essa pessoa é responsável por agir.

Sua Machine lê os eventos novos a cada 15 minutos. Para lê-los na hora, pressione **Verificar agora** em **Tarefas**.

## O que ela pode fazer

Nada no Stripe. Ela nunca emite reembolsos, tenta cobrar novamente nem altera nada. Ela solicita apenas acesso de leitura, e o Stripe mostra isso antes de você instalar a integração.

## Conectar

Entre com o Stripe, do jeito mais fácil:

1. No painel: **Conexões**, **Clientes**, Stripe. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Stripe. No seu próprio computador, primeiro conecte sua conta à Machine.
2. Pressione **Entrar com Stripe**. O Stripe pergunta qual conta você quer usar e mostra o que The Machine poderá ler.
3. Pressione **Instalar**. Você voltará para onde estava, e o Stripe estará conectado.

No seu próprio computador, você também pode colar uma chave restrita:

1. No Stripe, crie uma chave restrita com acesso de leitura a Events, Customers e Account, e sem acesso a todo o resto. Adicione acesso de leitura a Charges para ver de qual cliente é uma contestação.
2. Encontre o ID da sua conta (acct_...) em Settings, Business details.
3. Abra o Stripe como explicado acima (ou execute `assistant connect stripe`), abra **Ou cole uma chave restrita**, cole o ID da conta e a chave e pressione **Conectar**.

No seu próprio computador, se a opção Entrar com Stripe ainda não estiver disponível, Conexões avisará e abrirá esse formulário diretamente.

## Conectar uma vez para toda a equipe

Em um Fleet de Trabalho, uma pessoa proprietária ou administradora conecta o Stripe uma vez e compartilha com a equipe:

1. Conecte o Stripe na sua própria Machine (acima). A caixa **Conexões compartilhadas** na aba do Fleet também tem a opção **Conectar Stripe**.
2. Na aba do Fleet, abra **Compartilhar Stripe**. Todos estarão selecionados. Desmarque quem não deve ter acesso e pressione **Compartilhar**.

As Machines das outras pessoas da equipe também poderão ler os dados. Em Conexões, você pode ver quem compartilhou o acesso. Só as pessoas administradoras do Fleet podem alterá-lo ou interrompê-lo. Sua Machine renova o acesso delas a cada hora. Se ela estiver desligada, o acesso ao Stripe ficará pausado. Ninguém recebe seus dados de acesso. Se você entrar novamente no Stripe, o compartilhamento continua ativo. Saiba mais: [Fleets](fleet.md).

Compartilhou uma chave colada? As outras pessoas da equipe ainda podem ter essa chave. Por isso, entrar com o Stripe adiciona esse acesso sem remover a chave compartilhada. Para trocar, **Parar de compartilhar**, revogue a chave no Stripe e compartilhe o acesso pelo login.

Se alguém da equipe também conectar a mesma conta Stripe por conta própria, os dados serão lidos apenas uma vez: a conexão compartilhada ficará inativa.

Não é possível compartilhar uma conexão com o Stripe feita por um serviço cuja chave também dê acesso a outros apps. Em vez disso, conecte o Stripe diretamente para a equipe.

## Remover

- No painel: **Conexões**, abra Stripe, **Detalhes** e pressione **Desconectar**. Os dados que a integração já trouxe continuam disponíveis.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da conexão na página de configuração.
- Se a conexão foi compartilhada com um Fleet, primeiro pressione **Parar de compartilhar** na aba do Fleet.

## Revogar o acesso no Stripe

- Se você entrou com o Stripe: no Stripe, abra Settings, Installed apps e desinstale The Machine. O acesso termina na hora. Em uma Machine hospedada, o Stripe se desconectará sozinho, geralmente em alguns minutos. No seu próprio computador, ou se você compartilhar o acesso com um Fleet, a conexão continuará na lista e pedirá que você entre novamente até desconectá-la.
- Se usou uma chave restrita: no Stripe, abra Developers, API keys e exclua ou renove a chave.

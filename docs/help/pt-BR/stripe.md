---
title: Stripe
area: connections
summary: Pagamentos recusados, disputas, cancelamentos e novas assinaturas de alto valor. A conexão só permite leitura.
covers: connector:stripe
code: connectors/stripe.py, machine/fleet/shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 7380af1e4ab5a608
---
## O que ela lê

Eventos na sua conta do Stripe que podem exigir sua atenção: pagamentos recusados, disputas, cancelamentos e novas assinaturas de alto valor, junto com o cliente relacionado. O e-mail do cliente associa o evento à pessoa e à organização dela no [Graph](graph.md).

Um pagamento recusado informa a que se refere (um primeiro pagamento, uma renovação) e quando o Stripe tentará novamente. O evento não informa por que o cartão foi recusado. Para saber o motivo, abra o evento no Stripe.

Na conta do Stripe que você conectou, um pagamento recusado vira uma tarefa quando o Stripe não tenta novamente, e uma disputa vira uma tarefa quando precisa de resposta. Vários pagamentos pequenos podem virar uma única tarefa. Enquanto o Stripe ainda estiver tentando cobrar ou quando alguém da equipe já estiver cuidando do caso, nenhuma tarefa será criada. Um pagamento recusado ou uma disputa nunca marca uma tarefa como feita. Em uma conta que alguém da equipe compartilhou com você, cabe a essa pessoa agir.

Sua Machine consulta novos eventos a cada 15 minutos. Para consultar na hora, pressione **Verificar agora** em **Tarefas**.

## O que ela pode fazer

Nada no Stripe. Ela nunca reembolsa pagamentos, tenta cobrá-los novamente nem altera nada. Ela solicita apenas acesso de leitura, e o Stripe mostra isso antes de você instalar a conexão.

## Conectar

Entre com o Stripe, do jeito mais simples:

1. No painel: **Conexões**, **Clientes**, Stripe. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Stripe. No seu próprio computador, primeiro pareie sua Machine com sua conta.
2. Pressione **Entrar com Stripe**. O Stripe pergunta qual conta você quer usar e mostra o que a The Machine pode ler.
3. Pressione **Instalar**. Você voltará ao ponto de partida, e a conexão com o Stripe estará pronta.

No seu próprio computador, você também pode colar uma chave restrita:

1. No Stripe, crie uma chave restrita com acesso de leitura a Events, Customers e Account, e sem acesso a todo o resto. Adicione acesso de leitura a Charges para ver de qual cliente é uma disputa.
2. Encontre o ID da sua conta (acct_...) em Settings, Business details.
3. Abra o Stripe como indicado acima (ou execute `assistant connect stripe`), abra **Ou cole uma chave restrita**, cole o ID da conta e a chave e pressione **Conectar**.

No seu próprio computador, se a opção Entrar com Stripe ainda não estiver disponível, Conexões informa isso e abre este formulário diretamente.

## Conectar uma vez para toda a equipe

Em um Fleet de Trabalho, o proprietário ou um administrador conecta o Stripe uma vez e compartilha a conexão com a equipe:

1. Conecte o Stripe na sua própria Machine (acima). A caixa **Conexões compartilhadas** na aba Fleet também tem a opção **Conectar Stripe**.
2. Na aba Fleet, abra **Compartilhar Stripe**. Todas as pessoas estarão selecionadas. Desmarque quem não deve ter acesso e pressione **Compartilhar**.

As Machines das outras pessoas da equipe também poderão ler os dados. Conexões mostra quem compartilhou a conexão, e só os administradores do Fleet podem alterá-la ou interrompê-la. Sua Machine renova o acesso delas a cada hora. Se ela ficar desligada, o acesso ao Stripe será pausado. Ninguém recebe seus dados de login. Se você entrar no Stripe novamente, a conexão continuará compartilhada. Saiba mais: [Fleets](fleet.md).

Se você compartilhou uma chave colada, as outras pessoas da equipe ainda podem tê-la. Por isso, entrar com o Stripe adiciona o login junto da chave, que continua compartilhada. Para trocar, toque em **Parar de compartilhar**, revogue a chave no Stripe e depois compartilhe o login.

Se alguém da equipe também conectar por conta própria a mesma conta do Stripe, ela será lida uma vez só: a conexão compartilhada ficará inativa.

Uma conexão com o Stripe feita por um serviço cuja chave também dá acesso a outros apps não pode ser compartilhada. Em vez disso, conecte o Stripe diretamente para a equipe.

## Remover

- No painel: **Conexões**, abra Stripe, **Detalhes** e depois **Desconectar**. O que a conexão já trouxe continua disponível.
  Se você conectar a mesma conta novamente, ela continuará de onde parou. Nada será importado duas vezes.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da conexão na página de configuração.
- Se a conexão estiver compartilhada com um Fleet, primeiro pressione **Parar de compartilhar** na aba Fleet.

## Revogar o acesso no Stripe

- Se você entrou com o Stripe: no Stripe, abra Settings, Installed apps e desinstale The Machine. O acesso será encerrado na hora. Em uma Machine hospedada, a conexão com o Stripe será encerrada automaticamente, geralmente em poucos minutos. No seu próprio computador, ou se você compartilhar a conexão com um Fleet, ela continuará listada e pedirá que você entre novamente até desconectá-la.
- Se você usou uma chave restrita: no Stripe, abra Developers, API keys e exclua ou rotacione a chave.

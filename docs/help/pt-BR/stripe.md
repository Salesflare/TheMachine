---
title: Stripe
area: connections
summary: Pagamentos recusados, contestações, cancelamentos e novas assinaturas de alto valor. A conexão só permite leitura.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 73bfc4b90c338b08
---
## O que ela lê

Eventos da sua conta Stripe que talvez precisem da sua atenção: pagamentos recusados, contestações, cancelamentos e novas assinaturas de alto valor, com o cliente relacionado a cada um. O e-mail do cliente relaciona o evento à pessoa e à organização dela no [Graph](graph.md).

Um pagamento recusado informa a que se refere (um primeiro pagamento, uma renovação) e quando o Stripe tentará novamente. Ele não informa por que o cartão foi recusado: o evento do Stripe não inclui esse dado. Abra o evento no Stripe para ver o motivo.

Sua Machine lê novos eventos a cada 15 minutos. Para ler na hora, pressione **Verificar agora** em **Tarefas**.

## O que ela pode fazer

Nada no Stripe. Ela nunca reembolsa, tenta novamente nem altera nada. Ela solicita apenas acesso de leitura, e o Stripe mostra isso antes da instalação.

## Conectar

Entre com o Stripe, é fácil:

1. No painel: **Conexões**, **Clientes**, Stripe. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Stripe. No seu próprio computador, primeiro pareie a Machine com sua conta.
2. Pressione **Entrar com Stripe**. O Stripe pergunta qual conta você quer usar e mostra o que The Machine poderá ler.
3. Pressione **Instalar**. Você volta ao ponto de partida, e o Stripe fica conectado.

No seu próprio computador, você também pode colar uma chave restrita:

1. No Stripe, crie uma chave restrita com acesso de leitura a Events, Customers e Account, e acesso None a todo o resto.
2. Encontre o ID da sua conta (acct_...) em Settings, Business details.
3. Abra o Stripe como acima (ou execute `assistant connect stripe`), abra **Ou cole uma chave restrita**, cole o ID da conta e a chave, depois pressione **Conectar**.

No seu próprio computador, se a opção Entrar com Stripe ainda não estiver disponível, Conexões informa isso e abre esse formulário diretamente.

## Conectar uma vez para toda a equipe

Em um Fleet de Trabalho, uma pessoa proprietária ou administradora conecta o Stripe uma vez e compartilha a conexão com a equipe:

1. Conecte o Stripe na sua Machine (acima). A caixa **Conexões compartilhadas** na aba Fleet também tem a opção **Conectar Stripe**.
2. Na aba Fleet, abra **Compartilhar Stripe**. Todas as pessoas estão selecionadas. Desmarque quem não deve ter acesso e pressione **Compartilhar**.

As Machines das outras pessoas da equipe também poderão ler os dados. Conexões mostra quem compartilhou a conexão, e somente as pessoas administradoras do Fleet podem alterá-la ou interrompê-la. Sua Machine renova o acesso delas a cada hora. Enquanto ela estiver desligada, o acesso ao Stripe ficará pausado. Ninguém recebe seus dados de login. Se você entrar novamente com o Stripe, a conexão continuará compartilhada. Saiba mais: [Fleets](fleet.md).

Compartilhou uma chave colada? As outras pessoas da equipe ainda podem ter essa chave. Então, ao entrar com o Stripe, você adiciona o acesso da conta ao lado da chave, que continua compartilhada. Para trocar, pressione **Parar de compartilhar**, revogue a chave no Stripe e depois compartilhe o acesso da conta.

Se uma pessoa da equipe também conectar essa mesma conta do Stripe, os dados serão lidos uma vez só: a conexão compartilhada fica inativa.

Não é possível compartilhar uma conexão do Stripe feita por meio de um serviço cuja chave dá acesso a outros apps também. Em vez disso, conecte o Stripe diretamente para a equipe.

## Remover a conexão

- No painel: **Conexões**, abra Stripe, **Detalhes** e depois **Desconectar**. O que já foi importado continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da conexão na página de configuração.
- Se a conexão foi compartilhada com um Fleet, primeiro pressione **Parar de compartilhar** na aba Fleet.

## Revogar o acesso no Stripe

- Se você entrou com o Stripe: no Stripe, abra Settings, Installed apps e desinstale The Machine. O acesso termina na hora. Em uma Machine hospedada, o Stripe se desconecta automaticamente, geralmente em alguns minutos. No seu próprio computador, ou se você compartilhou a conexão com um Fleet, ela continua na lista e pede que você entre novamente até desconectá-la.
- Se você usou uma chave restrita: no Stripe, abra Developers, API keys e exclua ou troque a chave.

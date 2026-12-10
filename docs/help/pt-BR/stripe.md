---
title: Stripe
area: connections
summary: Pagamentos recusados, contestações, cancelamentos e novas assinaturas de valor alto. A integração só lê dados.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 6fa85b970e8685b0
---
## O que ela lê

Eventos na sua conta do Stripe que podem precisar da sua atenção: pagamentos recusados, contestações, cancelamentos e novas assinaturas de valor alto, com o cliente relacionado. O e-mail do cliente vincula o evento à pessoa e à organização dela no [Graph](graph.md).

Um pagamento recusado informa a que ele se refere (um primeiro pagamento, uma renovação) e quando o Stripe tentará novamente. Não informa por que o cartão foi recusado: o evento do Stripe não inclui esse dado. Para saber o motivo, abra o evento no Stripe.

## O que ela pode fazer

Nada no Stripe. Ela nunca faz reembolsos, tenta pagamentos novamente nem altera nada. A integração solicita apenas acesso de leitura, e o Stripe mostra isso antes da instalação.

## Conectar

Entre com o Stripe, do jeito mais fácil:

1. No painel: **Conexões**, **Clientes**, Stripe. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Stripe. No seu próprio computador, primeiro vincule a Machine à sua conta.
2. Pressione **Entrar com Stripe**. O Stripe perguntará qual conta usar e mostrará o que The Machine poderá ler.
3. Pressione **Instalar**. Você voltará à página anterior, e o Stripe estará conectado.

No seu próprio computador, você também pode colar uma chave restrita:

1. No Stripe, crie uma chave restrita com acesso de leitura a Events, Customers e Account, e sem acesso a todo o resto.
2. Encontre o ID da sua conta (acct_...) em Configurações, Detalhes da empresa.
3. Abra o Stripe como indicado acima (ou execute `assistant connect stripe`), abra **Ou cole uma chave restrita**, cole o ID da conta e a chave e pressione **Conectar**.

No seu próprio computador, se a opção Entrar com Stripe ainda não estiver disponível, Conexões avisará e abrirá este formulário diretamente.

## Conectar uma vez para a equipe

Em um Fleet de Trabalho, uma pessoa proprietária ou administradora conecta o Stripe uma vez e compartilha o acesso com a equipe:

1. Conecte o Stripe na sua própria Machine (acima). A caixa **Conexões compartilhadas** na aba do Fleet também tem a opção **Conectar Stripe**.
2. Na aba do Fleet, abra **Compartilhar Stripe**. Todas as pessoas estarão selecionadas. Desmarque quem não deve ter acesso e pressione **Compartilhar**.

As Machines das outras pessoas da equipe também poderão ler esses dados. Em Conexões, você verá quem compartilhou o acesso, e somente as pessoas administradoras do Fleet poderão alterá-lo ou interrompê-lo. Sua Machine renova o acesso delas a cada hora. Enquanto ela estiver desligada, o acesso ao Stripe ficará pausado. Ninguém terá acesso ao seu login. Se você entrar no Stripe novamente, o acesso continuará compartilhado. Saiba mais: [Fleets](fleet.md).

Compartilhou uma chave colada? As outras pessoas da equipe ainda podem ter essa chave. Por isso, entrar com o Stripe adiciona o login ao lado dela, e a chave continua compartilhada. Para trocar, **Parar de compartilhar**, revogue a chave no Stripe e depois compartilhe o login.

Se outra pessoa da equipe também conectar essa mesma conta do Stripe, os dados serão lidos apenas uma vez: a conexão compartilhada ficará inativa.

Não é possível compartilhar uma conexão do Stripe feita por um serviço cuja chave também dá acesso a outros aplicativos. Em vez disso, conecte o Stripe diretamente para a equipe.

## Remover

- No painel: **Conexões**, abra o Stripe, **Detalhes** e depois **Desconectar**. O que já foi importado continuará disponível.
- Em uma Machine hospedada, a sessão do Stripe iniciada por você mostra **Desconectar ↗**, que abre sua página de configuração. Pressione **Remover** ao lado da conexão.
- Se o acesso estiver compartilhado com um Fleet: primeiro, selecione **Parar de compartilhar** na aba do Fleet.

## Revogar o acesso no Stripe

- Se você entrou com o Stripe: no Stripe, abra Configurações, Aplicativos instalados e remova The Machine.
- Se você usou uma chave restrita: no Stripe, abra Desenvolvedores, Chaves de API e exclua ou altere a chave.

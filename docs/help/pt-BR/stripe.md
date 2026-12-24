---
title: Stripe
area: connections
summary: Pagamentos não realizados, contestações, cancelamentos e novas assinaturas de alto valor. A integração só lê dados.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: cc1d97a4e09c2569
---
## O que ela lê

Eventos na sua conta do Stripe que podem precisar da sua atenção: pagamentos não realizados, contestações, cancelamentos e novas assinaturas de alto valor, com o cliente relacionado a cada evento. O e-mail do cliente vincula o evento à pessoa e à organização dela no [Graph](graph.md).

Um pagamento não realizado informa o motivo da cobrança, como um primeiro pagamento ou uma renovação, e quando o Stripe tentará novamente. Ele não informa por que o cartão foi recusado: o evento do Stripe não inclui esse dado. Para saber o motivo, abra o evento no Stripe.

Em uma conta do Stripe que você conectou, um pagamento não realizado vira uma tarefa quando o Stripe não vai tentar novamente, e uma contestação vira uma tarefa quando precisa de resposta. Vários pagamentos pequenos podem aparecer em uma única tarefa. Se o Stripe ainda estiver tentando cobrar de novo ou se alguém da equipe já estiver cuidando do caso, nenhuma tarefa será criada. Um pagamento não realizado ou uma contestação nunca marca uma tarefa como Feito. Em uma conta compartilhada por alguém da equipe, essa pessoa é quem deve cuidar do caso.

Sua Machine lê novos eventos a cada 15 minutos. Para ler os eventos na hora, pressione **Verificar agora** em **Tarefas**.

## O que ela pode fazer

Nada no Stripe. Ela nunca reembolsa pagamentos, tenta cobrá-los novamente nem altera qualquer informação. Ela pede apenas acesso de leitura, e o Stripe mostra isso antes de você instalar a integração.

## Conectar

Entre com sua conta do Stripe. É mais fácil:

1. No painel: **Conexões**, **Clientes**, Stripe. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Stripe. No seu próprio computador, primeiro pareie a Machine com sua conta.
2. Pressione **Entrar com Stripe**. O Stripe pergunta qual conta usar e mostra o que a The Machine pode ler.
3. Pressione **Instalar**. Você voltará à página de onde começou, e o Stripe estará conectado.

No seu próprio computador, você também pode colar uma chave restrita:

1. No Stripe, crie uma chave restrita com acesso de leitura a Events, Customers e Account, e sem acesso a todo o resto. Adicione acesso de leitura a Charges para ver de qual cliente é uma contestação.
2. Encontre o ID da sua conta (acct_...) em Configurações, Detalhes da empresa.
3. Abra o Stripe como acima (ou execute `assistant connect stripe`), abra **Ou cole uma chave restrita**, cole o ID da conta e a chave e pressione **Conectar**.

No seu próprio computador, se a opção Entrar com Stripe ainda não estiver disponível, Conexões informa isso e abre o formulário diretamente.

## Conectar uma vez para toda a equipe

Em um Fleet de Trabalho, uma pessoa proprietária ou administradora conecta o Stripe uma vez e compartilha com a equipe:

1. Conecte o Stripe na sua Machine (acima). A caixa **Conexões compartilhadas** na guia Fleet também tem a opção **Conectar Stripe**.
2. Na guia Fleet, abra **Compartilhar Stripe**. Todas as pessoas estão selecionadas. Desmarque quem não deve ter acesso e pressione **Compartilhar**.

As Machines da equipe também poderão ler os dados. Em Conexões, você vê quem compartilhou o acesso, e só as pessoas administradoras do Fleet podem alterá-lo ou interrompê-lo. Sua Machine renova o acesso delas a cada hora. Enquanto o acesso estiver desativado, a conexão com o Stripe fica pausada. Ninguém recebe seus dados de login. Se você entrar novamente com o Stripe, o acesso continuará compartilhado. Saiba mais: [Fleets](fleet.md).

Se você compartilhou uma chave colada, as outras pessoas da equipe ainda podem tê-la. Nesse caso, entrar com o Stripe adiciona esse método de login, mas a chave continua compartilhada. Para trocar, pressione **Parar de compartilhar**, revogue a chave no Stripe e compartilhe o acesso pelo login.

Se alguém da equipe também conectar a mesma conta do Stripe, os dados serão lidos apenas uma vez: a conexão compartilhada fica inativa.

Não é possível compartilhar uma conexão do Stripe feita por um serviço cuja chave também dá acesso a outros aplicativos. Em vez disso, conecte o Stripe diretamente para toda a equipe.

## Remover

- No painel: **Conexões**, abra Stripe e selecione **Detalhes** e **Desconectar**. O que já foi importado continuará disponível.
  Se você conectar a mesma conta novamente, a leitura continuará de onde parou: nada será importado duas vezes.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da conexão na página de configuração.
- Se a conexão estiver compartilhada com um Fleet, primeiro selecione **Parar de compartilhar** na guia Fleet.

## Revogar o acesso no Stripe

- Se você entrou com o Stripe: no Stripe, abra Configurações, Aplicativos instalados e desinstale a The Machine. O acesso será encerrado na hora. Em uma Machine hospedada, a conexão com o Stripe será encerrada automaticamente, geralmente em alguns minutos. No seu próprio computador, ou se você compartilhar a conexão com um Fleet, ela continuará na lista e pedirá que você entre novamente até desconectá-la.
- Se você usou uma chave restrita: no Stripe, abra Developers, API keys e exclua ou troque a chave.

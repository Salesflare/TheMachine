---
title: Salesforce
area: connections
summary: Negócios, tarefas e atividades do Salesforce associados às suas pessoas e projetos. Se você ativar, sua Machine pode manter os dados de contato atualizados no Salesforce.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 1df4c098db540112
---
## O que ela lê

Novos negócios e negócios que mudam de etapa ou de valor. Suas tarefas em aberto, chamadas e outras tarefas marcadas como concluídas com anotações, além de reuniões com descrição. Os últimos 7 dias quando você conecta, e depois, novos itens a cada 15 minutos.

Cada negócio vira um projeto no seu Graph, e os contatos associados aparecem nas páginas das pessoas, como contatos do Salesforce na conta delas.

## O que ela pode alterar

Nada, até você ativar **Atualizar dados de contato**. O login do Salesforce continua na sua Machine.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup e acesse **Mais fontes**.
2. Abra o Salesforce e clique em **Conectar ao Salesforce**.
3. Entre no Salesforce e autorize a The Machine (criada pela Salesflare).

Ou, no painel: **Conexões**, **Clientes**, selecione Salesforce e clique em **Entrar com o Salesforce**. No seu próprio computador, primeiro faça a associação com sua conta.

Seu usuário do Salesforce precisa ter acesso à API, incluído na maioria das edições.

## Atualizar dados de contato

Quando sua Machine encontra dados mais recentes de um dos seus contatos do Salesforce, ela pode atualizar o contato por lá: cargo, telefone e link do LinkedIn, se sua organização tiver um campo de LinkedIn nos contatos.

1. Em **Conexões**, abra o Salesforce e, no cartão dele, acesse **Atualizar dados de contato**. Depois, clique em **Ver o que mudaria**.
2. Confira a lista e clique em **Ativar** ou **Agora não**.

O que ela considera:

- Apenas dados escritos pela própria pessoa, como no perfil do LinkedIn ou Slack, ou que você adicionou à página dela. Nunca algo presumido.
- Apenas quando o dado é mais recente do que a última alteração do contato no Salesforce. Uma edição feita por lá prevalece.
- Apenas campos diferentes e nunca um campo vazio. Ela nunca altera o endereço de e-mail nem a conta.
- Cada alteração aparece como uma linha com data na página da pessoa.

Clique em **Desativar** para interromper. Uma conexão compartilhada pelo seu Fleet só permite leitura.

## Remover a conexão

- No painel: **Conexões**, abra o Salesforce, acesse **Detalhes** e clique em **Desconectar**. O que já foi importado continua lá.
- Em uma Machine hospedada, **Desconectar ↗** abre sua página de configuração: clique em **Remover** ao lado do Salesforce.

## Revogar o acesso no Salesforce

No Salesforce, abra suas configurações pessoais e acesse Connected Apps OAuth Usage, ou peça ajuda à pessoa que administra sua conta, e revogue a autorização da The Machine. Ela não poderá mais ler nem alterar nada.

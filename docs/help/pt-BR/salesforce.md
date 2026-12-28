---
title: Salesforce
area: connections
summary: Negócios, tarefas e atividades do Salesforce sobre as pessoas e os projetos. Se você ativar essa opção, ela também poderá manter os dados de contato atualizados no Salesforce.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 9d1d70dab167ed04
---
## O que ela lê

Negócios novos e negócios que mudam de etapa ou de valor. Suas tarefas em aberto, ligações e outras tarefas registradas como feitas, com anotações, além de reuniões com descrição. Ela lê os últimos 7 dias quando você conecta o Salesforce e, depois, busca novos dados a cada 15 minutos.

Cada negócio vira um projeto no Graph, e os contatos associados a ele aparecem nas páginas das respectivas pessoas como contatos do Salesforce vinculados às contas delas.

## O que ela pode alterar

Nada, até você ativar **Atualizar dados de contato**. Seu login do Salesforce continua na sua Machine.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup e acesse **Mais fontes**.
2. Abra o Salesforce e pressione **Conectar ao Salesforce**.
3. Entre no Salesforce e autorize a The Machine, desenvolvida pela Salesflare.

Ou, no painel: **Conexões**, **Clientes**, selecione Salesforce e pressione **Entrar com o Salesforce**. No seu próprio computador, primeiro pareie sua Machine com sua conta.

Seu usuário do Salesforce precisa ter acesso à API, incluído na maioria das edições.

## Atualizar dados de contato

Quando sua Machine encontra dados mais recentes sobre um dos seus contatos do Salesforce, ela pode atualizar o contato por lá: cargo, telefone e link do LinkedIn, se sua organização tiver um campo do LinkedIn nos contatos.

1. Em **Conexões**, abra o Salesforce, depois **Atualizar dados de contato** no cartão dele e pressione **Ver o que mudaria**.
2. Confira a lista e pressione **Ativar** ou **Agora não**.

O que ela considera:

- Apenas dados ditos pela própria pessoa, como os que aparecem no perfil do LinkedIn ou do Slack, ou dados que você adicionou à página dela. Nunca uma suposição.
- Apenas dados mais recentes do que a última alteração do contato no Salesforce. Uma alteração feita lá tem prioridade.
- Apenas campos com valores diferentes, nunca campos vazios. Ela nunca altera o endereço de e-mail nem a conta.
- Cada alteração aparece como uma linha com data na página da pessoa.

Pressione **Desativar** para interromper. Uma conexão compartilhada pelo seu Fleet só permite leitura.

## Remover a conexão

- No painel: **Conexões**, abra o Salesforce, acesse **Detalhes** e pressione **Desconectar**. Os dados que ela já importou permanecem.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Salesforce na página de configuração.

## Revogar o acesso no Salesforce

No Salesforce, abra suas configurações pessoais e acesse Connected Apps OAuth Usage. Você também pode pedir ao administrador que revogue o acesso da The Machine. Depois disso, ela não poderá mais ler nem alterar nada.

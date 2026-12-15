---
title: Salesforce
area: connections
summary: Negócios, tarefas e atividades do Salesforce sobre suas pessoas e projetos. A The Machine pode manter os dados de contato atualizados por lá, se você ativar essa opção.
covers: connector:salesforce
code: connectors/salesforce.py, crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: c278286d0e0e73a5
---
## O que ela lê

Novos negócios e negócios que mudam de etapa ou de valor. Suas tarefas em aberto, ligações e outras tarefas registradas como concluídas com notas, além de reuniões com descrição. Os últimos 7 dias ao conectar e, depois, novos dados a cada 15 minutos.

Cada negócio vira um projeto no seu Graph, e os contatos associados aparecem nas páginas das pessoas correspondentes, como contatos do Salesforce na conta delas.

## O que ela pode alterar

Nada, até você ativar **Atualizar dados de contato**. Seu login do Salesforce fica na sua Machine.

## Conectar

Em uma Machine hospedada:

1. Acesse sua página de configuração em app.themachine.computer/setup e vá até **Mais fontes**.
2. Abra o Salesforce e selecione **Conectar ao Salesforce**.
3. Entre no Salesforce e autorize a The Machine, criada pela Salesflare.

Ou, no painel: **Conexões**, **Clientes**, selecione Salesforce e escolha **Entrar com o Salesforce**. No seu próprio computador, primeiro conecte a Machine à sua conta.

Seu usuário do Salesforce precisa ter acesso à API, incluído na maioria das edições.

## Atualizar dados de contato

Quando sua Machine tiver informações mais recentes sobre um dos seus contatos do Salesforce, ela poderá atualizar o contato por lá: cargo, telefone e link do LinkedIn, se a sua organização tiver um campo do LinkedIn nos contatos.

1. Em **Conexões**, abra o Salesforce, selecione **Atualizar dados de contato** no cartão e escolha **Ver o que mudaria**.
2. Confira a lista e escolha **Ativar** ou **Agora não**.

Ela segue estas regras:

- Só usa informações escritas pela própria pessoa, como no perfil do LinkedIn ou do Slack, ou definidas por você na página dela. Nunca faz suposições.
- Só atualiza se a informação for mais recente do que a última alteração do contato no Salesforce. Uma edição feita por lá tem prioridade.
- Só altera campos diferentes e nunca os deixa em branco. Nunca altera o endereço de e-mail nem a conta.
- Cada alteração aparece como uma linha com data na página da pessoa.

Escolha **Desativar** para interromper. Uma conexão compartilhada pelo seu Fleet só permite leitura.

## Remover a conexão

- No painel: **Conexões**, abra o Salesforce, selecione **Detalhes** e depois **Desconectar**. O que já foi importado continua na Machine.
- Em uma Machine hospedada, **Desconectar ↗** abre sua página de configuração. Selecione **Remover** ao lado do Salesforce.

## Revogar o acesso no Salesforce

No Salesforce, abra suas configurações pessoais e acesse Connected Apps OAuth Usage. Você também pode pedir ao administrador para revogar o acesso da The Machine. Depois disso, ela não poderá mais ler nem alterar nada.

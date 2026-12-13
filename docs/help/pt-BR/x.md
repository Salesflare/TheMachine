---
title: X
area: connections
summary: Suas menções, respostas e mensagens diretas no X, lidas no navegador da sua Machine. As mensagens só são enviadas depois da sua aprovação.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: a92b40a9e9adfc4b
---
## O que ela lê

Suas menções, respostas e mensagens diretas no X, no navegador da sua Machine, com você conectado à sua conta. Ela não marca nada como lido e não consegue ler o X Chat criptografado.

## O que ela pode enviar

Uma mensagem direta quando você toca em **Enviar** na [Caixa de entrada](inbox.md), ou uma resposta ou mensagem direta que você aprova em uma tarefa. Sua Machine usa a conta conectada à conversa e aguarda se ainda estiver alternando contas por causa de outra solicitação do X.

O X está transferindo contas para um novo app web. Se a sua conta já tiver sido transferida, sua Machine ainda não poderá enviar respostas. Nesse caso, uma resposta que você aprovar será interrompida antes de ser publicada, e ela avisará você. Mensagens diretas continuam sendo enviadas.

Isso não passa pela API oficial do X. É muito improvável que a leitura e uma resposta ocasional aprovada por você causem problemas. O envio em massa ou automatizado pode fazer com que a conta seja bloqueada.

As reações aparecem na mensagem direta em que foram feitas. Use o próprio X para reagir a uma mensagem direta. Esta conexão não pode enviar reações.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup e acesse **Mais fontes**.
2. Abra o X, digite seu nome de usuário sem o @, entre no X pelo navegador da sua Machine quando solicitado e toque em **Conectar**.

No seu computador:

1. No painel, abra **Conexões**, depois **Chat** e selecione X.
2. Selecione **Trabalho** com o nome da empresa ou **Pessoal**, digite seu nome de usuário sem o @ e toque em **Conectar**.
3. Toque em **Conectar ao X** e entre no X pelo navegador da sua Machine. A conexão será feita automaticamente quando você entrar.

Ou execute `assistant connect x` em um terminal.

Se o X desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Remover

- No painel: abra **Conexões**, selecione X, toque em **Detalhes** e depois em **Desconectar**. A leitura será interrompida. O que já foi importado continuará lá.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do X na página de configuração.

## Sair da conta no X

No X, abra Configurações, Segurança e acesso à conta, Aplicativos e sessões, Sessões e encerre a sessão do navegador da sua Machine.

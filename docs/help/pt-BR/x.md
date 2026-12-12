---
title: X
area: connections
summary: Suas menções, respostas e mensagens diretas no X, lidas no navegador da sua Machine. Só envia depois da sua aprovação.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: fb0c25064edfc2fe
---
## O que ela lê

Suas menções, respostas e mensagens diretas no X, no navegador da sua Machine, com a sua conta conectada. Ela não marca nada como lido e não consegue ler o X Chat criptografado.

## O que ela pode enviar

Uma mensagem direta quando você toca em **Enviar** na [Caixa de entrada](inbox.md), ou uma resposta ou mensagem direta que você aprova em uma tarefa. Sua Machine usa a conta conectada à conversa e aguarda se ainda estiver trocando de conta por causa de outra solicitação do X.

O X está migrando contas para um novo app da web. Se isso já aconteceu com a sua conta, sua Machine ainda não consegue enviar respostas. Por isso, uma resposta que você aprovar será interrompida antes de ser publicada, e ela avisará você. Mensagens diretas continuam sendo enviadas.

Isso não passa pela API oficial do X. É muito improvável que a leitura e o envio ocasional de uma resposta aprovada por você causem problemas. O envio em massa ou automatizado pode fazer com que sua conta seja bloqueada.

Use o próprio X para reagir a uma mensagem direta. Essa conexão não pode enviar reações.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup e acesse **Mais fontes**.
2. Abra o X, digite seu identificador sem o @, entre no X pelo navegador da sua Machine quando solicitado e toque em **Conectar**.

No seu próprio computador:

1. No painel, abra **Conexões**, depois **Chat** e selecione X.
2. Selecione **Trabalho** com o nome da empresa ou **Pessoal**, digite seu identificador sem o @ e toque em **Conectar**.
3. Toque em **Entrar no X** e entre pelo navegador da sua Machine. A conexão será feita automaticamente assim que você entrar.

Ou execute `assistant connect x` em um terminal.

Se o X desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Remover

- No painel: abra **Conexões**, selecione X, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler. O conteúdo que já trouxe continua lá.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado de X na página de configuração.

## Encerrar a sessão da sua Machine no X

No X, abra Configurações, Segurança e acesso à conta, Apps e sessões, Sessões e encerre a sessão do navegador da sua Machine.

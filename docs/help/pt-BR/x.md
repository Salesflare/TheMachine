---
title: X
area: connections
summary: Suas menções, respostas e mensagens diretas no X, lidas no navegador da sua Machine. Só envia depois que você aprova.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: bdd4089feebbc102
---
## O que ela lê

Suas menções, respostas e mensagens diretas no X, no navegador da sua Machine, com sua conta conectada. Ela não marca nada como lido e não consegue ler o X Chat criptografado.

Uma mensagem das [Notificações do Android](android.md) pode antecipar a próxima verificação enquanto você estiver acordado. Se ela corresponder a um chat na [Caixa de entrada](inbox.md), uma prévia será exibida até a mensagem completa chegar.

## O que ela pode enviar

Uma mensagem direta quando você toca em **Enviar** na [Caixa de entrada](inbox.md), ou uma resposta ou mensagem direta que você aprova em uma tarefa. Sua Machine usa a conta conectada à conversa e aguarda se ainda estiver trocando de conta por causa de outra solicitação do X.

O X está transferindo contas para um novo app da Web. Se sua conta já usa esse app, sua Machine ainda não consegue enviar respostas. Por isso, uma resposta que você aprovar será interrompida antes de ser publicada, e você receberá um aviso. Mensagens diretas ainda são enviadas.

Esta conexão não usa a API oficial do X. É muito improvável que a leitura e uma resposta ocasional aprovada por você causem problemas. O envio em massa ou automatizado pode fazer com que uma conta seja bloqueada.

As reações aparecem na mensagem direta à qual foram adicionadas. Use o próprio X para reagir a uma mensagem direta. Esta conexão não pode enviar reações.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup e acesse **Mais fontes**.
2. Abra o X, digite seu nome de usuário sem o @, entre no X pelo navegador da sua Machine quando solicitado e toque em **Conectar**.

No seu computador:

1. No painel, abra **Conexões**, depois **Chat**, e selecione X.
2. Selecione **Trabalho** e a empresa correspondente ou **Pessoal**, digite seu nome de usuário sem o @ e toque em **Conectar**.
3. Toque em **Entrar no X** e entre pelo navegador da sua Machine. A conexão é feita automaticamente depois que você entra.

Ou execute `assistant connect x` em um terminal.

Se o X desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Remover

- No painel: abra **Conexões**, selecione X, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler. O que já importou continua lá.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do X na página de configuração.

## Sair do X

No X, abra Configurações, Segurança e acesso à conta, Aplicativos e sessões, Sessões e encerre a sessão do navegador da sua Machine.

---
title: X
area: connections
summary: Suas menções, respostas e mensagens diretas no X, lidas no navegador próprio da sua Machine. Ela só envia depois da sua aprovação.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: 312c9243079d65e0
---
## O que ela lê

Suas menções, respostas e mensagens diretas no X, no navegador próprio da sua Machine, com sua sessão iniciada. Ela não marca nada como lido e não consegue ler o X Chat criptografado.

## O que ela pode enviar

Uma mensagem direta quando você toca em **Enviar** na [Caixa de entrada](inbox.md), ou uma resposta ou mensagem direta que você aprova em uma tarefa. Sua Machine usa a conta conectada à conversa e aguarda se ainda estiver trocando de conta para atender a outra solicitação do X.

O X está migrando as contas para um novo app da Web. Se sua conta já estiver nele, sua Machine ainda não pode enviar respostas. Por isso, uma resposta que você aprovar será interrompida antes de ser publicada, e você receberá um aviso. As mensagens diretas continuam sendo enviadas.

Isso não passa pela API oficial do X. A leitura e o envio ocasional de uma resposta aprovada por você dificilmente causarão problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

## Conectar

Em uma Machine hospedada:

1. Acesse sua página de configuração em app.themachine.computer/setup e vá para **Mais fontes**.
2. Abra o X, digite seu nome de usuário sem o @, entre no X pelo navegador da sua Machine quando solicitado e toque em **Conectar**.

No seu próprio computador:

1. No painel, abra **Conexões**, depois **Chat**, e escolha X.
2. Escolha **Trabalho** e a empresa correspondente, ou **Pessoal**. Digite seu nome de usuário sem o @ e toque em **Conectar**.
3. Toque em **Entrar no X** e entre pelo navegador da sua Machine. A conexão será feita automaticamente assim que você entrar.

Ou execute `assistant connect x` em um terminal.

Se o X encerrar a sessão da sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Remover

- No painel: abra **Conexões**, escolha X, toque em **Detalhes** e depois em **Desconectar**. A leitura será interrompida. O que ela já trouxe continua disponível.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do X na sua página de configuração.

## Encerrar a sessão no X

No X, abra Configurações, Segurança e acesso à conta, Aplicativos e sessões, Sessões e encerre a sessão do navegador da sua Machine.

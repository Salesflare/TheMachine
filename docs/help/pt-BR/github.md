---
title: GitHub
area: connections
summary: Confira solicitações de revisão, menções, atribuições e execuções de CI que falharam. Só abre issues quando você confirma.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: d58f37a28346ee35
---
## O que lê

Suas notificações do GitHub: solicitações de revisão, menções, atribuições, respostas e execuções de CI que falharam. Nunca marca notificações como lidas.

## O que pode fazer

A leitura nunca altera nada no GitHub. Quando uma tarefa termina com uma etapa no GitHub, como abrir uma issue, ela avisa e só executa a etapa depois que você toca em **Confirmar** ou quando você pede exatamente isso no chat da tarefa. As capturas de tela são enviadas pelo navegador da sua Machine. Sem o GitHub conectado, a tarefa avisa que vai usar o navegador e mostra **Conectar o GitHub**.

## Conectar

Em uma Machine hospedada:

1. Abra **Conexões**, depois **Código**, e escolha GitHub.
2. Escolha **Trabalho** ou **Pessoal** e toque em **Sign in with GitHub**.
3. Toque em **Abrir GitHub ↗**, digite o código exibido e autorize o acesso. A conexão é feita automaticamente.

A página de configuração em app.themachine.computer/setup tem a mesma opção de login em **More sources**.

No seu computador:

1. Abra **Conexões**, depois **Código**, e escolha GitHub.
2. Escolha **Trabalho** com a empresa correspondente ou **Pessoal**, e toque em **Conectar**.
3. Se solicitado, toque em **Abrir GitHub ↗**, digite o código e autorize o acesso. A conexão é feita automaticamente.

Ou execute `assistant connect github` e confirme seu login no GitHub.

## Remover

- Abra **Conexões**, depois GitHub, **Detalhes** e **Desconectar**. A leitura é interrompida. O que já foi importado continua disponível.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do GitHub na página de configuração.

## Desinstalar no GitHub

No GitHub, abra Configurações, Aplicativos, Aplicativos OAuth autorizados e revogue o acesso do GitHub CLI. No seu computador, `gh auth logout` também encerra a sessão.

---
title: Shortcut
area: connections
summary: Histórias que mudam de status, com responsáveis e prazos. A integração só lê.
covers: connector:shortcut
code: connectors/shortcut.py
site: Sign in with Shortcut, Connect, More sources, Remove
translated: 1054739f57343832
---
## O que lê

Histórias do seu espaço de trabalho do Shortcut que mudam de status, com responsáveis e prazos.

## O que pode fazer

Não altera nada no Shortcut. Só faz leituras.

## Conectar

1. No painel: **Conexões**, **Projetos e tarefas**, Shortcut. Ou na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Shortcut. No seu computador, primeiro pareie a Machine com sua conta.
2. Clique em **Entrar com Shortcut** e autorize o acesso de leitura. Ela solicita ao Shortcut apenas acesso de leitura.
3. De volta à The Machine, ela verifica a conexão na hora e mostra qual conta foi conectada e em qual espaço de trabalho.

Tem mais de um espaço de trabalho no Shortcut? Primeiro, mude para esse espaço de trabalho no Shortcut. Para conectar outro espaço de trabalho, adicione Shortcut novamente.

## Colar um token

Em **Ou cole um token de API**, clique em **Criar seu token**. O Shortcut abre a página de tokens de API em uma nova aba: crie um token, copie, cole e clique em **Conectar**. No seu computador, `assistant connect shortcut` também solicita o token. O token tem acesso total à sua conta, mas a The Machine só o usa para leitura.

## Remover

- No painel: **Conexões**, abra Shortcut, **Detalhes** e clique em **Desconectar**. O que já foi importado continua lá.
- Em uma Machine hospedada, você também pode clicar em **Remover** ao lado de Shortcut na página de configuração.

## Revogar no Shortcut

Se você colou um token, exclua-o na página de tokens de API. Se conectou pela conta, desconectar por aqui interrompe todas as leituras.

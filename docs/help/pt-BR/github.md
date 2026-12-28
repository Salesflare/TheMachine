---
title: GitHub
area: connections
summary: Veja solicitações de revisão, menções, atribuições e respostas. Só abre issues quando você confirma.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: c8e25b1286741b48
---
## O que ele lê

Suas notificações do GitHub: solicitações de revisão, menções, atribuições e respostas. Ele nunca as marca como lidas.

## Verificações com falha

As verificações com falha (GitHub Actions) só chegam quando você tem uma [rotina](routines.md) que é executada com base nelas, como “Sempre que uma verificação falhar na branch main do GitHub, me diga o que deu errado e por quê”. Elas chegam somente a essa rotina: nunca viram tarefas por conta própria.

- Onde procura: na branch padrão dos repositórios para os quais você enviou alterações nas últimas duas semanas, até 20. Mencione um repositório ou uma branch na rotina para procurar lá. Ela vê o que aparece quando você entra no GitHub, sem acesso adicional.
- O que conta: uma mensagem por commit, independentemente de quantas verificações falharam nele. Se uma verificação falhar e for executada novamente, nenhuma mensagem adicional chega. Verificações em pull requests não contam.
- Quando: procura a cada 10 minutos e lê o final do registro da verificação com falha para explicar o motivo. Pause ou interrompa a rotina para que ela pare de procurar.

## O que ela pode fazer

A leitura nunca altera nada no GitHub. Quando uma tarefa termina com uma etapa no GitHub, como abrir uma issue, a tarefa informa isso, e a etapa só é executada depois que você toca em **Confirmar** ou quando você pede exatamente isso no chat. As capturas de tela são adicionadas pelo navegador da sua Machine. Se o GitHub não estiver conectado, a tarefa informa que vai usar o navegador e mostra **Conectar o GitHub**.

## Conectar

Em uma Machine hospedada:

1. Abra **Conexões**, depois **Código**, e escolha GitHub.
2. Escolha **Trabalho** ou **Pessoal** e toque em **Entrar com GitHub**.
3. Toque em **Abrir GitHub ↗**, digite o código exibido e autorize. A conexão é feita automaticamente.

A página de configuração em app.themachine.computer/setup tem a mesma opção de login em **Mais fontes**.

No seu próprio computador:

1. Abra **Conexões**, depois **Código**, e escolha GitHub.
2. Escolha **Trabalho** com o nome da empresa ou **Pessoal**, e toque em **Conectar**.
3. Se solicitado, toque em **Abrir GitHub ↗**, digite o código e autorize. A conexão é feita automaticamente.

Ou execute `assistant connect github` e confirme seu login do GitHub.

## Remover

- Abra **Conexões**, depois GitHub, **Detalhes** e **Desconectar**. A leitura será interrompida. O que já foi recebido continuará disponível.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do GitHub na página de configuração.

## Desinstalar no GitHub

No GitHub, abra Configurações, Aplicativos, Aplicativos OAuth autorizados e revogue o acesso do GitHub CLI. No seu próprio computador, `gh auth logout` também encerra a sessão.

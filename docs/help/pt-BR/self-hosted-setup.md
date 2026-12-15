---
title: Rode no seu próprio computador
area: getting-started
summary: Instale o app de código aberto no Linux, macOS ou Windows. É grátis, com seu próprio modelo e seus próprios dados.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 7c700fa3ff9a84aa
---
Rode a The Machine no seu computador de graça. O código é aberto (AGPL), e seus dados ficam com você. A instalação exige o uso do terminal. Para conectar suas contas, não.

## O que você precisa

- OpenClaw 2026.11.10 ou mais recente, o agente de código aberto usado pela The Machine. A instalação oferece a opção de instalá-lo.
- Python 3.12 ou mais recente e Node.js 24 (24.22.1 ou mais recente) ou 26.12.1 ou mais recente, não a versão 25.
- Tailscale, para acessar seu painel pelo celular.
- Uma conta de usuário comum, não root.

## Instalação

No Linux ou macOS (o macOS está em beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

No Windows (beta), o app roda no WSL2. No PowerShell, execute `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Esse comando configura o WSL2 com Ubuntu e tudo o que o app precisa e, em seguida, executa `./install.sh`.

Já fez login no Claude Code aí e tem um plano pago do Claude? A instalação pergunta se sua Machine pode usar esse login, para você não precisar fazer login em um modelo de novo.

A instalação encontra suas contas, conecta cada uma delas e mostra uma prévia da semana passada antes de ativar qualquer coisa.

## Depois da instalação

- Conecte seu e-mail: no topo de **Tarefas**, clique em **Gmail** (ou **Outlook**) e depois em **Parear esta Machine** para parear sua Machine com sua conta. Se você não tiver uma conta, **Usar seu próprio app** fica logo abaixo.
- Depois, clique em **Fazer login com o Google** (ou **Fazer login com a Microsoft**, para o Outlook). O e-mail e o calendário são conectados juntos.
- Outras fontes: **Conexões** e, em seguida, o tipo da fonte. Para usar seu próprio cliente do Google ou app do Entra: execute `assistant connect` no terminal.
- Verifique tudo com `assistant doctor`. O comando mostra uma solução para cada problema.
- A instalação usa a versão assinada mais recente e se atualiza todas as noites, somente com versões assinadas, quando não há nada em execução. No Linux e no Windows, isso é feito por um temporizador do sistema. No Mac, por uma tarefa em segundo plano. Se o Mac ficar em repouso durante a noite, a atualização é feita quando ele é reativado. Se uma atualização falhar ou sua Machine ficar desatualizada por uma semana, uma tarefa avisa você. Para atualizar manualmente, defina `"auto_update": false` em config.json e execute `./install.sh` novamente.
- Pareie sua Machine com sua conta, e o app para celular abrirá sua Machine depois que você fizer login. A instalação oferece essa opção ao final. Para fazer isso depois, execute `assistant pair`. Para desfazer, execute `assistant unpair`.

O guia completo está no repositório: [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).

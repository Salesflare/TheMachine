---
title: Rode no seu próprio computador
area: getting-started
summary: Instale o app de código aberto no Linux, macOS ou Windows. É grátis, e você usa seu próprio modelo e mantém seus dados com você.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: b9507da14e67c408
---
Rode a The Machine no seu computador de graça. O código é aberto (AGPL), e seus dados ficam com você. A instalação exige o uso do terminal. Para conectar suas contas, não é preciso.

## O que você precisa

- OpenClaw 2026.11.10 ou mais recente, o agente de código aberto usado pela The Machine. O instalador oferece a instalação dele.
- Python 3.12 ou mais recente e Node.js 24 (24.22.1 ou mais recente) ou 26.12.1 ou mais recente, não a versão 25.
- Tailscale, para acessar o painel pelo celular.
- Uma conta de usuário comum, não root.

## Instale

No Linux ou macOS (o macOS está em beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

No Windows (beta), o app roda no WSL2. No PowerShell, execute `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. O comando configura o WSL2 com Ubuntu e tudo de que o app precisa, depois executa `./install.sh`.

O instalador encontra suas contas, conecta cada uma delas e mostra uma prévia da semana passada antes de ativar qualquer coisa.

## Depois da instalação

- Conecte seu e-mail: no topo de **Tarefas**, toque em **Gmail** (ou **Outlook**) e depois em **Parear esta Machine** para pareá-la com sua conta. Se não tiver uma conta, **Usar seu próprio app** aparece logo abaixo.
- Depois, toque em **Fazer login com o Google** (ou em **Fazer login com a Microsoft**, no caso do Outlook). O e-mail e o calendário são conectados juntos.
- Outras fontes: **Conexões** e, em seguida, o tipo da fonte. Para usar seu próprio app cliente do Google ou do Entra: execute `assistant connect` no terminal.
- Verifique tudo com `assistant doctor`. O comando mostra como corrigir cada problema.
- A versão assinada mais recente é instalada, e sua Machine se atualiza todas as noites, apenas com versões assinadas, quando nada está em execução. No Linux e no Windows, isso é feito por um temporizador do sistema. No Mac, por um processo em segundo plano. Se o Mac ficar suspenso durante a noite, a atualização é feita quando ele despertar. Se uma atualização falhar ou sua Machine estiver desatualizada há uma semana, uma tarefa avisa. Para atualizar manualmente, defina `"auto_update": false` em config.json e execute `./install.sh` novamente.
- Pareie a Machine com sua conta para que o app do celular abra a Machine depois que você fizer login. O instalador oferece essa opção no final. Para fazer isso depois, execute `assistant pair`. Desparear remove esse vínculo.

O guia completo está no repositório: [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).

---
title: Rode no seu próprio computador
area: getting-started
summary: Instale o app de código aberto no Linux, macOS ou Windows. Grátis, com seu próprio modelo e seus próprios dados.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: c2db05cfc26b8067
---
Use The Machine no seu computador de graça. Ela é de código aberto (AGPL), e seus dados ficam com você. Para instalar, é preciso usar o terminal. Para conectar suas contas, não.

## Requisitos

- OpenClaw 2026.11.10 ou mais recente, o agente de código aberto que a The Machine usa. O instalador oferece a opção de instalá-lo.
- Python 3.12 ou mais recente e Node.js 24 (24.22.1 ou mais recente) ou 26.12.1 ou mais recente, não a versão 25.
- Tailscale, para acessar seu painel pelo celular.
- Uma conta de usuário comum, não root.

## Instalação

No Linux ou macOS (o macOS está em beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

No Windows (beta), o app roda no WSL2. No PowerShell, execute `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. O comando configura o WSL2 com Ubuntu e tudo de que o app precisa. Depois, executa `./install.sh`.

O instalador encontra suas contas, conecta uma por uma e mostra uma prévia da semana passada antes de ativar qualquer coisa.

## Depois da instalação

- Conecte seu e-mail: no topo de **Tarefas**, toque em **Gmail** (ou **Outlook**) e depois em **Parear esta Machine** para pareá-la com sua conta. Se não tiver uma conta, **Usar seu próprio app** fica logo abaixo.
- Depois, toque em **Fazer login com o Google** (ou **Fazer login com a Microsoft** para Outlook). O e-mail e o calendário são conectados juntos.
- Outras fontes: **Conexões** e, em seguida, o tipo da fonte. Para usar seu próprio app cliente do Google ou app do Entra: execute `assistant connect` no terminal.
- Confira tudo com `assistant doctor`. O comando mostra uma correção para cada problema.
- O instalador instala a versão assinada mais recente, e as atualizações também são distribuídas como versões assinadas.
- Pareie sua Machine com sua conta, e o app para celular abrirá sua Machine depois que você fizer login. Desparear remove esse vínculo.

O guia completo está no repositório: [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).

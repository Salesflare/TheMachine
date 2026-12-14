---
title: Execute no seu próprio computador
area: getting-started
summary: Instale o app de código aberto no Linux, macOS ou Windows. É grátis, com seu próprio modelo e seus próprios dados.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 967e37b77aedb893
---
Execute The Machine no seu próprio computador, de graça. Ela é de código aberto (AGPL), e seus dados ficam com você. Para instalar, é preciso usar um terminal. Para conectar suas contas, não.

## Requisitos

- OpenClaw 2026.11.10 ou mais recente, o agente de código aberto usado pela The Machine. O instalador oferece a opção de instalá-lo.
- Python 3.12 ou mais recente e Node.js 24 (24.22.1 ou mais recente) ou 26.12.1 ou mais recente, não a versão 25.
- Tailscale, para acessar seu painel pelo celular.
- Uma conta de usuário comum, não root.

## Instalar

No Linux ou macOS (o macOS está em versão beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

No Windows (versão beta), ela é executada no WSL2. No PowerShell, execute `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Isso configura o WSL2 com Ubuntu e tudo de que o app precisa, e depois executa `./install.sh`.

O instalador encontra suas contas, conecta cada uma delas e mostra uma prévia da semana passada antes de ativar qualquer coisa.

## Depois da instalação

- Conecte seu e-mail: na parte de cima de **Tarefas**, pressione **Gmail** (ou **Outlook**) e depois **Parear esta Machine** para pareá-la com sua conta. Se você não tiver uma conta, **Usar seu próprio app** fica logo abaixo.
- Depois, pressione **Fazer login com o Google** (ou **Fazer login com a Microsoft**, no caso do Outlook). O e-mail e a agenda são conectados juntos.
- Outras fontes: **Conexões** e, em seguida, o tipo de fonte. Para usar seu próprio app cliente do Google ou do Entra: execute `assistant connect` em um terminal.
- Verifique tudo com `assistant doctor`. Ele mostra como corrigir cada problema.
- A versão assinada mais recente é instalada, e a Machine se atualiza todas as noites, apenas com versões assinadas, quando nada está em execução. No Linux e no Windows, isso é feito por um temporizador do sistema; no Mac, por um processo em segundo plano. Se o Mac ficar em repouso durante a noite, a atualização acontece quando ele sair do repouso. Se uma atualização falhar ou sua Machine ficar uma semana sem estar atualizada, uma tarefa avisa você. Para atualizar manualmente, defina `"auto_update": false` em config.json e execute `./install.sh` novamente.
- Pareie sua Machine com sua conta para que o app do celular a abra depois que você fizer login. Ao desfazer o pareamento, esse vínculo é removido.

O guia completo está no repositório: [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).

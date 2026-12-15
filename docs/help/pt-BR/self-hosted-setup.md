---
title: Instale no seu próprio computador
area: getting-started
summary: Instale o app de código aberto no Linux, macOS ou Windows. É grátis, com seu próprio modelo e seus próprios dados.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 67902cc4744eeaa7
---
Execute The Machine no seu próprio computador gratuitamente. O código é aberto (AGPL), e seus dados ficam com você. Para instalar, é preciso usar o terminal. Para conectar suas contas, não.

## Requisitos

- OpenClaw 2026.11.10 ou mais recente, o agente de código aberto usado pela The Machine. O instalador oferece a opção de instalá-lo.
- Python 3.12 ou mais recente e Node.js 24 (24.22.1 ou mais recente) ou 26.12.1 ou mais recente, não a versão 25.
- Tailscale, para acessar seu painel pelo celular.
- Uma conta de usuário comum, não root.

## Instalação

No Linux ou macOS (o macOS está em beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

No Windows (beta), o app roda no WSL2. No PowerShell, execute `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. O comando configura o WSL2 com o Ubuntu e tudo de que o app precisa, depois executa `./install.sh`.

Você já fez login no Claude Code por lá e tem um plano pago do Claude? O instalador pergunta se sua Machine pode usá-lo, para que você não precise fazer login em um modelo novamente.

O instalador encontra suas contas, conecta cada uma delas e mostra uma prévia da semana passada antes de ativar qualquer coisa.

## Depois da instalação

- Conecte seu e-mail: no topo de **Tarefas**, selecione **Gmail** (ou **Outlook**) e depois **Parear esta Machine** para pareá-la com sua conta. Se não tiver uma conta, **Usar seu próprio app** aparece logo abaixo.
- Depois, selecione **Fazer login com Google** (ou **Fazer login com Microsoft** para o Outlook). O e-mail e o calendário são conectados juntos.
- Outras fontes: **Conexões** e depois o tipo da fonte. Para usar seu próprio app cliente do Google ou app do Entra: execute `assistant connect` no terminal.
- No computador em que sua Machine roda, `assistant open` abre seu painel sem o Tailscale. Esse navegador continua conectado por 30 dias após o último uso. `assistant open --sign-out` encerra a sessão. Ainda não foi testado no Mac nem no Windows.
- Confira tudo com `assistant doctor`. O comando mostra uma solução para cada problema.
- O instalador instala a versão assinada mais recente e atualiza o app todas as noites, usando apenas versões assinadas, quando nada está em execução. No Linux e no Windows, isso é feito por um temporizador do sistema; no Mac, por uma tarefa em segundo plano. Se o Mac ficar suspenso durante a noite, a atualização acontece quando ele voltar a funcionar. Se uma atualização falhar ou sua Machine ficar uma semana sem estar atualizada, uma tarefa avisa você. Para atualizar manualmente, defina `"auto_update": false` em config.json e execute `./install.sh` novamente.
- Pareie sua Machine com sua conta e o app para celular abrirá sua Machine depois que você fizer login. O instalador oferece essa opção no final. Para fazer isso depois, execute `assistant pair`. Para desfazer, execute `assistant unpair`.

O guia completo está no repositório: [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).

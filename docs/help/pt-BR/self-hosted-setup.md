---
title: Use no seu próprio computador
area: getting-started
summary: Instale o app de código aberto no Linux, macOS ou Windows. É grátis, com seu próprio modelo e seus próprios dados.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: bc683adafc7f2551
---
Use The Machine no seu próprio computador, de graça. O código é aberto (AGPL), e seus dados ficam com você. Para instalar, é preciso usar o terminal. Para conectar suas contas, não.

## O que você precisa

- OpenClaw 2026.11.10 ou mais recente, o agente de código aberto que The Machine usa. O instalador oferece instalar o OpenClaw.
- Python 3.12 ou mais recente e Node.js 24 (24.22.1 ou mais recente) ou 26.12.1 ou mais recente, não a versão 25.
- Tailscale, para acessar seu painel pelo celular.
- Uma conta de usuário comum, não root.

## Instalar

No Linux ou macOS (o macOS está em beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

No Windows (beta), o app roda no WSL2. No PowerShell, execute `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Ele configura o WSL2 com Ubuntu e tudo de que o app precisa, depois executa `./install.sh`.

Já entrou no Claude Code nesse computador e tem um plano pago do Claude? O instalador pergunta se sua Machine pode usar esse acesso, para você não precisar fazer login em um modelo de novo.

O instalador encontra suas contas, conecta uma de cada vez e mostra uma prévia da semana passada antes de ativar qualquer coisa.

## Depois da instalação

- Conecte seu e-mail: no topo de **Tarefas**, pressione **Gmail** (ou **Outlook**) e depois **Parear esta Machine** para parear sua Machine com sua conta. Sem uma conta, **Usar seu próprio app** aparece logo abaixo.
- Depois, pressione **Fazer login com o Google** (ou **Fazer login com a Microsoft** para Outlook). O e-mail e o calendário são conectados juntos.
- Outras fontes: **Conexões**, depois escolha o tipo da fonte. Para usar seu próprio cliente do Google ou app do Entra: execute `assistant connect` no terminal.
- No computador em que sua Machine roda, `assistant open` abre seu painel sem Tailscale. Na primeira instalação, o painel é aberto no final. Essa sessão do navegador permanece ativa por 30 dias depois do último uso. `assistant open --sign-out` encerra a sessão. Ainda não foi testado no Mac nem no Windows.
- Confira tudo com `assistant doctor`. O comando mostra uma correção para cada problema.
- O app instala a versão assinada mais recente e se atualiza todas as noites, apenas com versões assinadas, quando nada está em execução. No Linux e no Windows, isso é feito por um temporizador do sistema; no Mac, por um processo em segundo plano. Se o Mac passar a noite em repouso, ele se atualiza quando voltar a funcionar. Se uma atualização falhar ou sua Machine ficar uma semana sem estar atualizada, uma tarefa avisa você. Para atualizar manualmente, defina `"auto_update": false` em config.json e execute `./install.sh` de novo.
- Pareie sua Machine com sua conta e o app para celular vai abrir o painel depois que você fizer login. O instalador oferece essa opção no final. Para fazer isso depois, execute `assistant pair`. Para desfazer, execute `assistant unpair`.

O guia completo está no repositório: [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).

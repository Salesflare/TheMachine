---
title: Execute sua Machine no seu próprio computador
area: getting-started
summary: Instale o app de código aberto no Linux, macOS ou Windows. É grátis, com seu próprio modelo e seus próprios dados.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 990ede6740a05957
---
Use a The Machine no seu computador de graça. Ela é de código aberto (AGPL), e seus dados ficam com você. A instalação exige o terminal. Para conectar suas contas, não.

## Requisitos

- OpenClaw 2026.11.10 ou mais recente, o agente de código aberto usado pela The Machine. O instalador oferece a opção de instalá-lo.
- Python 3.12 ou mais recente e Node.js 24 (24.22.1 ou mais recente) ou 26.12.1 ou mais recente. Não use a versão 25.
- Tailscale, para acessar o painel pelo celular.
- Uma conta de usuário comum, não root.

## Instalação

No Linux ou macOS (o macOS está em versão beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

No Windows (beta), ela roda no WSL2. No PowerShell, execute `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. O comando configura o WSL2 com Ubuntu e tudo de que o app precisa, depois executa `./install.sh`.

Já está conectado ao Claude Code nesse computador e tem um plano pago do Claude? O instalador pergunta se sua Machine pode usá-lo, para você não precisar fazer login em um modelo de novo.

O instalador encontra suas contas, conecta cada uma delas e mostra uma prévia da semana passada antes de ativar qualquer coisa.

## Depois da instalação

- Conecte seu e-mail: no topo de **Tarefas**, selecione **Gmail** (ou **Outlook**) e depois **Parear esta Machine** para conectá-la à sua conta. Se não tiver uma conta, **Usar seu próprio app** aparece logo abaixo.
- Depois, selecione **Fazer login com o Google** (ou **Fazer login com a Microsoft**, no caso do Outlook). O e-mail e o calendário são conectados juntos.
- Se você pulou a prévia, sua Machine começa a primeira análise assim que sua IA passar por um teste rápido e chegar o primeiro e-mail. **Tarefas** mostra o progresso e, depois, o que ela leu.
- Para outras fontes, acesse **Conexões** e selecione o tipo da fonte. Para usar seu próprio cliente do Google ou app do Entra: execute `assistant connect` no terminal.
- No computador onde sua Machine está em execução, `assistant open` abre o painel sem precisar do Tailscale. Na primeira instalação, ele abre automaticamente no final. O navegador continua conectado por 30 dias após o último uso. Execute `assistant open --sign-out` para sair. Isso ainda não foi testado no Mac nem no Windows.
- Verifique tudo com `assistant doctor`. O comando mostra como corrigir cada problema.
- A instalação usa a versão assinada mais recente e se atualiza todas as noites, apenas com versões assinadas, quando nada está em execução. No Linux e no Windows, isso é feito por um temporizador do sistema; no Mac, por uma tarefa em segundo plano. Se o Mac estiver suspenso durante a noite, a atualização acontece quando ele for reativado. Se uma atualização falhar ou sua Machine ficar uma semana sem estar atualizada, uma tarefa avisa você. Para atualizar manualmente, defina `"auto_update": false` em config.json e execute `./install.sh` de novo.
- Pareie sua Machine com sua conta para que o app para celular a abra depois que você fizer login. O instalador oferece essa opção no final. Para fazer isso depois, execute `assistant pair`. Para desfazer, execute `assistant unpair`.

O guia completo está no repositório: [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).

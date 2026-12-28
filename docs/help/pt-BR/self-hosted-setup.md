---
title: Use a The Machine no seu próprio computador
area: getting-started
summary: Instale o app de código aberto no Linux, macOS ou Windows. É grátis, com seu próprio modelo e seus próprios dados.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: f328ea1bbbfda86a
---
Use The Machine no seu próprio computador, de graça. O código é aberto (AGPL), e seus dados ficam com você. Para instalar, você precisa usar o terminal. Para conectar suas contas, não.

## O que você precisa

- Uma IA: seu plano do ChatGPT ou Claude, ou uma chave de API.
- Python 3.12 ou mais recente e Node.js 24 (24.16 ou mais recente) ou 26.1 ou mais recente. Não use a versão 25.
- Tailscale, para acessar seu painel pelo celular.
- Uma conta de usuário comum, não root.

## Instalação

No Linux ou macOS (o macOS está em beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.the-machine/app`
2. `cd ~/.the-machine/app && ./install.sh`

No Windows (beta), o app roda no WSL2. No PowerShell, execute `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. O comando configura o WSL2 com Ubuntu e tudo de que o app precisa, depois executa `./install.sh`.

Já entrou no Claude Code nesse computador com um plano pago do Claude? O instalador pergunta se sua Machine pode usar esse plano, assim você não precisa entrar em um modelo de novo. Caso contrário, escolha sua IA no painel: veja [Escolha sua IA](choose-your-ai.md).

Já usa OpenClaw nesse computador? Sua Machine vai funcionar com ele e usar o modelo e o login configurados nele.

O instalador encontra suas contas, conecta cada uma e mostra uma prévia da semana passada antes de ativar qualquer coisa.

## Depois da instalação

- Conecte seu e-mail: no topo de **Tarefas**, clique em **Gmail** (ou **Outlook**) e depois em **Parear esta Machine** para conectar sua conta. Se não tiver uma conta, **Usar seu próprio app** aparece logo abaixo.
- Depois, clique em **Fazer login com o Google** (ou **Fazer login com a Microsoft**, no caso do Outlook). O e-mail e o calendário são conectados juntos.
- Se você pulou a prévia, sua Machine começa a primeira análise assim que sua IA passar por um teste rápido e o primeiro e-mail chegar. **Tarefas** mostra o andamento e, depois, o que ela leu.
- Outras fontes: **Conexões** e, em seguida, o tipo da fonte. Para usar seu próprio cliente do Google ou app do Entra: `assistant connect` no terminal.
- No computador em que sua Machine está rodando, `assistant open` abre seu painel sem o Tailscale. Na primeira instalação, o painel é aberto no final. Você continua conectado nesse navegador por 30 dias após o último uso. `assistant open --sign-out` encerra a sessão. Ainda não foi testado no Mac nem no Windows.
- Verifique tudo com `assistant doctor`. O comando mostra como corrigir cada problema.
- O instalador instala a versão assinada mais recente e se atualiza à noite, apenas com versões assinadas, quando nada está em execução. No Linux e no Windows, isso é feito por um temporizador do sistema. No Mac, é feito por uma tarefa em segundo plano. Se o Mac passar a noite em repouso, a atualização acontece quando ele for reativado. Se uma atualização falhar ou sua Machine ficar uma semana sem estar atualizada, uma tarefa avisa você. Para atualizar manualmente, defina `"auto_update": false` em config.json e execute `./install.sh` de novo.
- Pareie-a com sua conta para que o app para celular abra sua Machine depois que você entrar. O instalador oferece essa opção no final. Para fazer isso depois, execute `assistant pair`. Para desfazer, execute `assistant unpair`.

O guia completo está no repositório: [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).

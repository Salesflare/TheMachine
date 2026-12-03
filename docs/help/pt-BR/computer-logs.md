---
title: Problemas no seu computador
area: troubleshooting
summary: Sua Machine lê os logs do próprio computador e avisa sobre problemas reais, explicando a causa e como resolver. Uma solução só é executada quando você toca em Fazer.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 527cddec92cef746
---
## O que ela lê

No Linux com systemd, sua Machine lê o log da sua própria sessão de usuário: seus próprios serviços e os relatórios de falha dos seus próprios programas. No Omarchy, ela também verifica o Hyprland e a barra. Ela nunca lê o log do sistema inteiro nem pede mais acesso.

Ela lê qual serviço parou, como terminou e qual programa travou. Nunca lê o conteúdo das linhas do log, então nenhum texto dos logs é armazenado ou sai do seu computador.

## O que é considerado um problema

Um serviço que continua reiniciando, que falhou várias vezes em um dia ou permanece inativo, que ficou sem memória, ou um programa que travou. No Omarchy, também entram falhas do Hyprland ou da barra e erros nas configurações do Hyprland.

Uma única reinicialização ou execução com falha é normal e não gera aviso. O mesmo vale para um serviço que falhou algumas vezes, mas depois voltou a funcionar normalmente, e para um serviço com falha que ninguém tenta executar: um serviço que não está ativado e que nenhum outro serviço ou timer inicia.

Navegadores controlados por testes e agentes (headless, Playwright, Puppeteer, CI) não geram avisos. O mesmo vale para um programa que para enquanto o serviço está sendo parado ou reiniciado. Execuções de desenvolvimento também não geram avisos: o que um agente de programação executa, testes e programas iniciados em uma pasta temporária ou de cache. Se um programa trava repetidamente, uma única tarefa informa com que frequência e quando isso aconteceu.

Um script aparece pelo próprio nome, como backup.py, e não como python3 ou node. Um serviço que sua Machine executa para uma das suas conexões aparece com o nome dela, como Signal.

## O que você recebe

Uma tarefa explica em palavras simples o que aconteceu, por que isso importa e o que você pode fazer. Os comandos que mostram o motivo ficam em **Mostrar mais**, exceto no caso de um serviço que continua reiniciando: o chat da tarefa investiga isso para você. Pergunte no chat dela e The Machine investiga. Qualquer alteração que ela fizer fica pendente da sua aprovação, como em **Fazer**.

Quando há uma solução segura, a tarefa inclui **Fazer**. Para um serviço seu que permanece inativo, essa opção inicia o serviço novamente. No Omarchy, ela também reativa a barra. **Fazer** executa apenas aquele comando, e o resultado aparece no chat da tarefa. Ela nunca mexe nos próprios serviços da The Machine nem no OpenClaw Gateway.

O mesmo problema gera no máximo uma tarefa a cada duas semanas, e nunca enquanto a tarefa correspondente ainda estiver aberta. O limite é de duas tarefas novas por dia. Uma tarefa sobre um serviço inativo é encerrada automaticamente assim que ele volta a funcionar ou a falha é eliminada.

## No terminal

`assistant doctor` lista os mesmos problemas do último dia.

## Outros computadores

No macOS, no Windows e em computadores sem systemd, ela não lê nada e informa isso em `assistant doctor`.

Em uma Machine hospedada, nós cuidamos do servidor: os problemas são encaminhados à equipe da The Machine, não aparecem para você como tarefas.

## Desativar

Defina `"computer_logs": false` em config.json e reinicie o serviço.

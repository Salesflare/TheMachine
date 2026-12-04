---
title: Problemas no seu computador
area: troubleshooting
summary: Sua Machine lê os próprios registros do computador e avisa sobre problemas reais, explicando a causa e como resolver. Uma correção só é aplicada quando você toca em Fazer.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 00dbdbaa6b4518f3
---
## O que ela lê

No Linux com systemd, sua Machine lê os registros da sua própria sessão de usuário: seus serviços e os relatórios de falha dos seus programas. No Omarchy, ela também verifica o Hyprland e a barra. Ela nunca lê os registros do sistema inteiro nem pede mais acesso.

Ela lê qual serviço parou, como terminou e qual programa falhou. Nunca o conteúdo de uma linha do registro. Assim, nenhum texto dos registros é armazenado ou sai do seu computador.

## O que é considerado um problema

Um serviço que fica reiniciando, que falha várias vezes no mesmo dia ou continua parado, que fica sem memória, e um programa que falha. No Omarchy, também uma falha do Hyprland ou da barra, além de erros nas configurações do Hyprland.

Uma única reinicialização ou falha é normal e não gera aviso. O mesmo vale para um serviço que falhou algumas vezes e depois voltou a funcionar normalmente, como um que caiu quando a rede foi desconectada e voltou quando ela se reconectou, e para um serviço com falha que ninguém tenta iniciar: um que não está ativado e que nenhum outro serviço ou timer inicia.

Navegadores controlados por testes e agentes (headless, Playwright, Puppeteer, CI) não geram avisos. O mesmo vale para um programa que para enquanto o serviço está sendo encerrado ou reiniciado. Execuções de desenvolvimento também não geram avisos: o que um agente de programação executa, testes e programas iniciados em uma pasta temporária ou de cache. Se um programa falhar repetidamente, uma única tarefa informa quantas vezes isso aconteceu e quando.

Um script é identificado pelo próprio nome, como backup.py, não por python3 ou node. Um serviço que sua Machine executa para uma das suas conexões é identificado pelo nome dela, como Signal.

## O que você recebe

Uma tarefa que explica em palavras simples o que aconteceu, por que isso importa e o que você pode fazer. Os comandos que mostram o motivo ficam em **Mostrar mais**, exceto no caso de um serviço que fica reiniciando: o chat da tarefa investiga isso para você. Pergunte no chat da tarefa e The Machine investiga. Qualquer alteração só é feita depois da sua autorização, como acontece com **Fazer**.

Quando há uma correção segura, a tarefa inclui **Fazer**. Se um serviço seu continuar parado, essa opção inicia o serviço novamente. No Omarchy, ela também restaura a barra. **Fazer** executa somente aquele comando, e o resultado aparece no chat da tarefa. Ela nunca mexe nos próprios serviços da The Machine nem no OpenClaw Gateway.

O mesmo problema gera no máximo uma tarefa a cada duas semanas, e nunca enquanto a tarefa ainda estiver aberta. São criadas no máximo duas tarefas novas por dia. Uma tarefa sobre um serviço parado é encerrada automaticamente quando ele volta a funcionar ou é removido. Uma tarefa sobre um serviço que falhou ou reiniciou repetidamente é encerrada automaticamente quando ele funciona normalmente por 30 minutos, a menos que você esteja conversando no chat da tarefa.

## No terminal

`assistant doctor` lista os mesmos problemas das últimas 24 horas.

## Outros computadores

No macOS, Windows e computadores sem systemd, ela não lê nada e informa isso em `assistant doctor`.

Em uma Machine hospedada, a responsabilidade por manter o servidor em funcionamento é nossa: os problemas são enviados à equipe da The Machine, não a você como tarefas.

## Desativar

Defina `"computer_logs": false` em config.json e reinicie o serviço.

---
title: Problemas no seu computador
area: troubleshooting
summary: Sua Machine lê os próprios logs do computador e avisa sobre problemas reais, com a causa e uma solução. Uma solução só é executada quando você toca em Fazer.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 7a1bf9b097359e17
---
## O que ela lê

No Linux com systemd, sua Machine lê o log da sua própria sessão de usuário: seus próprios serviços e os relatórios de falha dos seus programas. No Omarchy, ela também verifica o Hyprland e a barra. Ela nunca lê o log do sistema inteiro nem pede mais acesso.

Ela lê qual serviço parou, como terminou e qual programa travou. Nunca lê o conteúdo de uma linha do log, então nenhum texto dos logs é armazenado ou sai do seu computador.

## O que é considerado um problema

Um serviço que fica reiniciando, um que falhou várias vezes em um dia ou continua parado, um que ficou sem memória e um programa que travou. No Omarchy, também uma falha do Hyprland ou da barra, além de erros nas configurações do Hyprland.

Um único reinício ou uma única execução com falha é normal e não gera avisos. O mesmo vale para um serviço que falhou algumas vezes e depois voltou a funcionar, como um que caiu com a sua rede e voltou, e para um serviço com falha que ninguém tenta iniciar: um que não está habilitado e que nenhum outro serviço ou timer inicia.

Uma tarefa iniciada apenas por um timer não é considerada parada enquanto aguarda a próxima execução agendada. Uma tarefa aparece se falhar duas vezes seguidas ou três vezes em um dia. Uma execução posterior bem-sucedida fecha essa tarefa, mesmo que o serviço fique inativo entre as execuções.

Navegadores controlados por testes e agentes (headless, Playwright, Puppeteer, CI) não geram avisos. O mesmo vale para um programa que para enquanto o serviço está sendo parado ou reiniciado. Execuções de desenvolvimento também não geram avisos: o que um agente de programação executa, testes e programas iniciados em uma pasta temporária ou de cache. Um programa que trava repetidamente gera uma única tarefa que informa quantas vezes isso aconteceu e quando.

Um script é identificado pelo próprio nome, como machine/backup/core.py, e não por python3 ou node. Um serviço que sua Machine executa para uma das suas conexões recebe o nome dela, como Signal.

## O que você recebe

Uma tarefa que explica em palavras simples o que aconteceu, por que isso importa e o que você pode fazer. Os comandos que mostram o motivo ficam em **Mostrar mais**, exceto no caso de um serviço que fica reiniciando: o chat dele investiga isso para você. Pergunte no chat dele e a The Machine investiga. Qualquer alteração aguarda sua aprovação, assim como acontece com **Fazer**.

Quando há uma solução segura, a tarefa tem **Fazer**. Para um serviço seu que continua parado, essa opção o inicia novamente. No Omarchy, ela também restaura a barra. **Fazer** executa apenas esse comando, e o resultado aparece no chat da tarefa. Ela nunca mexe nos serviços da The Machine nem no OpenClaw Gateway.

O mesmo problema gera no máximo uma tarefa a cada duas semanas, e nunca enquanto a tarefa ainda estiver aberta. No máximo duas tarefas novas por dia. Uma tarefa sobre um serviço parado é fechada na próxima verificação de integridade da Machine, quando o serviço voltar a funcionar ou for removido.

Para um serviço que continua funcionando, uma tarefa sobre falhas ou reinícios anteriores é fechada quando ele funciona normalmente por pelo menos 30 minutos. Uma tarefa sobre falhas anteriores continua aberta enquanto o chat dela estiver em uso.

## No terminal

`assistant doctor` lista os mesmos problemas das últimas 24 horas.

## Outros computadores

No macOS, Windows e em computadores sem systemd, ela não lê nada e informa isso em `assistant doctor`.

Em uma Machine hospedada, a responsabilidade por manter o servidor funcionando é nossa: os problemas são enviados à equipe da The Machine, não aparecem para você como tarefas.

## Desativar

Defina `"computer_logs": false` em config.json e reinicie o serviço.

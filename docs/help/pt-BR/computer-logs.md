---
title: Problemas no seu computador
area: troubleshooting
summary: Sua Machine lê os registros do próprio computador e avisa sobre problemas reais, explicando a causa e como resolver. Uma correção só é executada quando você toca em Fazer.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 66d4ade9c371d949
---
## O que ela lê

No Linux com systemd, sua Machine lê os registros da sua própria sessão de usuário: seus serviços e os relatórios de falha dos seus programas. No Omarchy, ela também verifica o Hyprland e a barra. Ela nunca lê os registros de todo o sistema nem pede mais acesso.

Ela lê qual serviço parou, como terminou e qual programa travou. Nunca lê o conteúdo das linhas de registro, então nenhum texto dos registros fica armazenado nem sai do seu computador.

## O que conta como problema

Um serviço que fica reiniciando, um serviço que falha várias vezes em um dia ou continua parado, um serviço que fica sem memória e um programa que trava. No Omarchy, também entram travamentos do Hyprland ou da barra, além de erros nas configurações do Hyprland.

Uma única reinicialização ou falha é normal e não gera aviso. O mesmo vale para um serviço que falha algumas vezes e depois volta a funcionar normalmente, como um serviço que cai junto com a sua rede e volta quando ela retorna, e para um serviço com falha que ninguém tenta executar: um serviço que não está habilitado e que nenhum outro serviço ou temporizador inicia.

Uma tarefa iniciada apenas por um temporizador não é considerada parada enquanto aguarda a próxima execução agendada. Uma tarefa aparece se falhar duas vezes seguidas ou três vezes no mesmo dia. Uma execução posterior bem-sucedida fecha essa tarefa, mesmo que o trabalho fique inativo entre as execuções.

Navegadores controlados por testes e agentes (headless, Playwright, Puppeteer, CI) não geram avisos. O mesmo vale para um programa que para enquanto o serviço está sendo encerrado ou reiniciado. Execuções de desenvolvimento também não geram avisos: o que um agente de programação executa, os testes e os programas executados em uma pasta temporária ou de cache. Se um programa travar repetidamente, uma única tarefa informa quantas vezes isso aconteceu e quando.

Um script aparece com o próprio nome, como backup.py, e não como python3 ou node. Um serviço que sua Machine executa para uma das suas conexões aparece com o nome dela, como Signal.

## O que você recebe

Uma tarefa que explica em palavras simples o que aconteceu, por que isso importa e o que você pode fazer. Os comandos que mostram o motivo ficam em **Mostrar mais**, exceto quando um serviço fica reiniciando: o chat da tarefa investiga isso para você. Pergunte no chat da tarefa, e a The Machine investiga. Qualquer alteração só é feita com a sua aprovação, como acontece com **Fazer**.

Quando há uma correção segura, a tarefa inclui **Fazer**. Se um serviço seu continuar parado, a ação o inicia novamente. No Omarchy, ela restaura a barra. **Fazer** executa somente esse comando, e o resultado aparece no chat da tarefa. Ela nunca altera os próprios serviços da The Machine nem o OpenClaw Gateway.

O mesmo problema gera no máximo uma tarefa a cada duas semanas e nunca gera outra enquanto a tarefa correspondente ainda estiver aberta. São criadas no máximo duas tarefas novas por dia. Uma tarefa sobre um serviço parado é encerrada na próxima verificação de saúde da Machine, quando o serviço voltar a funcionar ou for removido.

Para um serviço que continua funcionando, uma tarefa sobre falhas ou reinicializações anteriores é encerrada quando ele funciona normalmente por pelo menos 30 minutos. Uma tarefa sobre falhas anteriores continua aberta enquanto o chat correspondente estiver em uso.

## No terminal

`assistant doctor` lista os mesmos problemas das últimas 24 horas.

## Outros computadores

No macOS, no Windows e em computadores sem systemd, ela não lê nada e informa isso em `assistant doctor`.

Em uma Machine hospedada, nós cuidamos para manter o servidor funcionando. Os problemas são encaminhados à equipe da The Machine, não aparecem para você como tarefas.

## Desativar

Defina `"computer_logs": false` em config.json e reinicie o serviço.

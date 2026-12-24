---
title: Problemas no seu computador
area: troubleshooting
summary: Sua Machine lê os próprios logs do computador e avisa sobre problemas reais, explicando a causa e como corrigir. Uma correção só é executada quando você toca em Fazer.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: aa3804300707a8ae
---
## O que ela lê

No Linux com systemd, sua Machine lê o log da sua própria sessão de usuário: seus próprios serviços e os relatórios de falhas dos seus próprios programas. No Omarchy, ela também verifica o Hyprland e a barra. Ela nunca lê o log do sistema inteiro nem pede mais acesso.

Ela lê qual serviço parou, como ele terminou e qual programa falhou. Nunca lê o conteúdo das linhas do log, então nenhum texto dos logs é armazenado ou sai do seu computador.

## O que é considerado um problema

Um serviço que fica reiniciando, que falhou várias vezes em um dia ou que continua parado, um serviço que ficou sem memória e um programa que falhou. No Omarchy, também entram falhas do Hyprland ou da barra, além de erros nas configurações do Hyprland.

Uma única reinicialização ou falha é normal e não gera avisos. O mesmo vale para um serviço que falhou algumas vezes, mas depois voltou a funcionar normalmente, como um serviço que caiu junto com a rede e voltou quando ela retornou. Também não gera aviso um serviço que falhou, mas que ninguém tenta iniciar: um serviço que não está habilitado e que nenhum outro serviço ou timer inicia.

Um job iniciado apenas por um timer não é considerado parado enquanto aguarda a próxima execução programada. Uma tarefa aparece se ele falhar duas vezes seguidas ou três vezes no mesmo dia. Uma execução posterior bem-sucedida fecha essa tarefa, mesmo que o job fique inativo entre as execuções.

Navegadores controlados por testes e agentes (headless, Playwright, Puppeteer, CI) não geram avisos. O mesmo vale para um programa que para enquanto o serviço está sendo parado ou reiniciado. Execuções de desenvolvimento também não geram avisos: o que um agente de programação executa, os testes e os programas iniciados de uma pasta temporária ou de cache. Se um programa falhar repetidamente, uma única tarefa informa quantas vezes isso aconteceu e quando.

Um script é identificado pelo próprio nome, como machine/backup/core.py, não por python3 ou node. Um serviço que sua Machine executa para uma das suas conexões é identificado pelo nome da conexão, como Signal.

## O que você recebe

Uma tarefa que explica em palavras simples o que aconteceu, por que isso importa e o que você pode fazer. Os comandos que mostram a causa ficam em **Mostrar mais**, exceto no caso de um serviço que fica reiniciando: o chat investiga isso para você. Pergunte no chat da tarefa para que The Machine investigue. Qualquer alteração só é feita com a sua aprovação, assim como ao tocar em **Fazer**.

Quando há uma correção segura, a tarefa inclui **Fazer**. Se um serviço seu continuar parado, ela o inicia novamente. No Omarchy, ela também restaura a barra. **Fazer** executa apenas esse comando, e o resultado aparece no chat da tarefa. Ela nunca altera os próprios serviços da The Machine nem um OpenClaw Gateway, se você tiver um.

O mesmo problema gera no máximo uma tarefa a cada duas semanas, e nunca enquanto a tarefa correspondente estiver aberta. São criadas no máximo duas tarefas novas por dia. Uma tarefa sobre um serviço parado é fechada na próxima verificação de integridade da Machine, assim que o serviço voltar a funcionar ou for removido.

Para um serviço que continua funcionando, uma tarefa sobre falhas ou reinicializações anteriores é fechada quando ele funciona normalmente por pelo menos 30 minutos. Uma tarefa sobre falhas anteriores continua aberta enquanto o chat dela estiver em uso.

## No terminal

`assistant doctor` lista os mesmos problemas do último dia.

## Outros computadores

No macOS, no Windows e em computadores sem systemd, ela não lê nada e informa isso em `assistant doctor`.

Em uma Machine hospedada, nós mantemos o servidor em funcionamento. Os problemas são enviados à equipe da The Machine, e não chegam até você como tarefas.

## Desativar

Defina `"computer_logs": false` em config.json e reinicie o serviço.

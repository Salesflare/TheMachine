---
title: Problemas no seu computador
area: troubleshooting
summary: Sua Machine lê os registros do próprio computador e avisa sobre problemas reais, explicando a causa e como resolver. Uma solução só é executada quando você toca em Fazer.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 4db69f6f57a21bea
---
## O que ela lê

No Linux com systemd, sua Machine lê os registros da sua própria sessão de usuário: os serviços que você usa e os relatórios de falha dos seus programas. No Omarchy, ela também verifica o Hyprland e a barra. Ela nunca lê os registros do sistema inteiro nem pede mais acesso.

Ela lê qual serviço parou, como ele foi encerrado e qual programa travou. Nunca lê o conteúdo das linhas de registro, então nenhum texto dos registros fica armazenado ou sai do seu computador.

## O que conta como problema

Um serviço que fica reiniciando, que falhou várias vezes em um dia ou continua parado, que ficou sem memória, e um programa que travou. No Omarchy, também uma falha do Hyprland ou da barra, além de erros nas configurações do Hyprland.

Um único reinício ou uma única falha é normal e não gera aviso. O mesmo vale para um serviço que falhou algumas vezes ou ficou sem memória, mas depois voltou a funcionar normalmente, como um serviço que parou quando a rede caiu e voltou quando ela se restabeleceu, e para um serviço que falhou sem que nada tente iniciá-lo: um serviço que não está habilitado e que nenhum outro serviço ou temporizador inicia.

Um trabalho iniciado apenas por um temporizador não é considerado parado enquanto aguarda a próxima execução agendada. Uma tarefa aparece se ele falhar duas vezes seguidas ou três vezes em um dia. Uma execução bem-sucedida depois disso encerra a tarefa, mesmo que o trabalho fique inativo entre as execuções.

Navegadores controlados por testes e agentes (headless, Playwright, Puppeteer, CI) não geram avisos. O mesmo vale para um programa que para enquanto o serviço está sendo encerrado ou reiniciado. Execuções de desenvolvimento também não geram avisos: o que um agente de programação executa, testes e programas iniciados em uma pasta temporária ou de cache. Se um programa travar repetidamente, uma única tarefa informa quantas vezes isso aconteceu e quando.

Um script é identificado pelo próprio nome, como machine/backup/core.py, e não por python3 ou node. Um serviço que sua Machine executa para uma das suas conexões recebe o nome dela, como Signal.

## O que você recebe

Uma tarefa que explica em palavras simples o que aconteceu, por que isso importa e o que você pode fazer. Os comandos que mostram o motivo ficam em **Mostrar mais**, exceto no caso de um serviço que fica reiniciando: o chat da tarefa investiga isso para você. Pergunte no chat da tarefa e a The Machine investiga. Qualquer alteração que ela fizer só acontece com a sua aprovação, assim como ao tocar em **Fazer**.

Quando há uma solução segura, a tarefa mostra **Fazer**. Se um serviço seu continuar parado, ela o inicia novamente. No Omarchy, ela restaura a barra. **Fazer** executa somente aquele comando, e o resultado aparece no chat da tarefa. Ela nunca mexe nos próprios serviços da The Machine nem em um OpenClaw Gateway, se você tiver um.

Explique o motivo tocando em **Não precisa**, e a preferência valerá para a próxima ocorrência: “não me avise quando eu não puder fazer nada a respeito” mantém esse tipo de problema sem aviso, para esse serviço ou para todos, conforme o que você disser. Um serviço que continuar com problemas ainda será avisado, a menos que você diga que também não quer receber esse aviso. **Aprendizado** mostra o que foi guardado. Se você apagar algo ali, essas tarefas voltarão a aparecer.

O mesmo problema gera no máximo uma tarefa a cada duas semanas, e nunca enquanto a tarefa correspondente ainda estiver aberta. São criadas no máximo duas tarefas novas por dia. Uma tarefa sobre um serviço parado é encerrada na próxima verificação de saúde da Machine, assim que o serviço voltar a funcionar ou for removido.

Para um serviço que continua em execução, uma tarefa sobre falhas, reinícios ou falta de memória anteriores é encerrada quando o serviço funciona normalmente por pelo menos 30 minutos. Uma tarefa sobre falhas anteriores continua aberta enquanto o chat estiver em uso.

## No terminal

`assistant doctor` lista os mesmos problemas das últimas 24 horas.

## Outros computadores

No macOS, Windows e em computadores sem systemd, ela não lê nada e informa isso em `assistant doctor`.

Em uma Machine hospedada, nós cuidamos para manter o servidor em execução. Os problemas vão para a equipe da The Machine, e não aparecem para você como tarefas.

## Desativar

Defina `"computer_logs": false` em config.json e reinicie o serviço.

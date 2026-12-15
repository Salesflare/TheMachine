---
title: Nenhuma tarefa nova
area: troubleshooting
summary: As verificações estão desligadas, aguardando ou pausadas por causa do limite de uso do seu modelo. Veja como saber o que está acontecendo e o que fazer.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, model_budget.py, machine/app/ahead_hold.py
order: 3
translated: 8278a00d7cf9890a
---
As tarefas vêm das verificações: sua Machine analisa o que chegou nos últimos 15 minutos, aproximadamente.

## Você acabou de se cadastrar

Em uma nova Machine hospedada, as verificações começam sozinhas assim que a IA e o e-mail estão conectados. A tela Tarefas mostra uma barra de progresso durante a primeira análise, sem indicar uma quantidade até a leitura começar. Quando já sabe quanto tempo vai levar, ela informa uma estimativa: "Primeiras tarefas em cerca de 2 min." Se faltar alguma etapa, **Precisa de você** indica qual é, como **Conectar e-mail**, com um link para essa etapa.

Enquanto lê, a tela Tarefas mostra até onde chegou ("20 de 132 mensagens lidas. Lendo as próximas 40…"), algumas pessoas e organizações que encontrou e sua primeira tarefa assim que ela estiver pronta. O número indica quantas mensagens terminou de ler. A barra continua avançando enquanto lê as próximas. Os nomes vêm dos seus e-mails e só você pode vê-los.

Se a primeira análise não encontrar nada para você, ela informa o que leu e sugere próximos passos, como conectar um serviço que costuma enviar e-mails ou perguntar o que mudou nesta semana.

## As verificações estão desligadas

No topo da tela Tarefas, aparece "As verificações estão desligadas, então nenhuma tarefa nova vai aparecer por enquanto." Em uma Machine hospedada, toque em **Ligar as verificações**. No seu computador, execute `./install.sh --activate`.

## Limite do seu modelo

Para deixar espaço para seus próprios chats, as verificações pausam quando chegam a cerca de 65% do limite de 5 horas do seu plano de IA e a 90% do limite semanal. Se você tiver um modelo reserva em outro plano, as verificações não aguardam. Consulte [Modelo](model.md).

Enquanto as verificações aguardam, no topo do painel aparece até quando, por exemplo: "As verificações aguardam até 07:15 para poupar seu limite semanal do ChatGPT." **Verificar agora** inicia uma verificação mesmo assim. Em **Configurações**, **Modelo**, você vê seus limites.

Nada se perde: o que chegou é verificado assim que possível. Depois de uma espera longa, as mensagens recentes de pessoas são verificadas primeiro, e parte de cada verificação analisa as mais antigas.

Até que tudo esteja em dia, as tarefas novas aparecem sem um rascunho, para que seu plano priorize suas mensagens. Os rascunhos chegam depois, e as tarefas urgentes não precisam esperar. Toque em **Fazer** para criar um rascunho agora.

## À noite

Das 00:00 às 06:30, as verificações pausam e as mensagens novas aguardam. Elas são verificadas juntas às 06:30, antes do resumo da manhã. Em **Verificações**, aparece "Pausadas durante a noite. Em dia às 06:30". Use o app, escreva no chat ou toque em uma tarefa para as verificações voltarem a funcionar. Elas continuam até você ficar uma hora sem usar o app. **Verificar agora** inicia uma verificação imediatamente.

## Uma execução falhou

Em **Conexões**, **Verificações**, a seção **Execuções recentes** mostra cada execução. Se uma falhar, ela é repetida automaticamente. Se a IA parar de responder, por exemplo porque sua sessão expirou, entre novamente em **Configurações**, **Modelo**. As verificações recomeçam logo depois.

Se uma execução parou por causa do limite de uso do seu plano de IA, aparece **O limite de uso da IA foi atingido.** e o horário em que o limite será liberado. Isso é uma pausa, não uma falha: as mensagens aguardam e são verificadas quando o limite é redefinido. Nada vai para os [relatórios de erro](error-reports.md).

## Deixados de lado

Quando uma verificação adia uma mensagem duas vezes, ela é deixada de lado. Em **Conexões**, **Verificações**, você vê quantas são. A seção **Deixados de lado** mostra a lista.

Se uma mensagem fizer todas as verificações falharem enquanto sua IA estiver funcionando, ela também será deixada de lado, para que as outras sejam verificadas.

Uma mensagem de alguém que está escrevendo para você, de uma pessoa que você conhece ou de um cliente é verificada mais uma vez, cerca de 3 dias depois de chegar. Essa verificação cria uma tarefa ou encerra a mensagem. O que você descartou ou adiou continua assim.

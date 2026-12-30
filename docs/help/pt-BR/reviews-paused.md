---
title: Nenhuma tarefa nova
area: troubleshooting
summary: As verificações estão desativadas, aguardando ou pausadas por causa do limite de uso do seu modelo. Veja como identificar o motivo e o que fazer.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, machine/models/budget.py, machine/app/ahead_hold.py
order: 3
translated: 738650342d89de5b
---
As tarefas vêm das verificações: sua Machine analisa o que chegou a cada 15 minutos, aproximadamente.

## Acabou de se cadastrar

Em uma Machine hospedada nova, as verificações começam automaticamente quando sua IA e seu e-mail estão conectados. A seção Tarefas mostra uma barra de progresso durante a primeira análise, sem contagem até a leitura começar. Quando já sabe quanto tempo vai levar, ela mostra uma estimativa, como: "Primeiras tarefas em cerca de 2 min." Se faltar alguma etapa, **Precisa de você** informa qual é, como **Conectar e-mail**, e inclui um link para ela.

Durante a leitura, Tarefas mostra o progresso ("20 de 132 mensagens lidas. Lendo as próximas 40…"), algumas pessoas e organizações encontradas e sua primeira tarefa assim que ela estiver pronta. A contagem mostra quantas mensagens já foram lidas; a barra continua avançando enquanto as próximas são lidas. Os nomes vêm dos seus e-mails e só você pode vê-los.

Quando a primeira análise não encontra nada para você, ela informa o que leu e sugere próximos passos, como conectar um serviço que envia e-mails com frequência ou perguntar o que mudou nesta semana. Até sua primeira tarefa aparecer, você vê quantas mensagens já foram lidas. A tarefa fica disponível por até uma semana.

Se houver menos de três tarefas na semana passada, a primeira análise continua direto com os e-mails do último mês, uma única vez. Ela lê até 40 desses e-mails: perguntas que você nunca respondeu e contas e reservas com uma data que ainda não chegou. Tarefas informa isso enquanto analisa. Uma tarefa criada a partir de um desses e-mails informa há quanto tempo ele foi escrito. Se o [Histórico](history.md) estiver desativado para uma caixa de e-mail, ela fica de fora.

## As verificações estão desativadas

No topo da seção Tarefas, aparece "As verificações estão desligadas, então nenhuma tarefa chega ainda." Em uma Machine hospedada, toque em **Ativar as verificações**. No seu computador, execute `./install.sh --activate`.

## Limite do seu modelo

Para reservar espaço para seus próprios chats, as verificações são pausadas quando chegam a cerca de 65% do limite de 5 horas do seu plano de IA e a 90% do limite semanal. Se você tiver um modelo de backup em outro plano, as verificações não precisam esperar. Consulte [Modelo](model.md).

Enquanto as verificações aguardam, o topo do painel mostra até quando, por exemplo: "As verificações esperam até 07:15 para poupar sua semana do ChatGPT." **Verificar agora** inicia uma verificação mesmo assim. **Configurações**, **Modelo** mostra seus limites.

Nada se perde: as mensagens recebidas são verificadas assim que possível. Depois de uma longa espera, as mensagens recentes de pessoas são priorizadas, e parte de cada verificação também processa as mais antigas.

Até que tudo esteja em dia, as novas tarefas aparecem sem rascunho, para que seu plano seja usado primeiro nas suas mensagens. Os rascunhos vêm depois, e as tarefas urgentes não esperam. Toque em **Fazer** para receber um rascunho agora.

## À noite

Da meia-noite às 06:30, as verificações são pausadas e as mensagens novas ficam aguardando. Elas são verificadas juntas às 06:30, antes do resumo da manhã. **Verificações** mostra "Em pausa durante a noite, põe tudo em dia às 06:30". Use o app, escreva no chat ou toque em uma tarefa para as verificações voltarem a funcionar. Elas continuam até você ficar uma hora sem usar o app. **Verificar agora** faz uma verificação na hora.

## Uma execução falhou

**Execuções recentes**, em **Conexões**, **Verificações**, mostra cada execução. Uma execução que falha é tentada novamente automaticamente. Se sua IA parar de responder, por exemplo, porque a sessão expirou, entre novamente em **Configurações**, **Modelo**. As verificações recomeçam logo depois.

Uma execução interrompida pelo limite de uso do seu plano de IA mostra **O limite de uso da IA foi atingido.** e informa quando ele será liberado. Isso é uma pausa, não uma falha: as mensagens aguardam e são verificadas depois da redefinição do limite. Nada vai para os [relatórios de erro](error-reports.md).

## Deixados de lado

Quando uma verificação adia uma mensagem duas vezes, ela é deixada de lado. **Conexões**, **Verificações** mostra quantas mensagens há, e **Deixados de lado** lista todas.

Uma mensagem que faz todas as verificações falharem, mesmo quando sua IA está funcionando, também é deixada de lado, para que as outras sejam verificadas.

Uma mensagem de alguém que escreveu para você, de alguém que você conhece ou de um cliente recebe outra análise cerca de 3 dias depois de chegar. Essa análise cria uma tarefa ou encerra a mensagem. O que você descartou ou adiou continua assim.

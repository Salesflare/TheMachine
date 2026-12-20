---
title: App para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com a The Machine, grave notas de reuniões e ouça o dia todo (um experimento) pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7df6d003d5662a48
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login já existente no seu celular Android pareado, sem precisar parear ou fazer login no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies nem credenciais. Todas as solicitações vão do relógio para o app no celular pelo Wearable Data Layer do Google, e o celular se conecta à sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app. Até as primeiras chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversa** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito: o relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona o que você disse como tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e vai para sua Machine quando o celular voltar.

## Respostas na hora

Defina The Machine como o app de assistente digital do relógio para pressionar e segurar o botão, depois pressione e segure e faça uma pergunta. Algumas perguntas comuns recebem uma resposta em cerca de um segundo, com base nas tarefas e reuniões que já estão no relógio, sem uma chamada de IA:

- "O que tem na minha lista?": quantas tarefas estão em **Para você** e as três primeiras.
- "O que vem agora?": a primeira tarefa em **Para você**.
- "Tem algo urgente?": tarefas que vencem hoje ou estão atrasadas.
- "Qual é minha próxima reunião?": a próxima reunião nas 24 horas seguintes e o horário.
- "Adicione … à minha lista" ou "Me lembre de …": adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no idioma dele. Toque em uma tarefa na resposta para abri-la ou em **Conversa** para continuar. Qualquer outra pergunta inicia **Conversa** na hora, então faça a pergunta novamente ali. As mesmas perguntas feitas em **Adicionar tarefa** recebem uma resposta, em vez de virar uma tarefa.

## Converse ao vivo pelo relógio

Toque em **Conversa** na tela principal ou no bloco **Conversa**, ou faça outra pergunta ao assistente mantendo o botão pressionado, para iniciar a conversa completa na barra lateral. Ela percorre **Para você** tarefa por tarefa, lê e altera rascunhos, adia tarefas, marca como feitas, adiciona tarefas, busca pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita comandos como "faça" e "relate um bug". Veja [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera até você tocar em **Conversa**.

Abra qualquer tarefa no relógio e toque em **Conversa** para falar apenas sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos, com uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, quando conectados, fones Bluetooth, e é transmitido pelo celular Android pareado. Fale para interromper. O microfone do relógio fica ligado apenas durante **Ao vivo** e quando não está silenciado; o áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada, e dizer tchau encerra a conversa.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Bcc, assunto, arquivos e texto), só um "sim" claro envia, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais aguardam a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no relógio

Adicione a complicação **Tarefas** ao mostrador para ver quantas tarefas estão em **Para você**: é o mesmo número que aparece em **Para você** no app. Toque nela para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das três primeiras tarefas, e o app do relógio lista tudo que está em **Para você**, na mesma ordem do app. As solicitações da sua Fleet e as tarefas que ultrapassam as primeiras 100 ficam no celular; no fim da lista, o relógio mostra quantas são.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e a data de vencimento ("Vence amanhã", "Vence qui."), depois toque em **Conversa**, **Marcar como feito** ou **Adiar**. Não há um botão Enviar direto no relógio; o envio só acontece pela leitura e confirmação em Conversa ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos regulares. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo com o app fechado. Se você abrir o app do relógio, o bloco ou a complicação e as tarefas estiverem desatualizadas, o relógio pede novas tarefas ao celular.

## Gravar notas de reuniões

Toque em **Gravar reunião** no relógio (ou no bloco **Conversa**). A tela lembra você de avisar às pessoas na reunião que a gravação está ativa. A gravação só começa quando você toca em **Começar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. A gravação pode durar até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como em [entrada por voz](voice-input.md), associa a gravação à reunião do calendário que ocorrer ao mesmo tempo (somente se houver exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver nenhuma reunião ao mesmo tempo, as notas são salvas como suas.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da sua gravação das 14:02** (ou **Notas de** mais o nome da reunião) contém o resumo completo; toque em **Ler notas** para abri-lo. Uma próxima etapa que ninguém mais assumiu fica para você.

O áudio é excluído do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros, além do provedor de IA configurado na sua Machine.

## Ouvir o dia todo

É um experimento, desativado até você ativá-lo por conta própria com `"wear_listen_all_day": true` no `config.json` da sua Machine. Ele não é oferecido em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio ouve, **Ouvindo o dia todo** aparece no início da tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Um toque pausa a escuta e desliga o microfone. **Parar de ouvir** encerra a escuta.

O relógio mantém apenas a voz: sons com o tom de alguém falando. Cada trecho de fala, que termina após um minuto de silêncio ou ao chegar a 10 minutos, é enviado à sua Machine. Um trecho gravado durante uma reunião do calendário é incluído nas notas dessa reunião.

O restante é mantido discretamente como conversas: trechos separados por alguns minutos ou menos são reunidos em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória, como suas outras fontes, mas não criam uma tarefa de "Notas da sua gravação". Só um follow-up de verdade vira tarefa, como algo que você prometeu fazer ou que alguém pediu, com a conversa como origem.

Silêncio, ruídos como farfalhar, passos ou trânsito e sons curtos nunca saem do relógio. O áudio de cada trecho é excluído do relógio e do celular assim que sua Machine o recebe.

Após uma atualização do app, uma reinicialização do relógio ou uma interrupção para liberar memória, o Android não permite que o app ligue o microfone novamente por conta própria. Nesse caso, o mostrador e as notificações exibem **A escuta foi interrompida após uma atualização** (ou após uma reinicialização). Toque uma vez para começar a ouvir novamente. Se você pausou ou encerrou a escuta, ela continua assim e nada é exibido.

O microfone fica ligado o dia todo, o que consome bateria. Em **Parar de ouvir**, o relógio mostra o nível da bateria no início da escuta, o nível atual e o consumo por hora após 15 minutos. Quando você para, o relógio mantém a última medição. Avise às pessoas ao redor quando a escuta estiver ativada.

## Quando o celular não estiver por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A **Conversa** ao vivo precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feito**, **Adiar** e trechos de reuniões gravadas ficam na fila, em segurança, no relógio e são enviadas automaticamente quando o celular se reconecta. Se sua Machine não puder ser acessada, as ações continuam na fila e o relógio tenta novamente.

Uma gravação aguardando envio nunca é excluída automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo que estiver aguardando pertence à Machine em que o celular estava conectado quando você criou o conteúdo. Se o celular estiver conectado a outra Machine, o relógio descarta o conteúdo e avisa você, em vez de enviá-lo para lá.

---
title: App para relógio Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas instantâneas, converse com a The Machine, grave notas de reuniões e ouça o dia todo (um experimento) no relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 122c7cb2dd8ed9dc
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou superior). Ele usa o login já existente no seu celular Android pareado, sem precisar parear ou fazer login no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale a The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale a The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app. Até as primeiras chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** no mostrador.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito: o relógio começa a ouvir na hora e, quando você parar de falar, sua Machine adiciona o que você disse como tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pedirá acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e vai para sua Machine quando o celular voltar.

## Respostas instantâneas

Defina a The Machine como app de assistente digital ao manter o botão pressionado no relógio. Depois, mantenha o botão pressionado e faça uma pergunta. Algumas perguntas comuns recebem resposta em cerca de um segundo, com base nas tarefas e reuniões já disponíveis no relógio, sem precisar chamar a IA:

- “O que tenho na minha lista?”: quantas tarefas estão em **Para você** e as três primeiras.
- “O que vem agora?”: a primeira tarefa em **Para você**.
- “Tem algo urgente?”: tarefas vencendo hoje ou atrasadas.
- “Qual é minha próxima reunião?”: a próxima reunião nas próximas 24 horas e o horário.
- “Adicione … à minha lista” ou “Me lembre de …”: adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no idioma dele. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** na hora. Faça a pergunta de novo por lá. As mesmas perguntas feitas em **Adicionar tarefa** recebem uma resposta, em vez de virarem uma tarefa.

## Converse ao vivo pelo relógio

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente mantendo o botão pressionado, para iniciar a conversa completa na barra lateral. Ela percorre **Para você** tarefa por tarefa, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita comandos como “faça isso” e “relate um bug”. Consulte [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre a The Machine, a conversa espera você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar somente sobre ela (por até 10 minutos; a conversa na barra lateral pode durar até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. A transmissão passa pelo celular Android pareado. Fale por cima para interromper. O microfone do relógio só fica ligado enquanto a conversa está **Ao vivo** e sem o áudio silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela desligada. Dizer tchau encerra a conversa.

Se a conexão com o celular cair por um instante, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece a opção **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só um “sim” claro envia, a contagem regressiva de **Desfazer** aparece na tela do relógio e pode ser acompanhada por voz, e rascunhos longos demais ficam aguardando você usar a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como lidos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no relógio

Adicione a complicação **Tarefas** ao mostrador para ver quantas tarefas estão em **Para você**: o número é o mesmo que aparece em **Para você** no app. Toque nela para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das três primeiras tarefas, e o app do relógio lista todas as tarefas de **Para você** na mesma ordem do app. As perguntas sobre seu Fleet e as tarefas que passam das primeiras 100 ficam no celular. No fim da lista, aparece quantas tarefas ficaram de fora.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e o prazo (“Vence amanhã”, “Vence qui.”). Depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão **Enviar** no relógio. O envio só acontece depois que a conversa lê o conteúdo e você confirma, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos programados. O celular envia tarefas atualizadas quando sua Machine envia uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo com o app fechado. Se você abrir o app, o bloco ou a complicação quando as tarefas tiverem mais tempo que isso, o relógio pedirá novas tarefas ao celular.

## Gravar notas de reuniões

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar às pessoas da reunião que a gravação está ativa. A gravação só começa quando você toca em **Começar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido para o celular em trechos de 30 segundos. Sua Machine transcreve o áudio como em [entrada por voz](voice-input.md), associa a transcrição à reunião da agenda que coincidir com o horário (somente quando houver exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver uma reunião coincidente, as notas são salvas como suas.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguida do nome da reunião) contém o resumo completo, e **Ler notas** abre as notas. Uma próxima etapa que ninguém mais assumiu fica atribuída a você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Este é um experimento, desativado por padrão. Para ativá-lo, use `"wear_listen_all_day": true` na sua Machine em `config.json`. Ele não está disponível em nenhum outro lugar. Depois disso, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto ouve, o relógio mostra **Ouvindo o dia todo** no topo da tela principal, com um ponto vermelho, e um ícone de atividade no mostrador. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a gravação.

O relógio mantém apenas vozes: sons com o tom de alguém falando, que varia como a voz de uma pessoa. Cada trecho de fala, que termina após um minuto de silêncio ou ao chegar a 10 minutos, é enviado para sua Machine. Um trecho gravado durante uma reunião da agenda é incluído nas notas dela.

Os outros trechos são mantidos discretamente como conversas: trechos separados por poucos minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória, como as outras fontes, mas não geram uma tarefa chamada “Notas da sua gravação”. Só uma ação de follow-up se torna uma tarefa, como algo que você prometeu fazer ou que alguém pediu, com a conversa como fonte.

Silêncio, ruídos como farfalhar, passos ou trânsito, sons constantes como os de um ventilador ou geladeira e sons curtos nunca saem do relógio. O mesmo vale para trechos com pouca fala. O áudio de cada trecho é apagado do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, de reiniciar o relógio ou de o relógio encerrar o app para liberar memória, o Android não permite que o app ligue o microfone novamente por conta própria. Nesse caso, o mostrador e as notificações exibem **A gravação parou após uma atualização** (ou após uma reinicialização). Toque uma vez para voltar a ouvir. Se você pausou ou parou a gravação, ela continua assim e nada é exibido.

Manter o microfone ativo consome bateria. Por isso, quando está tudo quieto, o relógio só capta meio segundo de áudio a cada 2,5 segundos, mantendo o microfone desligado entre as gravações. Assim que detecta algo que pode ser uma voz, o microfone fica ligado até o trecho de fala terminar. Por isso, em geral, cerca de um segundo do começo de uma conversa não é captado. Às vezes, alguns segundos podem não ser captados. De qualquer forma, trechos curtos nunca são mantidos.

O microfone também desliga automaticamente quando o relógio não está no pulso, está no modo hora de dormir ou no modo cinema. A tela principal mostra **Fora do pulso: microfone desligado** ou **Modo hora de dormir: microfone desligado**, e a gravação recomeça automaticamente quando o relógio volta ao pulso. Nem todos os relógios avisam os apps quando são retirados do pulso.

Para reduzir o custo de envio, o relógio compacta o áudio para cerca de um décimo do tamanho original (com o app do celular atualizado) e o envia em lotes a cada poucos minutos, em vez de a cada 30 segundos. Enquanto o relógio carrega, o envio é feito na hora. Por isso, as notas podem demorar alguns minutos para chegar.

Em **Parar de ouvir**, o relógio mostra o consumo de bateria por hora depois de 15 minutos. Depois, mostra o nível da bateria quando a gravação começou e o nível atual. O tempo no carregador não é contado. A contagem recomeça quando você tira o relógio do carregador. Depois que você parar, o último valor continua sendo exibido. Avise às pessoas por perto quando a gravação estiver ativa.

## Quando o celular estiver longe

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A conversa **Conversar** ao vivo precisa do celular e não começa até a conexão ser restabelecida. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e os trechos de reuniões gravadas ficam na fila do relógio, em segurança, e são enviados automaticamente quando o celular se reconecta. Se sua Machine não estiver disponível, eles continuam na fila e tentam de novo.

Uma gravação aguardando envio nunca é apagada automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver aguardando pertence à Machine em que o celular estava conectado quando você criou o conteúdo. Se o celular estiver conectado a outra Machine, o relógio descarta o conteúdo e avisa você, em vez de enviá-lo para a outra Machine.

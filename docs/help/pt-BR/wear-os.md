---
title: App para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com a The Machine, grave notas de reuniões e ouça o dia todo (um experimento) pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 492895e17cb5d218
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login já existente no seu celular Android pareado, sem precisar parear ou fazer login no relógio.

O relógio nunca armazena o endereço, os cookies nem as credenciais da sua Machine. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com a sua Machine.

## Configurar

1. Instale The Machine no celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app. Até chegarem as primeiras, o relógio mostra **Atualizando…**.
4. Opcional: adicione o bloco **Adicionar uma tarefa**, o bloco **Conversar**, o bloco **Tarefas** e a complicação **Tarefas** ao mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar uma tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito: o relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona o que você disse como tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título da tarefa. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e vai para a sua Machine quando o celular voltar.

## Respostas na hora

Defina The Machine como o app de assistente digital do relógio para pressionar e segurar o botão, pressione e segure e faça uma pergunta. Algumas perguntas comuns recebem resposta em cerca de um segundo, com base nas tarefas e reuniões que já estão no relógio, sem chamar a IA:

- “O que está na minha lista?”: quantas tarefas estão em **Para você** e as três primeiras.
- “O que vem a seguir?”: a primeira tarefa em **Para você**.
- “Tem algo urgente?”: tarefas que vencem hoje ou estão atrasadas.
- “Qual é minha próxima reunião?”: a próxima reunião nas 24 horas seguintes e o horário.
- “Adicione … à minha lista” ou “Lembre-me de …”: adiciona uma tarefa, como **Adicionar uma tarefa**.

O relógio reconhece essas perguntas no próprio idioma. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** na hora. Faça a pergunta novamente por lá. Se você fizer uma dessas perguntas em **Adicionar uma tarefa**, receberá a resposta em vez de criar uma tarefa.

## Converse ao vivo pelo relógio

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente pressionando e segurando o botão, para iniciar a conversa completa da barra lateral. Ela percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra conversas anteriores e entende comandos como “faça isso” e “relate um bug”. Veja [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar apenas sobre ela (por até 10 minutos; a conversa da barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. Ele é transmitido pelo celular Android pareado. Fale por cima para interromper. O microfone do relógio só fica ligado durante **Ao vivo** e sem o áudio mudo. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada. Diga adeus para encerrá-la.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só é enviado após um “sim” claro, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais aguardam você usar a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como lidos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no relógio

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. É o mesmo número que aparece em **Para você** no app. Toque para abrir o app no relógio. O bloco **Tarefas** mostra os três primeiros títulos, e o app do relógio lista todos os itens de **Para você** na ordem do app. As tarefas do seu Fleet e as que passarem das 100 primeiras ficam no celular. No fim da lista, aparece quantas tarefas ficaram de fora.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e a data de vencimento (“Vence amanhã”, “Vence qui.”). Depois, toque em **Conversar**, **Marcar como feito** ou **Adiar**. Não há um botão **Enviar** direto no relógio. O envio só acontece depois da leitura e da confirmação pela conversa, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos regulares. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo com o app fechado. Se você abrir o app, o bloco ou a complicação do relógio e as tarefas tiverem mais de 15 minutos, o relógio pede atualizações ao celular.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar às pessoas da reunião que a gravação está ativa. A gravação só começa quando você toca em **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O relógio ficou sem bateria, reiniciou ou atualizou no meio da gravação? As notas serão geradas com o que foi gravado até então, com até meio minuto de atraso, assim que o relógio estiver ligado novamente e perto do celular. Abra The Machine no relógio para enviar a gravação na hora.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve como em [Entrada por voz](voice-input.md), associa a gravação à reunião da agenda que coincidir com ela e cria notas da reunião e tarefas de follow-up. Se houver várias reuniões ao mesmo tempo, uma com outras pessoas tem prioridade sobre uma reunião individual. Reuniões com um link do Zoom, Meet ou Teams têm prioridade sobre as que não têm link. Se não houver uma reunião claramente correspondente, as notas são salvas como pessoais.

Quando as notas estiverem prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguido do nome da reunião) contém o resumo completo. Toque em **Ler notas** para abri-las. Uma próxima etapa que ninguém mais assumiu fica para você.

O áudio é excluído do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros fora do provedor de IA configurado na sua Machine.

## Ouvir o dia todo

É um experimento desativado por padrão, que você pode ativar usando `"wear_listen_all_day": true` nas `config.json` da sua Machine. Ele não aparece em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto estiver ouvindo, **Ouvindo o dia todo** aparece no topo da tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a escuta.

O relógio mantém apenas a voz: sons com o tom de alguém falando e que variam como uma voz. Cada trecho de fala, que termina após um minuto de silêncio ou ao chegar a 10 minutos, é enviado à sua Machine. Se acontecer durante uma reunião da agenda, ele é incluído nas notas da reunião.

Os outros trechos são salvos discretamente como conversas: trechos separados por poucos minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória como as outras fontes, mas não criam uma tarefa “Notas da gravação”. Só um follow-up de verdade vira tarefa, como algo que você prometeu ou que alguém pediu, com a conversa como fonte.

Silêncio, ruídos como folhas amassando, passos ou trânsito, zumbidos contínuos como os de um ventilador ou geladeira e sons curtos nunca saem do relógio. O mesmo vale para trechos com pouca voz e músicas com poucas pausas, como muitas músicas pop. Conversas na TV ou com música baixa ao fundo são mantidas. Conversas por cima de música quase tão alta podem não ser. O áudio de cada trecho é excluído do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, de uma reinicialização do relógio ou de uma interrupção para liberar memória, o Android não deixa o app ligar o microfone novamente sozinho. Nesse caso, o mostrador e as notificações exibem **A escuta parou após uma atualização** (ou após uma reinicialização). Toque uma vez para retomar a escuta. Se você pausou ou parou a escuta, ela continua assim e nenhuma mensagem é exibida.

Manter o microfone ligado consome bateria. Por isso, enquanto está tudo quieto, o relógio só monitora o ambiente: escuta por meio segundo a cada 5 segundos e fica com o microfone desligado e em repouso no intervalo. Assim que detecta algo que pode ser uma voz, mantém o microfone ligado até o fim daquele trecho. Por isso, geralmente os primeiros 2 ou 3 segundos de uma conversa não são capturados. Às vezes, podem ser até cerca de 5 segundos. De qualquer forma, comentários curtos nunca seriam mantidos.

O microfone também desliga automaticamente quando o relógio não está no seu pulso, está no modo hora de dormir ou no modo cinema. A tela principal mostra **Fora do pulso: microfone desligado** ou **Hora de dormir: microfone desligado**. A escuta recomeça automaticamente quando você coloca o relógio no pulso. Nem todos os relógios avisam os apps quando são retirados.

Para reduzir o custo do envio, o relógio comprime o áudio para cerca de um décimo do tamanho original (com o app do celular atualizado) e o envia em lotes a cada poucos minutos, em vez de a cada 30 segundos. Se o relógio estiver carregando, envia na hora. Por isso, as notas podem demorar alguns minutos para chegar.

Um segundo experimento, `"listen_richer_notes": true`, melhora as notas. Um trecho só é associado a uma reunião da qual você vai participar. Ele nunca é associado a uma reunião que você recusou, à reunião de um colega em um calendário compartilhado da qual você não participa ou a um bloco de concentração. Se a reunião tiver uma transcrição própria, do Google Meet, Zoom ou outro app de reunião, as notas serão criadas com base nela quando a reunião terminar.

Com esse recurso ativado, uma conversa fora de uma reunião recebe um título curto que descreve o assunto, em vez de “Conversa”.

Um terceiro experimento, `"listen_voice_labels": true`, identifica quem disse o quê. Sua Machine identifica as pessoas que estão falando: suas falas aparecem como “Você” e as outras como “Pessoa 2”, “Pessoa 3” e assim por diante. Nas notas, cada promessa é atribuída a quem a fez. Se os convidados da reunião ou um nome dito em voz alta deixarem claro quem está falando, as notas usam o nome.

Sua Machine aprende como é a sua voz apenas com sua própria entrada por voz. Primeiro, use esse recurso por cerca de um minuto no total. O que ela aprende fica na sua Machine. Use **Configurações**, **Geral**, **Sua voz**, **Excluir** para apagar esses dados. As outras pessoas são identificadas apenas durante o processamento de um trecho. Essa informação nunca é salva, e nenhum áudio sai da sua Machine para isso. Às vezes, os rótulos podem estar errados, principalmente em comentários curtos.

Em **Parar de ouvir**, o relógio mostra o consumo de bateria por hora depois de 15 minutos. Em seguida, mostra o nível da bateria no início da escuta e o nível atual. O tempo no carregador não conta. A medição recomeça quando você tira o relógio do carregador. Depois que você para a escuta, a última medição continua aparecendo. Avise as pessoas ao seu redor quando o recurso estiver ligado.

## Quando o celular não estiver por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A conversa **Conversar** ao vivo precisa do celular e só começa quando a conexão é restabelecida. Ações como **Adicionar uma tarefa**, **Marcar como feito** e **Adiar**, além dos trechos gravados de reuniões, ficam na fila privada do relógio e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, os itens continuam na fila e o relógio tenta novamente.

Uma gravação que está aguardando envio nunca é excluída automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo que está na fila pertence à Machine em que seu celular estava conectado quando você criou o item. Se o celular estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para ela.

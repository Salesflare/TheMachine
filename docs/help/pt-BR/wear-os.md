---
title: App para Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com The Machine, grave notas de reuniões e ouça o dia todo (um experimento) no relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8d6665e21140dd3c
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele funciona usando o login existente do seu celular Android pareado, sem precisar parear nem fazer login separadamente no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app do celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app no celular. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, a complicação de mostrador **Tarefas** e o bloco **The Machine** (a pequena Machine, mais abaixo).

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem seu próprio bloco. Toque nele e diga o que precisa ser feito: o relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona a tarefa, como **Nova tarefa** faz no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, o relógio guarda a tarefa e a envia para sua Machine quando o celular voltar.

## Respostas na hora

Configure The Machine como o app de assistente digital do relógio para pressionar e segurar o botão, pressione e segure e faça uma pergunta. Algumas perguntas comuns recebem uma resposta em cerca de um segundo, usando as tarefas e reuniões que já estão no relógio, sem chamar a IA:

- "O que tem na minha lista?": quantas tarefas estão em **Para você** e as três primeiras.
- "O que vem a seguir?": a primeira tarefa em **Para você**.
- "Tem algo urgente?": tarefas que vencem hoje ou estão atrasadas.
- "Quando é minha próxima reunião?": a próxima reunião nas 24 horas seguintes e o horário.
- "Adicione … à minha lista" ou "Me lembre de …": adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no idioma dele. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** na hora, então faça a pergunta novamente por lá. As mesmas perguntas feitas em **Adicionar tarefa** recebem uma resposta em vez de virar uma tarefa.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente que abre ao pressionar e segurar o botão, para iniciar a conversa completa na barra lateral. Ela percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, pesquisa pessoas, projetos, reuniões e promessas, lembra de conversas anteriores e aceita pedidos como "faça isso" e "relate um bug". Veja [Conversar ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera até você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar apenas sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos, com uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. Ele é transmitido pelo celular Android pareado. Você pode interromper a conversa falando. O microfone do relógio fica ligado somente quando está **Ao vivo** e sem áudio mudo, e o áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada. Dizer tchau encerra a conversa.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece a opção **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só é enviado depois de um sim claro, **Desfazer** mostra uma contagem regressiva na tela e por voz, e rascunhos longos demais ficam aguardando na tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador para ver quantas tarefas estão em **Para você**: o número é o mesmo que **Para você** mostra no app. Toque para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das três primeiras tarefas, e o app do relógio lista tudo que está em **Para você**, na mesma ordem do app. Perguntas da sua Fleet e tarefas que ultrapassem as primeiras 100 ficam no celular. No fim da lista, você vê quantas são.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e a data de vencimento ("Vence amanhã", "Vence qui."), depois toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão direto para enviar no relógio. O envio acontece somente pela leitura e confirmação em Conversar ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos regulares. O celular envia tarefas atualizadas quando sua Machine envia uma atualização, depois de uma ação e a cada 15 minutos enquanto o relógio está pareado, mesmo que o app do celular esteja fechado. Ao abrir o app, o bloco ou a complicação de tarefas no relógio, se os dados tiverem mais de 15 minutos, o celular busca tarefas atualizadas.

## A pequena Machine

Adicione o bloco **The Machine** para ver o robô da sua Machine no pulso. O rosto de LED mostra como estão as coisas: tranquilo, com a contagem do que precisa da sua atenção; de vez em quando, pensando enquanto trabalha em uma tarefa **Fazer**; feliz quando tudo está feito; e dormindo quando o celular está desconectado ou ainda não respondeu. Toque nele para abrir o app no relógio.

Se ela adormecer porque o celular não respondeu, tentará novamente sozinha e despertará quando o celular responder. Você não precisa abrir o app.

Nos outros mostradores, nossa complicação se chama **Tarefas**. Ela mostra quantas coisas precisam da sua atenção e funciona em qualquer mostrador.

### Mostrador da The Machine

No Wear OS 6, o app do relógio inclui seu próprio mostrador. Ele aparece na lista de mostradores quando o app é instalado, mas o mostrador atual nunca muda sem você escolher. Para usar o novo mostrador, toque em **Usar mostrador da The Machine** na parte inferior do app do relógio ou toque e segure o mostrador atual e escolha **The Machine**. O Wear OS pergunta uma vez se o app pode mudar o mostrador. Se você disser que não, escolha o mostrador na lista.

O botão só aparece enquanto o mostrador ainda não estiver em uso.

O mostrador exibe a hora e a data, a pequena Machine no centro com um indicador do que precisa da sua atenção e o nível da bateria na parte inferior. The Machine faz parte do mostrador, não é uma complicação que você possa trocar. Toque nela para abrir o app no relógio. Ela comemora quando tudo está feito e depois descansa para economizar bateria.

Quando algo precisar da sua atenção, ela se mexe sempre que você olha para o relógio: acena, lê, se espreguiça ou faz malabarismo. Na próxima vez que você olhar, ela continua de onde parou. De manhã, toma café; tarde da noite, boceja; e, no fim de semana, ouve música ou rega uma planta.

Enquanto sua Machine trabalha em uma tarefa **Fazer**, de vez em quando ela aparece trabalhando: digitando, pensando ou lendo o jornal. A contagem continua aparecendo. Ela para quando o trabalho termina ou depois de 10 minutos, se a execução demorar mais.

Você escolhe o que aparece nos dois anéis laterais. No início, eles mostram o clima (ou os passos, quando não há informações do clima) e a frequência cardíaca. Toque e segure o mostrador e toque em **Personalizar** para alterá-los. Toque em um anel para abrir o app correspondente. O anel da frequência cardíaca abre o app de frequência cardíaca do relógio.

Na tela sempre ativa, o mostrador fica cinza e escuro: sem brilho, cor ou movimento. A pequena Machine mantém o mesmo estado: tranquila com sua contagem, comemorando ou dormindo. A hora, a bateria, os anéis e a contagem de tarefas continuam atualizados.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar às pessoas na reunião que a gravação está ativada. A gravação só começa quando você toca em **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

A bateria do relógio acabou, ele reiniciou ou foi atualizado durante a gravação? As notas serão criadas a partir do que foi gravado até então, incluindo até o último meio minuto, quando o relógio estiver ligado novamente e perto do celular. Abra The Machine no relógio para enviar a gravação na hora.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine faz a transcrição como em [entrada por voz](voice-input.md), associa a gravação à reunião da agenda que coincidir com ela e cria notas da reunião e tarefas de follow-up. Se várias reuniões coincidirem, uma reunião com outras pessoas tem prioridade sobre uma reunião individual. Uma reunião com link do Zoom, Meet ou Teams tem prioridade sobre uma sem link. Se não houver uma reunião claramente correspondente, as notas são salvas como pessoais.

Quando as notas estiverem prontas, seu celular e relógio mostrarão **Notas prontas**. Uma tarefa chamada **Notas da gravação das 14:02** ou **Notas de**, seguida do nome da reunião, terá o resumo completo. Toque em **Ler notas** para abrir as notas. Uma próxima etapa que ninguém mais assumiu fica com você.

O áudio é excluído do relógio e do celular assim que sua Machine confirma o recebimento de cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Este é um experimento, desativado por padrão. Para ativá-lo, use `"wear_listen_all_day": true` nas `config.json` da sua Machine. Ele não é oferecido em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio estiver ouvindo, **Ouvindo o dia todo** aparece no topo da tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a gravação.

O relógio só guarda vozes: sons com o tom de alguém falando, que varia como o tom de uma voz. Cada trecho de fala, encerrado depois de um minuto de silêncio ou após 10 minutos, é enviado à sua Machine. Se o trecho ocorrer durante uma reunião da agenda, ele é incluído nas notas da reunião.

O restante é guardado discretamente como conversas: trechos separados por alguns minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória, como suas outras fontes, mas não criam uma tarefa chamada "Notas da sua gravação". Só algo que realmente exija follow-up vira uma tarefa, como algo que você prometeu ou que alguém pediu, com a conversa como fonte.

Silêncio, ruídos como algo farfalhando, passos ou trânsito, um zumbido constante como o de um ventilador ou geladeira e sons curtos nunca saem do relógio. Um trecho com pouca fala também não é enviado, nem músicas com poucas pausas, como muitas músicas pop. Conversas na TV ou com música baixa ao fundo são mantidas. Conversas sobre música quase tão alta quanto a voz podem não ser. O áudio de cada trecho é excluído do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, uma reinicialização do relógio ou quando o relógio interrompe o app para liberar memória, o Android não permite que o app ligue o microfone novamente sozinho. Nesse caso, o mostrador e as notificações avisam **A escuta parou após uma atualização** ou **A escuta parou após uma reinicialização**. Toque uma vez para voltar a ouvir. Se você pausou ou parou a escuta, ela continua assim e nenhuma mensagem é exibida.

Manter o microfone aberto consome bateria. Por isso, enquanto está silencioso, o relógio só verifica o áudio: ouve por meio segundo a cada 5 segundos, com o microfone desligado e o relógio em repouso nos intervalos. Assim que detecta algo que pode ser uma voz, o microfone permanece ligado até o trecho de fala terminar. Por isso, os primeiros 2 ou 3 segundos de uma conversa geralmente não são capturados. Às vezes, podem faltar até cerca de 5 segundos. Comentários curtos nunca seriam guardados de qualquer maneira.

O microfone também desliga sozinho quando o relógio não está no pulso, no modo hora de dormir ou no modo cinema. A tela principal mostra **Fora do pulso: microfone desligado** ou **Hora de dormir: microfone desligado**, e a escuta recomeça automaticamente quando o relógio volta ao pulso. Nem todo relógio informa aos apps quando é retirado do pulso.

Para reduzir o custo do envio, o relógio comprime o áudio para cerca de um décimo do tamanho original, se o app do celular estiver atualizado, e o envia em lotes a cada poucos minutos, em vez de a cada 30 segundos. Se o relógio estiver carregando, o envio é feito na hora. Por isso, as notas demoram alguns minutos para chegar.

Um segundo experimento, ativado por `"listen_richer_notes": true`, deixa as notas mais completas. Um trecho só é associado a uma reunião da qual você participará. Ele nunca é associado a uma reunião que você recusou, à reunião de um colega em uma agenda compartilhada da qual você não participa nem a um bloco de concentração. Se a reunião tiver sua própria transcrição, do Google Meet, Zoom ou outro app de reuniões, as notas serão criadas a partir dela, quando a reunião terminar.

Com esse recurso ativado, uma conversa fora de uma reunião recebe um título curto que descreve o assunto, em vez de "Conversa".

Um terceiro experimento, `"listen_voice_labels": true`, identifica quem disse o quê. Sua Machine distingue as pessoas que estão falando: suas falas aparecem como "Você" e as outras como "Pessoa 2", "Pessoa 3" e assim por diante. Nas notas, cada promessa é atribuída a quem a fez. Quando os convidados da reunião ou um nome dito em voz alta deixam claro quem é a pessoa, as notas usam o nome.

O recurso aprende como é a sua voz apenas com suas próprias gravações de voz. Use-o por cerca de um minuto no total para começar. O que ele aprende fica na sua Machine, e **Configurações**, **Geral**, **Sua voz**, **Excluir** apaga essas informações. As outras vozes só são mantidas durante o processamento de cada trecho e nunca são salvas. Nenhum áudio sai da sua Machine para isso. Às vezes, os rótulos podem estar errados, principalmente em comentários curtos.

Em **Parar de ouvir**, o relógio mostra o consumo por hora depois de 15 minutos. Em seguida, mostra o nível da bateria quando a escuta começou e o nível atual. O tempo no carregador não conta: a leitura recomeça quando o relógio é retirado do carregador. Depois que você para a escuta, a última leitura continua aparecendo. Avise às pessoas ao seu redor quando o recurso estiver ativado.

## Quando o celular não estiver por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A conversa ao vivo com **Conversar** precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e trechos gravados de reuniões ficam em uma fila privada no relógio e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, os itens ficam na fila e novas tentativas são feitas.

Uma gravação aguardando envio nunca é excluída automaticamente. Em **Gravar reunião**, ela aparece com as opções **Enviar agora** e **Descartar**.

Tudo que estiver aguardando pertence à Machine em que seu celular estava conectado quando você criou o item. Se agora o celular estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para lá.

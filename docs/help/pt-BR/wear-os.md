---
title: App da The Machine para Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com a The Machine, grave notas de reuniões e ouça o dia todo (um experimento) em um relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: b275977e07c3c42d
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login já configurado no seu celular Android pareado, sem precisar parear ou fazer login separadamente no relógio.

O relógio nunca armazena o endereço, os cookies ou as credenciais da sua Machine. Todas as solicitações vão do relógio para o app do celular pela Wearable Data Layer do Google, e o celular se comunica com a sua Machine.

## Configurar

1. Instale o app da The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam pelo celular sem que você precise abrir o app. Até as primeiras chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar uma tarefa**, **Conversa**, **Tarefas**, a complicação **Tarefas** para o mostrador e o bloco **The Machine** (a pequena Machine, abaixo).

## Adicionar uma tarefa por voz

**Adicionar uma tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito: o relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona o que foi dito como tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, o relógio guarda a tarefa e a envia para sua Machine quando o celular voltar.

## Respostas na hora

Defina The Machine como o app de assistente digital do relógio ao manter o botão pressionado. Depois, mantenha o botão pressionado e faça uma pergunta. Algumas perguntas comuns recebem uma resposta em cerca de um segundo, usando as tarefas e reuniões que já estão no relógio, sem uma chamada de IA:

- “O que tem na minha lista?”: quantas tarefas estão em **Para você** e as três primeiras.
- “O que vem agora?”: a primeira tarefa em **Para você**.
- “Tem algo urgente?”: tarefas que vencem hoje ou estão atrasadas.
- “Qual é minha próxima reunião?”: a próxima reunião nas 24 horas seguintes e o horário.
- “Adicione … à minha lista” ou “Me lembre de …”: adiciona uma tarefa, assim como **Adicionar uma tarefa**.

O relógio reconhece essas perguntas no idioma dele. Toque em uma tarefa na resposta para abri-la ou em **Conversa** para continuar. Qualquer outra pergunta inicia **Conversa** na hora. Faça a pergunta de novo por lá. As mesmas perguntas feitas em **Adicionar uma tarefa** recebem uma resposta, em vez de virarem tarefas.

## Converse ao vivo no pulso

Toque em **Conversa** na tela principal ou no bloco **Conversa**, ou faça outra pergunta ao assistente mantendo o botão pressionado, para iniciar a conversa completa na barra lateral. Ela percorre **Para você** tarefa por tarefa, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, busca pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita pedidos como “faça isso” e “avise sobre um bug”. Veja [Conversar ao vivo](talk-live.md#on-your-watch).

Quando outro app abre a The Machine, a conversa espera você tocar em **Conversa**.

Abra qualquer tarefa no relógio e toque em **Conversa** para falar apenas sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, quando disponíveis, fones Bluetooth conectados. A transmissão passa pelo celular Android pareado. Fale por cima para interromper. O microfone do relógio só fica ligado quando **Ao vivo** está ativo e o áudio não está silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela desligada, e dizer tchau encerra a conversa.

Se a conexão com o celular cair por um instante, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Bcc, assunto, arquivos e texto), só um “sim” claro envia, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais ficam aguardando até você usar a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como lidos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador para ver quantas tarefas estão em **Para você**: o número é o mesmo que aparece em **Para você** no app. Toque nele para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das três primeiras tarefas, e o app do relógio lista tudo que está em **Para você**, na mesma ordem do app. As solicitações do seu Fleet e as tarefas que passam das 100 primeiras ficam no celular. No fim da lista, aparece a quantidade delas.

Toque em uma tarefa para ler o título, o resumo de uma linha e a data de vencimento (“Vence amanhã”, “Vence qui.”). Depois, toque em **Conversa**, **Marcar como feita** ou **Adiar**. Não há um botão Enviar direto no relógio. O envio só acontece pela leitura e confirmação da conversa, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos programados. O celular envia tarefas atualizadas quando sua Machine envia uma atualização, depois de uma ação e a cada 15 minutos enquanto há um relógio pareado, mesmo com o app do celular fechado. Se as tarefas estiverem desatualizadas há mais tempo, abrir o app do relógio, o bloco ou a complicação solicita novas tarefas ao celular.

## A pequena Machine

Adicione o bloco **The Machine** para ver o robô da sua Machine no pulso. O rosto de LED mostra como estão as coisas: tranquilo, com a quantidade de itens que precisam de você; de vez em quando, pensando enquanto trabalha em uma tarefa **Fazer**; feliz quando tudo está feito; e dormindo enquanto você está desconectado no celular ou ele ainda não respondeu. Toque nele para abrir o app no relógio.

Se ela dormir porque o celular não respondeu, tenta de novo automaticamente e acorda quando o celular responder. Você não precisa abrir o app.

Nos outros mostradores, nossa complicação é **Tarefas**: ela mostra quantos itens precisam de você e funciona em qualquer mostrador.

### O mostrador da The Machine

No Wear OS 6, o app do relógio inclui um mostrador próprio. Ele aparece na lista de mostradores quando o app é instalado, mas o mostrador atual não muda até você escolher outro. Para usar esse mostrador, toque em **Usar o mostrador da The Machine** na parte inferior do app do relógio ou mantenha o dedo pressionado no mostrador e escolha **The Machine**. O Wear OS pergunta uma vez se o app pode mudar o mostrador. Se você disser não, escolha o mostrador na lista.

O botão só aparece se o mostrador ainda não for o seu.

O mostrador exibe a hora e a data, a pequena Machine no centro com um indicador do que precisa de você e a bateria na parte inferior. A Machine faz parte do mostrador, não é uma complicação que você possa trocar. Toque nela para abrir o app no relógio. Quando tudo estiver feito, ela comemora e depois descansa para economizar bateria.

Enquanto algo precisar de você, cada vez que olhar para o relógio, verá a Machine fazendo algo diferente por cerca de três segundos: acenando, olhando em volta, se espreguiçando ou lendo. De manhã, ela toma café. No fim da noite, boceja. No fim de semana, escuta música ou rega uma planta. Quando restam uma ou duas tarefas, ela balança de um lado para o outro. De vez em quando, aparece uma surpresa.

Enquanto sua Machine trabalha em uma tarefa **Fazer**, cerca de uma em cada três ou quatro vezes que você olhar para o relógio, ela estará trabalhando: digitando, pensando ou lendo o jornal. A quantidade de tarefas não muda. Ela para quando o trabalho termina ou depois de 10 minutos, se demorar mais que isso.

Você escolhe o que aparece nos dois anéis laterais: eles começam mostrando a previsão do tempo (ou os passos, se não houver previsão) e a frequência cardíaca. Mantenha o dedo pressionado no mostrador e toque em **Personalizar** para mudar os anéis. Toque em um anel para abrir o app correspondente. O anel de frequência cardíaca abre o app de frequência cardíaca do relógio.

Com a tela sempre ativa, o mostrador fica cinza e escuro: sem brilho, cor ou movimento. A pequena Machine mantém o humor do momento: fica parada em uma das poses, com a quantidade de tarefas, comemorando ou dormindo. A hora, a bateria, os anéis e a quantidade de tarefas continuam atualizados.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversa**. A tela mostra um lembrete para avisar às pessoas na reunião que a gravação está ativa. A gravação só começa quando você toca em **Começar a gravar**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O relógio ficou sem bateria, reiniciou ou foi atualizado no meio da gravação? As notas incluem o que foi gravado até então, com até meio minuto de margem, assim que o relógio estiver ligado novamente e perto do celular. Abra a The Machine no relógio para enviar as notas na hora.

O áudio é transmitido para o celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), encontra a reunião do calendário que coincide com a gravação e cria notas da reunião e tarefas de follow-up. Se houver várias reuniões ao mesmo tempo, uma reunião com outras pessoas tem prioridade sobre uma reunião individual. Uma reunião com link do Zoom, Meet ou Teams tem prioridade sobre uma sem link. Se não houver uma reunião claramente correspondente, as notas são salvas como suas.

Quando as notas ficam prontas, seu celular e relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguida do nome da reunião) contém o resumo completo, e **Ler notas** abre as notas. Qualquer próximo passo que ninguém mais tenha assumido fica com você.

O áudio é excluído do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouvir o dia todo

É um experimento, desativado até você ativá-lo com `"wear_listen_all_day": true` nas `config.json` da sua Machine. Ele não é oferecido em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio escuta, **Ouvindo o dia todo** aparece primeiro na tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Um toque pausa a escuta e desliga o microfone. **Parar de ouvir** encerra a escuta.

O relógio guarda apenas vozes: sons com o tom de alguém falando, que muda como o tom de uma voz. Cada trecho de fala, que termina após um minuto de silêncio ou ao chegar a 10 minutos, é enviado para sua Machine. Um trecho gravado durante uma reunião do calendário é incluído nas notas dela.

Os outros trechos são guardados em silêncio como conversas. Trechos separados por poucos minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória, como as outras fontes, mas não criam uma tarefa “Notas da sua gravação”. Só um follow-up de verdade vira tarefa, como algo que você prometeu ou que alguém pediu que fizesse, com a conversa como fonte.

Silêncio, ruídos como passos, trânsito ou algo farfalhando, um zumbido constante como o de um ventilador ou geladeira e sons curtos nunca saem do relógio. Um trecho com pouca voz também não é enviado, nem música com poucas pausas, como muitas músicas pop. Conversas que vêm da TV ou acontecem com música baixa ao fundo são guardadas. Já uma conversa por cima de música quase tão alta pode não ser. O áudio de cada trecho é excluído do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, uma reinicialização do relógio ou quando o relógio interrompe a escuta para economizar memória, o Android não permite que o app ligue o microfone sozinho. Nesse caso, o mostrador e as notificações mostram **Escuta interrompida após uma atualização** (ou após uma reinicialização). Toque uma vez para começar a ouvir de novo. Se você pausou ou parou a escuta, ela continua assim e nenhuma mensagem aparece.

Manter o microfone ligado consome bateria. Por isso, enquanto há silêncio, o relógio só faz amostragens: escuta por meio segundo a cada 5 segundos, com o microfone desligado e o relógio em repouso entre uma amostragem e outra. Assim que ouve algo que possa ser uma voz, mantém o microfone ligado até o fim daquele trecho de fala. Por isso, geralmente os primeiros 2 ou 3 segundos de uma conversa não são captados. Às vezes, podem faltar até cerca de 5 segundos. De qualquer forma, trechos curtos nunca seriam guardados.

O microfone também desliga sozinho quando o relógio não está no pulso, está no modo hora de dormir ou no modo teatro. A tela principal mostra **Fora do pulso: microfone desligado** ou **Modo hora de dormir: microfone desligado**, e a escuta é retomada automaticamente quando o relógio volta ao pulso. Nem todos os relógios informam aos apps quando são tirados do pulso.

Para reduzir o custo de envio, o relógio comprime o áudio para cerca de um décimo do tamanho original (com o app do celular atualizado) e o envia em lotes a cada poucos minutos, em vez de a cada 30 segundos. Enquanto o relógio carrega, o envio é imediato. Por isso, as notas podem levar alguns minutos para chegar.

Um segundo experimento, `"listen_richer_notes": true`, deixa as notas mais completas. Um trecho só é associado a uma reunião da qual você vai participar. Nunca a uma reunião que você recusou, à reunião de um colega em um calendário compartilhado da qual você não participa ou a um bloco de foco. Se essa reunião tiver uma transcrição própria, do Google Meet, Zoom ou outro app de reuniões, as notas serão feitas com base nela quando a reunião terminar.

Com o experimento ativado, uma conversa fora de uma reunião ganha um título curto que indica o assunto, em vez de “Conversa”.

Um terceiro experimento, `"listen_voice_labels": true`, identifica quem disse o quê. Sua Machine distingue as pessoas que estão falando: suas falas aparecem como “Você”, e as outras, como “Pessoa 2”, “Pessoa 3” e assim por diante. Nas notas, cada promessa fica associada a quem a fez. Quando os convidados da reunião ou um nome dito em voz alta deixam claro quem é a pessoa, as notas usam o nome dela.

Sua Machine aprende como é a sua voz apenas com a entrada por voz. Primeiro, use esse recurso por cerca de um minuto no total. O que ela aprende fica na sua Machine. Em **Configurações**, **Geral**, **Sua voz**, **Excluir**, você pode apagar o que foi aprendido. As outras vozes são mantidas apenas durante o processamento de um trecho, nunca são salvas e nenhum áudio sai da sua Machine para isso. Às vezes, os rótulos podem estar errados, principalmente em falas curtas.

Em **Parar de ouvir**, o relógio mostra o consumo de bateria por hora depois de 15 minutos. Em seguida, mostra o nível da bateria quando a escuta começou e o nível atual. O tempo no carregador não conta: a medição recomeça quando você tira o relógio do carregador. Depois que você para a escuta, a última medição continua aparecendo. Avise às pessoas ao seu redor quando a escuta estiver ativa.

## Quando o celular estiver longe

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A **Conversa** ao vivo precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar uma tarefa**, **Marcar como feita**, **Adiar** e trechos de reuniões gravados ficam na fila do relógio, em segurança, e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, eles continuam na fila e o relógio tenta novamente.

Uma gravação que está aguardando envio nunca é excluída automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo que estiver aguardando pertence à Machine em que o celular estava conectado quando você fez a gravação ou criou a tarefa. Se o celular agora estiver conectado a outra Machine, o relógio descarta o conteúdo e avisa você, em vez de enviá-lo para ela.

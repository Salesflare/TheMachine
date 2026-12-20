---
title: App para relógio Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas instantâneas, converse com a The Machine, grave notas de reunião e ouça o dia todo (um experimento) no relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7fb0544723333982
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login já existente no seu celular Android pareado, sem precisar parear ou fazer login separadamente no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Cada solicitação vai do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale a The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale a The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app nele. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Pressione-o e diga o que precisa ser feito: o relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona o que você disse como tarefa, assim como **Nova tarefa** faz no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, pressione **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e vai para sua Machine quando o celular voltar.

## Respostas instantâneas

Configure a The Machine como app de assistente digital do relógio para pressionar e segurar. Depois, pressione e segure e faça uma pergunta. Algumas perguntas comuns recebem uma resposta em cerca de um segundo, usando as tarefas e reuniões que já estão no relógio, sem chamar a IA:

- "O que tem na minha lista?": quantas tarefas estão em **Para você** e as três primeiras.
- "O que vem a seguir?": a primeira tarefa em **Para você**.
- "Tem algo urgente?": tarefas que vencem hoje ou estão atrasadas.
- "Qual é minha próxima reunião?": a próxima reunião nas 24 horas seguintes e o horário.
- "Adicione … à minha lista" ou "Me lembre de …": adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no idioma dele. Toque em uma tarefa na resposta para abri-la ou toque em **Conversar** para continuar. Qualquer outra pergunta que você fizer inicia **Conversar** na hora. Faça a pergunta novamente por lá. As mesmas perguntas feitas em **Adicionar tarefa** recebem uma resposta, em vez de virarem uma tarefa.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente que aparece ao pressionar e segurar, para iniciar a conversa completa na barra lateral. Ela percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita comandos como "faça isso" e "relatar um bug". Consulte [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre a The Machine, a conversa aguarda você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar apenas sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, quando disponíveis, fones Bluetooth conectados. Ele é transmitido pelo celular Android pareado. Fale por cima para interromper. O microfone do relógio só fica ligado enquanto **Ao vivo** estiver ativo e o áudio não estiver no mudo. O áudio nunca é armazenado. Uma atividade contínua mantém a conversa ativa com a tela apagada, e dizer tchau encerra a conversa.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só um "sim" claro envia, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais aguardam a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque nele para abrir o app no relógio. O bloco **Tarefas** mostra os três primeiros títulos, e o app do relógio lista todos os itens de **Para você**, na mesma ordem do app. Perguntas sobre seu Fleet e tarefas que não estejam entre as primeiras 100 ficam no celular. No fim da lista, aparece quantas tarefas ficaram de fora.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e o prazo ("Vence amanhã", "Vence qui."). Depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão **Enviar** direto no relógio. O envio só acontece depois que a conversa lê o conteúdo e você confirma, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações com um temporizador. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo que o app no celular esteja fechado. Se as tarefas no app do relógio, no bloco ou na complicação forem mais antigas do que isso, ao abrir esses itens o relógio pede tarefas atualizadas ao celular.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar às pessoas na reunião que a gravação está ativa. A gravação só começa quando você pressiona **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar**, e um indicador de atividade contínua no mostrador. A gravação pode durar até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido para o celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada de voz](voice-input.md), identifica a reunião da agenda que coincide com a gravação (somente quando houver exatamente uma) e cria notas de reunião e tarefas de follow-up. Se nenhuma reunião coincidir com a gravação, as notas são salvas como suas.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da sua gravação das 14:02** (ou **Notas de** seguido do nome da reunião) contém o resumo completo. Toque em **Ler notas** para abri-las. Uma próxima etapa que ninguém mais assumiu fica para você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA que você configurou para sua Machine.

## Ouça o dia todo

Este recurso experimental fica desativado, a menos que você o ative com `"wear_listen_all_day": true` nas configurações da sua Machine, `config.json`. Ele não está disponível em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio ouve, **Ouvindo o dia todo** aparece primeiro na tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade contínua. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra o recurso.

O relógio guarda apenas vozes: sons com o tom de alguém falando, que varia como o tom de uma voz. Cada trecho de fala, encerrado após um minuto de silêncio ou ao chegar a 10 minutos, é enviado à sua Machine. Se o trecho ocorrer durante uma reunião da agenda, ele é incluído nas notas da reunião.

Os outros trechos são guardados discretamente como conversas: trechos separados por alguns minutos ou menos são reunidos em uma conversa, com uma transcrição e um conjunto de notas. Eles aparecem na busca, no seu Graph e na memória, como as outras fontes, mas não criam uma tarefa chamada "Notas da sua gravação". Só um follow-up real vira uma tarefa, por exemplo, algo que você prometeu fazer ou que alguém pediu, com a conversa como fonte.

Silêncio, ruídos como algo farfalhando, passos ou trânsito, zumbidos contínuos como os de um ventilador ou geladeira e sons curtos nunca saem do relógio. O mesmo vale para um trecho com pouca voz. O áudio de cada trecho é apagado do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, de reiniciar o relógio ou de o relógio parar o app para liberar memória, o Android não permite que o app ligue o microfone novamente por conta própria. Nesse caso, o mostrador e as notificações mostram **O recurso parou de ouvir após uma atualização** (ou após uma reinicialização). Toque uma vez para começar a ouvir de novo. Se você pausou ou parou o recurso, ele continua assim e nada é exibido.

O microfone fica ligado o dia todo, o que consome bateria. Para reduzir o consumo, o relógio comprime o áudio para cerca de um décimo do tamanho original (com o app do celular atualizado) e o envia em lotes a cada poucos minutos, em vez de a cada 30 segundos. Enquanto o relógio carrega, o envio é imediato. Por isso, as notas chegam alguns minutos depois.

Em **Parar de ouvir**, o relógio mostra o nível da bateria quando começou a ouvir, o nível atual e o consumo por hora depois de 15 minutos. Depois que você para, a última leitura continua sendo exibida. Avise às pessoas ao seu redor quando o recurso estiver ligado.

## Quando o celular não estiver por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A conversa ao vivo em **Conversar** precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e trechos de reuniões gravadas ficam na fila do relógio, sem serem compartilhados, e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, eles continuam na fila e o relógio tenta novamente.

Uma gravação aguardando envio nunca é apagada automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo o que está aguardando envio pertence à Machine em que seu celular estava conectado quando você criou o item. Se o celular estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para lá.

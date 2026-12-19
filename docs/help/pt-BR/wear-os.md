---
title: App para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com The Machine, grave notas de reuniões e ouça o dia todo (um experimento) pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7f95bd471b2115b1
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou superior). Ele usa o acesso já configurado no seu celular Android pareado. Não é preciso parear nem fazer login no relógio.

O relógio nunca guarda o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app do celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configure

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente pelo celular, sem precisar abrir o app no celular. Até as primeiras chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicione uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito. O relógio começa a ouvir na hora. Quando você parar de falar, sua Machine adiciona o que você disse como tarefa, como acontece com **Nova tarefa** no app. **Adicionada** mostra o título da tarefa. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e é enviada para sua Machine quando o celular voltar.

## Respostas na hora

Defina The Machine como o app de assistente digital do relógio e mantenha o botão pressionado para fazer uma pergunta. Algumas perguntas comuns recebem resposta em cerca de um segundo, usando as tarefas e reuniões que já estão no relógio, sem chamar a IA:

- "O que tem na minha lista?": quantas tarefas estão em **Para você** e as três primeiras.
- "O que vem a seguir?": a primeira tarefa em **Para você**.
- "Tem algo urgente?": tarefas que vencem hoje ou estão atrasadas.
- "Qual é minha próxima reunião?": a próxima reunião nas 24 horas seguintes e o horário dela.
- "Adicione … à minha lista" ou "Lembre-me de …": adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no próprio idioma. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** imediatamente. Faça a pergunta novamente por lá. As mesmas perguntas feitas em **Adicionar tarefa** recebem uma resposta, em vez de virarem uma tarefa.

## Converse ao vivo pelo relógio

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente mantendo o botão pressionado, para iniciar uma conversa completa pela barra lateral. Ela percorre **Para você** tarefa por tarefa, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, busca pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita comandos como "faça isso" e "relate um erro". Veja [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera até você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar somente sobre ela (por até 10 minutos; a conversa pela barra lateral dura até 30 minutos, com uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones de ouvido Bluetooth. Ele é transmitido pelo celular Android pareado. Interrompa falando por cima. O microfone do relógio só fica ligado enquanto **Ao vivo** estiver ativo e o som não estiver silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada, e dizer "tchau" encerra a conversa.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e iniciar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Bcc, assunto, arquivos e texto), só um "sim" claro confirma o envio, **Desfazer** mostra uma contagem regressiva na tela e por voz, e rascunhos longos demais aguardam até você usar a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no relógio

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque nele para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das três primeiras tarefas, e o app do relógio lista tudo que está em **Para você**, na mesma ordem do app. Solicitações do seu Fleet e tarefas que passam das primeiras 100 ficam no celular. No fim da lista, o relógio informa quantas são.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e o prazo ("Vence amanhã", "Vence qui."). Depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão de envio direto no relógio. O envio acontece somente depois da leitura e confirmação em Conversar, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos fixos. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto há um relógio pareado, mesmo com o app do celular fechado. Se você abrir o app, o bloco ou a complicação do relógio e as tarefas tiverem mais de 15 minutos, o relógio pede atualizações ao celular.

## Grave notas de reuniões

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar às pessoas na reunião que a gravação está ativa. A gravação só começa quando você toca em **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião do calendário que coincidir com ela (somente se houver exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver nenhuma reunião coincidente, as notas são salvas como pessoais.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**, e uma tarefa chamada **Notas da sua gravação das 14:02** (ou **Notas de** seguida do nome da reunião) abre as notas. Uma próxima etapa que ninguém mais assumiu fica atribuída a você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouça o dia todo

Este recurso experimental fica desativado por padrão. Para ativá-lo, use `"wear_listen_all_day": true` nas `config.json` da sua Machine. Ele não é oferecido em nenhum outro lugar. Depois disso, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio ouve, **Ouvindo o dia todo** aparece no topo da tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra o recurso.

O relógio mantém somente a voz. Cada trecho de fala, que termina após um minuto de silêncio ou ao chegar a 10 minutos, é enviado à sua Machine como uma gravação de reunião. Um trecho gravado durante uma reunião do calendário é incluído nas notas dela. Os demais geram notas e tarefas próprias. Sons curtos e períodos de silêncio nunca saem do relógio, e o áudio de cada trecho é apagado do relógio e do celular assim que sua Machine o recebe.

O microfone fica ligado o dia todo, o que consome bateria. Abaixo de **Parar de ouvir**, o relógio mostra o nível da bateria quando a gravação começou, o nível atual e o consumo por hora depois de 15 minutos. Depois que você para, a última leitura continua sendo exibida. Avise às pessoas ao redor quando o recurso estiver ativo.

## Quando o celular não está por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A **Conversa** ao vivo precisa do celular e não começa até a conexão ser restabelecida. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e os trechos gravados de reuniões ficam na fila, em segurança, no relógio. Eles são enviados automaticamente quando o celular se reconecta. Se sua Machine estiver inacessível, as ações continuam na fila e novas tentativas são feitas.

Uma gravação que está aguardando envio nunca é apagada automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo que está na fila pertence à Machine em que o celular estava conectado quando você criou o item. Se o celular estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para lá.

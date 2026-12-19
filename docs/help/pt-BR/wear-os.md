---
title: App para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas instantâneas, converse com The Machine, gerencie suas tarefas e grave notas de reuniões no relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 7228394e3f878ea0
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou mais recente). Ele usa a sessão já iniciada no seu celular Android pareado. Não é preciso parear nem fazer login no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com a sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app no celular. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Pressione o botão e diga o que precisa ser feito. O relógio começa a ouvir na hora e, quando você parar de falar, sua Machine adiciona o que você disse como tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título da tarefa. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, pressione **Teclado**. Na primeira vez, o relógio pedirá acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e vai para sua Machine quando o celular voltar.

## Respostas instantâneas

Defina The Machine como app de assistente digital do relógio. Mantenha o botão pressionado e faça uma pergunta. Algumas perguntas comuns recebem resposta em cerca de um segundo, com base nas tarefas e reuniões que já estão no relógio, sem uma chamada de IA:

- “O que está na minha lista?”: quantas tarefas estão em **Para você** e as três primeiras.
- “O que vem a seguir?”: a primeira tarefa em **Para você**.
- “Tem algo urgente?”: tarefas que vencem hoje ou estão atrasadas.
- “Qual é minha próxima reunião?”: a próxima reunião nas próximas 24 horas e o horário dela.
- “Adicione … à minha lista” ou “Me lembre de …”: adiciona uma tarefa, assim como **Adicionar tarefa**.

O relógio reconhece essas perguntas no idioma dele. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** na hora, então faça a pergunta novamente nessa conversa. Se você fizer essas mesmas perguntas em **Adicionar tarefa**, receberá a resposta em vez de criar uma tarefa.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente mantendo o botão pressionado, para iniciar a conversa completa na barra lateral. Ela passa por **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra de conversas anteriores e entende comandos como “fazer” e “relatar um problema”. Consulte [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera até você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar apenas sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones Bluetooth. Ele é transmitido pelo celular Android pareado. Fale por cima para interromper. O microfone do relógio só fica ligado enquanto **Ao vivo** estiver ativo e o microfone não estiver silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada. Dizer tchau encerra a conversa.

Se a conexão com o celular cair por um instante, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

Ao enviar por voz, sua Machine segue as mesmas regras: o rascunho inteiro é lido em voz alta (destinatários, Cc, Bcc, assunto, arquivos e texto), só um “sim” claro envia, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais aguardam até que você use a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como lidos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque nele para abrir o app no relógio. O bloco **Tarefas** mostra os três primeiros títulos, e o app do relógio lista todos os itens de **Para você** na mesma ordem do app. As tarefas do seu Fleet e as que passarem das primeiras 100 ficam no celular. No fim da lista, o relógio mostra quantas são.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e o prazo (“Vence amanhã”, “Vence qui.”). Depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão **Enviar** direto no relógio. Para enviar, use a leitura e a confirmação em Conversar ou o celular ou computador.

Para economizar bateria, o relógio nunca verifica se há atualizações em intervalos fixos. O celular envia tarefas atualizadas quando sua Machine envia uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo que o app no celular esteja fechado. Se você abrir o app, o bloco ou a complicação e as tarefas tiverem mais de 15 minutos, o relógio pedirá novas tarefas ao celular.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar as pessoas na reunião que a gravação está ligada. A gravação só começa quando você pressiona **Começar a gravar**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador no mostrador. A gravação pode durar até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião do calendário que coincide com ela (somente se houver exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver nenhuma reunião coincidente, as notas são salvas como pessoais.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**, e uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguida do nome da reunião) abre as notas. Uma próxima etapa que ninguém mais assumir fica com você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma o recebimento de cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Quando o celular não está por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. **Conversar** ao vivo precisa do celular e não inicia até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e trechos de reuniões gravadas ficam na fila, com segurança, no relógio e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, eles continuam na fila e o relógio tenta novamente.

Uma gravação que está aguardando envio nunca é apagada automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo o que está na fila pertence à Machine em que o celular estava conectado quando você criou o item. Se o celular agora estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para a outra Machine.

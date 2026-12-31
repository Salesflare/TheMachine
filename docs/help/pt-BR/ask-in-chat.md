---
title: Pergunte à The Machine no Slack e no Telegram
area: connections
summary: Pergunte sobre suas mensagens, reuniões e pessoas ou delegue tarefas pelo chat do Slack ou do Telegram.
code: machine/bot/run.py, machine/owner_tools.py, machine/app/telegram_chat.py
translated: 0478c5f8f9055e20
---
## O que você pode perguntar

Escreva como se estivesse falando com uma assistente que conhece suas mensagens, reuniões, notas e pessoas:

- "O que está na minha lista?" informa quantas tarefas estão em **Para você** e mostra as cinco mais importantes.
- "O que minha irmã me pediu da última vez?" ou "Quem é Kim?" recebe uma resposta com base nas suas próprias mensagens.
- "Crie uma tarefa com isso", "adie até sexta-feira" ou "marque a segunda como feita" são ações realizadas na hora.
- "Escreva para Sam que sexta-feira está ótimo" vira uma tarefa, e a The Machine começa a trabalhar nela. O rascunho aparece no chat.

Ela se lembra das últimas mensagens, então você pode simplesmente continuar: “e quando é isso?” Pergunte “como você sabe?” e ela explica em que se baseou para responder, como um e-mail de dezembro ou algo que você contou ao ChatGPT.

## Onde escrever

No Slack, escreva diretamente para a The Machine ou mencione a assistente em um canal. Enquanto só vocês dois escrevem em uma conversa, não é preciso mencioná-la de novo. Ela está disponível para algumas equipes enquanto está em fase de testes: [Slack](slack.md#the-machine-in-slack) explica como adicioná-la.

No Telegram, escreva para [o bot da The Machine ou o da sua própria Machine](telegram.md#ask-it-anything). Ela responde apenas com base na sua Machine, e só você recebe a resposta.

## Quem lê a resposta

Em um canal do Slack, a resposta aparece onde você fez a pergunta, com base em tudo a que você tem acesso, e todos no canal podem lê-la. Acrescente "me responda em particular" para receber a resposta em uma mensagem direta.

Cada pessoa recebe respostas apenas da própria Machine. Os administradores do Slack da sua empresa talvez possam exportar mensagens diretas.

## O que ela faz sem perguntar

Ela responde e altera suas tarefas quando você pede. Nada é enviado a ninguém sem sua autorização: ela mostra o rascunho completo primeiro, e você aprova cada envio.

## Como parar

No Slack, pressione **Parar** abaixo de **Pode deixar**, ou abra a tarefa no app e pare por lá. No Telegram, envie /new para começar de novo.

Para remover o bot de um espaço de trabalho do Slack, o proprietário ou um administrador do Fleet deve removê-lo nas Configurações do Fleet, na página da sua conta. No Telegram, consulte [Remover o bot](telegram.md#remove-it).

## Bom saber

- Se uma resposta demorar, a The Machine avisa que ainda está procurando. Se sua Machine reiniciar, a resposta chega depois.
- Anexe uma imagem, PDF, digitalização, arquivo do Office ou de texto à mensagem, e ela também lê o conteúdo. Em tabelas longas, ela analisa todas as linhas e faz as somas para você. No Slack, isso só funciona se o espaço de trabalho permitir que o bot leia arquivos. Caso contrário, se sua própria conta do Slack estiver conectada, ela sugere criar uma tarefa com um link para sua mensagem.
- Se o resultado for longo, ela mostra o início e um link para a tarefa com o restante.

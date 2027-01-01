---
title: Fazer e o que é enviado
area: cards
summary: Fazer prepara o trabalho. Nada é enviado, pago ou alterado até você aprovar essa etapa.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: f0e9ce0406ead846
---
## O que Fazer faz

**Fazer** pede à sua Machine que prepare a tarefa: escreva um rascunho de resposta, pesquise informações ou preencha um formulário. Ela usa suas próprias contas e o próprio navegador, como você faria.

Em uma tarefa de compra, **Fazer** pode [encontrar produtos com o Shop](shop.md). Você escolhe um item e depois confere e paga na finalização da compra.

O botão diz o que ela vai escrever: **Escrever resposta** para responder a um e-mail ou mensagem de chat, **Escrever e-mail** ou **Escrever mensagem** para uma nova mensagem e **Escrever** para um documento. Para qualquer outra coisa, como uma reserva, um pagamento ou um formulário, o botão diz **Fazer**. Em todos os casos, ela só prepara: você confere antes de qualquer coisa ser enviada.

O trabalho no navegador é rápido: um modelo veloz pesquisa, clica, lê páginas e preenche formulários, e sua Machine confere o resultado. Esse modelo nunca digita uma senha ou um código e para antes de clicar em algo que envie, pague ou exclua.

Para acrescentar algo enquanto ela trabalha, escreva no chat da tarefa. Ela vai levar isso em conta (veja [Chat da tarefa](card-chat.md#add-something-while-it-works)).

Enquanto trabalha no navegador, a tarefa e o chat dela mostram a página ao vivo, inclusive entre etapas, até que o trabalho seja concluído ali. Clique na imagem para abrir o navegador. Na tarefa, ela abre maior, com **Parar**: um toque encerra a execução na hora.

No navegador, você e sua Machine se alternam: enquanto você clica ou digita, ela espera. Ela continua cerca de 10 segundos depois que você para ou quando fecha a visualização. Se ela pedir que você clique no lugar onde quer digitar, faça isso primeiro.

Antes de fazer um follow-up ou passar algo adiante, ela verifica se há respostas mais recentes, inclusive de um colega. Se o assunto já tiver sido resolvido, a tarefa avisa. Quando ela altera um documento ou uma página, a tarefa inclui um link para ele.

Quando uma tarefa difícil dá certo em um site ou fluxo de trabalho, sua Machine guarda as etapas como uma habilidade, sem dados de ninguém. Tarefas futuras nesse site recebem essas etapas como orientação, nunca como permissão: enviar ou pagar ainda depende de você. Elas aparecem em **Aprendizado > Habilidades** como **Aprendido em uma tarefa**.

Se as etapas de uma habilidade dessas não funcionarem em três tarefas seguidas, sua Machine a desativa até que uma tarefa futura mostre o que funciona agora ou você a ative novamente.

## Nada é enviado sem sua aprovação

- Uma resposta volta como rascunho. **Revisar e enviar** abre o texto para edição. Ele só é enviado quando você clica em **Enviar agora** (ou pressiona Ctrl+Enter, ⌘Enter em um Mac).
- O botão mostra **Enviando…** enquanto salva as alterações e inicia o envio. Se o salvamento falhar, o botão volta a aparecer e a janela explica o motivo.
- Se houver dois ou mais e-mails em uma tarefa, um único botão no chat dela permite revisar todos. Cada e-mail aparece por vez com **Próximo**, e a última etapa envia todos. Cada um só aparece como enviado depois que for de fato enviado.
- Um e-mail aparece como será exibido, com negrito, listas e links. Uma mensagem do Slack ou de chat aparece como texto simples.
- Use **Pedir mudanças** na mesma janela: diga o que quer mudar e sua Machine refaz o rascunho.
- Uma resposta responde ao e-mail mais recente da conversa, e a origem da tarefa abre esse e-mail.
- Uma etapa que confirma uma ação, como enviar, pagar ou reservar, aguarda sua confirmação ou que você peça isso no chat. Confirmar uma etapa não libera as outras: a tarefa só é encerrada quando todas as etapas forem concluídas. Se a mensagem também pediu outra coisa ou se estiverem esperando uma resposta sua, a tarefa continua aberta com essa resposta pronta para enviar.
- A tarefa e o chat dela mostram o que uma etapa desse tipo vai enviar antes de você tocar nela. Um convite de calendário mostra o título, o horário, os convidados e se um link para a reunião será adicionado.
- **Já feito**, acima de uma etapa, leva a outra tarefa que já fez a mesma coisa: pagou o mesmo número de fatura, fez a mesma reserva ou adicionou o mesmo evento, problema, comentário ou documento. **Tentativa feita…, resultado desconhecido** significa que uma tentativa anterior não foi confirmada: sua Machine verifica antes de tentar novamente. Uma quantia, um beneficiário ou uma descrição parecida, por si só, nunca faz isso aparecer. Isso também nunca aparece em uma tarefa recorrente. Você ainda pode confirmar.
- Os calendários conectados são levados em conta quando ela procura um horário: ela lê suas reuniões dos dias em questão antes de sugerir horários. Quando uma mensagem menciona um dia, como "sexta-feira às 11h" ou "na semana que vem", ela já começa sabendo o que está na sua agenda nesse período.
- No chat de uma tarefa, um rascunho nunca é enviado na mesma mensagem em que foi escrito.
- Até você aprovar, a tarefa fica em **Para você** como **Preparada**, e a lista avisa uma vez que nada será enviado até você aprovar. **Preparada** significa que há um rascunho ou resultado pronto para aprovação. Se o trabalho terminar sem um resultado porque precisa de você, por exemplo, para tomar uma decisão, informar um dado que falta, entrar em uma conta ou fazer uma escolha, a tarefa mostra **Precisa de você** e explica o que falta. O mesmo vale quando ela apenas responde ou explica algo ("Respondido. Nada feito ainda."), com **Fazer** em destaque. Isso também vale para a notificação da tarefa e o resumo da manhã. Ela só informa que um rascunho foi enviado depois que ele tiver sido enviado.
- Um rascunho que ainda não pode ser usado, como uma proposta sem o preço, também mostra **Precisa de você**: a pergunta aparece na descrição e **Responder** leva até ela. O rascunho continua na tarefa, com **Enviar** em **⋯** ou **Copiar rascunho** acima dos botões. Preencha o que falta e ele voltará a ficar **Preparada**.
- Uma resposta provisória que só promete o trabalho ("Vou enviar o orçamento") mostra **Precisa de você**: "Resposta provisória pronta. Ainda falta: enviar o orçamento." **Enviar** continua em primeiro lugar, e a tarefa permanece aberta depois do envio.
- Um rascunho que pode ser enviado como está continua **Preparada**. Se ainda houver algo que possa melhorar, a descrição avisa: "O rascunho está pronto. Uma pergunta: …".
- Um rascunho longo mostra as primeiras 3 linhas. **Mostrar mais** ou tocar no texto abre o restante. **Revisar e enviar** sempre mostra o texto completo.

Quando duas abordagens funcionam, **Outra abordagem**, abaixo do rascunho, permite ler a segunda. **Usar este rascunho** substitui o primeiro rascunho. Depois, você pode revisá-lo, editá-lo ou enviá-lo como de costume. A maioria dos rascunhos tem só uma abordagem.

Às vezes, **Pedir mudanças** sugere algumas edições abaixo do campo. Toque em uma para solicitá-la na hora, como se tivesse digitado e salvado o pedido. Para pedir outra coisa, escreva sua própria instrução. Nenhuma das opções envia a mensagem.

Ela pode enviar um e-mail, uma mensagem direta no Slack ou uma mensagem pelo WhatsApp, Telegram, LinkedIn ou X, dependendo da origem. O artigo de cada conexão explica o que ela pode enviar.

## Editar um e-mail

- Use os botões acima do texto ou `Ctrl B` para negrito, `Ctrl I` para itálico e `Ctrl K` para um link (`⌘` em um Mac). Também há botões para listas com marcadores e numeradas.
- Um link precisa começar com https://. O texto colado é inserido sem formatação, cores ou imagens.
- A formatação que não puder ser mantida no e-mail é removida primeiro, e a mensagem mostra como será enviada. Pressione **Enviar agora** novamente para enviá-la.
- O e-mail é enviado exatamente como aparece, com uma cópia em texto simples para apps de e-mail que não exibem formatação.

## Quando não é possível

- "Não é possível enviar daqui." significa que você precisa copiar o rascunho com **Copiar rascunho** e enviá-lo por conta própria.
- Um rascunho para uma página da Web, como um formulário ou uma publicação, mostra **Fazer**: sua Machine preenche a página no navegador e a envia depois que você toca no botão.
- Se **Precisa de você** aparecer sem nada que possa ser enviado, aberto ou lido, toque em **Responder**: diga o que falta e ela continua. Se a etapa só puder ser feita por você, como um pagamento no seu banco, toque em **Marcar como feita**.
- **Precisa da sua ajuda** significa que há uma pergunta: toque em **Responder**. **Travada** significa que ela parou sem fazer uma pergunta; a tarefa explica o motivo.
- Se houver mais de uma pergunta, cada uma terá suas próprias opções ou um campo curto, às vezes preenchido com a resposta anterior. **Responder** envia todas as respostas juntas.
- Se alguém pediu informações ou arquivos, ela prepara uma resposta com o que encontrou e pede apenas o que falta.
- Se estiver faltando algo que só você tem, ela pede isso e prepara apenas o que pode ser enviado sem essa informação, como uma resposta confirmando uma data. Ela não prepara uma resposta que só diga que a informação será enviada depois.
- **Tentar de novo** executa a tarefa mais uma vez. **Pedir mudanças** solicita outra coisa. Em uma tarefa travada, **Tentar de novo** aparece em destaque, e **Detalhes** mostra o que ela tentou fazer.
- **Isso está demorando mais que o normal. Tentando mais uma vez.** significa que a primeira tentativa esgotou o tempo. A segunda continua a partir do que a primeira encontrou. Se ela também não terminar, a tarefa avisa e aguarda você.
- Se a tarefa travar porque a execução falhou, sua Machine tenta executá-la mais uma vez por conta própria depois de atualizar.
- Ela tenta novamente uma execução que falhou no máximo duas vezes por conta própria. Depois disso, aguarda algo novo, como uma mensagem nova ou uma mensagem sua no chat da tarefa, ou que você toque em **Tentar de novo**.
- Se o serviço de IA estiver sobrecarregado ou parar de responder por um instante, a tarefa avisa e continua usando uma alternativa funcional que você configurou. Se não houver uma alternativa, ela tenta novamente em alguns segundos e, depois, em intervalos maiores por até seis horas, sem usar as tentativas habituais. Se ainda assim não conseguir continuar, toque em **Tentar de novo**.
- Enquanto prepara a tarefa, sua Machine informa em uma linha simples o que está fazendo, como “Lendo o e-mail”, “Lendo o PDF”, “Pensando” ou “Escrevendo o rascunho”. O robô ao lado faz o mesmo: lê, digita ou pensa. Quando precisa de algo de você, ele fica ao lado da pergunta com um ponto de exclamação. Quando algo dá errado, ele parece arrependido ao lado do motivo. Se o dispositivo pedir menos movimento, o robô fica parado. As etapas detalhadas ficam no chat da tarefa.
- Enquanto ela escreve uma mensagem, você vê o rascunho surgir na tarefa e no chat dela. Os botões para enviá-lo aparecem depois que ela o confere e salva. O texto final pode ser um pouco diferente do que você viu.
- Uma tarefa marcada como **Preparando…** começa em alguns segundos. Se precisar esperar, ela explica o motivo e dá uma previsão aproximada, como "Começa depois da tarefa atual".
- Sua Machine mantém prontas em **Para você** as tarefas elegíveis prioritárias, conforme o uso permite. Quando você abre o painel, ela prepara mais rascunhos na ordem da lista. Os rascunhos aguardam enquanto você usa **Fazer** ou pede algo no chat de uma tarefa. Nada é enviado sem sua aprovação.
- **Fazer** tem prioridade sobre os rascunhos preparados em segundo plano. Se você atingir o limite de uso do seu plano de IA, **Fazer** avisa e começa quando o limite for redefinido ou assim que outra IA puder assumir. Toque em **Fazer** em uma tarefa ou escreva no chat dela, e sua Machine tenta novamente na hora, no máximo uma vez por minuto.
- Um site pede que você entre na conta: toque em **Entrar** ou em **Abrir o navegador** e entre por lá. Depois, ela continua por conta própria. Se não continuar, toque em **Continuar**: sua Machine primeiro verifica o navegador novamente e, se o site ainda mostrar a tela de entrada, ela avisa em vez de começar de novo.
- Um código enviado para o seu celular ou uma permissão ausente pode interromper a tarefa. A tarefa informa o que precisa e mostra **Continuar** ou **Tentar de novo**. Se uma fonte não estiver conectada, como o Slack, **Conectar ao Slack** aparece na tarefa, e ela continua por conta própria assim que o Slack estiver conectado.

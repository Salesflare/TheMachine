---
title: Fazer, e o que é enviado
area: cards
summary: Fazer prepara o trabalho. Nada é enviado, pago ou alterado até você aprovar essa etapa.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 1ac3e7b90b2d774d
---
## O que Fazer faz

**Fazer** pede para sua Machine preparar a tarefa: escrever um rascunho de resposta, pesquisar ou preencher um formulário. Ela usa suas próprias contas e o próprio navegador, como você faria.

Em uma tarefa de compra, **Fazer** pode [encontrar produtos com o Shop](shop.md). Você escolhe um item e depois confere e paga no caixa.

O botão diz o que ela vai escrever: **Escrever resposta** para responder a um e-mail ou mensagem de chat, **Escrever e-mail** ou **Escrever mensagem** para criar uma nova mensagem e **Escrever** para um documento. Para qualquer outra coisa, como uma reserva, um pagamento ou um formulário, o botão diz **Fazer**. Em todos os casos, ela só prepara o trabalho: você confere antes de qualquer coisa ser enviada.

Preencher um formulário ou seguir as etapas de um assistente fica mais rápido: um modelo rápido clica e digita os valores, e sua Machine confere o resultado. Esse modelo nunca digita uma senha ou um código e para antes de clicar em algo que envie, pague ou exclua.

Enquanto trabalha no navegador, a tarefa e o chat mostram a página ao vivo, inclusive entre as etapas, até ela terminar. Clique na imagem para abrir o navegador. Na tarefa, ela aparece maior, com **Parar**: um toque encerra aquela execução na hora.

Antes de fazer follow-up ou passar o trabalho adiante, ela verifica se há respostas novas, inclusive de alguém da equipe. Se a tarefa já tiver sido resolvida, ela avisa. Quando altera um documento ou uma página, a tarefa inclui um link para ele.

Quando uma tarefa difícil dá certo em um site ou fluxo de trabalho, sua Machine guarda as etapas como uma habilidade, sem dados de ninguém. Tarefas futuras naquele site usam essas etapas como orientação, nunca como autorização: o envio ou pagamento ainda depende de você. Elas aparecem em **Configurações > Habilidades** como **Aprendido em uma tarefa**.

Se as etapas de uma habilidade desse tipo não funcionarem em três tarefas seguidas, sua Machine desativa a habilidade. Ela fica desativada até uma tarefa futura mostrar o que funciona agora ou você ativá-la novamente.

## Nada é enviado antes da sua aprovação

- Uma resposta volta como rascunho. **Revisar e enviar** abre o rascunho pronto para edição. Ele só é enviado quando você toca em **Enviar agora**.
- Se houver dois ou mais e-mails na mesma tarefa, um botão no chat da tarefa permite revisar todos. Eles aparecem um de cada vez com **Próximo**. Na última etapa, todos são enviados. Cada e-mail só aparece como enviado depois que é enviado.
- Um e-mail aparece como vai ser enviado, com negrito, listas e links. Uma mensagem do Slack ou de um chat é texto simples.
- **Pedir mudanças** na mesma janela: diga o que mudar e sua Machine refaz o rascunho.
- Uma resposta responde ao e-mail mais recente da conversa, e a origem da tarefa abre esse e-mail.
- Uma etapa que confirma algo, como enviar, pagar ou reservar, espera sua confirmação ou que você peça isso no chat. Confirmar uma etapa não libera as outras: a tarefa só é concluída quando todas as etapas terminam.
- A tarefa e o chat mostram o que uma etapa desse tipo vai enviar antes de você tocar no botão. Um convite de calendário mostra o título, o horário, os convidados e se inclui um link para a reunião.
- Os calendários conectados são considerados na busca por horários: antes de sugerir opções, ela lê seus compromissos desses dias.
- No chat de uma tarefa, um rascunho nunca é enviado na mesma mensagem em que foi escrito.
- Até você aprovar, a tarefa fica em **Para você** como **Preparada**, e a lista informa uma vez que nada será enviado até você aprovar. **Preparada** significa que um rascunho ou resultado está pronto para aprovação. Se o trabalho terminar sem um rascunho ou resultado porque precisa de você, por exemplo, para tomar uma decisão, informar algo que falta, entrar em uma conta ou fazer uma escolha, a tarefa mostra **Precisa de você** e informa o que está faltando. O mesmo acontece quando ela apenas respondeu ou explicou algo ("Respondido. Nada feito ainda."), com **Fazer** em destaque. Isso também vale para a notificação e o resumo da manhã. A tarefa só diz que um rascunho foi enviado depois que ele é enviado.
- Um rascunho que ainda não pode ser usado, como uma proposta sem preço, também mostra **Precisa de você**: a pergunta aparece na descrição, e **Responder** leva até ela. O rascunho continua na tarefa, com **Enviar** em **⋯** ou **Copiar rascunho** acima dos botões. Preencha o que falta e ele volta a ficar **Preparada**.
- Uma resposta provisória, que só promete concluir o trabalho ("Vou enviar a cotação"), mostra **Precisa de você**: "Resposta provisória pronta. Ainda falta enviar a cotação." **Enviar** continua em destaque, e a tarefa permanece aberta depois do envio.
- Um rascunho que já pode ser enviado fica como **Preparada**. Se ainda houver algo que possa melhorar, a descrição avisa: "O rascunho está pronto. Uma pergunta: …".
- Um rascunho longo mostra as três primeiras linhas. Toque no texto ou em **Mostrar mais** para ver o restante. **Revisar e enviar** sempre mostra o texto completo.

Ela pode enviar e-mails, mensagens diretas do Slack ou mensagens pelo WhatsApp, Telegram, LinkedIn ou X, dependendo da origem. O artigo de cada conexão explica o que ela pode enviar.

## Editar um e-mail

- Use os botões acima do texto ou `Ctrl B` para negrito, `Ctrl I` para itálico e `Ctrl K` para um link (`⌘` no Mac). Também há botões para listas com marcadores e numeradas.
- O link precisa ter um endereço que comece com https://. O texto colado fica sem formatação, cores ou imagens.
- Primeiro, a formatação incompatível com e-mails é removida, e a mensagem mostra como será enviada. Toque em **Enviar agora** novamente para enviá-la.
- O e-mail é enviado exatamente como aparece, com uma cópia em texto simples para aplicativos de e-mail que não mostram formatação.

## Quando não é possível

- "Não é possível enviar isso daqui." significa que você pode copiar o rascunho com **Copiar rascunho** e enviá-lo por conta própria.
- Se a tarefa mostra **Precisa de você** e ainda não há nada que possa ser enviado, aberto ou lido, toque em **Responder**: diga o que falta e ela continua. Se a etapa só puder ser feita por você, como um pagamento pelo seu banco, toque em **Marcar como feito**.
- **Precisa da sua ajuda** significa que ela tem uma pergunta: toque em **Responder**. **Travada** significa que ela parou sem fazer uma pergunta. A tarefa explica o motivo.
- Se ela fizer mais de uma pergunta, cada uma terá opções próprias ou um campo curto, às vezes preenchido com uma resposta anterior. **Responder** envia todas as respostas de uma vez.
- Se alguém pedir informações ou arquivos, ela prepara uma resposta com o que encontrou e pede apenas o que falta.
- Se estiver faltando algo que só você tem, ela pede isso e prepara apenas o que pode ser enviado sem essa informação, como uma resposta confirmando uma data. Ela não prepara uma resposta que só diga que vai enviar algo depois.
- **Tentar de novo** executa a tarefa mais uma vez. **Pedir mudanças** solicita outra coisa. Em uma tarefa travada, **Tentar de novo** aparece em destaque, e **Detalhes** mostra o que ela tentou fazer.
- Se a tarefa travou porque a execução falhou, sua Machine tenta executá-la mais uma vez após ser atualizada.
- Ela tenta executar novamente uma tarefa com falha no máximo duas vezes por conta própria. Depois disso, espera algo novo, como uma mensagem nova, uma mensagem sua no chat ou um toque em **Tentar de novo**.
- Enquanto prepara o trabalho, a tarefa mostra em uma frase simples o que sua Machine está fazendo, como "Lendo o e-mail", "Lendo o PDF" ou "Escrevendo o rascunho". As etapas detalhadas ficam no chat da tarefa.
- Uma tarefa marcada como **Preparando…** começa em alguns segundos. Quando precisa esperar, ela explica o motivo e dá uma previsão aproximada, como "Começa depois da tarefa atual".
- Uma tarefa que sua Machine prepara antes de você pedir pode esperar enquanto ela economiza uso. O botão **Fazer** continua aparecendo: toque nele para começar na hora, antes das outras tarefas. Nada é enviado antes da sua aprovação. Se o limite de uso do seu plano de IA for atingido, **Fazer** avisa, e a tarefa começa quando o limite for renovado.
- Se um site pedir que você entre na sua conta, toque em **Entrar** ou em **Abrir o navegador** e entre por lá. Depois, ela continua sozinha. Se isso não acontecer, toque em **Continuar**: sua Machine primeiro verifica o navegador novamente. Se o site ainda mostrar a tela de entrada, ela avisa em vez de começar do zero.
- Um código enviado para seu celular ou uma permissão que esteja faltando interrompe a tarefa. Ela informa o que precisa e mostra **Continuar** ou **Tentar de novo**. Se uma origem não estiver conectada, como o Slack, **Conectar ao Slack** aparece na tarefa. Ela continua sozinha depois que o Slack estiver conectado.

---
title: Chat da tarefa
area: cards
summary: Pergunte sobre uma tarefa ou altere o rascunho dela em um chat ligado a essa tarefa.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: 2f93b2d5ac14559e
---
## Abrir o chat

Toque em **Chat** na tarefa ou selecione-a na lista da barra lateral. Toque ou clique no título para editá-lo.

Uma tarefa com opções para cada item, como **Manter** ou **Encerrar** para cada assinatura, também mostra essas opções no chat.

## E-mails no chat

Cada e-mail mostra apenas o que há de novo. As mensagens anteriores citadas ficam recolhidas em **Mensagens anteriores**. **Ler a conversa** abre os e-mails na íntegra.

## O que ela fez

Enquanto ela trabalha, os pontos animados aparecem no chat, e **Parar** fica ao lado do botão de envio ou no lugar dele até você começar a digitar. Se a resposta demorar, o tempo decorrido aparece ao lado dos pontos, junto com o motivo da espera quando a IA está ocupada. Quando ela usa o navegador, uma pequena imagem da página também aparece.

O que cada execução faz aparece em uma linha discreta com uma contagem, como "Verificou 12 itens". Abra a linha para ver cada tipo de etapa uma vez, com o número de vezes que ocorreu: "Usou o navegador em example.com · 7". Ela mostra o nome do site, nunca o endereço, um comando ou um arquivo.

Com Claude Code, as etapas não aparecem no chat enquanto ela trabalha. A etapa mais recente aparece ao lado dos pontos animados, como "Lendo o e-mail".

Quando ela para para fazer uma pergunta, a pergunta também aparece em uma linha discreta, como "Perguntou: Envio hoje ou na segunda?". A mensagem abaixo mostra apenas a sua resposta.

Adiamentos consecutivos vindos do Todoist, TickTick, Microsoft To Do ou Google Tasks aparecem em uma única linha no chat. Abra a linha para ver o horário e a origem de cada um.

## O que perguntar

Antes de você escrever, o chat pode sugerir até três opções com base nessa tarefa, como "Oferecer terça-feira às 10h em vez disso". Ao tocar em uma delas, o texto aparece na caixa de mensagem, pronto para enviar ou editar. Se nenhuma opção for relevante, nenhuma será exibida.

- Sobre a conversa, as pessoas ou o contexto: "O que perguntaram da última vez?"
- Para alterar o rascunho: "Deixe mais curto" ou "Mencione a nova data".

Uma pergunta recebe uma resposta e não altera o rascunho. Você recebe a resposta no idioma em que escrever, mesmo que o painel esteja em outro idioma. Depois de apenas algumas palavras, a resposta pode vir no idioma do painel.

Adiar a tarefa, renomeá-la ou transformá-la em uma rotina também não altera o rascunho. Ele fica salvo até você enviá-lo, dizer que não quer mais ou concluir a tarefa. Se houver dois rascunhos prontos, alterar um mantém o outro, a menos que você peça para ignorá-lo.

O envio continua nos botões da tarefa: o chat nunca envia um rascunho na mesma resposta em que o escreveu. Uma alteração que você pede e que não afeta mais ninguém, como uma revisão em um documento, é feita na hora, sem pedir confirmação. Qualquer coisa além do que você pediu aguarda sua aprovação. Uma tarefa com mais de uma etapa continua aberta até que todas sejam concluídas.

Se sua Machine já enviou uma resposta ao mesmo e-mail, da mesma conta para as mesmas pessoas, incluindo Cc e Bcc, **Já respondeu** mostra quando isso aconteceu. Abra o link para conferir a tarefa anterior. Você ainda pode enviar um follow-up. Um assunto correspondente, por si só, nunca exibe esse aviso.

Selecione **Cancelar** ao lado de **Aguardando envio** para interromper uma mensagem aprovada. Ela continua na tarefa como rascunho. Selecione **Editar** para abri-la novamente. Quando a mensagem mostrar **Enviando…**, já é tarde demais para cancelar por aqui.

Quando você responde a uma conversa do Outlook e a adia, a tarefa mostra **Enviando…** e **Verificando se saiu…** enquanto o Outlook confirma o envio. Não é possível editar a resposta durante essa verificação. Se o Outlook não conseguir confirmar o envio, a conversa não será adiada. Confira o Outlook antes de tentar enviar novamente.

No computador, Enter ou Ctrl+Enter (Cmd+Enter no Mac) envia a mensagem, e Shift+Enter inicia uma nova linha. No celular, use o botão de envio.

## Quando algo está errado

Avise no chat, por exemplo: "Essa pessoa não é a CEO" ou "Ela saiu da empresa". A The Machine corrige a informação na origem: um cargo, uma empresa, um título, a etapa de um projeto, o projeto da tarefa ou uma regra que aprendeu. O chat mostra o que mudou, como "Corrigido: o cargo de Sam é Head of Sales, com base na assinatura do e-mail", com **Desfazer**. Desfazer restaura o valor antigo, a menos que ele tenha mudado desde então.

Os outros rascunhos baseados no valor errado são refeitos, um de cada vez. No chat deles, aparece **Refazendo o rascunho após uma correção**. Rascunhos que você editou ou aprovou, e os que estão sendo enviados, não mudam. A resposta informa quantos há de cada tipo.

Em uma página do GBrain, só a seção da The Machine muda. O que você escreveu nela permanece. Quando ela não consegue identificar a origem de algo, aprende com a sua observação.

## Modelo e raciocínio

Abaixo da caixa de mensagem, o chat mostra o modelo e o nível de raciocínio, como "GPT-6.2 Sol" e "Raciocínio baixo". Toque em um deles para escolher outro, apenas para esse chat. Novos chats usam o que você definiu em **Configurações**, **Modelo** (veja [Modelo](model.md)).

**Rápido**, no fim do menu de modelos, faz os chats de tarefas responderem mais rápido, por cerca do dobro do custo (ou consumindo o dobro do seu plano). Isso vale para as mensagens que você envia e para **Fazer**, em todos os seus chats de tarefas, nunca para o trabalho em segundo plano. A opção fica desativada por padrão e aparece esmaecida para modelos que não oferecem esse recurso.

## Interromper uma resposta

Enquanto a resposta está sendo escrita, **Parar** fica ao lado do botão de envio ou no lugar dele até você começar a digitar. Ao parar, a resposta é interrompida na hora e o que já foi escrito é mantido, com a indicação **Parada**. Uma mensagem que ela ainda não leu permanece no chat e segue com a próxima. Escreva uma nova mensagem para continuar ou toque em **Tentar de novo**.

Se o serviço de IA estiver sobrecarregado ou parar de responder por um instante, o chat explica o motivo e continua sozinho. Você ainda pode tocar em **Parar** se não quiser que ele continue.

## Adicionar algo enquanto ela trabalha

Teve uma ideia enquanto sua Machine trabalha na tarefa? Escreva no chat e envie, por exemplo: "Somente pessoas que podem começar antes de março". Com GPT-6.1 Terra e GPT-6.2 Sol, ela não recomeça do zero: lê sua mensagem antes da próxima etapa e continua com o que já tem.

Até lá, sua mensagem fica no fim do chat, com **Ainda não lida** logo abaixo. Você pode enviar várias mensagens. Ela as lê em ordem. Se estava quase terminando, ela continua sozinha com sua mensagem.

Com qualquer outra IA, como Claude ou GPT-6 Luna, ou enquanto OpenClaw faz o trabalho, sua mensagem interrompe a tarefa, que recomeça na hora com sua mensagem e o que ela já tinha encontrado.

Uma mensagem nunca autoriza o envio. Se um rascunho mudar por causa dela, ele aguardará sua aprovação novamente. Se algo já tiver sido enviado, o chat avisa.

## Adicionar arquivos

No computador, clique no clipe, cole uma captura de tela ou arraste arquivos para o chat. No celular ou tablet, toque em **+** ao lado da caixa de mensagem:

- **Câmera** abre a câmera no app. Tire uma ou mais fotos e toque na marca de seleção. Se não for possível abrir a câmera no app, a câmera do próprio celular será aberta.
- **Fotos** abre suas fotos.
- **Arquivos** abre qualquer arquivo.

Cada arquivo aparece acima da caixa de mensagem. Toque em × para removê-lo. Nada é enviado até você enviar a mensagem. Uma mensagem pode conter apenas arquivos.

- Imagens (PNG, JPEG, GIF, WebP) de até 5 MB são enviadas ao modelo como imagens.
- PDFs, arquivos de texto, planilhas (CSV) e arquivos do Office de até 10 MB: a The Machine os lê e pode anexá-los a um rascunho.
- Até 5 arquivos por mensagem.

Os arquivos ficam na sua Machine, criptografados como suas mensagens. Os arquivos adicionados, mas nunca enviados, são removidos depois de um dia. Uma nova tarefa também pode incluir arquivos, em **Nova tarefa** (veja [Criar uma tarefa por conta própria](cards.md#make-one-yourself)).

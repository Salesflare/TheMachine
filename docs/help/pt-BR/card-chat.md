---
title: Chat da tarefa
area: cards
summary: Pergunte sobre uma tarefa ou altere o rascunho dela no chat da própria tarefa.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: af7818c7086bc219
---
## Abrir o chat

Toque em **Chat** na tarefa ou escolha-a na lista da barra lateral. Toque ou clique no título para editá-lo.

Uma tarefa com uma opção por item, como **Manter** ou **Cancelar** para cada assinatura, também mostra essas opções no chat.

## E-mails no chat

Cada e-mail mostra apenas o que há de novo. As mensagens anteriores citadas ficam recolhidas em **Mensagens anteriores**. **Ler a conversa** abre os e-mails na íntegra.

## O que ela fez

Enquanto a tarefa está em andamento, aparecem pontos de digitação no chat, e **Parar** substitui o botão de envio. Se a resposta demorar, o tempo decorrido aparece ao lado dos pontos, junto do motivo da espera quando a IA está ocupada. Quando a tarefa usa o navegador, também aparece uma pequena imagem da página.

O que cada execução faz aparece em uma única linha discreta, com uma contagem, como "Verificou 12 itens". Abra a linha para ver cada tipo de etapa uma vez, junto do número de vezes que ocorreu: "Usou o navegador em example.com · 7". Ela mostra o nome do site, nunca o endereço, um comando ou um arquivo.

Com Claude Code, as etapas não aparecem no chat enquanto a tarefa está em andamento. A etapa mais recente aparece ao lado dos pontos de digitação, por exemplo, "Lendo o e-mail".

Quando a tarefa para para fazer uma pergunta, ela também aparece em uma linha discreta, como "Perguntou: envio hoje ou na segunda?". A mensagem abaixo mostra apenas sua resposta.

Adiamentos consecutivos de uma conversa do Todoist, TickTick, Microsoft To Do ou Google Tasks aparecem em uma única linha no chat. Abra a linha para ver o horário e a origem de cada um.

## O que perguntar

Antes de escrever, o chat pode sugerir até três mensagens baseadas na tarefa, como "Ofereça terça-feira às 10h em vez disso". Ao tocar em uma sugestão, ela vai para a caixa de mensagem, onde você pode enviá-la ou alterá-la. Se nenhuma sugestão específica servir, nenhuma aparece.

- Sobre a conversa, as pessoas ou o contexto: "O que pediram da última vez?"
- Para alterar o rascunho: "Deixe mais curto" ou "Mencione a nova data".

Uma pergunta recebe uma resposta e não altera o rascunho. Para enviar, use os botões da tarefa: o chat nunca envia um rascunho na mesma resposta em que o criou. Uma alteração que você pedir e que não afete mais ninguém, como corrigir um documento, é feita na hora, sem precisar confirmar. Qualquer coisa além do que você pediu espera sua confirmação. Uma tarefa com mais de uma etapa continua aberta até que todas estejam concluídas.

Se sua Machine já enviou uma resposta ao mesmo e-mail, da mesma conta para as mesmas pessoas, incluindo Cc e Bcc, **Já respondido** mostra quando isso aconteceu. Abra o link para conferir a tarefa anterior. Você ainda pode fazer follow-up. Um assunto igual, por si só, nunca mostra esse aviso.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper uma mensagem aprovada. Ela continua na tarefa como rascunho. Escolha **Editar** para abri-la novamente. Quando a mensagem mostrar **Enviando…**, já é tarde demais para cancelar por aqui.

Quando você responde e adia uma conversa do Outlook, a tarefa mostra **Enviando…** e **Verificando se saiu…** enquanto o Outlook confirma a resposta. Não é possível editar a resposta durante a verificação. Se o Outlook não conseguir confirmá-la, a conversa não será adiada. Confira no Outlook antes de enviar de novo.

No computador, Enter ou Ctrl+Enter (Cmd+Enter no Mac) envia a mensagem, e Shift+Enter começa uma nova linha. No celular, use o botão de envio.

## Quando algo está errado

Diga no chat o que está errado, por exemplo, "Essa pessoa não é a CEO" ou "Ela saiu da empresa". A Machine corrige a informação na origem: o cargo, a empresa, o título, a etapa de um projeto, o projeto da tarefa ou uma regra que aprendeu. O chat mostra o que mudou, por exemplo, "Corrigido: o cargo de Sam é Head of Sales, conforme a assinatura do e-mail", com **Desfazer**. Desfazer restaura o valor anterior, a menos que ele tenha mudado desde então.

Os outros rascunhos que usavam o valor errado são refeitos, um de cada vez. O chat deles mostra **Refazendo o rascunho após uma correção**. Os rascunhos que você editou ou aprovou, e os que estão sendo enviados, continuam como estão. A resposta informa quantos há de cada tipo.

Em uma página do GBrain, só muda a seção da própria The Machine. O que você escreveu nela continua igual. Quando não dá para saber de onde veio uma informação, a assistente aprende com sua observação.

## Modelo e raciocínio

Abaixo da caixa de mensagem, o chat mostra o modelo e o nível de raciocínio, como "GPT-6.2 Sol" e "Raciocínio baixo". Toque em qualquer um deles para escolher outro, só para este chat. Novos chats usam o que você definiu em **Configurações**, **Modelo** (consulte [Modelo](model.md)).

**Rápido**, no fim do menu de modelos, faz os chats de tarefas responderem mais depressa, por cerca do dobro do custo (ou o dobro do seu plano). Isso vale para as mensagens que você envia e para Fazer, em todos os chats de tarefas, mas nunca para o trabalho em segundo plano. A opção fica desativada por padrão e aparece esmaecida para modelos que não a oferecem.

## Parar uma resposta

Enquanto uma resposta está sendo escrita, o botão de envio muda para **Parar**. Parar encerra a resposta na hora e mantém o que já foi escrito, marcado como **Parada**. Escreva uma nova mensagem para continuar ou toque em **Tentar de novo**.

Se o serviço de IA estiver sobrecarregado ou parar de responder por um tempo, o chat explica o motivo e continua sozinho. Você ainda pode tocar em **Parar** se não quiser que ele continue.

## Adicionar arquivos

Toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o chat. Cada arquivo aparece acima da caixa de mensagem, e × remove o arquivo. A mensagem pode conter só arquivos.

- Imagens (PNG, JPEG, GIF, WebP) de até 5 MB são enviadas ao modelo como imagens.
- PDFs, arquivos de texto, planilhas (CSV) e arquivos do Office de até 10 MB: The Machine lê esses arquivos e pode anexá-los a um rascunho.
- Até 5 arquivos por mensagem.

Os arquivos ficam na sua Machine, criptografados como suas mensagens. Os arquivos que você adicionar, mas nunca enviar, são removidos depois de um dia. Uma nova tarefa também pode incluir arquivos, em **Nova tarefa** (consulte [Criar uma tarefa](cards.md#make-one-yourself)).

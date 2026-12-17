---
title: Chat da tarefa
area: cards
summary: Pergunte sobre uma tarefa ou altere o rascunho dela em um chat vinculado a essa tarefa.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 8114d7232ea6409c
---
## Abrir

Toque em **Chat** na tarefa ou selecione-a na lista da barra lateral. Toque ou clique no título para editá-lo.

Se uma tarefa tiver uma opção para cada item, como **Manter** ou **Cancelar** para cada assinatura, essas opções também aparecem no chat.

## E-mails no chat

Cada e-mail mostra apenas o que há de novo. As mensagens anteriores citadas aparecem recolhidas em **Mensagens anteriores**. **Ler a conversa** abre os e-mails na íntegra.

## O que ela fez

Enquanto trabalha, **Trabalhando nisso…** aparece acima da caixa de mensagem, e pontos indicam que ela está digitando no chat. Quando usa o navegador, também aparece uma pequena imagem da página.

O que acontece em cada execução aparece em uma única linha discreta com um contador, como "Verificou 12 itens". Abra a linha para ver cada tipo de etapa uma vez, com o número de vezes que ocorreu: "Usou o navegador em example.com · 7". Ela informa o nome do site, nunca o endereço, um comando ou um arquivo.

Com Claude Code, as etapas não aparecem no chat enquanto ela trabalha. A etapa mais recente aparece acima dos pontos de digitação, como "Lendo o e-mail", e não aparece nada acima da caixa de mensagem.

Quando ela para para perguntar algo, a pergunta também aparece em uma linha discreta, como "Perguntou: Envio hoje ou na segunda?", e sua mensagem abaixo mostra apenas sua resposta.

Adiamentos consecutivos de uma conversa no Todoist, TickTick, Microsoft To Do ou Google Tasks aparecem em uma única linha no chat. Abra a linha para ver o horário e a origem de cada um.

## O que perguntar

Antes de você escrever, o chat pode sugerir até três opções para tocar, com base nessa tarefa, como "Ofereça terça-feira às 10h em vez disso". Toque em uma delas para colocá-la na caixa de mensagem e enviar ou alterar. Se nenhuma opção específica for adequada, o chat não mostra nenhuma.

- Sobre a conversa, as pessoas ou o contexto: "O que perguntaram da última vez?"
- Para alterar o rascunho: "Deixe mais curto" ou "Mencione a nova data".

Uma pergunta recebe uma resposta e não altera o rascunho. O envio continua sendo feito pelos botões da tarefa: o chat nunca envia um rascunho na mesma resposta em que o escreveu. Uma alteração que você pedir e que não afete mais ninguém, como uma limpeza em um documento, é feita na hora, sem precisar de uma confirmação extra. Qualquer coisa além do que você pediu aguarda sua aprovação. Uma tarefa com mais de uma etapa continua aberta até que todas sejam concluídas.

Selecione **Cancelar** ao lado de **Aguardando envio** para interromper uma mensagem aprovada. Ela continua na tarefa como rascunho. Selecione **Editar** para abri-la novamente. Quando a mensagem mostrar **Enviando…**, já é tarde demais para cancelá-la aqui.

Quando você responde a uma conversa do Outlook e a adia, a tarefa mostra **Enviando…** e **Verificando se saiu…** enquanto o Outlook confirma a resposta. Não é possível editar a resposta durante a verificação. Se o Outlook não conseguir confirmá-la, a conversa não será adiada. Confira no Outlook antes de enviar novamente.

No computador, pressione Enter ou Ctrl+Enter (Cmd+Enter no Mac) para enviar e Shift+Enter para começar uma nova linha. No celular, use o botão de envio.

## Quando algo estiver errado

Avise no chat, por exemplo: "Essa pessoa não é a CEO" ou "Ela saiu da empresa". The Machine corrige a informação na origem: um cargo, uma empresa, um título, a etapa de um projeto, o projeto da tarefa ou uma regra que aprendeu. O chat mostra o que mudou, como "Corrigido: o cargo de Sam é Head of Sales, de acordo com a assinatura do e-mail", com **Desfazer**. Desfazer restaura o valor anterior, a menos que ele tenha mudado desde então.

Seus outros rascunhos baseados no valor incorreto são gerados novamente, um de cada vez. No chat deles, aparece **Refazendo o rascunho após uma correção**. Rascunhos que você editou ou aprovou, e os que estão sendo enviados, não mudam. A resposta informa quantos há de cada tipo.

Em uma página do GBrain, só muda a seção da própria The Machine. O que você escreveu nela continua como está. Se ela não conseguir identificar a origem de algo, aprende com sua observação.

## Modelo e raciocínio

Abaixo da caixa de mensagem, o chat mostra o modelo e o nível de raciocínio, como "GPT-6.2 Sol" e "Raciocínio baixo". Toque em qualquer um deles para escolher outro, só para esse chat. Novos chats usam o que você definiu em **Configurações**, **Modelo** (consulte [Modelo](model.md)).

**Rápido**, no fim do menu de modelos, faz os chats de tarefas responderem mais depressa, por cerca do dobro do custo (ou consumindo cerca do dobro do seu plano). Isso vale para as mensagens que você envia e para Fazer, em todos os seus chats de tarefas, mas nunca para o trabalho em segundo plano. A opção fica desativada por padrão e esmaecida para modelos que não oferecem esse recurso.

## Interromper uma resposta

Enquanto uma resposta está sendo escrita, o botão de envio muda para **Parar**. **Parar** interrompe a resposta na hora e mantém o que foi escrito até então, marcado como **Parada**. Escreva uma nova mensagem para continuar ou toque em **Tentar de novo**.

## Adicionar arquivos

Toque no clipe, cole uma captura de tela ou arraste arquivos para o chat. Cada arquivo aparece acima da caixa de mensagem, e × remove o arquivo. A mensagem pode conter apenas arquivos.

- Imagens (PNG, JPEG, GIF, WebP) de até 5 MB são enviadas ao modelo como imagens.
- PDFs, arquivos de texto, planilhas (CSV) e arquivos do Office de até 10 MB: The Machine os lê e pode anexá-los a um rascunho.
- Até 5 arquivos por mensagem.

Os arquivos ficam na sua Machine, criptografados como suas mensagens. Os arquivos que você adicionar, mas não enviar, são removidos depois de um dia. Uma nova tarefa também pode incluir arquivos, em **Nova tarefa** (consulte [Crie uma tarefa por conta própria](cards.md#make-one-yourself)).

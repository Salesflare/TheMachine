---
title: Chat da tarefa
area: cards
summary: Pergunte sobre uma tarefa ou altere o rascunho dela em um chat vinculado a essa tarefa.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2999742c9ce20389
---
## Abrir

Toque em **Chat** na tarefa ou selecione-a na lista da barra lateral. Tocar ou clicar no título permite editá-lo.

Uma tarefa com uma opção para cada item, como **Manter** ou **Cancelar** para cada assinatura, também mostra essas opções no chat.

## E-mails no chat

Cada e-mail mostra apenas o que há de novo nele. As mensagens anteriores citadas ficam recolhidas em **Mensagens anteriores**. **Ler a conversa** abre os e-mails na íntegra.

## O que ela fez

Enquanto a assistente trabalha, **Trabalhando nisso…** aparece acima da caixa de mensagem, junto com o indicador de digitação no chat. Quando ela usa o navegador, também aparece uma pequena imagem da página.

O que cada execução faz aparece em uma linha discreta, com uma contagem que vai aumentando, como "Verificou 12 itens". Abra a linha para ver cada tipo de etapa uma vez, com a quantidade de vezes: "Usou o navegador em example.com · 7". Ela informa o nome do site, nunca o endereço, um comando ou um arquivo.

Com o Claude Code, as etapas não aparecem no chat enquanto ele trabalha. A etapa mais recente aparece acima do indicador de digitação, como "Lendo os e-mails", sem nada acima da caixa de mensagem.

Quando ela para para perguntar algo, a pergunta também aparece em uma linha discreta, como "Perguntou: Envio hoje ou na segunda?". A mensagem abaixo mostra apenas a sua resposta.

Adiamentos consecutivos de uma tarefa do Todoist, Microsoft To Do ou Google Tasks aparecem em uma única linha no chat. Abra a linha para ver o horário e a origem de cada um.

## O que perguntar

Antes de você escrever, o chat pode sugerir até três opções baseadas nesta tarefa, como "Oferecer terça-feira às 10h em vez disso". Ao tocar em uma opção, o texto aparece na caixa de mensagem para você enviar ou alterar. Se nada específico fizer sentido, nenhuma opção aparece.

- Sobre a conversa, as pessoas ou o contexto: "O que perguntaram da última vez?"
- Para alterar o rascunho: "Deixe mais curto" ou "Mencione a nova data".

Uma pergunta recebe uma resposta e não altera o rascunho. Para enviar, use os botões da tarefa: o chat nunca envia um rascunho na mesma resposta em que o escreveu. Uma alteração que você pedir e que não afete mais ninguém, como uma revisão em um documento, é feita na hora, sem uma confirmação extra. Qualquer coisa além do que você pediu aguarda sua aprovação. Uma tarefa com mais de uma etapa continua aberta até que todas sejam concluídas.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper uma mensagem aprovada. Ela continua na tarefa como rascunho. Escolha **Editar** para abri-la novamente. Quando a mensagem mostrar **Enviando…**, já é tarde demais para cancelá-la aqui.

Quando você responde a uma conversa do Outlook e a adia, a tarefa mostra **Enviando…** e **Verificando se saiu…** enquanto o Outlook confirma a resposta. Não é possível editar a resposta durante essa verificação. Se o Outlook não conseguir confirmá-la, a conversa não será adiada. Confira no Outlook antes de tentar enviar novamente.

No computador, Enter ou Ctrl+Enter (Cmd+Enter em um Mac) envia a mensagem, e Shift+Enter inicia uma nova linha. No celular, use o botão de envio.

## Quando algo estiver errado

Avise no chat, por exemplo: "Essa pessoa não é a CEO" ou "Ela saiu da empresa". A The Machine corrige a informação na origem: um cargo, uma empresa, um título, a etapa de um projeto, o projeto da tarefa ou uma regra que aprendeu. O chat mostra o que mudou, como "Corrigido: o cargo de Sam é Head of Sales, de acordo com a assinatura do e-mail", junto com **Desfazer**. Desfazer restaura o valor anterior, a menos que ele tenha mudado desde então.

Seus outros rascunhos que usam o valor errado são refeitos, um de cada vez. O chat deles mostra **Refazendo o rascunho após uma correção**. Os rascunhos que você editou ou aprovou, e os que estão sendo enviados, permanecem como estão. A resposta informa quantos há de cada tipo.

Em uma página do GBrain, só muda a seção da própria The Machine. O que você escreveu continua igual. Quando ela não consegue identificar a origem de algo, aprende com a sua anotação.

## Modelo e raciocínio

Abaixo da caixa de mensagem, o chat mostra o modelo e o nível de raciocínio, como "GPT-6.2 Sol" e "Raciocínio baixo". Toque em um deles para escolher outro modelo ou nível só para este chat. Novos chats usam o que você definiu em **Configurações**, **Modelo** (veja [Modelo](model.md)).

**Rápido**, no fim do menu de modelos, faz os chats de tarefas responderem mais depressa, por cerca do dobro do custo (ou do dobro do seu plano). A opção se aplica às mensagens que você envia e a Fazer, em todos os chats de tarefas, nunca ao trabalho em segundo plano. Ela fica desativada por padrão e indisponível para modelos que não oferecem essa opção.

## Interromper uma resposta

Enquanto uma resposta está sendo escrita, o botão de envio vira **Parar**. **Parar** encerra a resposta na hora e mantém o que foi escrito até aquele momento, com a indicação **Parada**. Escreva uma nova mensagem para continuar ou toque em **Tentar de novo**.

## Adicionar arquivos

Toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o chat. Cada arquivo aparece acima da caixa de mensagem. Toque em × para removê-lo. Uma mensagem pode conter apenas arquivos.

- Imagens (PNG, JPEG, GIF, WebP) de até 5 MB são enviadas ao modelo como imagens.
- PDFs, arquivos de texto, planilhas (CSV) e arquivos do Office de até 10 MB: a The Machine lê esses arquivos e pode anexá-los a um rascunho.
- Até 5 arquivos por mensagem.

Os arquivos ficam na sua Machine, criptografados como suas mensagens. Os arquivos que você adicionar, mas nunca enviar, são removidos depois de um dia. Uma nova tarefa também pode incluir arquivos, em **Nova tarefa** (veja [Criar uma tarefa manualmente](cards.md#make-one-yourself)).

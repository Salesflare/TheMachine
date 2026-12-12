---
title: Chat da tarefa
area: cards
summary: Pergunte sobre uma tarefa ou altere o rascunho no chat vinculado a ela.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: da64992ae7aec8b6
---
## Abrir o chat

Toque em **Chat** na tarefa ou selecione-a na lista da barra lateral. Toque ou clique no título para editá-lo.

Uma tarefa que oferece uma opção para cada item, como **Manter** ou **Cancelar** para cada assinatura, também mostra essas opções no chat.

## E-mails no chat

Cada e-mail mostra apenas o que há de novo. As mensagens anteriores citadas nele ficam recolhidas em **Mensagens anteriores**. **Ler a conversa** abre os e-mails completos.

## O que a assistente fez

Enquanto a assistente trabalha, **Trabalhando nisso…** aparece acima da caixa de mensagem, junto com os pontos de digitação no chat. Quando ela usa o navegador, também aparece uma pequena imagem da página.

O que acontece em cada execução aparece em uma linha discreta que vai contando as ações, como "Verificou 12 itens". Abra a linha para ver cada tipo de ação uma vez, com o número de vezes que aconteceu: "Usou o navegador em example.com · 7". Ela mostra o nome do site, nunca o endereço, um comando ou um arquivo.

Com Claude Code, as etapas não aparecem no chat enquanto ele trabalha. A etapa mais recente aparece acima dos pontos de digitação, por exemplo, "Lendo os e-mails", e nada aparece acima da caixa de mensagem.

Quando a assistente para para perguntar algo, a pergunta também aparece em uma linha discreta, como "Perguntou: Envio hoje ou na segunda?". Abaixo dela, sua mensagem mostra apenas a resposta.

## O que perguntar

Antes de você escrever, o chat pode sugerir até três opções com base na tarefa, como "Ofereça terça-feira às 10h em vez disso". Ao tocar em uma delas, o texto vai para a caixa de mensagem, onde você pode enviar ou editar. Se nenhuma sugestão específica fizer sentido, nenhuma aparece.

- Sobre a conversa, as pessoas ou o contexto: "O que pediram da última vez?"
- Para alterar o rascunho: "Deixe mais curto" ou "Mencione a nova data".

Uma pergunta recebe uma resposta e não altera o rascunho. O envio continua pelos botões da tarefa: o chat nunca envia um rascunho na mesma resposta em que o criou. Uma alteração que você pedir e que não afete mais ninguém, como limpar um documento, é feita na hora, sem pedir confirmação. Qualquer coisa além do que você pediu espera sua aprovação. Uma tarefa com mais de uma etapa continua aberta até que todas sejam concluídas.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper o envio de uma mensagem aprovada. Ela continua na tarefa como rascunho. Escolha **Editar** para abri-la novamente. Quando a mensagem mostrar **Enviando…**, já é tarde demais para cancelar por aqui.

Quando você responde a uma conversa do Outlook e a adia, a tarefa mostra **Enviando…** e **Verificando se saiu…** enquanto o Outlook confirma a resposta. Não é possível editar a resposta durante a verificação. Se o Outlook não conseguir confirmá-la, a conversa não será adiada. Confira no Outlook antes de enviar novamente.

No computador, Enter ou Ctrl+Enter (Cmd+Enter no Mac) envia a mensagem, e Shift+Enter inicia uma nova linha. No celular, use o botão de envio.

## Quando algo estiver errado

Diga no chat o que está errado, por exemplo: "Essa pessoa não é a CEO" ou "Ela saiu da empresa". A The Machine corrige a informação na origem: o cargo, a empresa, o título, a etapa de um projeto, o projeto da tarefa ou uma regra que aprendeu. O chat mostra o que mudou, como "Corrigido: o cargo de Sam é Head of Sales, conforme a assinatura do e-mail", com **Desfazer**. Desfazer restaura o valor antigo, a menos que ele tenha mudado desde então.

Os outros rascunhos baseados no valor incorreto são refeitos, um de cada vez. O chat deles mostra **Refazendo o rascunho após uma correção**. Os rascunhos que você editou ou aprovou e os que estão sendo enviados continuam como estão. A resposta informa quantos rascunhos há em cada situação.

Em uma página do GBrain, só muda a seção da The Machine. O que você escreveu nela permanece. Quando não consegue identificar a origem de uma informação, a assistente aprende com sua observação.

## Modelo e raciocínio

Abaixo da caixa de mensagem, o chat mostra o modelo e o nível de raciocínio, como "GPT-6.2 Sol" e "Raciocínio baixo". Toque em um deles para escolher outro, apenas para este chat. Os novos chats usam o que você definiu em **Configurações**, em **Modelo** (veja [Modelo](model.md)).

**Rápido**, no fim do menu de modelos, faz os chats de tarefas responderem mais depressa, por cerca do dobro do custo (ou do dobro do consumo do seu plano). Isso vale para as mensagens que você envia e para Fazer, em todos os seus chats de tarefas, mas não para o trabalho em segundo plano. A opção vem desativada por padrão e aparece esmaecida nos modelos que não oferecem esse recurso.

## Interromper uma resposta

Enquanto uma resposta está sendo escrita, o botão de envio se transforma em **Parar**. Ao tocar nele, a resposta é interrompida na hora e o texto escrito até então é mantido, com a indicação **Parada**. Escreva uma nova mensagem para continuar ou toque em **Tentar de novo**.

## Adicionar arquivos

Toque no clipe, cole uma captura de tela ou arraste arquivos para o chat. Cada arquivo aparece acima da caixa de mensagem, e o × o remove. A mensagem pode conter apenas arquivos.

- Imagens (PNG, JPEG, GIF, WebP) de até 5 MB são enviadas ao modelo como imagens.
- PDFs, arquivos de texto, planilhas (CSV) e arquivos do Office de até 10 MB: a The Machine lê esses arquivos e pode anexá-los a um rascunho.
- Até 5 arquivos por mensagem.

Os arquivos ficam na sua Machine, criptografados como suas mensagens. Os arquivos que você adiciona, mas nunca envia, são removidos depois de um dia. Uma nova tarefa também pode incluir arquivos, em **Nova tarefa** (veja [Crie uma tarefa por conta própria](cards.md#make-one-yourself)).

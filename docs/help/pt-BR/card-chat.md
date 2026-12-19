---
title: Chat da tarefa
area: cards
summary: Pergunte sobre uma tarefa ou altere o rascunho dela em um chat vinculado à tarefa.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: b11640313619593c
---
## Abrir o chat

Toque em **Chat** na tarefa ou escolha a tarefa na lista da barra lateral. Toque ou clique no título para editá-lo.

Uma tarefa com opções para cada item, como **Manter** ou **Cancelar** para cada assinatura, também mostra essas opções no chat.

## E-mails no chat

Cada e-mail mostra apenas o que há de novo. As mensagens anteriores citadas ficam recolhidas em **Mensagens anteriores**. **Ler a conversa** abre os e-mails na íntegra.

## O que a assistente fez

Enquanto trabalha, **Trabalhando nisso…** aparece acima da caixa de mensagem, e pontos de digitação aparecem no chat. Quando usa o navegador, também aparece uma pequena imagem da página.

O que cada execução faz aparece em uma linha discreta com uma contagem, como "Verificou 12 itens". Abra a linha para ver cada tipo de etapa uma vez, com a quantidade de vezes: "Usou o navegador em example.com · 7". Ela mostra o nome do site, nunca o endereço, um comando ou um arquivo.

Com Claude Code, as etapas não aparecem no chat enquanto a assistente trabalha. A etapa mais recente aparece acima dos pontos de digitação, como "Lendo o e-mail", e nada aparece acima da caixa de mensagem.

Quando a assistente para para fazer uma pergunta, ela também aparece em uma linha discreta, como "Perguntou: Envio hoje ou na segunda?". A mensagem abaixo mostra apenas a sua resposta.

Adiamentos consecutivos de Todoist, TickTick, Microsoft To Do ou Google Tasks aparecem em uma única linha no chat. Abra a linha para ver o horário e a origem de cada um.

## O que perguntar

Antes de você escrever, o chat pode sugerir até três opções com base na tarefa, como "Ofereça terça-feira às 10h". Toque em uma opção para colocá-la na caixa de mensagem e enviar ou editar. Se nenhuma opção específica for adequada, nenhuma será exibida.

- Sobre a conversa, as pessoas ou o contexto: "O que pediram da última vez?"
- Para alterar o rascunho: "Deixe mais curto" ou "Mencione a nova data".

Uma pergunta recebe uma resposta e não altera o rascunho. Para enviar, use os botões da tarefa: o chat nunca envia um rascunho na mesma resposta em que o escreve. Uma alteração que você pedir e que não afete mais ninguém, como organizar um documento, é feita na hora, sem precisar de uma confirmação extra. Qualquer coisa além do que você pediu aguarda sua aprovação. Uma tarefa com mais de uma etapa fica aberta até que todas sejam concluídas.

Se sua Machine já enviou uma resposta ao mesmo e-mail, da mesma conta e para as mesmas pessoas, incluindo Cc e Bcc, **Já respondido** mostra quando isso aconteceu. Abra o link para conferir a tarefa anterior. Você ainda pode enviar um follow-up. A correspondência apenas do assunto nunca exibe esse aviso.

Selecione **Cancelar** ao lado de **Aguardando envio** para interromper uma mensagem aprovada. Ela continua na tarefa como rascunho. Selecione **Editar** para abri-la novamente. Quando a mensagem mostrar **Enviando…**, já será tarde demais para cancelá-la aqui.

Quando você responde a uma conversa do Outlook e a adia, a tarefa mostra **Enviando…** e **Verificando se saiu…** enquanto o Outlook confirma a resposta. Não é possível editar a resposta durante a verificação. Se o Outlook não conseguir confirmá-la, a conversa não será adiada. Confira no Outlook antes de enviar novamente.

No computador, Enter ou Ctrl+Enter (Cmd+Enter no Mac) envia a mensagem, e Shift+Enter inicia uma nova linha. No celular, use o botão de envio.

## Quando algo estiver errado

Avise no chat, por exemplo: "Essa pessoa não é a CEO" ou "Ela saiu da empresa". A Machine corrige a informação na origem: uma função, uma empresa, um cargo, a etapa de um projeto, o projeto da tarefa ou uma regra que aprendeu. O chat mostra o que mudou, como "Corrigido: Sam ocupa o cargo de Head of Sales, conforme a assinatura do e-mail", com **Desfazer**. Desfazer restaura o valor anterior, a menos que ele tenha mudado desde então.

Os outros rascunhos criados com base no valor incorreto são refeitos, um de cada vez. O chat deles mostra **Refazendo o rascunho após uma correção**. Os rascunhos que você editou ou aprovou, e os que estão sendo enviados, não mudam. A resposta informa quantos rascunhos há de cada tipo.

Em uma página do GBrain, apenas a seção da própria The Machine é alterada. O que você escreveu nela permanece. Quando não consegue identificar a origem de algo, a assistente aprende com a sua observação.

## Modelo e raciocínio

Abaixo da caixa de mensagem, o chat mostra o modelo e o nível de raciocínio, como "GPT-6.2 Sol" e "Raciocínio baixo". Toque em qualquer um deles para escolher outro, apenas para esse chat. Os novos chats usam o que você definiu em **Configurações**, **Modelo** (consulte [Modelo](model.md)).

**Rápido**, no fim do menu de modelos, faz os chats de tarefas responderem mais depressa, por cerca do dobro do custo (ou o dobro do seu plano). A opção se aplica às mensagens que você envia e a Fazer, em todos os chats de tarefas, mas nunca ao trabalho em segundo plano. Ela fica desativada por padrão e indisponível para modelos que não oferecem esse recurso.

## Interromper uma resposta

Enquanto uma resposta está sendo escrita, o botão de envio vira **Parar**. Parar interrompe a resposta na hora e mantém o que já foi escrito, marcado como **Parada**. Escreva uma nova mensagem para continuar ou toque em **Tentar de novo**.

Se o serviço de IA estiver sobrecarregado ou parar de responder por um instante, o chat informa o motivo e continua sozinho. Você ainda pode tocar em **Parar** se não quiser que a resposta continue.

## Adicionar arquivos

Toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o chat. Cada arquivo aparece acima da caixa de mensagem. Toque em × para removê-lo. A mensagem pode conter apenas arquivos.

- Imagens (PNG, JPEG, GIF, WebP) de até 5 MB são enviadas ao modelo como imagens.
- PDFs, arquivos de texto, planilhas (CSV) e arquivos do Office de até 10 MB: a Machine lê o conteúdo e pode anexá-los a um rascunho.
- Até 5 arquivos por mensagem.

Os arquivos ficam na sua Machine, criptografados como suas mensagens. Os arquivos adicionados, mas nunca enviados, são removidos depois de um dia. Uma nova tarefa também pode incluir arquivos, usando **Nova tarefa** (consulte [Criar uma tarefa você mesmo](cards.md#make-one-yourself)).

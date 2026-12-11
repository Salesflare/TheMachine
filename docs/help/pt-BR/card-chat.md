---
title: Chat da tarefa
area: cards
summary: Pergunte sobre uma tarefa ou altere o rascunho dela em um chat que pertence a essa tarefa.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 9a467eebc7f4d2ec
---
## Abrir

Toque em **Chat** na tarefa ou selecione-a na lista da barra lateral. Toque ou clique no título para editá-lo.

Uma tarefa com opções para cada item, como **Manter** ou **Cancelar** para cada assinatura, também mostra essas opções no chat.

## E-mails no chat

Cada e-mail mostra apenas o que há de novo nele. As mensagens anteriores citadas ficam recolhidas em **Mensagens anteriores**. **Ler a conversa** abre os e-mails por inteiro.

## O que ela fez

Enquanto a tarefa está em andamento, **Trabalhando nisso…** aparece acima da caixa de mensagem, junto com os pontos de digitação no chat. Quando a assistente usa o navegador, também aparece uma miniatura da página.

O que cada execução faz aparece em uma única linha discreta, que vai contabilizando, como "Verificou 12 itens". Abra a linha para ver cada tipo de etapa uma vez, com o número de vezes que ocorreu: "Usou o navegador em example.com · 7". A linha mostra o nome do site, nunca o endereço, um comando ou um arquivo.

Com Claude Code, as etapas não aparecem no chat enquanto a tarefa está em andamento. A etapa mais recente aparece acima dos pontos de digitação, como "Lendo o e-mail", e não aparece nada acima da caixa de mensagem.

Quando a assistente para para perguntar algo, a pergunta também aparece em uma linha discreta, como "Perguntou: Envio hoje ou segunda-feira?". A mensagem abaixo mostra apenas sua resposta.

## O que perguntar

Antes de escrever, o chat pode sugerir até três opções para tocar, criadas com base nessa tarefa, como "Ofereça terça-feira às 10h em vez disso". Ao tocar em uma opção, ela vai para a caixa de mensagem, onde você pode enviar ou alterar o texto. Quando nenhuma opção específica se encaixa, não aparece nenhuma.

- Sobre a conversa, as pessoas ou o contexto: "O que pediram da última vez?"
- Para alterar o rascunho: "Deixe mais curto" ou "Mencione a nova data".

Uma pergunta recebe uma resposta e não altera o rascunho. O envio continua nos botões da tarefa: o chat nunca envia um rascunho na mesma resposta em que o escreveu. Uma alteração que você pedir e que não afete ninguém, como uma revisão em um documento, é feita na hora, sem uma confirmação extra. Qualquer coisa além do que você pediu espera sua aprovação. Uma tarefa com mais de uma etapa continua aberta até que todas sejam concluídas.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper uma mensagem aprovada. Ela continua na tarefa como rascunho. Escolha **Editar** para abri-la novamente. Quando a mensagem mostra **Enviando…**, já é tarde demais para cancelá-la por aqui.

No computador, Enter ou Ctrl+Enter (Cmd+Enter no Mac) envia a mensagem, e Shift+Enter inicia uma nova linha. No celular, use o botão de envio.

## Quando algo está errado

Avise no chat, por exemplo: "Essa pessoa não é a CEO" ou "Ela saiu da empresa". A Machine corrige a informação na origem: um cargo, uma empresa, um título, a etapa de um projeto, o projeto da tarefa ou uma regra que aprendeu. O chat mostra o que mudou, como "Corrigido: o cargo de Sam é Head of Sales, conforme a assinatura de e-mail", com **Desfazer**. Ao desfazer, o valor antigo é restaurado, a menos que tenha mudado desde então.

Seus outros rascunhos baseados no valor incorreto são refeitos, um de cada vez. No chat deles, aparece "Refazendo o rascunho após uma correção". Os rascunhos que você editou ou aprovou, assim como os que estão sendo enviados, não mudam. A resposta informa quantos há de cada tipo.

Em uma página do GBrain, só muda a seção da própria Machine. O que você escreveu nela continua igual. Quando não dá para saber de onde veio uma informação, a assistente aprende com sua observação.

## Modelo e raciocínio

Abaixo da caixa de mensagem, o chat mostra o modelo e o nível de raciocínio, como "GPT-6.2 Sol" e "Raciocínio baixo". Toque em qualquer um deles para escolher outro, somente para esse chat. Os novos chats usam o que você definiu em **Configurações**, **Modelo** (consulte [Modelo](model.md)).

**Rápido**, no fim do menu de modelos, faz os chats de tarefas responderem mais depressa, por cerca do dobro do custo (ou do consumo do seu plano). Vale para as mensagens que você envia e para Fazer, em todos os seus chats de tarefas, mas não para o trabalho em segundo plano. Por padrão, fica desativado e aparece esmaecido nos modelos que não oferecem essa opção.

## Interromper uma resposta

Enquanto uma resposta está sendo escrita, o botão de envio muda para **Parar**. Toque em **Parar** para interrompê-la na hora e manter o que foi escrito até então, com o status **Parada**. Escreva uma nova mensagem para continuar ou toque em **Tentar de novo**.

## Adicionar arquivos

Toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o chat. Cada arquivo aparece acima da caixa de mensagem. Toque em × para removê-lo. A mensagem pode conter apenas arquivos.

- Imagens (PNG, JPEG, GIF, WebP) de até 5 MB são enviadas ao modelo como imagens.
- PDFs, arquivos de texto, planilhas (CSV) e arquivos do Office de até 10 MB: a Machine lê esses arquivos e pode anexá-los a um rascunho.
- Até 5 arquivos por mensagem.

Os arquivos ficam na sua Machine, criptografados como suas mensagens. Os arquivos que você adiciona, mas nunca envia, são removidos depois de um dia. Uma nova tarefa também pode incluir arquivos, em **Nova tarefa** (consulte [Criar uma tarefa](cards.md#make-one-yourself)).

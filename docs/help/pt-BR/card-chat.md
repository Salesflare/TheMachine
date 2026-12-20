---
title: Chat da tarefa
area: cards
summary: Pergunte sobre uma tarefa ou altere o rascunho dela em um chat que pertence a essa tarefa.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2aee521cba03c5e8
---
## Abrir

Clique em **Chat** na tarefa ou escolha-a na lista da barra lateral. Tocar ou clicar no título permite editá-lo.

Uma tarefa com opções para cada item, como **Manter** ou **Cancelar** para cada assinatura, também mostra essas opções no chat.

## E-mails no chat

Cada e-mail mostra apenas o que há de novo. As mensagens anteriores citadas ficam recolhidas em **Mensagens anteriores**. **Ler a conversa** abre os e-mails na íntegra.

## O que ela fez

Enquanto a tarefa está sendo executada, aparecem pontos de digitação no chat, e **Parar** substitui o botão Enviar. Se a resposta demorar, o tempo decorrido aparece ao lado dos pontos, assim como o motivo da espera quando a IA está ocupada. Quando a tarefa usa o navegador, também aparece uma pequena imagem da página.

O que cada execução faz aparece em uma linha discreta com uma contagem, como "Verificou 12 itens". Abra a linha para ver cada tipo de etapa uma vez, com a quantidade de vezes que ocorreu: "Usou o navegador em example.com · 7". Ela mostra o nome do site, nunca o endereço, um comando ou um arquivo.

Com Claude Code, as etapas não aparecem no chat enquanto a tarefa está sendo executada. Em vez disso, a etapa mais recente aparece ao lado dos pontos de digitação, como "Lendo o e-mail".

Quando a tarefa para para perguntar algo, a pergunta também aparece em uma linha discreta, como "Perguntou: Envio hoje ou na segunda?", e sua mensagem abaixo mostra apenas a resposta.

Adiamentos consecutivos de Todoist, TickTick, Microsoft To Do ou Google Tasks aparecem em uma única linha no chat. Abra a linha para ver o horário e a origem de cada um.

## O que perguntar

Antes de escrever, o chat pode sugerir até três opções baseadas na tarefa, como "Oferecer terça-feira às 10h em vez disso". Ao tocar em uma opção, o texto aparece na caixa de mensagem para você enviar ou editar. Se nenhuma opção específica se encaixar, nenhuma será exibida.

- Sobre a conversa, as pessoas ou o contexto: "O que perguntaram da última vez?"
- Para alterar o rascunho: "Deixe mais curto" ou "Mencione a nova data".

Uma pergunta recebe uma resposta e não altera o rascunho. Para enviar, use os botões da tarefa: o chat nunca envia um rascunho na mesma resposta em que o criou. Uma alteração solicitada que não afeta mais ninguém, como uma revisão em um documento, é feita na hora, sem precisar confirmar. Qualquer coisa além do que você pediu aguarda sua aprovação. Uma tarefa com mais de uma etapa permanece aberta até que todas sejam concluídas.

Se sua Machine já enviou uma resposta ao mesmo e-mail, da mesma conta e para as mesmas pessoas, incluindo Cc e Bcc, **Já respondida** mostra quando isso aconteceu. Abra o link para conferir a tarefa anterior. Você ainda pode enviar um follow-up. A correspondência apenas do assunto nunca mostra esse aviso.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper uma mensagem aprovada. Ela continua na tarefa como rascunho. Escolha **Editar** para abri-la novamente. Depois que a mensagem mostrar **Enviando…**, já é tarde para cancelá-la aqui.

Quando você responde e adia uma conversa do Outlook, a tarefa mostra **Enviando…** e **Verificando se saiu…** enquanto o Outlook confirma o envio. Não é possível editar a resposta durante a verificação. Se o Outlook não conseguir confirmar o envio, a conversa não será adiada. Confira no Outlook antes de enviar novamente.

No computador, Enter ou Ctrl+Enter (Cmd+Enter no Mac) envia a mensagem, e Shift+Enter inicia uma nova linha. No celular, use o botão de envio.

## Quando algo está errado

Diga isso no chat, como "Essa pessoa não é CEO" ou "Ela saiu da empresa". A Machine corrige a informação na origem: um cargo, uma empresa, um título, a etapa de um projeto, o projeto da tarefa ou uma regra que aprendeu. O chat mostra o que mudou, como "Corrigido: o cargo de Sam é Head of Sales, conforme a assinatura do e-mail", com **Desfazer**. Desfazer restaura o valor anterior, a menos que ele tenha mudado desde então.

Seus outros rascunhos baseados no valor incorreto são refeitos, um de cada vez. O chat deles mostra **Refazendo o rascunho após uma correção**. Rascunhos que você editou ou aprovou, e os que estão sendo enviados, permanecem como estão. A resposta informa quantos há de cada tipo.

Em uma página do GBrain, só muda a seção da própria The Machine. O que você escreveu nela permanece. Quando não é possível identificar a origem de algo, a Machine aprende com sua observação.

## Modelo e raciocínio

Abaixo da caixa de mensagem, o chat mostra o modelo e o nível de raciocínio, como "GPT-6.2 Sol" e "Raciocínio baixo". Toque em um deles para escolher outro, apenas para este chat. Novos chats usam o que você definiu em **Configurações**, **Modelo** (consulte [Modelo](model.md)).

**Rápido**, no fim do menu de modelos, faz os chats de tarefas responderem mais depressa, por cerca do dobro do custo (ou do dobro do seu plano). Isso vale para as mensagens que você envia e para Fazer, em todos os seus chats de tarefas, nunca para o trabalho em segundo plano. A opção fica desativada por padrão e aparece esmaecida nos modelos que não oferecem esse recurso.

## Parar uma resposta

Enquanto uma resposta está sendo escrita, o botão de envio muda para **Parar**. Parar encerra a resposta na hora e mantém o que foi escrito até então, marcado como **Parada**. Escreva uma nova mensagem para continuar ou toque em **Tentar de novo**.

Se o serviço de IA estiver sobrecarregado ou parar de responder por um momento, o chat explica o motivo e continua sozinho. Você ainda pode tocar em **Parar** se não quiser que ele continue.

## Adicionar arquivos

Toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o chat. Cada arquivo aparece acima da caixa de mensagem, e × remove o arquivo. A mensagem pode conter apenas arquivos.

- Imagens (PNG, JPEG, GIF, WebP) de até 5 MB são enviadas ao modelo como imagens.
- PDFs, arquivos de texto, planilhas (CSV) e arquivos do Office de até 10 MB: a Machine os lê e pode anexá-los a um rascunho.
- Até 5 arquivos por mensagem.

Os arquivos ficam na sua Machine, criptografados como suas mensagens. Os arquivos que você adiciona, mas nunca envia, são removidos após um dia. Uma nova tarefa também pode incluir arquivos, usando **Nova tarefa** (consulte [Criar uma tarefa por conta própria](cards.md#make-one-yourself)).

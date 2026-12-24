---
title: Chat da tarefa
area: cards
summary: Pergunte sobre uma tarefa ou altere o rascunho dela no chat vinculado à tarefa.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, machine/learning/corrections.py
order: 4
translated: c108c2e81deb587d
---
## Abrir

Pressione **Chat** na tarefa ou escolha-a na lista da barra lateral. Toque ou clique no título para editá-lo.

Uma tarefa com uma opção por item, como **Manter** ou **Cancelar** para cada assinatura, também mostra essas opções no chat.

## E-mails no chat

Cada e-mail mostra apenas o que há de novo. As mensagens anteriores citadas ficam recolhidas em **Mensagens anteriores**. **Ler a conversa** abre os e-mails na íntegra.

## O que aconteceu

Enquanto a assistente trabalha, aparecem pontos de digitação no chat e **Parar** substitui o botão Enviar. Se a resposta demorar, o tempo decorrido aparece ao lado dos pontos, assim como o motivo da espera quando a IA está ocupada. Quando ela usa o navegador, também aparece uma pequena imagem da página.

O que cada execução faz aparece em uma linha discreta com uma contagem, como "Verificou 12 itens". Abra a linha para ver cada tipo de etapa uma vez, com a quantidade de vezes: "Usou o navegador em example.com · 7". Ela indica o nome do site, nunca o endereço, um comando ou um arquivo.

Com Claude Code, as etapas não aparecem no chat enquanto ele trabalha. Em vez disso, a etapa mais recente aparece ao lado dos pontos de digitação, como "Lendo o e-mail".

Quando a assistente para para perguntar algo, a pergunta também aparece em uma linha discreta, como "Perguntou: Envio hoje ou na segunda?", e sua mensagem logo abaixo mostra apenas sua resposta.

Adiamentos consecutivos de Todoist, TickTick, Microsoft To Do ou Google Tasks aparecem em uma única linha no chat. Abra a linha para ver o horário e a origem de cada um.

## O que perguntar

Antes de você escrever, o chat pode sugerir até três opções com base nesta tarefa, como "Ofereça terça-feira às 10h em vez disso". Ao tocar em uma opção, ela aparece na caixa de mensagem para você enviar ou alterar. Quando nenhuma opção específica se encaixa, nenhuma é exibida.

- Sobre a conversa, as pessoas ou o contexto: "O que perguntaram da última vez?"
- Para alterar o rascunho: "Deixe mais curto" ou "Mencione a nova data".

Uma pergunta recebe uma resposta e não altera o rascunho. O envio continua sendo feito pelos botões da tarefa: o chat nunca envia um rascunho na mesma resposta em que o escreveu. Uma alteração que você pedir e que não afete mais ninguém, como uma limpeza em um documento, é feita na hora, sem confirmação adicional. Qualquer coisa além do que você pediu espera sua aprovação. Uma tarefa com mais de uma etapa permanece aberta até que todas sejam concluídas.

Se sua Machine já enviou uma resposta ao mesmo e-mail, da mesma conta e para as mesmas pessoas, incluindo Cc e Bcc, **Já respondido** mostra quando isso aconteceu. Abra o link para conferir a tarefa anterior. Você ainda pode fazer follow-up. A observação nunca aparece apenas por causa de um assunto igual.

Escolha **Cancelar** ao lado de **Aguardando envio** para interromper uma mensagem aprovada. Ela continua na tarefa como rascunho. Escolha **Editar** para abri-la novamente. Quando a mensagem mostrar **Enviando…**, já é tarde demais para cancelar por aqui.

Ao responder e adiar uma conversa do Outlook, a tarefa mostra **Enviando…** e **Verificando se saiu…** enquanto o Outlook confirma a resposta. Não é possível editar a resposta durante a verificação. Se o Outlook não conseguir confirmá-la, a conversa não será adiada. Confira o Outlook antes de enviar novamente.

No computador, Enter ou Ctrl+Enter (Cmd+Enter no Mac) envia a mensagem, e Shift+Enter inicia uma nova linha. No celular, use o botão de envio.

## Quando algo está errado

Diga isso no chat, como "Essa pessoa não é CEO" ou "Ela saiu da empresa". A Machine corrige a informação na origem: um cargo, uma empresa, um título, a etapa de um projeto, o projeto da tarefa ou uma regra que aprendeu. O chat mostra o que mudou, como "Corrigido: o cargo de Sam é Head of Sales, de acordo com a assinatura do e-mail", com **Desfazer**. Desfazer restaura o valor anterior, a menos que ele tenha mudado desde então.

Seus outros rascunhos baseados no valor errado são refeitos, um de cada vez. O chat deles mostra **Refazendo o rascunho após uma correção**. Os rascunhos que você editou ou aprovou, e os que estão sendo enviados, permanecem como estão. A resposta informa quantos há de cada tipo.

Em uma página do GBrain, apenas a seção da própria The Machine é alterada. O que você escreveu nela permanece. Quando não consegue identificar a origem de algo, a assistente aprende com sua observação.

## Modelo e raciocínio

Abaixo da caixa de mensagem, o chat mostra o modelo e o nível de raciocínio, como "GPT-6.2 Sol" e "Raciocínio baixo". Toque em um deles para escolher outra opção apenas para este chat. Novos chats usam o que você definiu em **Configurações**, **Modelo** (consulte [Modelo](model.md)).

**Rápido**, no fim do menu de modelos, faz os chats de tarefas responderem mais depressa, por cerca do dobro do custo (ou pelo dobro do seu plano). Isso se aplica às mensagens que você envia e a **Fazer**, em todos os seus chats de tarefas, mas nunca ao trabalho em segundo plano. A opção vem desativada por padrão e fica acinzentada para modelos que não a oferecem.

## Parar uma resposta

Enquanto uma resposta está sendo escrita, o botão de envio se transforma em **Parar**. Parar encerra a resposta imediatamente e mantém o que já foi escrito, marcado como **Parada**. Escreva uma nova mensagem para continuar ou toque em **Tentar de novo**.

Se o serviço de IA estiver sobrecarregado ou parar de responder por um breve período, o chat informa o motivo e continua sozinho. Você ainda pode pressionar **Parar** se não quiser que a resposta continue.

## Adicionar arquivos

Toque no clipe de papel, cole uma captura de tela ou arraste arquivos para o chat. Cada arquivo aparece acima da caixa de mensagem, e × o remove. A mensagem pode conter apenas arquivos.

- Imagens (PNG, JPEG, GIF, WebP) de até 5 MB são enviadas ao modelo como imagens.
- PDFs, arquivos de texto, planilhas (CSV) e arquivos do Office de até 10 MB: a Machine lê esses arquivos e pode anexá-los a um rascunho.
- Até 5 arquivos por mensagem.

Os arquivos ficam na sua Machine, criptografados como suas mensagens. Os arquivos que você adicionar, mas nunca enviar, são removidos depois de um dia. Uma nova tarefa também pode incluir arquivos, em **Nova tarefa** (consulte [Criar uma tarefa por conta própria](cards.md#make-one-yourself)).

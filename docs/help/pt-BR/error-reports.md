---
title: Relatórios de erro
area: security
summary: Quando algo dá errado, sua Machine informa à equipe da The Machine o que falhou e onde isso aconteceu no código. Ela nunca envia suas mensagens, nomes ou endereços.
covers: error-reports
code: machine/error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 8b0d806689c08c28
---
## O que são

Quando algo dá errado na The Machine, sua Machine envia à nossa equipe uma nota curta e anônima sobre o erro, para que possamos corrigi-lo antes que alguém o relate. O envio fica ativado por padrão e requer a [The Machine Network](/network).

## O que é enviado

Somente estas informações, para cada tipo de erro:

- o tipo de erro, como `KeyError`, e, se for um erro no próprio serviço da The Machine, a etapa em que ocorreu;
- em uma sincronização ou na página do app, a mensagem com os dados específicos removidos: números, IDs, trechos entre aspas, endereços de e-mail, links, caminhos de arquivos, chaves e qualquer palavra que possa ser um nome. Um erro no próprio serviço não envia nenhuma mensagem;
- em que parte do código da The Machine aconteceu, nunca uma pasta do seu computador;
- a versão do app, quantas vezes aconteceu e quando aconteceu pela primeira e pela última vez.

Por exemplo: `IndexError.fault_event`, em `machine/faults.py:fault_event:246`, versão `05b17ee6ac79`, 1 vez.

## O que nunca é enviado

O conteúdo das suas mensagens, tarefas, rascunhos ou chats. Nomes, endereços de e-mail, números de telefone, links ou senhas. A conta ou a pessoa relacionada ao erro.

## De onde vêm os erros

- tarefas em segundo plano: verificações de novas mensagens, preparação de tarefas, chats, conexões e sincronizações;
- o painel, no navegador ou no app, incluindo os erros exibidos;
- solicitações do painel que falham ou expiram: qual solicitação, nunca o que ela enviou;
- trabalhos do agente de programação que falham: somente a ferramenta e o tipo de falha, como sessão encerrada ou limite de uso, descritos com nossas próprias palavras;
- o teste rápido da sua IA quando falha: o erro da IA, com os dados específicos removidos;
- a atualização noturna no seu computador quando falha ou fica atrasada: somente a etapa ou o motivo.

Uma verificação interrompida porque o plano da sua IA atingiu o limite de uso não é um erro e não é enviada: ela aguarda a redefinição do limite. O mesmo vale para uma falha porque sua IA está desconectada: **Precisa de você** pede que você entre novamente. Também não é enviado um erro causado pela recusa do provedor à sua própria chave de API ou pela falta de créditos na conta: **Precisa de você** informa o que corrigir.

Quando a conexão com Signal, WhatsApp ou Telegram é interrompida até você vinculá-la novamente, isso é contado uma vez, quando a conexão cai, e não a cada sincronização. O cartão da conexão em **Conexões** pede que você a vincule novamente.

Um conector que você adicionou por conta própria (seu próprio arquivo em `connectors/`) envia somente o nome do serviço e o rótulo do erro, como `notes` e `notes_http: HTTP unauthorized`, para que possamos ajudar a corrigi-lo. Nenhuma outra informação do código é enviada. O cartão da conexão mostra o erro completo.

Erros repetidos são contabilizados, mas não são enviados novamente. No máximo, um lote é enviado a cada 10 minutos. Nós os guardamos por 30 dias.

## Intervalos

As tarefas em segundo plano aguardam quando os limites do plano da sua IA estão quase no fim, para deixar espaço para seus próprios chats (veja [Seu modelo de IA](model.md)).

Enquanto os relatórios de erro são enviados, sua Machine também nos informa uma vez por dia quantas vezes isso aconteceu: por pausa, o horário, qual limite, por quanto tempo e quantas tarefas aguardaram. Nada sobre quais eram as tarefas.

## Desativar

Em **Configurações** > **Segurança**, desative **Ajudar a melhorar a The Machine**. Isso também interrompe o envio de [aprendizados e votos](share-learnings.md) e o registro de assuntos da ajuda. Nada mais é registrado ou enviado, e o que estava aguardando é excluído. Os erros continuam aparecendo na sua Machine, que pode sugerir uma solução.

Veja [Segurança e privacidade](security-and-privacy.md).

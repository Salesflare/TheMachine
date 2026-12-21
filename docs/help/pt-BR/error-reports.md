---
title: Relatórios de erro
area: security
summary: Quando algo dá errado, sua Machine informa à equipe da The Machine o que falhou e onde no código. Nunca envia suas mensagens, nomes ou endereços.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: e0deabf5ef852e6f
---
## O que é

Quando algo dá errado na The Machine, sua Machine envia à nossa equipe uma nota curta e anônima sobre o erro. Assim, podemos corrigir o problema antes que alguém o relate. O envio fica ativado por padrão e precisa da [The Machine Network](/network).

## O que é enviado

Somente estas informações, para cada tipo de erro:

- o tipo de erro, como `KeyError`, e, se o erro ocorrer no próprio serviço da The Machine, a etapa que falhou;
- se o erro ocorrer durante uma sincronização ou na página do app, a mensagem sem informações específicas, como números, identificadores, trechos entre aspas, endereços de e-mail, links, caminhos de arquivos, chaves e qualquer palavra que possa ser um nome. Se o erro ocorrer no próprio serviço, nenhuma mensagem é enviada;
- o local do código da The Machine em que o erro ocorreu, nunca uma pasta do seu computador;
- a versão do app, quantas vezes o erro ocorreu e quando aconteceu pela primeira e pela última vez.

Por exemplo: `IndexError.fault_event`, em `machine/faults.py:fault_event:246`, versão `05b17ee6ac79`, 1 vez.

## O que nunca é enviado

O conteúdo das suas mensagens, tarefas, rascunhos ou chats. Nomes, endereços de e-mail, números de telefone, links ou senhas. A conta ou a pessoa a que o erro se referia.

## De onde vêm os erros

- tarefas em segundo plano: verificação de novas mensagens, preparação de tarefas, chats, conexões e sincronizações;
- o painel, no navegador ou no app, incluindo os erros exibidos;
- solicitações do painel que falham ou atingem o tempo limite: qual solicitação, nunca o que ela enviou;
- tarefas de agentes de programação que falham: apenas a ferramenta e o tipo de falha, como sessão encerrada ou limite de uso, descritos com nossos próprios termos;
- o teste rápido da sua IA quando falha: o erro da IA, sem informações específicas;
- a atualização noturna no seu computador quando falha ou fica atrasada: apenas a etapa ou o motivo.

Uma verificação interrompida porque o plano da sua IA atingiu o limite de uso não é um erro e não é enviada. Ela aguarda a redefinição do limite. O mesmo vale para uma verificação que falhou porque sua IA está desconectada: **Precisa de você** pede que você entre novamente. Também não é enviado um erro causado pela recusa da sua própria chave de API pelo provedor ou pela falta de créditos na conta dele: **Precisa de você** informa o que corrigir.

Quando o Signal, o WhatsApp ou o Telegram para de funcionar até você conectar de novo, isso é contabilizado uma vez, quando acontece, e não a cada sincronização. O cartão da conexão em **Conexões** pede que você conecte o serviço novamente.

Um conector que você adicionou por conta própria, ou seja, seu próprio arquivo em `connectors/`, envia apenas o nome do serviço e o rótulo do erro, como `notes` e `notes_http: HTTP unauthorized`, para que possamos ajudar a corrigir o problema. Nenhuma outra informação do código é enviada. O cartão da conexão mostra o erro completo.

Erros repetidos são contabilizados, mas não são enviados novamente. No máximo, um lote é enviado a cada 10 minutos. Guardamos os relatórios por 30 dias.

## Limites de envio

As tarefas em segundo plano aguardam quando os limites do plano da sua IA estão perto de se esgotar, para deixar espaço para seus próprios chats (consulte [Seu modelo de IA](model.md)).

Com o envio de relatórios de erro ativado, sua Machine também nos informa uma vez por dia com que frequência isso aconteceu: para cada pausa, o horário, o limite envolvido, a duração e quantas tarefas aguardaram. Nenhuma informação sobre o conteúdo das tarefas é enviada.

## Desativar o envio

Em **Configurações**, abra **Segurança** e desative **Enviar relatórios de erro**. Nenhuma outra informação é registrada ou enviada, e os relatórios que estavam aguardando são excluídos. Os erros ainda aparecem na sua Machine, que pode sugerir uma solução.

Consulte [Segurança e privacidade](security-and-privacy.md).

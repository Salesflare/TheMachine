---
title: Relatórios de erro
area: security
summary: Quando algo dá errado, sua Machine informa à equipe da The Machine o que falhou e onde no código. Nunca envia suas mensagens, nomes ou endereços.
covers: error-reports
code: error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 7a625ebd267ef0ac
---
## O que são

Quando algo dá errado na The Machine, sua Machine envia à nossa equipe um aviso curto e anônimo sobre o erro, para que possamos corrigir antes que alguém o relate. O envio fica ativado por padrão e requer a [The Machine Network](/network).

## O que é enviado

Somente estas informações, para cada tipo de erro:

- o tipo de erro, como `KeyError`, e, se o erro ocorrer em um serviço da própria The Machine, a etapa em que aconteceu;
- em uma sincronização ou na página do app, a mensagem de erro sem informações específicas: números, IDs, trechos entre aspas, endereços de e-mail, links, caminhos de arquivos, chaves e qualquer palavra que possa ser um nome. Um erro no próprio serviço não envia nenhuma mensagem;
- o local em que o erro ocorreu no código da própria The Machine, nunca uma pasta do seu computador;
- a versão do app, quantas vezes ocorreu e quando ocorreu pela primeira e pela última vez.

Por exemplo: `IndexError.fault_event`, em `machine/faults.py:fault_event:246`, versão `05b17ee6ac79`, 1 vez.

## O que nunca é enviado

O conteúdo das suas mensagens, tarefas, rascunhos ou chats. Nomes, endereços de e-mail, números de telefone, links ou senhas. A conta ou a pessoa a que se referia.

## De onde vêm os erros

- tarefas em segundo plano: verificações de novas mensagens, preparação de tarefas, chats, conexões e sincronizações;
- o painel, no navegador ou no app, incluindo erros que ele mostrou;
- solicitações do painel que falham ou atingem o tempo limite: qual solicitação falhou, nunca o que ela enviou;
- tarefas de agentes de programação que falham: somente a ferramenta e o tipo de falha, como sessão encerrada ou limite de uso, descritos com nossas próprias palavras;
- o teste rápido da sua IA quando falha: o erro da IA, sem informações específicas;
- a atualização noturna no seu computador quando falha ou fica atrasada: somente a etapa ou o motivo.

Uma verificação que parou por causa do limite de uso do seu plano de IA não é um erro e não é enviada: ela aguarda a redefinição do limite. O mesmo vale para uma verificação que falhou porque sua IA está desconectada: **Precisa de você** pede que você entre novamente. Também não é enviado um erro causado pela recusa do seu provedor em aceitar sua própria chave de API ou pela falta de créditos na conta: **Precisa de você** informa o que corrigir.

Quando o Signal, o WhatsApp ou o Telegram para de funcionar até você conectá-lo novamente, isso é contabilizado uma vez, quando para, e não a cada sincronização. O cartão da conexão em **Conexões** pede que você conecte o serviço novamente.

Um conector que você adicionou por conta própria, com um arquivo seu em `connectors/`, envia somente o nome do serviço e o rótulo do erro, como `notes` e `notes_http: HTTP unauthorized`, para que possamos ajudar a corrigi-lo. Nada mais do código é enviado. O cartão da conexão mostra o erro completo.

Erros repetidos são contabilizados, mas não são enviados novamente. No máximo, um lote é enviado a cada 10 minutos. Mantemos os relatórios por 30 dias.

## Limites de uso

As tarefas em segundo plano aguardam quando os limites do seu plano de IA estão quase no fim, para deixar espaço para seus próprios chats (veja [Seu modelo de IA](model.md)).

Com os relatórios de erro ativados, sua Machine também nos informa uma vez por dia com que frequência isso aconteceu: para cada pausa, a hora, o limite atingido, a duração e quantas tarefas aguardaram. Nenhuma informação sobre o conteúdo das tarefas é enviada.

## Desativar

Em **Configurações**, abra **Segurança** e desative **Enviar relatórios de erro**. Nada mais será registrado ou enviado, e os relatórios que estavam aguardando serão excluídos. Os erros ainda aparecem na sua própria Machine, que pode sugerir uma solução.

Veja [Segurança e privacidade](security-and-privacy.md).

---
title: Relatórios de erro
area: security
summary: Quando algo dá errado, sua Machine informa à equipe da The Machine o que falhou e onde no código. Nunca envia suas mensagens, nomes ou endereços.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: da0ef0291f378c40
---
## O que são

Quando algo dá errado na The Machine, sua Machine envia à nossa equipe uma nota curta e anônima sobre o erro, para podermos corrigir antes que alguém o relate. O envio fica ativado por padrão e requer a [The Machine Network](/network).

## O que é enviado

Somente estas informações, por tipo de erro:

- o tipo de erro, como `KeyError`, e, se o erro ocorrer no próprio serviço da The Machine, a etapa em que aconteceu;
- se for uma sincronização ou uma página do app, a mensagem com tudo que possa identificar algo removido: números, IDs, texto entre aspas, endereços de e-mail, links, caminhos de arquivos, chaves e qualquer palavra que possa ser um nome. Um erro no próprio serviço não envia nenhuma mensagem;
- onde o erro aconteceu no código da própria The Machine, nunca em uma pasta do seu computador;
- a versão do app, quantas vezes aconteceu e quando ocorreu a primeira e a última vez.

Por exemplo: `IndexError.fault_event`, em `machine/faults.py:fault_event:246`, versão `05b17ee6ac79`, 1 vez.

## O que nunca é enviado

O conteúdo das suas mensagens, tarefas, rascunhos ou chats. Nomes, endereços de e-mail, números de telefone, links ou senhas. A conta ou a pessoa envolvida.

## De onde vêm os erros

- tarefas em segundo plano: verificações de novas mensagens, preparação de tarefas, chat, conexões e sincronizações;
- o painel, no navegador ou no app, incluindo erros exibidos para você;
- solicitações do painel que falham ou expiram: qual solicitação, nunca o que ela enviou;
- tarefas de agentes de programação que falham: somente a ferramenta e o tipo de falha, como sessão encerrada ou limite de uso, descritos com nossas próprias palavras;
- o teste rápido da sua IA quando ela falha: o erro da IA, com tudo que possa identificar algo removido;
- a atualização noturna no seu computador quando falha ou fica atrasada: somente a etapa ou o motivo.

Uma verificação que parou por causa do limite de uso do plano da sua IA não é um erro e não é enviada. Ela aguarda a renovação do limite. O mesmo vale para uma verificação que falhou porque a sessão da sua IA foi encerrada: **Precisa de você** pede que você entre novamente.

Quando o Signal, o WhatsApp ou o Telegram para de funcionar até você conectar de novo, isso é contado uma vez, quando para, e não a cada sincronização. O cartão dele em **Conexões** pede que você conecte novamente.

Um conector que você adicionou, ou seja, seu próprio arquivo em `connectors/`, envia somente o nome do serviço e o rótulo do erro, como `notes` e `notes_http: HTTP unauthorized`, para podermos ajudar a corrigir o problema. Nenhuma outra informação do código é enviada. O cartão da conexão mostra o erro completo.

Erros repetidos são contabilizados, mas não são enviados novamente. No máximo, um lote é enviado a cada 10 minutos. Os dados são mantidos por 30 dias.

## Limites de uso

As tarefas em segundo plano aguardam quando os limites do plano da sua IA estão perto de acabar, para reservar espaço para seus próprios chats (veja [Seu modelo de IA](model.md)).

Com os relatórios de erro ativados, sua Machine também nos informa uma vez por dia com que frequência isso aconteceu: para cada pausa, a hora, o limite envolvido, quanto tempo durou e quantas tarefas aguardaram. Nada sobre o conteúdo das tarefas é enviado.

## Desativar

Em **Configurações**, **Segurança**, desative **Enviar relatórios de erro**. Nenhum outro dado será registrado ou enviado, e o que estiver aguardando será excluído. Os erros ainda aparecem na sua Machine, que pode sugerir uma correção.

Veja [Segurança e privacidade](security-and-privacy.md).

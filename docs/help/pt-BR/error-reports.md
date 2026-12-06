---
title: Relatórios de erro
area: security
summary: Quando algo dá errado, sua Machine conta à equipe da The Machine o que falhou e onde no código. Nunca envia suas mensagens, nomes ou endereços.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: cb79f8a995350fdb
---
## O que é

Quando algo na The Machine dá errado, sua Machine envia à nossa equipe uma nota curta e anônima sobre o erro, para podermos corrigir antes que alguém o relate. O envio fica ativado por padrão e precisa da [The Machine Network](/network).

## O que é enviado

Somente estas informações, para cada tipo de erro:

- o tipo de erro, como `KeyError`, e, quando o erro acontece no próprio serviço da The Machine, a etapa em que ocorreu;
- no caso de uma sincronização ou da página do app, a mensagem, com todos os dados específicos removidos: números, IDs, trechos entre aspas, endereços de e-mail, links, caminhos de arquivos, chaves e qualquer palavra que possa ser um nome. Erros no próprio serviço não enviam mensagem alguma;
- onde o erro aconteceu no código da própria The Machine, nunca uma pasta do seu computador;
- a versão do app, quantas vezes aconteceu e quando ocorreu a primeira e a última vez.

Por exemplo: `IndexError.fault_event`, em `machine/faults.py:fault_event:246`, versão `05b17ee6ac79`, 1 vez.

## O que nunca é enviado

O conteúdo das suas mensagens, tarefas, rascunhos ou chats. Nomes, endereços de e-mail, números de telefone, links ou senhas. A conta ou a pessoa a que se referia.

## De onde vêm os erros

- tarefas em segundo plano: verificações de novas mensagens, preparação de tarefas, chats, conexões e sincronizações;
- o painel, no navegador ou no app, incluindo erros exibidos para você;
- solicitações do painel que falham ou expiram: qual solicitação, nunca o que ela enviou;
- tarefas de agentes de programação que falham: somente a ferramenta e o tipo de falha, como sessão encerrada ou limite de uso, descritos com nossas próprias palavras;
- o teste rápido da sua IA quando ela falha: o erro da IA, com todos os dados específicos removidos.

Uma verificação interrompida pelo limite de uso do seu plano de IA não é um erro e não é enviada: ela aguarda até o limite ser redefinido. O mesmo vale para uma verificação que falhou porque sua IA está desconectada: **Precisa de você** pede que você entre na conta novamente.

Quando Signal, WhatsApp ou Telegram para de funcionar até você vincular de novo, isso é contabilizado uma vez, quando para, e não a cada sincronização. O cartão do app em **Conexões** pede que você o vincule novamente.

Uma integração que você adicionou, usando seu próprio arquivo em `connectors/`, envia somente o nome do serviço e o rótulo do erro, como `notes` e `notes_http: HTTP unauthorized`, para podermos ajudar a corrigir o problema. Nenhum outro dado do código é enviado. O cartão da conexão mostra o erro completo.

Erros repetidos são contabilizados, mas não enviados novamente. É enviado no máximo um lote a cada 10 minutos. Os dados são mantidos por 30 dias.

## Ritmo

As tarefas em segundo plano aguardam quando os limites do seu plano de IA estão perto de acabar, para deixar espaço para seus próprios chats (consulte [Seu modelo de IA](model.md)).

Com o envio de relatórios de erro ativado, sua Machine também nos informa uma vez por dia quantas vezes isso aconteceu: para cada pausa, a hora, qual limite foi atingido, quanto tempo durou e quantas tarefas aguardaram. Nada sobre o que eram essas tarefas.

## Desativar

Em **Configurações**, **Segurança**, desative **Enviar relatórios de erro**. Nenhum outro dado será registrado ou enviado, e o que estiver aguardando será excluído. Os erros ainda aparecem na sua Machine, que pode sugerir uma solução.

Consulte [Segurança e privacidade](security-and-privacy.md).

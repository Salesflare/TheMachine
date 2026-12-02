---
title: Relatórios de erro
area: security
summary: Quando algo dá errado, sua Machine conta à equipe da The Machine o que falhou e onde no código. Nunca envia suas mensagens, nomes ou endereços.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 43c733744b51931a
---
## O que são

Quando algo dá errado na The Machine, sua Machine envia à nossa equipe uma nota curta e anônima sobre o erro, para que possamos corrigi-lo antes que alguém o relate. Esse recurso vem ativado por padrão e precisa da [The Machine Network](/network).

## O que é enviado

Somente estas informações, para cada tipo de erro:

- o tipo de erro, como `KeyError`, e, se o erro for no próprio serviço da The Machine, a etapa em que ocorreu;
- no caso de uma sincronização ou da página do app, a mensagem, sem informações específicas: números, IDs, textos entre aspas, endereços de e-mail, links, caminhos de arquivos, chaves e qualquer palavra que possa ser um nome. Um erro no próprio serviço não envia nenhuma mensagem;
- onde o erro ocorreu no código da The Machine, nunca em uma pasta do seu computador;
- a versão do app, quantas vezes aconteceu e quando ocorreu a primeira e a última vez.

Por exemplo: `IndexError.fault_event`, em `machine/faults.py:fault_event:246`, versão `05b17ee6ac79`, 1 vez.

## O que nunca é enviado

O conteúdo das suas mensagens, tarefas, rascunhos ou chats. Nomes, endereços de e-mail, números de telefone, links ou senhas. A conta ou a pessoa envolvida.

## De onde vêm os erros

- tarefas em segundo plano: verificações de novas mensagens, preparação de tarefas, chats, conexões e sincronizações;
- o painel, no navegador ou no app, incluindo erros exibidos para você;
- solicitações do painel que falham ou expiram: qual solicitação, nunca o que ela enviou;
- tarefas de agentes de programação que falham: somente a ferramenta e o tipo de falha;
- o teste rápido da sua IA quando falha: o erro da IA, sem informações específicas.

Uma verificação interrompida porque seu plano de IA atingiu o limite de uso não é um erro e não é enviada. Ela aguarda a renovação do limite. O mesmo vale para uma verificação que falhou porque sua IA está desconectada: **Precisa de você** pede que você entre novamente.

Um conector que você adicionou por conta própria (seu próprio arquivo em `connectors/`) envia somente o nome do serviço e o rótulo do erro, como `notes` e `notes_http: HTTP unauthorized`, para que possamos ajudar a corrigir o problema. Nada mais do código é enviado. O cartão da conexão mostra o erro completo.

Erros repetidos são contabilizados, mas não são enviados de novo. No máximo, um lote é enviado a cada 10 minutos. Mantemos os dados por 30 dias.

## Limites de uso

As tarefas em segundo plano aguardam quando os limites do seu plano de IA estão perto de ser atingidos, para deixar espaço para seus próprios chats (veja [Seu modelo de IA](model.md)).

Com os relatórios de erro ativados, sua Machine também nos informa uma vez por dia com que frequência isso aconteceu: para cada pausa, a hora, o limite atingido, a duração e quantas tarefas aguardaram. Nada sobre o conteúdo das tarefas.

## Desativar

Em **Configurações**, **Segurança**, desative **Enviar relatórios de erro**. Nada mais é registrado ou enviado, e o que estava aguardando é excluído. Os erros continuam aparecendo na sua Machine, que pode sugerir uma correção.

Veja [Segurança e privacidade](security-and-privacy.md).

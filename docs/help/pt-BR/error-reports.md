---
title: Relatórios de erro
area: security
summary: Quando algo dá errado, sua Machine informa à equipe da The Machine o que falhou e onde no código. Nunca informa suas mensagens, nomes ou endereços.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 14aa05877f25473b
---
## O que é

Quando algo dá errado na The Machine, sua Machine envia à nossa equipe uma nota curta e anônima sobre o erro, para que possamos corrigi-lo antes que alguém o relate. O envio fica ativado por padrão e precisa da [The Machine Network](/network).

## O que é enviado

Somente estas informações, para cada tipo de erro:

- o tipo de erro, como `KeyError`, e, se o erro ocorrer no serviço da própria The Machine, a etapa em que ele aconteceu;
- se for uma sincronização ou uma página do app, a mensagem com qualquer dado específico removido: números, IDs, texto entre aspas, endereços de e-mail, links, caminhos de arquivos, chaves e qualquer palavra que possa ser um nome. Um erro no próprio serviço não envia nenhuma mensagem;
- onde o erro aconteceu no código da própria The Machine, nunca em uma pasta do seu computador;
- a versão do app, quantas vezes aconteceu e quando ocorreu pela primeira e pela última vez.

Por exemplo: `IndexError.fault_event`, em `machine/faults.py:fault_event:246`, versão `05b17ee6ac79`, 1 vez.

## O que nunca é enviado

O conteúdo das suas mensagens, tarefas, rascunhos ou chats. Nomes, endereços de e-mail, números de telefone, links ou senhas. A conta ou a pessoa envolvida.

## De onde vêm os erros

- tarefas em segundo plano: verificações de novas mensagens, preparação de tarefas, chat, conexões e sincronizações;
- o painel, no navegador ou no app, incluindo erros que apareceram para você;
- solicitações do painel que falham ou atingem o tempo limite: qual solicitação falhou, nunca o que ela enviou;
- tarefas de agentes de programação que falham: somente a ferramenta e o tipo de falha;
- o teste rápido da sua IA quando falha: o erro da IA, com qualquer dado específico removido.

Uma verificação interrompida porque o limite de uso do seu plano de IA foi atingido não é um erro e não é enviada: ela aguarda a renovação do limite. O mesmo vale para uma verificação que falhou porque sua IA está desconectada: **Precisa de você** pede que você entre novamente.

Quando Signal, WhatsApp ou Telegram para de funcionar até você conectar o serviço novamente, isso é contabilizado uma vez, quando para, e não a cada sincronização. O cartão do serviço em **Conexões** pede que você conecte de novo.

Um conector que você adicionou por conta própria (seu próprio arquivo em `connectors/`) envia somente o nome do serviço e o rótulo do erro, como `notes` e `notes_http: HTTP unauthorized`, para que possamos ajudar a corrigir o problema. Nada mais do código é enviado. O cartão da conexão mostra o erro completo.

Erros repetidos são contabilizados, mas não são enviados novamente. No máximo, um lote é enviado a cada 10 minutos. Mantemos os dados por 30 dias.

## Ritmo

As tarefas em segundo plano aguardam quando os limites do seu plano de IA estão quase no fim, para deixar espaço para seus próprios chats (consulte [Seu modelo de IA](model.md)).

Com os relatórios de erro ativados, sua Machine também nos informa uma vez por dia com que frequência isso aconteceu: para cada pausa, a hora, qual limite foi atingido, quanto tempo durou e quantas tarefas ficaram aguardando. Nada sobre o que eram as tarefas.

## Desativar

Em **Configurações**, **Segurança**, desative **Enviar relatórios de erro**. Nada mais será registrado ou enviado, e o que estava aguardando será apagado. Os erros ainda aparecem na sua Machine, que pode sugerir uma correção.

Consulte [Segurança e privacidade](security-and-privacy.md).

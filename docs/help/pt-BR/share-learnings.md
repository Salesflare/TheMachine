---
title: Compartilhe aprendizados com a equipe
area: security
summary: No máximo uma vez por dia, sua Machine envia alguns aprendizados gerais para a equipe da The Machine e vota em aprendizados de outras Machines.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
translated: e9c729ea48da8198
---
## O que é

No máximo uma vez por dia, quando há algo novo, sua Machine transforma o que aprendeu com você em alguns aprendizados gerais que podem tornar a The Machine melhor para todo mundo. Por exemplo: "Rascunhos para pessoas que ainda não conhecem o contexto devem apresentá-lo primeiro." Ela nunca oferece o mesmo aprendizado duas vezes.

Cada aprendizado vem com 1 a 3 casos de uso: uma situação, o que você faz e o que deve acontecer. Por exemplo: uma primeira resposta a um cliente que ainda não conhece você; você abre o rascunho; ele diz quem você é antes de fazer o pedido. A equipe usa esses casos como base.

## O que é enviado e o que nunca é

- Só o padrão geral, com um exemplo curto e fictício se ajudar.
- Nada de conversas que você definiu como **Só você**, nem de conversas com alguém que você mantém em sigilo.
- Nomes, endereços de e-mail, links, números de telefone, datas e valores são removidos da melhor forma possível. Cada aprendizado informa o que foi removido.
- Os casos de uso passam por uma verificação mais rigorosa: sem citações e sem nomes. Um caso que não passar fica de fora, mesmo depois que você o editar.
- A filtragem pode deixar passar alguns detalhes. Quando sua Machine perguntar, leia o texto exato antes de tocar em **Enviar**.
- Um log de erros só é incluído quando você marca **Adicionar o log de erros**. Leia esse trecho também.

## Quando aparece a pergunta

Os aprendizados são enviados automaticamente, a menos que você tenha escolhido receber uma pergunta ou que venham de tarefas Pessoais (veja abaixo).

Quando sua Machine perguntar, uma notificação em **Aprendizado**, **Compartilhado** diz: “Compartilhar 3 aprendizados com a equipe da The Machine?” Toque em **Revisar** para ver exatamente o que seria enviado. Edite ou remova qualquer aprendizado ou caso de uso (cada aprendizado precisa manter pelo menos um) e toque em **Enviar**. Ou escolha **Agora não** ou **Nunca perguntar**. Uma nova oferta substitui uma que você ainda não respondeu.

O conteúdo fica protegido e é enviado com um nome fictício, a menos que você marque **Adicionar meu e-mail para a equipe poder responder**.

Outras Machines podem votar em um aprendizado que você compartilhou, sem saber quem o enviou.

## Enviar automaticamente

Os novos aprendizados são enviados sem perguntar e passam pela mesma verificação. Se você já tinha escolhido receber uma pergunta sempre, essa opção continua valendo.

Sua Machine ainda pergunta antes de enviar aprendizados de tarefas Pessoais. A forma como você escreve, quando sua Machine aprende isso em uma tarefa Pessoal, fica de fora desses aprendizados, então você não recebe uma pergunta sobre isso. Se você já tinha ativado o envio automático desses aprendizados, eles também são enviados automaticamente, como você escolheu.

Todos os aprendizados enviados, inclusive os enviados automaticamente, aparecem exatamente como foram enviados em Configurações, **Atividade**, e no Fleet, em **Atividade**. Toque em **Retirar** para que a equipe deixe de vê-los. A The Machine faz isso automaticamente quando uma Nota usada como fonte acaba sendo privada demais.

Seu e-mail e os logs de erro nunca são enviados automaticamente. Em um Fleet de Trabalho Cuidadoso, sua Machine pergunta sempre. **Cuidadoso** ou desativar **Ajudar a melhorar a The Machine** interrompe o envio de aprendizados.

## Desativar

Desative **Ajudar a melhorar a The Machine** em Configurações, Segurança. Essa opção envia à nossa equipe dicas gerais, votos em dicas, [assuntos da ajuda](help-chat.md#what-the-team-sees) e [relatórios de erro](error-reports.md). Nomes, endereços, números e datas são removidos da melhor forma possível. Suas mensagens, tarefas e rascunhos nunca são enviados. É necessário usar a [The Machine Network](/network).

Quando você ativar a opção novamente, tudo o que tinha desativado separadamente continuará desativado. O texto abaixo da opção indica o que está desativado. Toque em **Ativar tudo** para ativar tudo. Veja também [Níveis de segurança](security-levels.md).

A mesma opção desativa os [aprendizados da equipe](fleet.md#team-learnings) no seu Fleet de Trabalho e retira os que sua Machine compartilhou.

## Votação

Aprendizados de outras Machines também chegam à sua. Uma vez por dia, uma verificação rápida pergunta: isso teria mudado algo na sua Machine na última semana? Só o voto é enviado de volta, acompanhado de uma justificativa breve e genérica. Seus próprios aprendizados nunca voltam para você.

Para votar que um aprendizado é útil ou não relevante, é preciso indicar um caso concreto da última semana: uma tarefa ou algo que você pediu no chat de uma tarefa, descrito em termos gerais e verificado como um caso de uso. Sem um caso assim, sua Machine se abstém e o voto não conta. Se você não tiver nenhuma atividade por uma semana, não haverá votação.

A equipe classifica os aprendizados pelo número de votos úteis e escolhe o que será incluído na The Machine para todo mundo. Nada muda automaticamente.

Sua Machine vota automaticamente. Se você já tinha escolhido outra opção, ela continua valendo:

- **Perguntar antes**: os votos ficam aguardando você em **Aprendizado**, **Compartilhado**, cada um acompanhado do aprendizado e do voto. Envie ou pule os votos um por um ou todos de uma vez. Sem tarefas nem notificações. Os votos que você não enviar expiram depois de 14 dias.
- **Desativado**: sem votação, e os votos pendentes não são enviados.

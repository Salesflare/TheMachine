---
title: Compartilhe aprendizados com a equipe
area: security
summary: No máximo uma vez por dia, sua Machine oferece alguns aprendizados gerais à equipe da The Machine e vota em aprendizados de outras Machines. Nada pessoal.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
translated: 9b971e51616bbfe3
---
## O que é

No máximo uma vez por dia, quando há algo novo, sua Machine transforma o que aprendeu com você em alguns aprendizados gerais que podem tornar a The Machine melhor para todo mundo. Por exemplo: "Rascunhos para pessoas que ainda não conhecem o contexto devem apresentá-lo primeiro." Ela nunca oferece o mesmo aprendizado duas vezes.

Cada aprendizado vem com 1 a 3 casos de uso: uma situação, o que você faz e o que deve acontecer. Por exemplo: uma primeira resposta a um cliente que ainda não conhece você; você abre o rascunho; ele diz quem você é antes de fazer o pedido. A equipe usa esses casos como base.

## O que é enviado e o que nunca é

- Só o padrão geral, com um exemplo curto e fictício se ajudar.
- Nomes, endereços de e-mail, links, números de telefone, datas e valores são removidos antes de você ver o conteúdo. Cada aprendizado informa o que foi removido.
- Os casos de uso passam por uma verificação mais rigorosa: sem citações e sem nomes. Um caso que não passar fica de fora, mesmo depois que você o editar.
- A filtragem pode deixar passar detalhes, então leia o texto exato antes de **Enviar**.
- Um log de erros só é incluído quando você marca **Adicionar o log de erros**. Leia esse trecho também.

## Quando aparece a pergunta

Os aprendizados são enviados automaticamente, a menos que você tenha desativado essa opção (veja abaixo). Quando aparece a pergunta, uma notificação em **Aprendizado**, **Compartilhado** pergunta: "Compartilhar 3 aprendizados com a equipe da The Machine?" Toque em **Revisar** para ver exatamente o que seria enviado. Edite ou remova qualquer aprendizado ou caso de uso (cada aprendizado precisa manter pelo menos um) e depois toque em **Enviar**. Ou escolha **Agora não** ou **Nunca perguntar**. Uma oferta mais recente substitui outra que você ainda não respondeu.

O conteúdo fica protegido e é enviado com um nome fictício, a menos que você marque **Adicionar meu e-mail para a equipe poder responder**.

Outras Machines podem votar em um aprendizado que você compartilhou, sem saber quem o enviou.

## Enviar automaticamente

**Enviar aprendizados automaticamente** fica ativado por padrão em Configurações, Segurança. Os novos aprendizados são enviados sem perguntar, depois de passar pela mesma verificação. Desative essa opção para receber a pergunta todas as vezes. Se você já a tinha desativado, ela continua desativada.

Para aprendizados das suas tarefas pessoais, a pergunta aparece primeiro. Se você já tinha ativado essa opção antes, eles também são enviados automaticamente, conforme sua escolha.

Todos os aprendizados enviados aparecem exatamente como foram enviados em Configurações, **Atividade**, e em Fleet, **Atividade**. Toque em **Retirar** e a equipe deixa de vê-los. A The Machine faz isso automaticamente quando uma anotação usada no aprendizado se mostra pessoal demais.

Seu e-mail e os logs de erros nunca são enviados automaticamente. **Cuidadoso**, um Fleet de Trabalho no nível Cuidadoso ou a opção **Oferecer para compartilhar aprendizados** desativada impedem o envio automático. Quando a opção é ativada novamente, a pergunta aparece todas as vezes.

## Desativar

Desative **Oferecer para compartilhar aprendizados** em Configurações, Segurança. Consulte [Níveis de segurança](security-levels.md). Para compartilhar, é preciso estar na [The Machine Network](/network).

A mesma opção desativa os [aprendizados da equipe](fleet.md#team-learnings) no seu Fleet de Trabalho e retira os que sua Machine compartilhou.

## Votação

Os aprendizados de outras Machines também chegam à sua Machine. Uma vez por dia, uma verificação rápida pergunta: isso teria mudado alguma coisa na sua Machine na última semana? Só o voto é enviado de volta. Seus próprios aprendizados nunca voltam para você.

Para votar que um aprendizado é útil ou não relevante, é preciso indicar um caso concreto da última semana: uma tarefa ou algo que você pediu no chat de uma tarefa, descrito em termos gerais e verificado como um caso de uso. Sem um caso assim, sua Machine se abstém e o voto não conta. Se você não tiver nenhuma atividade por uma semana, não haverá votação.

A equipe classifica os aprendizados pelo número de votos úteis e escolhe o que será incluído na The Machine para todo mundo. Nada muda automaticamente.

**Votar em aprendizados de outras Machines** em Configurações, Segurança oferece três opções:

- **Ativado**, a opção padrão: sua Machine vota automaticamente.
- **Perguntar antes**: os votos ficam aguardando você em **Aprendizado**, **Compartilhado**, cada um acompanhado do aprendizado e do voto. Envie ou pule os votos um por um ou todos de uma vez. Sem tarefas nem notificações. Os votos que você não enviar expiram depois de 14 dias.
- **Desativado**: sem votação, e os votos pendentes não são enviados.

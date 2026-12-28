---
title: Regras de compartilhamento
area: fleet
summary: O que sua Machine pode responder em cada Fleet e para cada tipo de pergunta. Escolha Perguntar antes, Sempre ou Nunca e decida se nomes podem ser mencionados.
covers:
code: machine/fleet/core.py, dashboard.html
order: 2
keywords: share, sharing, colleagues, teammates, team, what others see, answer for me
translated: c280dbcaca274aa8
---
## Defina as regras

Decida o que sua Machine conta ao seu Fleet. Na aba **Fleet**, abra **Compartilhamento**. Cada tipo de pergunta tem uma regra:

- **Perguntar antes**: você vê cada pergunta e decide.
- **Sempre**: sua Machine responde sozinha.
- **Nunca**: ela responde que não.
- **Nomes**: define se a resposta pode dizer quem é, como pelo nome de uma pessoa convidada, ou se omite os nomes.

Ela nunca compartilha um e-mail inteiro nem o assunto das suas reuniões. Na sua Família, **Perguntas** (como "Alguma novidade sobre o tapete?") ficam como Perguntar antes ou Nunca, com **Sempre** para uma pessoa de cada vez: veja [Família](family.md#always-for-one-person). **Diferente para alguém? Adicione uma exceção** define uma regra para uma pessoa.

As regras só podem ser alteradas no painel, nunca por mensagem. Depois de uma restauração que você escolheu fazer sem um registro que a Machine possa considerar confiável, a regra permanece como **Perguntar antes** até você escolher **Manter** ou **Restaurar** em **Backup**, inclusive em um Fleet de Trabalho.

## Em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, quem conhece alguém, o contexto das reuniões e quem cuida dos e-mails compartilhados têm apenas as opções **Sempre** e **Nunca**. Com **Sempre**, sua Machine responde usando apenas o que o [Graph da equipe](team-graph.md) já compartilha com a equipe, e menciona apenas as pessoas que ele compartilha. Uma regra salva como **Perguntar antes** funciona como **Sempre**.

Enquanto o Graph da equipe não estiver compartilhando, quem conhece alguém e o contexto das reuniões também continuam com **Perguntar antes**. O mesmo vale para um Fleet Cuidadoso. Veja [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).

## Quando alguém pergunta pela primeira vez

Uma pergunta que precisa da sua resposta chega como uma tarefa, com as opções **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca compartilhar**.

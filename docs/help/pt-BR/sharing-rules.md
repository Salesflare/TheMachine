---
title: Regras de compartilhamento
area: fleet
summary: O que sua Machine pode responder por Fleet e por tipo de pergunta. Escolha Perguntar antes, Sempre ou Nunca e decida se ela pode compartilhar nomes.
covers:
code: fleet.py, dashboard.html
order: 2
keywords: share, sharing, colleagues, teammates, team, what others see, answer for me
translated: 57adaf97ca0e2c9f
---
## Defina as regras

Decida o que sua Machine conta ao seu Fleet. Na guia **Fleet**, abra **Compartilhamento**. Cada tipo de pergunta tem uma regra:

- **Perguntar antes**: você vê cada pergunta e decide.
- **Sempre**: sua Machine responde sozinha.
- **Nunca**: ela recusa.
- **Nomes**: decida se a resposta pode dizer quem é a pessoa, como o nome de um convidado, ou se deve omitir os nomes.

Ela nunca compartilha um e-mail inteiro nem o assunto das suas reuniões. Na sua Fleet da Família, **Perguntas** (como "Alguma novidade sobre o tapete?") ficam como Perguntar antes ou Nunca, com **Sempre** para uma pessoa por vez: veja [Família](family.md#always-for-one-person). **Diferente para alguém? Adicione uma exceção** define uma regra para uma pessoa.

As regras só mudam no painel, nunca por mensagem. Depois de uma restauração sem um registro em que a Machine possa confiar, a regra continua em **Perguntar antes** até você escolher **Manter** ou **Restaurar** em **Backup**, inclusive em uma Fleet de Trabalho.

## Em uma Fleet de Trabalho

Em uma Fleet de Trabalho padrão, as regras para quem conhece alguém, o contexto das reuniões e quem cuida dos e-mails compartilhados têm apenas as opções **Sempre** e **Nunca**. Com **Sempre**, a resposta inclui somente o que o [Graph da equipe](team-graph.md) já compartilha com sua equipe, e só cita nomes de pessoas cujas informações são compartilhadas. Uma regra salva como **Perguntar antes** funciona como **Sempre**.

Enquanto o Graph da equipe não estiver compartilhando informações, as regras para quem conhece alguém e para o contexto das reuniões também continuam como **Perguntar antes**. O mesmo vale para uma Fleet Cuidadosa. Veja [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).

## Na primeira vez que alguém pergunta

Uma pergunta que precisa de você chega como uma tarefa, com as opções **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca compartilhar**.

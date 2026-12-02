---
title: Regras de compartilhamento
area: fleet
summary: O que sua Machine pode responder, por Fleet e tipo de pergunta. Escolha Perguntar antes, Sempre ou Nunca e decida se ela pode dizer nomes.
covers:
code: fleet.py, dashboard.html
order: 2
keywords: share, sharing, colleagues, teammates, team, what others see, answer for me
translated: 6e85b33dc1eaebf2
---
## Defina as regras

Decida o que sua Machine conta ao seu Fleet. Na aba **Fleet**, abra **Compartilhamento**. Cada tipo de pergunta tem uma regra:

- **Perguntar antes**: você vê cada pergunta e decide.
- **Sempre**: sua Machine responde por conta própria.
- **Nunca**: sua Machine recusa.
- **Nomes**: decida se a resposta pode identificar alguém, como dizer o nome de uma visita, ou se deve omitir os nomes.

Sua Machine nunca compartilha um e-mail inteiro nem o assunto das suas reuniões. Na sua Família, **Perguntas** (como "Alguma novidade sobre o carpete?") têm as opções **Perguntar antes** ou **Nunca**. A opção **Sempre** fica disponível para uma pessoa por vez. Consulte [Família](family.md#always-for-one-person). Para definir uma regra para uma pessoa, use **Diferente para alguém? Adicione uma exceção**.

As regras só mudam no painel, nunca por mensagem. Depois de uma restauração que você escolheu executar sem um registro confiável para sua Machine, uma regra permanece em **Perguntar antes** até você escolher **Manter** ou **Restaurar** em **Backup**, inclusive em um Fleet de Trabalho.

## Em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, as regras para quem conhece alguém, o contexto das reuniões e quem cuida dos e-mails compartilhados são apenas **Sempre** e **Nunca**. Com **Sempre**, sua Machine responde apenas com o que o [Graph da equipe](team-graph.md) já compartilha com a equipe, e só cita nomes de pessoas que ele compartilha. Uma regra salva como **Perguntar antes** funciona como **Sempre**.

Enquanto o Graph da equipe não estiver compartilhando, as regras para quem conhece alguém e o contexto das reuniões também permanecem em **Perguntar antes**. O mesmo vale para um Fleet com regras mais cautelosas. Consulte [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).

## Na primeira vez que alguém pergunta

Uma pergunta que precisa da sua participação chega como uma tarefa, com as opções **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca compartilhar**.

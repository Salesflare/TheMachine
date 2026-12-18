---
title: Atividade
area: settings
summary: Uma lista de tudo que The Machine fez por você, da atividade mais recente à mais antiga: mensagens, documentos, respostas do Fleet, aprendizados, conexões e muito mais.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 5800e9964ab89419
---
## O que aparece

Acesse **Configurações** e **Atividade**. Cada linha mostra uma ação da The Machine, da mais recente à mais antiga, organizada por dia:

- o que ela fez e como terminou: enviada, recusada, com erro ou desfeita; no caso de uma mensagem que [será enviada mais tarde](send-later.md), também mostra quando foi agendada, alterada ou cancelada
- quando aconteceu, qual conta ou app ela usou e [o que permitiu a ação](activity.md#what-allowed-it)
- um link para a tarefa, se houver
- no caso de uma IA conectada, como ChatGPT ou Claude: o nome seguido de **(IA conectada)**, para você não confundi-la com a própria The Machine

A lista inclui mensagens e respostas, alterações em documentos e calendários, ações na Web, correções que ela mesclou, agentes de programação, perguntas e respostas do Fleet, aprendizados enviados à equipe da The Machine, habilidades, importações do Graph, fatos que você pediu para sua assistente esquecer (com **Desfazer**), conexões adicionadas ou removidas e cada acesso da nossa equipe em [Acesso do suporte](get-support.md#support-access), inclusive os recusados.

## O que permitiu a ação

Cada mensagem, alteração em documento ou calendário, ação na Web e correção mesclada informa o que permitiu a ação no momento em que aconteceu:

- **Aprovado na tarefa** ou **Aprovado no Telegram**: você tocou em Enviar, Confirmar ou Mesclar
- **Aprovado por voz**: você disse que sim no Talk
- No caso de uma [IA conectada](ai-connections.md#send-when-i-say-so), a Atividade informa qual IA pediu o envio e cita as palavras que ela relatou. Você pode desfazer o envio aqui até ele começar. As palavras relatadas não são incluídas na exportação de conhecimento.
- **Aprovado com a Siri**: você confirmou na própria Siri, no app para iPhone
- **“Fazer” tocado**: você tocou em Fazer na tarefa
- **Pedido no chat**: você pediu a ação por escrito. A lista mostra o início da sua mensagem entre aspas. A citação só aparece enquanto essas palavras ainda estiverem na sua mensagem.
- **Follow-up que ela enviou sozinha**, **Pequena correção, mesclada sozinha**, **Novo documento privado, criado por ela mesma** ou **Preparada com antecedência, sozinha**: a ação foi permitida por uma configuração sua ou por uma regra da própria The Machine
- **Nenhuma aprovação registrada**: não há registro de aprovação. A ação também aparece nos nossos [relatórios de erro](error-reports.md), para que possamos encontrar o caminho que falhou.

As ações na Web também mostram as execuções de uma tarefa que clicou ou digitou em uma página e o que permitiu cada execução. Se o trabalho continuar depois de ser adiado, ele mantém o que permitiu a ação antes do adiamento.

As linhas mais antigas, de antes desse registro existir, mantêm os textos anteriores, como **Depois do seu OK**.

## Filtrar a atividade

Escolha um tipo na lista no topo, como **Mensagens** ou **Fleet**. **Recusado ou bloqueado** mostra apenas o que não foi feito e o motivo. Toque em **Mostrar mais** para carregar linhas mais antigas.

## Outros lugares

O chat de uma tarefa também conta a própria história, e a Atividade leva você até ele. Em Fleet, **Atividade** mostra as mesmas linhas dos seus Fleets e aprendizados, com a opção **Retirar** para um aprendizado. Em Configurações, **Segurança** e **Ver cada acesso em Atividade** abre a lista de acessos da nossa equipe.

A Atividade mostra apenas o que aconteceu. Ela nunca altera o que The Machine pode fazer.

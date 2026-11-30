---
title: Atividade
area: settings
summary: Uma lista de tudo que a The Machine fez por você, da atividade mais recente à mais antiga: mensagens, documentos, respostas do Fleet, aprendizados, conexões e muito mais.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: a1d2f4138bada157
---
## O que aparece

Abra **Configurações** e toque em **Atividade**. Cada linha mostra uma ação da The Machine, da mais recente à mais antiga, organizada por dia:

- o que ela fez e como terminou: enviada, recusada, falhou ou foi desfeita; para uma mensagem que [fica para depois](send-later.md), também mostra quando foi agendada, alterada ou cancelada
- quando aconteceu, qual conta ou app ela usou e [o que permitiu a ação](activity.md#what-allowed-it)
- um link para a tarefa, se houver
- quando se trata de uma IA conectada, como ChatGPT ou Claude: o nome dela vem acompanhado de **(IA conectada)**, para você diferenciá-la da própria The Machine

A lista inclui mensagens e respostas, alterações em documentos e no calendário, ações na web, correções que ela mesclou, agentes de programação, perguntas e respostas do Fleet, aprendizados enviados à equipe da The Machine, habilidades, importações do Graph, fatos que você pediu para sua assistente esquecer no chat (com **Desfazer**), conexões adicionadas ou removidas e cada acesso da nossa equipe em [Acesso do suporte](get-support.md#support-access), inclusive os recusados.

## O que permitiu a ação

Cada mensagem, alteração em documento ou no calendário, ação na web e correção mesclada informa o que permitiu a ação no momento em que aconteceu:

- **Aprovado na tarefa** ou **Aprovado no Telegram**: você tocou em Enviar, Confirmar ou Mesclar
- **Aprovado por voz**: você disse sim no Talk
- **Aprovado com a Siri**: você confirmou na própria Siri, no app para iPhone
- **“Fazer” tocado**: você tocou em **Fazer** na tarefa
- **Pedido no chat**: você pediu por escrito, e o início da sua mensagem aparece entre aspas. A citação só aparece enquanto esse trecho ainda estiver na sua mensagem.
- **Follow-up que ela enviou sozinha**, **Pequena correção, mesclada sozinha**, **Novo documento privado, criado por ela mesma** ou **Preparada com antecedência, sozinha**: uma configuração sua ou uma das regras da própria The Machine
- **Nenhuma aprovação registrada**: nada foi registrado para essa ação. Ela também aparece nos nossos [relatórios de erro](error-reports.md), para que possamos encontrar o caminho que não a registrou.

Ações na web também mostram a execução de uma tarefa que clicou ou digitou em uma página e o que permitiu essa execução. Se o trabalho continuar depois de ser adiado, ele mantém a autorização que tinha antes do adiamento.

Linhas mais antigas, de antes desse registro, mantêm os textos anteriores, como **Depois do seu OK**.

## Filtrar a atividade

Escolha um tipo na lista no topo, como **Mensagens** ou **Fleet**. **Recusado ou bloqueado** mostra apenas o que não foi feito e o motivo. Toque em **Mostrar mais** para carregar linhas mais antigas.

## Outros lugares

O chat de uma tarefa continua mostrando o que aconteceu; a Atividade leva até ele. No Fleet, **Atividade** mostra as mesmas linhas dos seus Fleets e aprendizados, com a opção **Retirar** para um aprendizado. Em **Configurações** > **Segurança**, **Ver cada acesso em Atividade** abre a lista de acessos da nossa equipe.

A Atividade só mostra o que aconteceu. Ela nunca altera o que a The Machine pode fazer.

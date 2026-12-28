---
title: Atividade
area: settings
summary: Uma lista de tudo que a The Machine fez por você, da atividade mais recente à mais antiga: mensagens, documentos, respostas do Fleet, aprendizados, conexões e muito mais.
covers: settings:activity
code: machine/runs/activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 9047874a3edebf75
---
## O que aparece

Acesse **Configurações** e **Atividade**. Cada linha mostra algo que a The Machine fez, da atividade mais recente à mais antiga, organizado por dia:

- o que ela fez e como terminou: enviada, recusada, com falha ou desfeita; no caso de uma mensagem que [será enviada mais tarde](send-later.md), também quando foi agendada, alterada ou cancelada
- quando aconteceu, qual conta ou app ela usou e [o que permitiu a ação](activity.md#what-allowed-it)
- um link para a tarefa, se houver
- no caso de uma IA conectada, como ChatGPT ou Claude: o nome dela com **(IA conectada)**, para você saber que não foi a própria The Machine

A lista inclui mensagens e respostas, alterações em documentos e calendários, etapas na web, correções que ela mesclou, agentes de programação, perguntas e respostas do Fleet, aprendizados enviados à equipe The Machine, habilidades, importações do Graph, informações que você pediu para sua assistente esquecer no chat (com **Desfazer**), conexões adicionadas ou removidas e cada acesso da nossa equipe em [Acesso do suporte](get-support.md#support-access), inclusive os recusados.

## O que permitiu a ação

Cada mensagem, alteração em documento ou calendário, etapa na web e correção mesclada mostra o que permitiu a ação no momento em que aconteceu:

- **Aprovado na tarefa** ou **Aprovado no Telegram**: você tocou em Enviar, Confirmar ou Mesclar
- **Aprovado por voz**: você disse que sim em Falar
- No caso de uma [IA conectada](ai-connections.md#send-when-i-say-so), a Atividade informa qual IA pediu o envio e cita as palavras que ela relatou. Você pode desfazer o envio aqui até ele começar. As palavras relatadas não aparecem na exportação de conhecimento.
- **Aprovado com a Siri**: você confirmou na própria Siri, no app para iPhone
- **“Fazer” tocado**: você tocou em Fazer na tarefa
- **Pedido no chat**: você pediu a ação por escrito. A lista mostra o começo da sua mensagem entre aspas. A citação só aparece enquanto essas palavras ainda estiverem na sua mensagem.
- **Follow-up que ela enviou sozinha**, **Pequena correção, mesclada sozinha**, **Novo documento privado, criado por ela mesma** ou **Preparada com antecedência, sozinha**: uma configuração sua ou uma regra da própria The Machine
- **Nenhuma aprovação registrada**: nada foi registrado para essa ação. Ela também aparece nos nossos [relatórios de erro](error-reports.md), para que possamos descobrir o que aconteceu.

As etapas na web também mostram as execuções de uma tarefa que clicaram ou digitaram em uma página, além do que permitiu cada execução. O trabalho que continua depois de ser adiado mantém o que permitiu a ação antes do adiamento.

As linhas mais antigas, de antes desse registro existir, mantêm os termos usados na época, como **Depois do seu OK**.

## Filtrar a lista

Escolha um tipo na lista no alto, como **Mensagens** ou **Fleet**. **Recusado ou bloqueado** mostra só o que não foi feito e o motivo. Toque em **Mostrar mais** para carregar linhas mais antigas.

## Outros lugares

O chat de uma tarefa ainda mostra o próprio histórico, e a Atividade tem um link para ele. Em **Atividade** do Fleet, você vê as mesmas linhas dos seus Fleets e aprendizados, com a opção **Retirar** para um aprendizado. Em **Configurações**, acesse **Segurança** e toque em **Ver cada acesso em Atividade** para ver os acessos da nossa equipe.

A Atividade mostra apenas o que aconteceu. Ela nunca altera o que a The Machine pode fazer.

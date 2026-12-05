---
title: Notion
area: connections
summary: Comentários, menções e tarefas atribuídas a você no Notion. Respostas, novas páginas, edições e conclusão de tarefas só acontecem com sua aprovação.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 5f2725ec4c9b760a
---
## O que a integração lê

As páginas às quais sua conexão com o Notion tem acesso. Ela importa:

- Comentários nas suas páginas, respostas em discussões das quais você participa e comentários que mencionam você. Um comentário que exige uma ação sua vira uma tarefa.
- Itens de banco de dados atribuídos a você, com prazo e status. Cada item vira uma tarefa, e o prazo aparece em **Calendário**. Quando o item é concluído no Notion, a tarefa é fechada automaticamente. **Desfazer** reabre a tarefa.
- Novas páginas adicionadas por outras pessoas às quais você tem acesso.
- Um aviso discreto quando alguém altera uma página que você pediu para alterarem. Ele nunca emite um som.

A primeira sincronização busca dados dos últimos 7 dias. As pessoas são associadas ao seu [Graph](graph.md) pelo endereço de e-mail. Quando o Notion não compartilha um endereço, a associação só acontece pelo nome completo, se houver exatamente uma pessoa com esse nome no seu Graph.

Para usar a integração só para executar ações, desative **Ler comentários e menções** em **Detalhes**.

## O que ela pode fazer

Quando uma tarefa ou reunião precisa do texto de uma página, sua Machine lê somente aquela página, apenas enquanto trabalha nela. De um arquivo nessa página, ela vê apenas o nome. Ela encontra páginas pelo título, não pelos arquivos nelas.

Para cada uma destas ações, sua aprovação é solicitada na tarefa correspondente:

- Responder a um comentário na discussão correspondente.
- Criar uma nova página. Ela fica privada até você compartilhá-la.
- Editar uma página. Pressione **Revisar alterações** para comparar cada parágrafo antes e depois e, em seguida, **Salvar**. A Machine só escreve na página como você a viu. Se alguém tiver feito alterações nesse meio-tempo, nada será salvo e a tarefa avisará.
- Marcar como concluída uma tarefa atribuída a você. Só o status muda.

Ela nunca exclui, compartilha nem move páginas.

## Conectar

1. No painel: **Conexões**, **Documentos e arquivos**, Notion. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Notion. Em um computador próprio, primeiro conecte sua Machine à sua conta.
2. Pressione **Entrar com Notion**, escolha seu espaço de trabalho e as páginas às quais a integração pode ter acesso e autorize o acesso.
3. Ao voltar para The Machine, ela verifica a conexão imediatamente e mostra o nome do espaço de trabalho.

Para conectar outro espaço de trabalho, adicione o Notion novamente.

## Usar um token

Em **Ou cole um token de integração**, pressione **Criar seu token**. O Notion abre a página de integrações: crie uma integração interna, permita que ela leia e insira conteúdo e comentários e leia informações de usuários com endereços de e-mail. Copie o token, cole-o e pressione **Conectar**.

Depois, compartilhe suas páginas com a integração no Notion, em **Conexões**, na página de cada uma. Em um computador próprio, `assistant connect notion` também solicita o token.

## Remover a conexão

- No painel: **Conexões**, abra o Notion, selecione **Detalhes** e pressione **Desconectar**. O conteúdo já importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Notion na página de configuração.

## Revogar o acesso no Notion

No Notion: **Configurações**, **Conexões** e desconecte The Machine. Se você usou um token, exclua a integração na página de integrações.

---
title: Notion
area: connections
summary: Suas páginas, comentários, menções e tarefas atribuídas a você no Notion. Respostas, novas páginas, edições e conclusão de tarefas aguardam sua aprovação.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6a101153493bd0c6
---
## O que ela lê

As páginas que sua conexão com o Notion consegue acessar. Ela importa:

- Comentários nas suas páginas, respostas em discussões das quais você participa e comentários que mencionam você. Se algum precisar da sua atenção, ele vira uma tarefa.
- Itens de bancos de dados atribuídos a você, com a data de vencimento e o status. Cada item vira uma tarefa, e a data de vencimento aparece no **Calendário**. Quando o item é concluído no Notion, a tarefa é encerrada automaticamente. **Desfazer** reabre a tarefa.
- Páginas que você escreveu ou editou nos últimos 2 dias, com o texto. Uma caixa de seleção desmarcada, um item de ação ou um follow-up depois de uma reunião pode virar uma tarefa. O restante serve de contexto.
- Novas páginas que outras pessoas adicionam e que você consegue ver, com o texto. Em um banco de dados, apenas as linhas criadas por um app, como um app de anotações.
- Anotações de reuniões: anotações de reunião do Notion AI e páginas de transcrição criadas por um app de anotações, por exemplo, como linhas em um banco de dados de reuniões. Elas aparecem na reunião no **Calendário**, identificadas como **Do Notion**, assim como as anotações do Zoom ou do Granola. Só os itens de ação atribuídos a você viram tarefas. Caixas marcadas e itens atribuídos a outras pessoas servem de contexto.
- Um aviso discreto quando alguém altera uma página que você pediu para alterar. Ele nunca toca.

As páginas funcionam como notas do [Obsidian](obsidian.md). Quando você edita uma página, a mesma página é atualizada. Quando sua Machine trabalha em uma tarefa, ela lê apenas as páginas relacionadas a ela, e somente na área da tarefa. Na primeira conexão, suas páginas entram apenas como contexto, sem preencher suas tarefas.

Quando uma tarefa menciona algo que você pode ter anotado, como uma decisão, um preço ou um plano, sua Machine pesquisa suas páginas uma vez, incluindo páginas antigas pelo título.

A primeira sincronização volta 7 dias. Depois disso, suas páginas mais antigas são importadas aos poucos como [histórico](history.md), por padrão até cerca de um ano atrás, para que sua Machine possa encontrá-las pelo significado. Elas nunca viram tarefas. As pessoas são associadas ao seu [Graph](graph.md) pelo endereço de e-mail. Quando o Notion não compartilha um endereço, a associação só é feita pelo nome completo, se houver exatamente uma pessoa com esse nome no seu Graph.

Para usar o Notion apenas para executar tarefas, desative **Ler páginas e comentários** em **Detalhes**.

## O que ela pode fazer

Quando uma tarefa ou reunião precisar de outra página, sua Machine lê essa página, somente enquanto trabalha nela. De um arquivo em uma página, ela vê apenas o nome. Ela encontra páginas pelo título, não pelos arquivos nelas.

Cada uma destas ações aguarda sua aprovação na tarefa correspondente:

- Responder a um comentário na discussão correspondente.
- Criar uma nova página. Ela fica privada até você compartilhá-la.
- Editar uma página. Pressione **Revisar alterações** para ver cada parágrafo antes e depois, depois pressione **Salvar**. Ela só escreve na página que você viu. Se alguém tiver alterado a página nesse meio-tempo, nada será escrito e a tarefa informará isso.
- Marcar como concluída uma tarefa atribuída a você. Só o status muda.

Ela nunca exclui, compartilha ou move uma página.

## Conectar

1. No painel: **Conexões**, **Documentos e arquivos**, Notion. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Notion. No seu próprio computador, primeiro emparelhe a Machine com sua conta.
2. Pressione **Entrar com o Notion**, escolha seu espaço de trabalho e as páginas que ela pode acessar e autorize o acesso.
3. De volta à The Machine, ela verifica o acesso imediatamente e mostra o nome do espaço de trabalho.

Para conectar outro espaço de trabalho, adicione o Notion novamente.

## Colar um token

Em **Ou cole um token de integração**, pressione **Criar seu token**. O Notion abre a página de integrações: crie uma integração interna, permita a leitura e a inserção de conteúdo e comentários, além da leitura das informações de usuários com endereços de e-mail. Copie o token, cole-o e pressione **Conectar**.

Depois, compartilhe suas páginas com a integração no Notion, em **Conexões**, em cada página. No seu próprio computador, `assistant connect notion` também pede o token.

## Remover a conexão

- No painel: **Conexões**, abra o Notion, selecione **Detalhes** e depois **Desconectar**. O conteúdo que já foi importado continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Notion na página de configuração.

## Revogar o acesso no Notion

No Notion: **Configurações**, **Conexões** e desconecte a The Machine. Se você colou um token, exclua a integração na página de integrações.

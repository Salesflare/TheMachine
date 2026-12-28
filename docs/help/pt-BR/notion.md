---
title: Notion
area: connections
summary: Suas páginas, comentários, menções e tarefas atribuídas a você no Notion. Respostas, novas páginas, edições e marcação de tarefas como feitas dependem da sua aprovação.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 046715c134d0496a
---
## O que ela lê

As páginas que sua conexão com o Notion consegue acessar. Ela importa:

- Comentários nas suas páginas, respostas em discussões das quais você participa e comentários que mencionam você. Um comentário que exige sua atenção vira uma tarefa.
- Itens de banco de dados atribuídos a você, com prazo e status. Cada um vira uma tarefa, e o prazo aparece no **Calendário**. Quando o item é concluído no Notion, a tarefa é fechada automaticamente. **Desfazer** reabre a tarefa.
- Páginas que você escreveu ou editou nos últimos 2 dias, com o texto. Uma caixa de seleção desmarcada, um item de ação ou um follow-up depois de uma reunião pode virar uma tarefa. O restante serve de contexto.
- Novas páginas que outra pessoa adiciona e que você consegue ver, com o texto. Em um banco de dados, ela importa apenas as linhas criadas por um app, como um app de anotações.
- Anotações de reunião: anotações de reunião do Notion AI e páginas de transcrição criadas por um app de anotações, por exemplo, como linhas em um banco de dados de reuniões. Elas aparecem na reunião no **Calendário**, identificadas como **Do Notion**, como as anotações do Zoom ou do Granola. Só os itens de ação que cabem a você viram tarefas. Caixas marcadas e itens atribuídos a outras pessoas servem de contexto.
- Um aviso discreto quando alguém altera uma página que você pediu para alterar. Ele nunca dispara uma notificação.

As páginas funcionam como notas do [Obsidian](obsidian.md). Quando você edita uma página, a mesma página é atualizada. Quando sua Machine trabalha em uma tarefa, ela lê apenas as páginas relevantes para ela, na área da tarefa. Ao conectar pela primeira vez, suas páginas são importadas apenas como contexto, para não preencher suas tarefas.

Quando você exclui uma página, move para a lixeira ou deixa de compartilhá-la com a The Machine, sua Machine a esquece na próxima verificação: o texto, as versões anteriores e os comentários.

Quando uma tarefa depende de algo que você pode ter anotado, como uma decisão, um preço ou um plano, sua Machine pesquisa suas páginas uma vez, incluindo páginas mais antigas pelo título.

A primeira sincronização busca os últimos 7 dias. Depois, suas páginas mais antigas são importadas aos poucos como [histórico](history.md), por padrão, até cerca de um ano atrás, para que sua Machine encontre informações por significado. Elas nunca viram tarefas. As pessoas são associadas ao seu [Graph](graph.md) pelo endereço de e-mail. Quando o Notion não fornece um, a associação é feita apenas pelo nome completo, se ele corresponder exatamente ao de uma única pessoa no seu Graph.

Para usar o Notion apenas para executar tarefas, desative **Ler páginas e comentários** em **Detalhes**.

## O que ela pode fazer

Quando uma tarefa ou reunião precisa de outra página, sua Machine lê essa página apenas enquanto trabalha nela. De um arquivo em uma página, ela vê apenas o nome. Ela encontra páginas pelo título, não pelos arquivos que elas contêm.

Cada uma destas ações aguarda sua aprovação na tarefa correspondente:

- Responder a um comentário na discussão correspondente.
- Criar uma nova página. Ela fica privada até você compartilhá-la.
- Editar uma página. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Ela só grava na página como você a viu. Se alguém tiver alterado a página nesse meio-tempo, nada será gravado e a tarefa informará isso.
- Marcar como feita uma tarefa atribuída a você. Apenas o status dela muda.

Ela nunca exclui, compartilha nem move uma página.

## Conectar

1. No painel: **Conexões**, **Documentos e arquivos**, Notion. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Notion. No seu próprio computador, primeiro pareie sua Machine com sua conta.
2. Pressione **Entrar com o Notion**, escolha seu espaço de trabalho e as páginas que ela pode acessar e autorize o acesso.
3. De volta à The Machine, ela verifica o acesso imediatamente e mostra o nome do espaço de trabalho.

Para adicionar outro espaço de trabalho, conecte o Notion novamente.

## Usar um token

Em **Ou cole um token de integração**, pressione **Criar seu token**. O Notion abre a página de integrações: crie uma integração interna, permita a leitura e a inserção de conteúdo e comentários, além da leitura das informações dos usuários com endereços de e-mail. Copie o token, cole-o e pressione **Conectar**.

Depois, compartilhe suas páginas com a integração no Notion, em **Conexões** em cada página. As páginas dentro de uma página compartilhada também ficam disponíveis. Se ela encontrar pouquíssimas páginas, o cartão dela em **Conexões** informa isso. No seu próprio computador, `assistant connect notion` também pede o token.

## Remover

- No painel: **Conexões**, abra o Notion, selecione **Detalhes** e pressione **Desconectar**. O que ela já importou permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado dela na página de configuração.

## Revogar o acesso no Notion

No Notion: **Configurações**, **Conexões** e desconecte a The Machine. Se você colou um token, exclua a integração na página de integrações.

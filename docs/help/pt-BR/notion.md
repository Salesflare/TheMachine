---
title: Notion
area: connections
summary: Suas páginas, comentários, menções e tarefas atribuídas a você no Notion. Respostas, páginas novas, edições e marcação de tarefas como concluídas aguardam sua aprovação.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 9dad02ca9db240c6
---
## O que ela lê

As páginas que sua conexão com o Notion consegue acessar. Ela importa:

- Comentários nas suas páginas, respostas em discussões das quais você participa e comentários que mencionam você. Um comentário que precisa de você vira uma tarefa.
- Itens do banco de dados atribuídos a você, com prazo e status. Cada um vira uma tarefa, e o prazo aparece no **Calendário**. Quando o item é concluído no Notion, a tarefa é encerrada automaticamente. **Desfazer** reabre a tarefa.
- Páginas que você escreveu ou editou nos últimos 2 dias, com o texto. Uma caixa desmarcada, uma ação ou um follow-up depois de uma reunião pode virar uma tarefa. O restante serve de contexto.
- Páginas novas que outra pessoa adiciona e que você consegue ver, com o texto. Em um banco de dados, somente as linhas criadas por um aplicativo, como um app de anotações.
- Anotações de reuniões: anotações de reunião do Notion AI e páginas de transcrição criadas por um app de anotações, por exemplo, como linhas em um banco de dados de reuniões. Elas aparecem na reunião no **Calendário**, identificadas como **Do Notion**, assim como as anotações do Zoom ou do Granola. Só as ações atribuídas a você viram tarefas. Caixas marcadas e itens atribuídos a outras pessoas servem de contexto.
- Um aviso discreto quando alguém altera uma página que você pediu para alterar. Ela nunca vibra.

As páginas funcionam como as anotações do [Obsidian](obsidian.md). Quando você edita uma página, a mesma página é atualizada. Quando sua Machine trabalha em uma tarefa, ela lê somente as páginas relacionadas a ela, e apenas na área da tarefa. Quando você conecta pela primeira vez, suas páginas entram apenas como contexto, para não encher sua lista de tarefas.

Quando você exclui uma página, move para a lixeira ou deixa de compartilhá-la com a The Machine, sua Machine a esquece na próxima verificação: o texto, as versões anteriores e os comentários.

Quando uma tarefa menciona algo que você pode ter anotado, como uma decisão, um preço ou um plano, sua Machine pesquisa suas páginas uma vez, incluindo páginas antigas, pelo título.

A primeira sincronização busca os últimos 7 dias. Depois, suas páginas mais antigas são importadas aos poucos como [histórico](history.md), por padrão, até cerca de um ano atrás, para que sua Machine possa encontrá-las pelo significado. Elas nunca viram tarefas. As pessoas são associadas ao seu [Graph](graph.md) pelo endereço de e-mail. Quando o Notion não compartilha um endereço, a associação é feita pelo nome completo, somente se houver exatamente uma pessoa com esse nome no seu Graph.

Para usar o Notion só para executar tarefas, desative **Ler páginas e comentários** em **Detalhes**.

## O que ela pode fazer

Quando uma tarefa ou reunião precisa de outra página, sua Machine lê essa página somente enquanto trabalha nela. De um arquivo em uma página, ela vê apenas o nome. Ela encontra páginas pelo título, não pelos arquivos que elas contêm.

Cada uma destas ações aguarda sua aprovação na tarefa correspondente:

- Responder a um comentário na discussão correspondente.
- Criar uma página nova. Ela fica privada até você compartilhá-la.
- Editar uma página. Pressione **Revisar alterações** para ver cada parágrafo antes e depois, depois pressione **Salvar**. Ela escreve somente na página que você viu. Se alguém a alterar nesse meio-tempo, nada será escrito e a tarefa informará isso.
- Marcar como concluída uma tarefa atribuída a você. Somente o status muda.

Ela nunca exclui, compartilha ou move uma página.

## Conectar

1. No painel: **Conexões**, **Documentos e arquivos**, Notion. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Notion. No seu próprio computador, primeiro emparelhe a Machine com sua conta.
2. Pressione **Entrar com o Notion**, escolha seu espaço de trabalho e as páginas que ela pode acessar, e autorize o acesso.
3. Ao voltar para The Machine, ela verifica o acesso imediatamente e mostra o nome do espaço de trabalho.

Para conectar outro espaço de trabalho, adicione o Notion novamente.

## Colar um token

Em **Ou cole um token de integração**, pressione **Criar seu token**. O Notion abre a página de integrações: crie uma integração interna, permita a leitura e a inserção de conteúdo e comentários, além da leitura das informações dos usuários com endereços de e-mail. Copie o token, cole-o e pressione **Conectar**.

Depois, compartilhe suas páginas com a integração no Notion, em **Conexões** em cada página. No seu próprio computador, `assistant connect notion` também pede o token.

## Remover a conexão

- No painel: **Conexões**, abra o Notion, selecione **Detalhes** e depois **Desconectar**. O conteúdo que ela já importou permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Notion na página de configuração.

## Revogar o acesso no Notion

No Notion: **Configurações**, **Conexões** e desconecte The Machine. Se você colou um token, exclua a integração na página de integrações.

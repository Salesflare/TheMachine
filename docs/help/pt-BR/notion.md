---
title: Notion
area: connections
summary: Suas páginas, comentários, menções e tarefas atribuídas a você no Notion. Respostas, novas páginas, edições e a marcação de tarefas como feitas aguardam sua aprovação.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 676fcb14df724776
---
## O que ela lê

As páginas que sua conexão com o Notion pode acessar. Ela importa:

- Comentários nas suas páginas, respostas em discussões das quais você participa e comentários que mencionam você. O que precisar da sua atenção vira uma tarefa.
- Itens de banco de dados atribuídos a você, com prazo e status. Cada item vira uma tarefa, e o prazo aparece no **Calendário**. Quando o item é marcado como concluído no Notion, a tarefa é encerrada automaticamente. **Desfazer** reabre a tarefa.
- Páginas que você escreveu ou editou nos últimos 2 dias, com o texto. Uma caixa desmarcada, um item de ação ou um follow-up depois de uma reunião pode virar uma tarefa. O restante serve como contexto.
- Novas páginas que outra pessoa adiciona e que você pode ver, com o texto. Em um banco de dados, ela importa apenas linhas criadas por um app, como um app de notas.
- Notas de reunião: notas de reunião do Notion AI e páginas de transcrição criadas por um app de notas, por exemplo, como linhas em um banco de dados de reuniões. Elas aparecem na reunião no **Calendário**, marcadas como **Do Notion**, como as notas do Zoom ou do Granola. Só os itens de ação atribuídos a você viram tarefas. As caixas marcadas e os itens atribuídos a outras pessoas servem como contexto.
- Um aviso discreto quando alguém altera uma página que você pediu para alterar. Ele nunca toca.

As páginas funcionam como notas do [Obsidian](obsidian.md). Quando você edita uma página, a mesma página é atualizada. Quando sua Machine trabalha em uma tarefa, ela lê apenas as páginas relacionadas a ela, e somente na área da tarefa. Quando você conecta o Notion pela primeira vez, suas páginas são importadas apenas como contexto, sem preencher suas tarefas.

Quando uma tarefa depende de algo que você talvez tenha anotado, como uma decisão, um preço ou um plano, sua Machine pesquisa suas páginas uma vez, incluindo páginas antigas, usando o título delas.

A primeira sincronização busca dados dos últimos 7 dias. As pessoas são vinculadas ao seu [Graph](graph.md) pelo endereço de e-mail. Quando o Notion não compartilha um endereço, o vínculo só é feito pelo nome completo se houver exatamente uma pessoa com esse nome no seu Graph.

Para usar o Notion apenas para executar ações, desative **Ler páginas e comentários** em **Detalhes**.

## O que ela pode fazer

Quando uma tarefa ou reunião precisa de outra página, sua Machine lê essa página apenas enquanto trabalha nela. De um arquivo em uma página, ela só vê o nome. Ela encontra páginas pelo título, não pelos arquivos nelas.

Cada uma destas ações aguarda sua aprovação na tarefa correspondente:

- Responder a um comentário na discussão correspondente.
- Criar uma nova página. Ela fica privada até você compartilhá-la.
- Editar uma página. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Ela grava apenas na página como você a viu. Se alguém a alterar nesse meio-tempo, nada será gravado e a tarefa informará isso.
- Marcar como feita uma tarefa atribuída a você. Apenas o status dela muda.

Ela nunca exclui, compartilha ou move uma página.

## Conectar

1. No painel: **Conexões**, **Documentos e arquivos**, Notion. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Notion. No seu próprio computador, primeiro conecte-a à sua conta.
2. Pressione **Entrar com o Notion**, escolha seu espaço de trabalho e as páginas que ela pode acessar e autorize o acesso.
3. Ao voltar para The Machine, ela verifica o acesso imediatamente e mostra o nome do espaço de trabalho.

Para conectar outro espaço de trabalho, adicione o Notion novamente.

## Colar um token

Em **Ou cole um token de integração**, pressione **Criar seu token**. O Notion abre a página de integrações: crie uma integração interna, permita a leitura e a inserção de conteúdo e comentários, e a leitura de informações de usuários com endereços de e-mail. Copie o token, cole-o e pressione **Conectar**.

Depois, compartilhe suas páginas com a integração no Notion, em **Conexões**, em cada página. No seu próprio computador, `assistant connect notion` também solicita o token.

## Remover

- No painel: **Conexões**, abra o Notion, selecione **Detalhes** e, em seguida, **Desconectar**. O que ela já importou continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Notion na página de configuração.

## Revogar o acesso no Notion

No Notion: **Configurações**, **Conexões** e, em seguida, desconecte a The Machine. Se você colou um token, exclua a integração na página de integrações.

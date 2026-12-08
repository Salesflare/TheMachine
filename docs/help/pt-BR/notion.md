---
title: Notion
area: connections
summary: Suas páginas, comentários, menções e tarefas atribuídas a você no Notion. Respostas, páginas novas, edições e conclusão de tarefas aguardam sua aprovação.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6d9c5670e851266b
---
## O que ela lê

As páginas que sua conexão com o Notion consegue acessar. Ela traz:

- Comentários nas suas páginas, respostas em discussões das quais você participa e comentários que mencionam você. Os que precisam da sua atenção viram tarefas.
- Itens do banco de dados atribuídos a você, com prazo e status. Cada um vira uma tarefa, e o prazo aparece no **Calendário**. Quando o item é concluído no Notion, a tarefa é encerrada automaticamente. **Desfazer** a reabre.
- Páginas que você escreveu ou editou nos últimos 2 dias, com o texto. Uma caixa desmarcada, uma ação a fazer ou um follow-up depois de uma reunião pode virar uma tarefa. O restante serve de contexto.
- Páginas novas que outras pessoas adicionam e que você consegue acessar, com o texto. Em um banco de dados, só entram as linhas criadas por um app, como um app de notas.
- Anotações de reunião: anotações de reunião do Notion AI e páginas com transcrições criadas por um app de notas, por exemplo, como linhas em um banco de dados de reuniões. Elas aparecem na reunião no **Calendário**, identificadas como **Do Notion**, assim como as anotações do Zoom ou do Granola. Só os itens de ação que são seus viram tarefas. Caixas marcadas e itens atribuídos a outras pessoas servem de contexto.
- Um aviso discreto quando alguém altera uma página que você pediu para alterar. Ele nunca envia uma notificação sonora.

As páginas funcionam como as notas do [Obsidian](obsidian.md). Quando você edita uma página, a mesma página é atualizada. Quando sua Machine trabalha em uma tarefa, ela lê apenas as páginas relacionadas a ela, dentro da área da tarefa. Em arquivos anexados a uma página, ela só vê o nome. Ela encontra páginas pelo título, não pelos arquivos anexados.

Na primeira sincronização, ela busca os últimos 7 dias. As pessoas são associadas ao seu [Graph](graph.md) pelo endereço de e-mail. Quando o Notion não informa um endereço, a associação só acontece se houver uma única pessoa no seu Graph com exatamente o mesmo nome completo.

Para usar a integração apenas para realizar ações, desative **Ler páginas e comentários** em **Detalhes**.

## O que ela pode fazer

Quando uma tarefa ou reunião precisa de outra página, sua Machine lê essa página enquanto trabalha nela. De um arquivo em uma página, ela só vê o nome. Ela encontra páginas pelo título, não pelos arquivos anexados.

Cada uma destas ações aguarda sua aprovação na tarefa correspondente:

- Responder a um comentário na discussão correspondente.
- Criar uma página. Ela fica privada até você compartilhá-la.
- Editar uma página. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Ela só escreve na página como você a viu. Se alguém a alterar nesse meio-tempo, nada será escrito, e a tarefa vai avisar você.
- Marcar como concluída uma tarefa atribuída a você. Só o status muda.

Ela nunca exclui, compartilha nem move uma página.

## Conectar

1. No painel: **Conexões**, **Documentos e arquivos**, Notion. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Notion. No seu computador, primeiro vincule sua Machine à sua conta.
2. Pressione **Entrar com o Notion**, escolha seu espaço de trabalho e as páginas que ela pode acessar e autorize o acesso.
3. Ao voltar para The Machine, ela verifica o acesso na hora e mostra o nome do espaço de trabalho.

Para adicionar outro espaço de trabalho, adicione o Notion novamente.

## Cole um token

Em **Ou cole um token de integração**, pressione **Criar seu token**. O Notion abre a página de integrações: crie uma integração interna, permita ler e inserir conteúdo e comentários, e ler informações de usuários com endereços de e-mail. Copie o token, cole-o e pressione **Conectar**.

Depois, compartilhe suas páginas com a integração no Notion, em **Conexões**, na página de cada uma. No seu computador, `assistant connect notion` também solicita o token.

## Remover a integração

- No painel: **Conexões**, abra o Notion, **Detalhes** e pressione **Desconectar**. O conteúdo que ela já trouxe continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da integração na página de configuração.

## Revogar o acesso no Notion

No Notion: **Configurações**, **Conexões** e desconecte The Machine. Para revogar um token colado, exclua a integração na página de integrações.

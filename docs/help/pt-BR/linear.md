---
title: Linear
area: connections
summary: Suas issues, menções, comentários, solicitações de revisão e prazos do Linear. Comentários, mudanças de status e de responsável e novas issues aguardam sua aprovação.
covers: connector:linear
code: connectors/linear.py, machine/sending/linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: f8c3218a0db69def
---
## O que ela lê

Sua caixa de entrada do Linear e as issues atribuídas a você. Ela importa:

- Issues atribuídas a você: as novas e aquelas cujo status, prazo ou título mudou. Quando uma issue é concluída ou cancelada no Linear, a tarefa correspondente é fechada automaticamente. **Desfazer** reabre a tarefa.
- Menções a você e comentários e respostas em issues que você acompanha.
- Solicitações de revisão e issues adicionadas à triagem.
- Lembretes de prazo.

Cada item vira uma tarefa somente quando precisa da sua atenção, com base no que diz. Suas próprias alterações nunca são importadas. A primeira sincronização considera os últimos 7 dias. As pessoas são vinculadas ao seu [Graph](graph.md) pelo endereço de e-mail que o Linear mostra para elas.

Para usar a integração apenas para executar ações, desative **Ler issues** em **Detalhes**.

## O que ela pode fazer

Cada uma destas ações aguarda sua aprovação na tarefa correspondente:

- Comentar em uma issue relacionada à tarefa ou responder em uma conversa de comentários. O comentário é publicado em seu nome.
- Alterar o status dessa issue para um dos status da equipe.
- Atribuir a issue a alguém da equipe ou a você.
- Criar uma issue em uma das suas equipes.

Ela nunca exclui nem arquiva uma issue, nem a move para outra equipe.

## Conectar

1. No painel: **Conexões**, **+ Adicionar**, Linear. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Linear. No seu computador, primeiro pareie sua Machine com sua conta.
2. Pressione **Entrar com Linear**, escolha seu espaço de trabalho e autorize o acesso.
3. Ao voltar para a The Machine, ela verifica a conexão na hora e mostra o nome do espaço de trabalho.

Para adicionar outro espaço de trabalho, adicione Linear novamente. Escolha **Trabalho** ou **Pessoal**, como em qualquer conexão.

## Colar uma chave de API

Em **Ou cole uma chave de API**, pressione **Criar seu token**. O Linear abre **Configurações**, **Segurança e acesso**: crie uma chave de API pessoal, copie e cole a chave e pressione **Conectar**. No seu computador, `assistant connect linear` também solicita a chave.

## Remover

- No painel: **Conexões**, abra Linear, **Detalhes** e pressione **Desconectar**. O que já foi importado continua lá.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da conexão na página de configuração.

## Revogar o acesso no Linear

No Linear: **Configurações**, **Segurança e acesso** e revogue o acesso da The Machine em aplicativos autorizados. Se você colou uma chave, revogue-a na mesma página.

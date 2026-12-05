---
title: Linear
area: connections
summary: Seus problemas, menções, comentários, pedidos de revisão e prazos no Linear. Comentários, mudanças de status e de responsável e novos problemas aguardam sua aprovação.
covers: connector:linear
code: connectors/linear.py, linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: 6176859bb522b662
---
## O que ele lê

Sua caixa de entrada do Linear e os problemas atribuídos a você. A integração traz:

- Problemas atribuídos a você: os novos e aqueles cujo status, prazo ou título mudou. Quando um problema é concluído ou cancelado no Linear, a tarefa correspondente é fechada automaticamente. **Desfazer** reabre a tarefa.
- Menções a você, comentários e respostas em problemas que você acompanha.
- Pedidos de revisão e problemas adicionados à triagem.
- Lembretes de prazo.

Cada item vira uma tarefa apenas quando exige sua atenção, de acordo com o conteúdo. Suas próprias alterações nunca são importadas. A primeira sincronização considera os últimos 7 dias. As pessoas são vinculadas ao seu [Graph](graph.md) pelo endereço de e-mail que o Linear mostra para elas.

Para usar a integração apenas para executar ações, desative **Ler problemas** em **Detalhes**.

## O que ela pode fazer

Cada uma destas ações aguarda sua aprovação na tarefa correspondente:

- Comentar no problema relacionado à tarefa ou responder em uma conversa de comentários. A publicação será feita em seu nome.
- Alterar o status do problema para um dos status da equipe responsável.
- Atribuir o problema a alguém da equipe ou a você.
- Criar um novo problema em uma das suas equipes.

A integração nunca exclui, arquiva ou move um problema para outra equipe.

## Conectar

1. No painel: **Conexões**, **+ Adicionar**, Linear. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Linear. No seu próprio computador, primeiro pareie a Machine com sua conta.
2. Pressione **Entrar com Linear**, escolha seu espaço de trabalho e permita o acesso.
3. Ao voltar para The Machine, a integração verifica a conexão na hora e mostra o nome do espaço de trabalho.

Para conectar outro espaço de trabalho, adicione o Linear novamente. Escolha **Trabalho** ou **Pessoal**, como em qualquer conexão.

## Cole uma chave de API

Em **Ou cole uma chave de API**, pressione **Criar seu token**. O Linear abre **Configurações**, **Segurança e acesso**. Crie uma chave de API pessoal, copie e cole-a e pressione **Conectar**. No seu próprio computador, `assistant connect linear` também solicita a chave.

## Remover

- No painel: **Conexões**, abra o Linear, acesse **Detalhes** e selecione **Desconectar**. O conteúdo que já foi importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da integração na página de configuração.

## Revogar o acesso no Linear

No Linear: **Configurações**, **Segurança e acesso**. Depois, revogue o acesso da The Machine em aplicativos autorizados. Se você colou uma chave, revogue-a na mesma página.

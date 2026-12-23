---
title: LeadDelta
area: connections
summary: E-mails, telefones e cargos das suas conexões do LinkedIn, associados a pessoas que você já conhece. Ela só lê.
covers: connector:leaddelta
code: connectors/leaddelta.py, machine/people/leaddelta.py, onboarding.py
site: Connect, More sources, Remove
translated: cafb583f1093a78b
---
## O que ela lê

Suas conexões do LinkedIn, como LeadDelta as mantém: nome, endereços de e-mail, telefone, cargo, empresa e localização. Ela lê a lista inteira aproximadamente uma vez por dia.

Ela adiciona informações a pessoas que já estão no [Graph](graph.md) e nunca adiciona pessoas novas. Primeiro, uma conexão é associada por endereço de e-mail. Se não houver e-mail, a associação é feita pelo nome quando há apenas uma pessoa no Graph e uma conexão com esse nome. A pessoa associada recebe o cargo, a empresa, a localização, o telefone e os endereços de e-mail da conexão. Assim, um e-mail futuro enviado por ela será reconhecido desde a primeira mensagem.

Quando o cargo ou a empresa de alguém muda, a página da pessoa mostra essa informação uma vez, na mesma linha que as conexões do LinkedIn escrevem. Ela não importa mensagens nem cria tarefas.

## O que ela pode fazer

Nada no LeadDelta. Ela só lê e nunca altera, marca com tags nem exclui um contato.

## O que ela pede

Uma chave de API do LeadDelta, disponível nos planos pagos. O LeadDelta não permite entrar em apps, apenas usar essa chave. Como a chave também poderia alterar seus dados no LeadDelta, a The Machine só pede acesso à sua lista de contatos.

## Conecte

1. No LeadDelta: **Integrações**, **Chave de API**, **Gerar chave de API**. Copie a chave.
2. No painel: **Conexões**, **Clientes**, LeadDelta. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, LeadDelta. No seu próprio computador, `assistant connect leaddelta` também pede a chave.
3. Cole a chave e clique em **Conectar**.

A chave é verificada na hora. Se o LeadDelta deixar de aceitá-la, LeadDelta em **Conexões** solicitará uma nova chave.

## Remova

- No painel: **Conexões**, abra LeadDelta e selecione **Detalhes** e depois **Desconectar**. O que já foi adicionado continua lá.
- Em uma Machine hospedada, você também pode clicar em **Remover** ao lado de LeadDelta na página de configuração.
- **Excluir permanentemente** em uma pessoa também remove as informações que o LeadDelta tinha sobre ela, e a pessoa não será adicionada novamente na próxima leitura.

## Revogue a chave no LeadDelta

No LeadDelta: **Integrações**, **Chave de API**. Gere uma nova chave ou remova a atual.

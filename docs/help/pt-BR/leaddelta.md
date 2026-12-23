---
title: LeadDelta
area: connections
summary: E-mails, telefones e cargos das suas conexões do LinkedIn, associados a pessoas que você já conhece. Só leitura.
covers: connector:leaddelta
code: connectors/leaddelta.py, leaddelta_people.py, onboarding.py
site: Connect, More sources, Remove
translated: 035b7772da8d22e2
---
## O que ela lê

Suas conexões do LinkedIn, com os dados que o LeadDelta mantém: nome, endereços de e-mail, telefone, cargo, empresa e localização. A lista inteira é lida cerca de uma vez por dia.

Os dados são associados a pessoas que já estão no seu [Graph](graph.md), sem adicionar pessoas novas. A correspondência é feita primeiro pelo endereço de e-mail ou, quando só há uma pessoa no seu Graph e uma conexão com aquele nome, pelo nome. A pessoa correspondente recebe o cargo, a empresa, a localização, o telefone e os endereços de e-mail da conexão. Assim, um e-mail futuro dessa pessoa é reconhecido já na primeira mensagem.

Quando o cargo ou a empresa de alguém muda, a página da pessoa mostra essa mudança uma vez, na mesma linha que aparece nas conexões do LinkedIn. A integração não importa mensagens nem cria tarefas.

## O que ela pode fazer

Nada no LeadDelta. A integração só lê e nunca altera, marca nem exclui um contato.

## O que ela pede

Uma chave de API do LeadDelta, disponível nos planos pagos. O LeadDelta não permite que apps façam login, só oferece essa chave. Como a chave também pode alterar seus dados no LeadDelta, a The Machine só pede acesso à sua lista de contatos.

## Conectar

1. No LeadDelta: **Integrações**, **Chave de API**, **Gerar chave de API**. Copie a chave.
2. No painel: **Conexões**, **Clientes**, LeadDelta. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, LeadDelta. No seu próprio computador, `assistant connect leaddelta` também pede a chave.
3. Cole a chave e selecione **Conectar**.

A chave é validada na hora. Se o LeadDelta deixar de aceitá-la, o LeadDelta em **Conexões** pedirá uma nova chave.

## Remover

- No painel: **Conexões**, abra o LeadDelta, selecione **Detalhes** e depois **Desconectar**. O que já foi adicionado continua lá.
- Em uma Machine hospedada, você também pode selecionar **Remover** ao lado do LeadDelta na página de configuração.
- **Excluir permanentemente** em uma pessoa também remove os dados que o LeadDelta tinha sobre ela. Esses dados não voltam na próxima leitura.

## Revogar no LeadDelta

No LeadDelta: **Integrações**, **Chave de API** e crie uma nova chave ou remova a atual.

---
title: Zoom
area: connections
summary: Resumos e transcrições do AI Companion das reuniões que você organiza, além das suas próprias notas. Ela só lê.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 97c39c353b9563fb
---
## O que ela lê

O resumo do AI Companion de cada reunião do Zoom que você organiza e a transcrição, quando disponível: dos últimos 7 dias quando você conecta sua conta e, depois, das novas reuniões conforme elas acontecem. Ela também lê seu nome e e-mail do Zoom para saber de quem são as reuniões.

Os resumos exigem um plano pago do Zoom, o AI Companion ativado durante a reunião e a ausência de criptografia de ponta a ponta.

Quando outra pessoa organiza uma reunião, o Zoom mantém suas notas de IA (Minhas notas) na sua própria conta do Zoom. Sua Machine lê essas notas para as reuniões do Zoom na sua agenda, inclusive quando são organizadas por outra empresa, assim que seu acesso ao Zoom permitir a leitura das Minhas notas.

O Zoom também envia um e-mail quando as notas ficam prontas. Quando o e-mail é verificado como sendo realmente do Zoom e contém o resumo, a reunião mostra esse resumo até que a cópia do próprio Zoom chegue. Quando o e-mail contém apenas um link, a reunião mostra **Notas no Zoom**, que abre as notas no Zoom.

## O que ela faz com elas

Cada resumo é associado à reunião correspondente na sua agenda. Ele aparece em **Notas** e a transcrição, em **Transcrição**, marcada como **Do Zoom**, junto com tudo o que você adicionou. Sua Machine cria tarefas com as próximas etapas que cabem a você. Nada é enviado até você enviar.

## O que ela pode fazer

Ela só lê e apenas as suas próprias reuniões. Nunca cria, altera ou exclui nada no Zoom. Seu acesso ao Zoom fica na sua Machine.

## Conecte o Zoom

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup e acesse **Mais fontes**.
2. Abra o Zoom, escolha profissional ou pessoal e clique em **Conectar ao Zoom**.
3. Entre no Zoom e autorize a The Machine (desenvolvida pela Salesflare).

Ou, no painel: **Conexões**, **Reuniões**, escolha Zoom e clique em **Entrar com Zoom**. Quando terminar, você voltará ao painel.

No seu próprio computador, depois que ela estiver [pareada à sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **Reuniões**, escolha Zoom e clique em **Entrar com Zoom**.

Uma conexão Maton existente continua funcionando. Abra essa conexão e clique em **Entrar com Zoom**. Use a mesma conta do Zoom para manter seu histórico e suas configurações.

## Remova a conexão

- No painel: **Conexões**, abra o Zoom, **Detalhes** e depois **Desconectar**. A leitura será interrompida. O que já foi importado continuará disponível.
- Em uma Machine hospedada, você também pode clicar em **Remover** ao lado do Zoom na página de configuração.

## Desinstale no Zoom

Entre em marketplace.zoom.us, abra Manage, depois Added Apps e remova a The Machine. Ela não poderá mais ler nada. O que já foi importado continuará na sua Machine até você excluir. Consulte [Cancelar e excluir](cancel-and-delete.md).

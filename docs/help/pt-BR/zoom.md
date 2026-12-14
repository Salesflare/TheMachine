---
title: Zoom
area: connections
summary: Resumos e transcrições do AI Companion das reuniões que você organiza, além das suas próprias anotações do My Notes. A integração só lê.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 9d19950677f8f5c8
---
## O que ela lê

O resumo do AI Companion de cada reunião do Zoom que você organiza e a transcrição, quando disponível: os últimos 7 dias quando você conecta a integração e, depois, as novas reuniões à medida que acontecem. Ela também lê seu nome e e-mail do Zoom para saber de quem são as reuniões.

Os resumos exigem um plano pago do Zoom, o AI Companion ativado durante a reunião e a ausência de criptografia de ponta a ponta.

Quando outra pessoa organiza uma reunião, o Zoom mantém suas anotações com IA (My Notes) na sua própria conta do Zoom. Sua Machine lê essas anotações nas reuniões do Zoom que estão na sua agenda, mesmo quando outra empresa organiza a reunião, assim que seu acesso ao Zoom permite ler o My Notes.

O Zoom também envia um e-mail quando as anotações ficam prontas. Quando confirmamos que o e-mail realmente veio do Zoom e que contém o resumo, a reunião mostra o resumo até que a cópia do próprio Zoom chegue. Se o e-mail tiver apenas um link, a reunião mostra **Notas no Zoom**, que abre as anotações no Zoom.

## O que ela faz com essas informações

Cada resumo é associado à reunião correspondente na sua agenda. Ele aparece em **Notas** na reunião, e a transcrição aparece em **Transcrição**, marcada como **Do Zoom**, junto com tudo o que você adicionou. Sua Machine cria tarefas com as próximas etapas que cabem a você. Nada é enviado até você enviar.

## O que ela pode fazer

A integração só lê informações, e apenas das suas próprias reuniões. Ela nunca cria, altera ou exclui nada no Zoom. Seu acesso ao Zoom continua na sua Machine.

## Conecte a integração

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup e acesse **Mais fontes**.
2. Abra o Zoom, escolha entre conta de trabalho ou pessoal e clique em **Conectar ao Zoom**.
3. Entre no Zoom e autorize a The Machine, desenvolvida pela Salesflare.

Ou, no painel: **Conexões**, **Reuniões**, escolha Zoom e clique em **Entrar com Zoom**. Quando terminar, você voltará ao painel.

No seu próprio computador, depois que ele estiver [vinculado à sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **Reuniões**, escolha Zoom e clique em **Entrar com Zoom**.

Uma conexão existente com Maton continua funcionando. Abra essa conexão e clique em **Entrar com Zoom**. Use a mesma conta do Zoom para manter seu histórico e suas configurações.

## Remova a integração

- No painel: **Conexões**, abra o Zoom, acesse **Detalhes** e clique em **Desconectar**. A integração para de ler informações. O que ela já importou permanece.
- Em uma Machine hospedada, você também pode clicar em **Remover** ao lado da integração na página de configuração.

## Desinstale no Zoom

Entre em marketplace.zoom.us, abra Manage, depois Added Apps e remova The Machine. A integração não poderá mais ler nada. O que ela já importou continuará na sua Machine até você excluir: consulte [Cancelar e excluir](cancel-and-delete.md).

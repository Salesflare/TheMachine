---
title: Zoom
area: connections
summary: Os resumos e as transcrições do AI Companion das reuniões que você organiza, além das suas anotações do My Notes. A integração só lê.
covers: connector:zoom
code: connectors/zoom.py, machine/meetings/meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 1b9b7e274fc81df6
---
## O que ele lê

O resumo do AI Companion de cada reunião do Zoom que você organiza e a transcrição, quando disponível: as dos últimos 7 dias quando você conecta sua conta e, depois, as novas que forem chegando. Ele também lê seu nome e e-mail do Zoom para saber de quem são as reuniões.

Os resumos exigem um plano pago do Zoom, o AI Companion ativado durante a reunião e que a criptografia de ponta a ponta esteja desativada.

Quando outra pessoa organiza a reunião, o Zoom guarda suas anotações de IA (My Notes) na sua própria conta do Zoom. Sua Machine lê essas anotações das reuniões do Zoom que estão no seu calendário, inclusive quando outra empresa organiza a reunião, assim que sua conexão com o Zoom permite ler o My Notes.

O Zoom também envia um e-mail quando as anotações ficam prontas. Quando confirmamos que o e-mail veio mesmo do Zoom e que ele contém o resumo, a reunião mostra esse resumo até que a cópia do próprio Zoom chegue. Quando o e-mail contém apenas um link, a reunião mostra **Notas no Zoom**, que abre as anotações no Zoom.

## O que ela faz com eles

Cada resumo é associado à reunião correspondente no seu calendário. Ele aparece em **Notas** da reunião, e a transcrição aparece em **Transcrição**, marcada como **Do Zoom**, junto com o que você adicionou. Sua Machine cria tarefas com os próximos passos que cabem a você. Nada é enviado até você enviar.

## O que ela pode fazer

Ela só lê, e apenas as suas próprias reuniões. Nunca cria, altera ou exclui nada no Zoom. Seu acesso ao Zoom fica na sua Machine.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup e acesse **Mais fontes**.
2. Abra o Zoom, escolha trabalho ou pessoal e pressione **Conectar Zoom**.
3. Entre no Zoom e autorize The Machine, criada pela Salesflare.

Ou, no painel: **Conexões**, **Reuniões**, escolha Zoom e pressione **Entrar com Zoom**. Quando terminar, você voltará ao painel.

No seu próprio computador, depois que ele estiver [pareado com sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **Reuniões**, escolha Zoom e pressione **Entrar com Zoom**.

Uma conexão existente com o Maton continua funcionando. Abra essa conexão e pressione **Entrar com Zoom**. Use a mesma conta do Zoom para manter seu histórico e suas configurações.

## Remover

- No painel: acesse **Conexões**, abra o Zoom e selecione **Detalhes** e **Desconectar**. A leitura será interrompida. O que já foi importado continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Zoom na página de configuração.

## Desinstalar do Zoom

Entre em marketplace.zoom.us, abra Manage, depois Added Apps e remova The Machine. Ela não poderá mais ler nada. O que já foi importado continuará na sua Machine até você excluir: veja [Cancelar e excluir](cancel-and-delete.md).

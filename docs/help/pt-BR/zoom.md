---
title: Zoom
area: connections
summary: Os resumos e as transcrições do AI Companion das reuniões que você organiza, além das suas próprias notas em Minhas notas. Ele só lê.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 2827abc29672d027
---
## O que ela lê

O resumo do AI Companion de cada reunião do Zoom que você organiza e a transcrição, quando houver: dos últimos 7 dias quando você conecta sua conta e, depois, das novas reuniões à medida que acontecem. Ela também lê seu nome e e-mail no Zoom para saber de quem são as reuniões.

Os resumos exigem um plano pago do Zoom, o AI Companion ativado durante a reunião e a ausência de criptografia de ponta a ponta.

Quando outra pessoa organiza a reunião, o Zoom mantém suas notas de IA (Minhas notas) na sua própria conta do Zoom. Sua Machine as lê para as reuniões do Zoom que estão no seu calendário, inclusive quando outra empresa organiza a reunião, assim que seu acesso ao Zoom permite ler Minhas notas.

O Zoom também envia um e-mail quando as notas estão prontas. Quando o e-mail é verificado como sendo realmente do Zoom e contém o resumo, ele aparece na reunião até que a cópia do próprio Zoom chegue. Quando o e-mail contém apenas um link, a reunião mostra **Notas no Zoom**, que abre as notas no Zoom.

## O que ela faz com elas

Cada resumo é associado à reunião correspondente no seu calendário. Ele aparece em **Notas** nessa reunião, e a transcrição aparece em **Transcrição**, marcada como **Do Zoom**, junto do que você adicionou. Sua Machine cria tarefas com as próximas etapas que cabem a você. Nada é enviado até você enviar.

## O que ela pode fazer

Ela só lê, e apenas suas próprias reuniões. Nunca cria, altera ou exclui nada no Zoom. Seu acesso ao Zoom fica na sua Machine.

## Conectar

Em uma Machine hospedada:

1. Abra sua página de configuração em app.themachine.computer/setup e acesse **Mais fontes**.
2. Abra o Zoom, escolha entre uso profissional ou pessoal e selecione **Conectar ao Zoom**.
3. Entre no Zoom e autorize a The Machine (criada pela Salesflare).

Ou, no painel: **Conexões**, **Reuniões**, selecione Zoom e escolha **Entrar com o Zoom**. Quando terminar, você voltará ao painel.

No seu próprio computador, depois que ela estiver [conectada à sua conta](friends.md#a-machine-on-your-own-computer): abra **Conexões**, depois **Reuniões**, selecione Zoom e escolha **Entrar com o Zoom**.

## Remover

- No painel: **Conexões**, abra o Zoom, acesse **Detalhes** e selecione **Desconectar**. Ela para de ler. O que já foi importado continua lá.
- Em uma Machine hospedada, você também pode selecionar **Remover** ao lado do Zoom na página de configuração.

## Desinstalar no Zoom

Entre em marketplace.zoom.us, abra Manage, depois Added Apps e remova a The Machine. Ela não poderá mais ler nada. O que já foi importado continua na sua Machine até você excluir: consulte [Cancelar e excluir](cancel-and-delete.md).

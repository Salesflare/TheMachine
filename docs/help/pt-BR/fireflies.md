---
title: Fireflies
area: connections
summary: Resumos e transcrições das reuniões gravadas pelo Fireflies. Ele só lê.
covers: connector:fireflies
code: connectors/fireflies.py, meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: d44f7eeec8bf92ce
---
## O que lê

Os resumos e as transcrições que o Fireflies fez das reuniões de que você participou: os últimos 7 dias quando você conecta, e as novas reuniões conforme chegam. Uma reunião que o Fireflies ainda está resumindo chega quando fica pronta.

Cada item é associado à reunião correspondente no seu Calendário: aquela que o Fireflies identifica pelo nome, ou, se não houver, a reunião com o mesmo link do Zoom ou do Google Meet, ou então a reunião no mesmo horário. O resumo geral, os itens de ação e as palavras-chave do Fireflies vão para Notas, e a transcrição com os participantes vai para Transcrição, marcada como **Do Fireflies**. O que você adicionou fica como está.

Depois da reunião, The Machine lê esses dados para identificar o que foi prometido, decidido ou ainda está pendente, como "Vou enviar a apresentação", e cria tarefas apenas para próximos passos claros. As pessoas da reunião são vinculadas ao seu [Graph](graph.md) pelo endereço de e-mail.

## O que pode fazer

Nada no Fireflies. Ele só lê e nunca altera, compartilha ou exclui uma reunião.

## O que solicita

Sua chave de API do Fireflies. Ele lê as reuniões que você pode ver no Fireflies, mas só importa aquelas de que você participou. O plano gratuito do Fireflies permite 500 solicitações de API por dia, o que é suficiente: The Machine verifica a cada 15 minutos e lê cada reunião uma vez.

## Conectar

1. No Fireflies: **Integrações**, **Fireflies API**. Copie sua chave de API.
2. No painel: **Conexões**, **Reuniões**, Fireflies. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Fireflies. No seu próprio computador, `assistant connect fireflies` também solicita a chave.
3. Cole a chave, escolha **Trabalho** ou **Pessoal** e pressione **Conectar**.

A chave é verificada na hora, e a conexão recebe o nome do seu endereço do Fireflies. Se o Fireflies recusar a chave mais tarde, Fireflies em **Conexões** solicitará uma nova. Se o Fireflies ficar ocupado ou offline por algum tempo, The Machine tentará novamente automaticamente.

## Remover

- No painel: **Conexões**, abra Fireflies, **Detalhes** e **Desconectar**. O que já foi importado continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da conexão na página de configuração.

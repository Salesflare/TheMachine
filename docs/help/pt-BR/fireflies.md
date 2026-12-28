---
title: Fireflies
area: connections
summary: Resumos e transcrições das reuniões gravadas pelo Fireflies. A integração só lê.
covers: connector:fireflies
code: connectors/fireflies.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 61f94ffe984c5aa2
---
## O que ela lê

Os resumos e as transcrições que o Fireflies fez das reuniões de que você participou: os últimos 7 dias no momento da conexão e, depois, as novas reuniões conforme chegam. Uma reunião que o Fireflies ainda estiver resumindo só aparece quando estiver pronta.

Cada item é associado à reunião correspondente no seu Calendário: primeiro, à reunião indicada pelo Fireflies; se não houver, à reunião com o mesmo link do Zoom ou do Google Meet; caso contrário, à reunião no mesmo horário. A visão geral, os itens de ação e as palavras-chave do Fireflies aparecem em Notas, e a transcrição com os participantes aparece em Transcrição, com a indicação **Do Fireflies**. O que você adicionou por conta própria continua lá.

Depois da reunião, a The Machine lê esses dados para identificar o que foi prometido, decidido ou ainda está pendente, como “Vou enviar a apresentação”, e cria tarefas apenas para próximos passos claros. As pessoas da reunião são vinculadas ao seu [Graph](graph.md) pelo endereço de e-mail.

## O que ela pode fazer

Nada no Fireflies. A integração só lê e nunca altera, compartilha ou exclui uma reunião.

## O que ela precisa

Sua chave de API do Fireflies. A integração lê as reuniões que você consegue ver no Fireflies, mas só importa aquelas de que você participou. O plano gratuito do Fireflies permite 500 solicitações de API por dia, o que é suficiente: The Machine verifica a cada 15 minutos e lê cada reunião uma única vez.

## Conectar

1. No Fireflies, acesse **Integrações** e **Fireflies API**. Copie sua chave de API.
2. No painel, acesse **Conexões**, **Reuniões** e Fireflies. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup, acesse **Mais fontes** e Fireflies. No seu próprio computador, `assistant connect fireflies` também pede a chave.
3. Cole a chave, escolha **Trabalho** ou **Pessoal** e toque em **Conectar**.

A chave é verificada na hora, e a conexão recebe o nome do seu endereço no Fireflies. Se o Fireflies deixar de aceitar a chave, Fireflies em **Conexões** pede uma nova. Se o Fireflies estiver ocupado ou fora do ar por algum tempo, a integração tenta novamente por conta própria.

## Remover

- No painel, acesse **Conexões**, abra Fireflies, toque em **Detalhes** e depois em **Desconectar**. O que já foi importado continua lá.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado da conexão na página de configuração.

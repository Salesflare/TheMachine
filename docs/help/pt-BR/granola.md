---
title: Granola
area: connections
summary: Notas e transcrições das reuniões em que você participou no Granola. Só leitura.
covers: connector:granola
code: connectors/granola.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 418adf8d0c15c712
---
## O que ela lê

As notas e transcrições das reuniões em que você participou no Granola: as dos últimos 7 dias quando você conecta a conta e, depois, as novas conforme chegam. As notas que ainda estão sendo escritas chegam quando o Granola termina de prepará-las.

Cada nota é associada à reunião correspondente na sua agenda, à reunião que o Granola identifica ou, se não encontrar uma, à reunião no mesmo horário. As notas do Granola ficam em Notas, e a transcrição, em Transcrição, com a marcação **Do Granola**. O que você adicionou fica como está.

Depois da reunião, a The Machine lê as notas e transcrições para identificar o que foi prometido, decidido ou ainda ficou pendente, como "Vou enviar a apresentação", e cria tarefas apenas para próximos passos claros. As pessoas na reunião são vinculadas ao seu [Graph](graph.md) pelo endereço de e-mail.

## O que ela pode fazer

Nada no Granola. Ela só lê e nunca altera, compartilha ou exclui uma nota.

## O que ela pede

Uma chave de API pessoal do Granola. O Granola oferece chaves de API nos planos Business e Enterprise. A chave lê suas notas e as que foram compartilhadas com você, como aparecem para você no Granola.

## Conectar

1. No app para computador do Granola: **Configurações**, **Conectores**, **Chaves de API**. Crie uma chave com acesso a notas pessoais e copie-a.
2. No painel: **Conexões**, **Reuniões**, Granola. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Granola. No seu próprio computador, `assistant connect granola` também pede a chave.
3. Cole a chave, escolha **Trabalho** ou **Pessoal** e pressione **Conectar**.

A chave é verificada na hora. Se o Granola deixar de aceitá-la, Granola em **Conexões** pedirá uma nova chave.

## Remover

- No painel: **Conexões**, abra Granola, selecione **Detalhes** e depois **Desconectar**. O que já foi importado continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado de Granola na página de configuração.

## Revogar a chave no Granola

No app para computador do Granola: **Configurações**, **Conectores**, **Chaves de API**. Depois, exclua a chave.

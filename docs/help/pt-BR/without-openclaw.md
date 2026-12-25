---
title: Pare de usar OpenClaw no seu computador
area: getting-started
summary: Deixe uma Machine instalada com OpenClaw fazer o trabalho por conta própria, usando o modelo e as chaves que você já tem.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 0a4865302cf20872
---
Para uma Machine instalada com OpenClaw em um computador seu. Ela pode fazer todo o trabalho por conta própria, sem que você precise configurar nada de novo. O OpenClaw continua sendo seu: a IA, as chaves, as ferramentas, os chats e os arquivos dele continuam como estão. Só o plugin da The Machine é desativado nesse computador, e um pequeno plugin é instalado para manter as chaves fora dos chats salvos do OpenClaw, como antes. Não quer isso? Adicione `--without-key-guard` na etapa 3.

## Se você usa OpenClaw e quer que a The Machine funcione sem ele

1. No terminal, execute `assistant openclaw unused`. Nada muda ainda: o comando lista o que será mantido, o que não será e o que vai funcionar de forma limitada.
2. Se for solicitado que você faça login, execute `assistant openclaw sign-ins` e abra o link. Um **Plano do ChatGPT** precisa de um login para a própria The Machine, com **Também para o trabalho que ela faz por conta própria** ativada. Um **Plano do Claude** é ativado pelo Claude Code nesse computador.
3. De acordo com a lista? Execute `assistant openclaw unused --yes`. Sua Machine faz uma pergunta rápida sobre cada chave e endereço primeiro. Se algum deles não responder, ela continua usando o OpenClaw e explica o motivo.

Um modelo que só entra em ação quando o principal falha e que não está conectado aqui não será transferido. A lista informa qual é.

A partir daí, você escolhe a IA em **Configurações**, **Modelo**. O que você alterar no OpenClaw não terá mais efeito na The Machine.

Mantenha a pasta do OpenClaw, `~/.openclaw`. As anotações e habilidades da sua assistente, as regras para as ferramentas e os servidores de ferramentas continuam lá. O próprio programa OpenClaw pode parar de funcionar. Se a pasta não estiver lá, o painel informa o que está faltando.

Para voltar, inicie o OpenClaw e execute `assistant openclaw back`. Isso reativa o plugin da The Machine nesse computador. Se sua Machine não iniciar desse jeito, ela continua funcionando sem o OpenClaw, como antes. Caso contrário, ela volta a usar as configurações do OpenClaw e exclui sua própria cópia das chaves, inclusive as que você adicionou na The Machine desde então.

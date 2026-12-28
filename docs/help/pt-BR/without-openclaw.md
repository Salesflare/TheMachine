---
title: Pare de usar OpenClaw no seu próprio computador
area: getting-started
summary: Deixe sua Machine, instalada com OpenClaw, trabalhar por conta própria, usando o modelo e as chaves que você já tem.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 302f2173f5888e88
---
Este artigo é para quem tem uma Machine instalada com OpenClaw em um computador próprio. Ela pode fazer todo o trabalho por conta própria, sem que você precise configurar nada de novo. OpenClaw continua sendo seu: a IA, as chaves, as ferramentas, os chats e os arquivos dele continuam como estão. Só o plugin da The Machine é desativado ali, e um plugin pequeno é instalado para manter as chaves fora dos chats salvos dela, como antes. Não quer isso? Adicione `--without-key-guard` na etapa 3.

## Se você usa OpenClaw e quer que a The Machine funcione sem ele

1. No terminal, execute `assistant openclaw unused`. Nada muda ainda: o comando lista o que será mantido, o que não será e o que terá menos recursos.
2. Se aparecer uma solicitação de login, execute `assistant openclaw sign-ins` e abra o link. Para usar um **Plano do ChatGPT**, você precisa entrar na própria The Machine e ativar **Também para o trabalho que ela faz por conta própria**. Um **Plano do Claude** continua funcionando pelo Claude Code nesse computador.
3. Tudo certo com a lista? Execute `assistant openclaw unused --yes`. Primeiro, sua Machine faz uma pergunta rápida a cada chave e endereço. Se algum não responder, ela continua usando OpenClaw e explica o motivo.

Um modelo que só entra em ação quando o principal falha e que não está conectado aqui fica de fora. A lista informa qual é.

A partir daí, escolha a IA em **Configurações**, **Modelo**. O que você mudar no OpenClaw não terá mais efeito na The Machine.

Mantenha a pasta do OpenClaw, `~/.openclaw`. As anotações e habilidades do seu assistente, as regras para as ferramentas e os servidores de ferramentas continuam lá. O programa OpenClaw em si pode ser encerrado. Se a pasta não estiver lá, o painel informa o que está faltando.

## Use a The Machine no seu OpenClaw

Seus chats no OpenClaw deixam de ter as ferramentas do plugin da The Machine. Para usar a The Machine ali novamente, conecte-a como uma IA: consulte “No OpenClaw” em [Conexões de IA](ai-connections.md).

- Voltam a funcionar: suas tarefas, o que a The Machine aprendeu, lembrar de algo, rotinas e editar um rascunho.
- Só no painel: esquecer algo, monitorar uma página da web e comunicar um bug.

## Voltar

Para voltar, inicie o OpenClaw e execute `assistant openclaw back`. Isso reativa o plugin da The Machine ali. Se sua Machine não iniciar assim, ela continuará funcionando sem o OpenClaw, como antes. Caso contrário, ela volta a usar as configurações do OpenClaw e apaga a própria cópia das chaves, inclusive as que você adicionou na The Machine nesse meio-tempo.

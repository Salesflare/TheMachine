---
title: Trakkr
area: connections
summary: Acompanhe as pontuações diárias de como as respostas de IA mencionam sua marca, com o Trakkr. Ele só lê os dados.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a5897258e8152dc0
---
## O que ele lê

As pontuações que o Trakkr registra para suas marcas nas respostas de IA, como ChatGPT, Claude, Perplexity e Gemini: os últimos 30 dias quando você conecta e, depois, cada novo dia.

Para cada dia: sua pontuação de visibilidade (de 0 a 100; quanto mais cedo as respostas de IA mencionarem você, maior a pontuação), presença (quantas respostas mencionam você), sua posição média e as menções, além das pontuações dos concorrentes. A cada dia, também é atualizado um resumo dos últimos 30 dias, com sua pontuação por modelo de IA e os sites mais citados pelas respostas de IA.

[Páginas](pages.md) e o chat podem usar esses números e vinculá-los como fontes. Eles nunca criam tarefas.

## O que ele pode fazer

Nada. O Trakkr só lê os dados e nunca altera suas marcas, prompts ou configurações.

## O que ele pede

Uma chave de API do Trakkr. A API do Trakkr está incluída no plano Scale. Ela lê até cinco marcas ativas às quais a chave tem acesso.

## Conectar

1. No Trakkr: **Exports**, **API keys**. Crie uma chave e copie-a.
2. No painel: **Conexões**, **+ Adicionar**, Trakkr. No seu próprio computador, `assistant connect trakkr` também pede a chave.
3. Cole a chave, mantenha **Trabalho** (ou escolha **Pessoal**) e clique em **Conectar**.

A chave é verificada na hora, e a conexão recebe o nome da sua marca. Se o Trakkr deixar de aceitar a chave, ele pedirá uma nova em **Conexões**.

O Trakkr está sendo testado primeiro em algumas Machines, então talvez ainda não apareça em **+ Adicionar**.

## Remover

No painel: **Conexões**, abra o Trakkr, **Detalhes** e, em seguida, **Desconectar**. O que já foi importado continua disponível.

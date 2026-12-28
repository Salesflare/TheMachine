---
title: Rankshift
area: connections
summary: Veja diariamente quantas respostas de IA mencionam sua marca, com dados do Rankshift. A integração só lê dados.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 53f08d61096c45e5
---
## O que ela lê

Os números que o Rankshift acompanha sobre sua marca em respostas de IA, como as do ChatGPT, Perplexity e Gemini: os últimos 30 dias no momento da conexão e, depois, cada novo dia.

Para cada dia: sua visibilidade (em quantas respostas de IA sua marca apareceu), sua participação de voz, quantas vezes seu site foi citado, a visibilidade em cada modelo de IA e os concorrentes que o Rankshift acompanha junto com você. A cada dia, também é atualizada uma visão geral dos últimos 30 dias com os sites mais citados em respostas de IA.

Pergunte sobre esses números no chat ou encontre-os em Pesquisar. Eles nunca criam tarefas.

## O que ela pode fazer

Nada no Rankshift. A integração só lê dados e nunca altera seus prompts, suas marcas ou suas configurações.

## O que ela pede

Um token de API do Rankshift. Cada token dá acesso de leitura a um projeto. O acesso à API está incluído nos planos pagos do Rankshift.

## Conectar

1. No Rankshift, acesse **Integrações** e **API**. Crie um token e copie-o.
2. No painel, acesse **Conexões**, **Análises** e Rankshift. No seu próprio computador, `assistant connect rankshift` também pede o token.
3. Cole o token, mantenha **Trabalho** (ou escolha **Pessoal**) e pressione **Conectar**.

O token é verificado na hora, e a conexão recebe o nome da sua marca. Se o projeto ainda não tiver uma marca definida como sua, a integração pedirá que você faça isso primeiro no Rankshift. Se depois o Rankshift recusar o token, o Rankshift em **Conexões** pedirá um novo.

## Remover

No painel, acesse **Conexões**, abra o Rankshift e selecione **Detalhes** e **Desconectar**. Os dados que já foram importados continuam disponíveis.

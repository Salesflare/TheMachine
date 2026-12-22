---
title: Rankshift
area: connections
summary: Dados diários sobre quantas vezes respostas de IA mencionam sua marca, fornecidos pelo Rankshift. Ele só lê.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 28d9bf8cf2596a21
---
## O que ele lê

Os dados que o Rankshift acompanha sobre sua marca em respostas de IA, como as do ChatGPT, Perplexity e Gemini: os últimos 30 dias no momento da conexão e, depois, cada novo dia.

A cada dia: sua visibilidade (em quantas respostas de IA sua marca apareceu), sua participação de voz, quantas vezes seu site foi citado, a visibilidade por modelo de IA e os concorrentes que o Rankshift acompanha junto com você. A cada dia, também atualiza uma visão geral dos últimos 30 dias com os sites mais citados nas respostas de IA.

[Páginas](pages.md) e o chat podem usar esses dados e incluí-los como fontes. Eles nunca criam tarefas.

## O que ele pode fazer

Nada no Rankshift. Ele só lê e nunca altera suas instruções, marcas ou configurações.

## O que ele solicita

Um token de API do Rankshift. Cada token dá acesso a um projeto. O acesso à API está incluído nos planos pagos do Rankshift.

## Conectar

1. No Rankshift: **Integrações**, **API**. Crie um token e copie-o.
2. No painel: **Conexões**, **+ Adicionar**, Rankshift. No seu próprio computador, `assistant connect rankshift` também solicita o token.
3. Cole o token, mantenha **Trabalho** (ou escolha **Pessoal**) e pressione **Conectar**.

O token é verificado na hora, e a conexão recebe o nome da sua marca. Se o projeto ainda não tiver uma marca definida como sua, você receberá uma mensagem para defini-la primeiro no Rankshift. Se mais tarde o Rankshift recusar o token, o Rankshift em **Conexões** solicitará um novo.

O Rankshift está em fase de testes em algumas Machines, então talvez ainda não apareça em **+ Adicionar**.

## Remover

No painel: **Conexões**, abra o Rankshift, **Detalhes** e, em seguida, **Desconectar**. O que ele já importou continua disponível.

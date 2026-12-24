---
title: Trakkr
area: connections
summary: Pontuações diárias da Trakkr sobre como as respostas de IA mencionam sua marca. A integração só consulta dados.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a6b5993db8d62830
---
## O que ela lê

As pontuações que a Trakkr registra para suas marcas em respostas de IA, como ChatGPT, Claude, Perplexity e Gemini: os últimos 30 dias quando você conecta a integração e, depois, cada novo dia.

Para cada dia: sua pontuação de visibilidade (de 0 a 100; quanto mais cedo as respostas de IA mencionarem você, maior a pontuação), presença (quantas respostas mencionam você), sua posição média e o número de menções, além das pontuações dos concorrentes. A cada dia, ela também atualiza um resumo dos últimos 30 dias, com sua pontuação por modelo de IA e os sites mais citados nas respostas de IA.

Pergunte sobre esses números no chat ou encontre-os na Busca. Eles nunca geram tarefas.

## O que ela pode fazer

Nada na Trakkr. Ela só consulta dados e nunca altera suas marcas, prompts ou configurações.

## O que ela solicita

Uma chave de API da Trakkr. A API da Trakkr está incluída no plano Scale. Ela consulta até cinco marcas ativas que a chave pode acessar.

## Conectar

1. Na Trakkr: **Exportações**, **Chaves de API**. Crie uma chave e copie-a.
2. No painel: **Conexões**, **Análises**, Trakkr. No seu próprio computador, `assistant connect trakkr` também solicita a chave.
3. Cole a chave, mantenha **Trabalho** (ou escolha **Pessoal**) e pressione **Conectar**.

A integração verifica a chave na hora e dá à conexão o nome da sua marca. Se mais tarde a Trakkr rejeitar a chave, a Trakkr em **Conexões** solicitará uma nova.

## Remover

No painel: **Conexões**, abra a Trakkr, **Detalhes** e depois **Desconectar**. O que ela já importou continua.

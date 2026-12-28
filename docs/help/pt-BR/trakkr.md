---
title: Trakkr
area: connections
summary: Pontuações diárias da Trakkr sobre como as respostas de IA mencionam sua marca. A integração só consulta dados.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove, API and MCP
translated: d7453e9a607e5249
---
## O que ela lê

As pontuações que a Trakkr registra para suas marcas em respostas de IA, como ChatGPT, Claude, Perplexity e Gemini: os últimos 30 dias quando você conecta a integração e, depois, cada novo dia.

Para cada dia: sua pontuação de visibilidade (de 0 a 100; quanto mais cedo as respostas de IA mencionarem você, maior a pontuação), presença (quantas respostas mencionam você), sua posição média e o número de menções, além das pontuações dos concorrentes. A cada dia, ela também atualiza um resumo dos últimos 30 dias, com sua pontuação por modelo de IA e os sites mais citados nas respostas de IA.

Pergunte sobre esses números no chat ou encontre-os em Pesquisar. Eles nunca geram tarefas.

## O que ela pode fazer

Nada na Trakkr. A integração só consulta dados e nunca altera suas marcas, prompts ou configurações.

## O que ela solicita

Sua autorização na Trakkr, em qualquer um dos planos pagos. Sem o plano Scale, você não precisa de uma chave de API. A integração lê até cinco marcas ativas às quais você tem acesso lá.

Se o seu plano não incluir concorrentes ou sites citados, eles também não aparecerão aqui. No plano Scale, você pode usar uma chave de API.

## Conectar

1. No painel: **Conexões**, **Análises**, Trakkr. No seu computador, `assistant connect trakkr` também funciona.
2. Mantenha **Trabalho** (ou escolha **Pessoal**) e clique em **Entrar com Trakkr**.
3. Clique em **Abrir Trakkr** e autorize o acesso por lá. A conexão é feita automaticamente. Se o navegador mostrar uma página que não abrir, copie o endereço e cole aqui.

Para usar uma chave: clique em **Usar uma chave de API**. Crie uma na Trakkr em **Exportações**, **Chaves de API**, cole-a e clique em **Conectar**.

A integração lê suas marcas na hora e dá à conexão o nome delas. Se a Trakkr encerrar a sessão ou rejeitar a chave, a conexão da Trakkr em **Conexões** pedirá que você conecte novamente. Outro espaço de trabalho da Trakkr precisa de uma conexão própria: adicione-o com **+ Adicionar**.

Já se conectou com uma chave? Faça login do mesmo jeito. A conexão mantém o histórico, e os dados não são importados duas vezes.

## Remover

No painel: **Conexões**, abra Trakkr e selecione **Detalhes** e **Desconectar**. Os dados já importados permanecem. A sessão é removida da sua Machine; você também pode encerrá-la na Trakkr em **Configurações**, **API e MCP**.

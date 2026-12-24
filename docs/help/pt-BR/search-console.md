---
title: Google Search Console
area: connections
summary: Veja o desempenho dos seus sites na Busca do Google com o Google Search Console. A integração só lê dados.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py
site: Connect, Remove
translated: 3ff6a905d09eff8b
---
## O que ela lê

Para cada site que você acompanha: cliques, impressões, taxa de cliques e posição média por dia. Os últimos 30 dias quando você conecta, e depois cada novo dia. O Google leva dois ou três dias para consolidar os dados de cada dia, então os números mais recentes têm alguns dias.

A cada novo dia, também atualiza um resumo dos últimos 28 dias: como eles se comparam aos 28 dias anteriores, suas principais pesquisas e páginas e aquelas que ganharam ou perderam cliques de forma significativa. O Google omite pesquisas raras, então a soma das pesquisas fica abaixo do total.

Pergunte sobre esses números no chat ou encontre-os na Busca. Eles nunca viram tarefas.

## O que ela pode fazer

Nada no Search Console. Ela só lê dados e nunca altera seus sites, sitemaps ou usuários.

## O que ela pede

Permissão para visualizar os dados do Search Console na Conta do Google que você escolher. Esse login é separado: o que essa conta já faz aqui, como e-mail e calendário, continua igual.

Ela funciona em uma Machine no seu próprio computador, desde que o Gmail ou o Google Calendar esteja conectado nela com seu próprio app do Google. As Machines hospedadas por nós ainda não oferecem essa opção.

## Conectar

1. No painel: **Conexões**, **Análises**, Google Search Console. No seu próprio computador, `assistant connect search_console` faz a mesma coisa.
2. Mantenha **Trabalho** (ou escolha **Pessoal**) e pressione **Conectar**.
3. Escolha a Conta do Google que você usa para acessar o Search Console e permita o acesso na página do Google.
4. Escolha seus sites. Quando o Search Console mostra um domínio inteiro, os endereços separados dele fazem parte do domínio e não aparecem na lista.

Se aparecer uma mensagem dizendo que a API do Search Console está desativada no seu projeto do Google Cloud, pressione **Abrir Google Cloud**. Faça login com a conta usada para criar seu app do Google, pressione **Ativar** e aguarde um minuto. Depois, pressione **Tentar de novo**. Se o Google encerrar sua sessão mais tarde, o Search Console em **Conexões** vai pedir que você faça login novamente.

Para acompanhar outros sites, abra o Search Console em **Conexões**, pressione **Detalhes** e depois **Reconectar**.

## Remover

No painel: **Conexões**, abra o Search Console, pressione **Detalhes** e depois **Desconectar**. O login será removido da sua Machine. O que ela já importou continua na sua Machine.

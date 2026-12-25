---
title: Google Search Console
area: connections
summary: Veja o desempenho dos seus sites na Pesquisa Google com o Google Search Console. A integração só consulta dados.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: a7ca5d96adecf19f
---
## O que ela consulta

Para cada site que você acompanha: cliques, impressões, taxa de cliques e posição média por dia. Os últimos 30 dias quando você conecta e, depois, cada novo dia. O Google leva dois ou três dias para consolidar os dados de um dia, então os números mais recentes têm alguns dias.

Cada novo dia também atualiza um resumo dos últimos 28 dias: uma comparação com os 28 dias anteriores, suas principais pesquisas e páginas e aquelas que tiveram aumento ou queda clara no número de cliques. O Google omite pesquisas raras, então a soma delas é menor que o total.

Pergunte sobre esses números no chat ou encontre-os na Busca. Eles nunca viram tarefas.

## O que ela pode fazer

Nada no Search Console. Ela só consulta dados e nunca altera seus sites, sitemaps ou usuários.

## O que ela solicita

Permissão para consultar os dados do Search Console na Conta do Google que você escolher. Esse login é separado: o que essa conta já faz aqui, como gerenciar e-mails e agenda, continua igual.

Ela funciona em uma Machine no seu próprio computador, desde que o Gmail ou o Google Calendar esteja conectado nela com seu próprio app do Google. Machines hospedadas por nós ainda não oferecem esse recurso.

## Conectar

1. No painel: **Conexões**, **Análises**, Google Search Console. No seu próprio computador, `assistant connect search_console` faz o mesmo.
2. Mantenha **Trabalho** (ou escolha **Pessoal**) e pressione **Conectar**.
3. Escolha a Conta do Google que você usa para abrir o Search Console, pressione **Abrir o Google** e permita o acesso.
4. Escolha seus sites. Quando o Search Console inclui um domínio inteiro, os endereços separados que fazem parte dele não aparecem na lista.

No navegador do computador em que sua Machine está, o processo continua automaticamente depois que você permite o acesso. No celular ou em outro computador, o navegador termina em uma página que não abre. Isso mesmo: copie o endereço dessa página, volte ao painel e pressione **Colar**. Fechou a página do Google ou voltou tarde? A configuração continua aberta: pressione **Abrir o Google de novo**.

Se aparecer uma mensagem dizendo que a API do Search Console está desativada no seu projeto do Google Cloud, pressione **Abrir o Google Cloud**. Faça login com a conta que criou seu app do Google, pressione **Ativar**, espere um minuto e pressione **Tentar de novo**. Se o Google encerrar o login mais tarde, o Search Console em **Conexões** vai pedir que você faça login novamente.

Para acompanhar outros sites, abra o Search Console em **Conexões**, **Detalhes** e pressione **Reconectar**.

## Remover

No painel: **Conexões**, abra o Search Console, **Detalhes** e pressione **Desconectar**. O login é removido da sua Machine. O que já foi importado continua lá.

---
title: Google Search Console
area: connections
summary: Veja o desempenho dos seus sites na Pesquisa Google com o Google Search Console. A integração só consulta dados.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: b710bafa4e20806c
---
## O que ela consulta

Para cada site que você acompanha: cliques, impressões, taxa de cliques e posição média por dia. Os últimos 30 dias quando você conecta e, depois, cada novo dia. O Google leva dois ou três dias para consolidar os dados de um dia, então os números mais recentes têm alguns dias.

Cada novo dia também atualiza um resumo dos últimos 28 dias: uma comparação com os 28 dias anteriores, suas principais pesquisas e páginas e aquelas que tiveram aumento ou queda clara no número de cliques. O Google omite pesquisas raras, então a soma delas é menor que o total.

Pergunte sobre esses números no chat ou encontre-os em Pesquisar. Eles nunca viram tarefas.

## O que ela pode fazer

Nada no Search Console. Ela só consulta dados e nunca altera seus sites, sitemaps ou usuários.

## O que ela solicita

Permissão para consultar os dados do Search Console na Conta do Google que você escolher. Esse login é separado: o que essa conta já faz aqui, como gerenciar e-mails e agenda, continua igual.

Ela funciona em uma Machine no seu próprio computador, desde que o Gmail ou o Google Agenda esteja conectado nela com seu próprio app do Google. Machines hospedadas por nós ainda não oferecem esse recurso.

## Conectar

1. No painel: **Conexões**, **Análises**, Google Search Console. No seu próprio computador, `assistant connect search_console` faz o mesmo.
2. Mantenha **Trabalho** (ou escolha **Pessoal**) e pressione **Conectar**.
3. Escolha a Conta do Google que você usa para abrir o Search Console, pressione **Abrir o Google** e permita o acesso.
4. Marque os sites que quiser acompanhar e pressione **Acompanhar**. Os que tiveram cliques nos últimos 28 dias já vêm marcados.

Uma **Propriedade de domínio** inclui um domínio inteiro e todos os endereços dele. Um **Prefixo do URL** inclui apenas os endereços que começam exatamente com aquele endereço. Um endereço dentro de um domínio da sua lista aparece logo abaixo dele, desmarcado. Os números do domínio já incluem as visitas a esse endereço. Marque-o também para ver os números dele separadamente. Cada um mantém seus próprios números, então não some os valores.

Faça isso no app da The Machine, no celular ou computador: depois que você permitir o acesso, a configuração continua automaticamente. O mesmo vale para um navegador no computador da própria Machine.

Em outro navegador, pressione **Abrir no app da The Machine**: a configuração continua por lá, e a página que você deixou continua automaticamente. Não tem o app neste dispositivo? Pressione **Baixar o app** ou **Colar um endereço**: permita o acesso, copie o endereço da página que não abrir e cole no painel.

Fechou a página do Google ou voltou depois? A configuração continua aberta: pressione **Abrir o Google de novo**.

Se aparecer uma mensagem dizendo que a API do Search Console está desativada no seu projeto do Google Cloud, pressione **Abrir o Google Cloud**. Faça login com a conta que criou seu app do Google, pressione **Ativar**, espere um minuto e pressione **Tentar de novo**. Se o Google encerrar o login mais tarde, o Search Console em **Conexões** vai pedir que você faça login novamente.

## Alterar seus sites

Abra o Search Console em **Conexões**, **Detalhes** e pressione **Mudar** ao lado de **Sites**. Você não precisa fazer login de novo. Um site que você desmarcar não recebe novos dados, e os dados que já estão aqui continuam. **Reconectar** serve apenas para fazer login novamente.

## Remover

No painel: **Conexões**, abra o Search Console, **Detalhes** e pressione **Desconectar**. O login é removido da sua Machine. O que já foi importado continua lá.

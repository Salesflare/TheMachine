---
title: Google Search Console
area: connections
summary: Veja o desempenho dos seus sites na Pesquisa Google com o Google Search Console. A integração só consulta dados.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: bb720ee1c56fd8ce
---
## O que ela consulta

Para cada site que você acompanha: cliques, impressões, taxa de cliques e posição média por dia. Os últimos 30 dias quando você conecta e, depois, cada novo dia. O Google leva dois ou três dias para consolidar os dados de um dia, então os números mais recentes têm alguns dias.

Cada novo dia também atualiza um resumo dos últimos 28 dias: uma comparação com os 28 dias anteriores, suas principais pesquisas e páginas e aquelas que tiveram aumento ou queda clara no número de cliques. O Google omite pesquisas raras, então a soma delas é menor que o total.

Pergunte sobre esses números no chat ou encontre-os em Pesquisar. Eles nunca viram tarefas.

## O que ela pode fazer

Nada no Search Console. Ela só consulta dados e nunca altera seus sites, sitemaps ou usuários.

## O que ela solicita

Permissão para consultar os dados do Search Console na Conta do Google que você escolher. Esse login é separado: o que essa conta já faz aqui, como gerenciar e-mails e agenda, continua igual.

Isso é **Entrar com o Google**, tanto nas Machines hospedadas por nós quanto no seu próprio computador, depois que ele for [pareado à sua conta](friends.md#a-machine-on-your-own-computer). Você volta automaticamente. Um computador que não está pareado usa seu próprio app do Google.

## Conectar

1. No painel: **Conexões**, **Análises**, Google Search Console.
2. Pressione **Entrar com o Google**, escolha a Conta do Google que você usa para acessar o Search Console e permita o acesso.
3. Marque os sites que quer acompanhar, quantos quiser, e pressione **Acompanhar**. Os sites que tiveram cliques nos últimos 28 dias já vêm marcados. Só é possível acompanhar um site por vez.

Uma **Propriedade de domínio** inclui um domínio inteiro e todos os endereços dele. Um **Prefixo do URL** inclui apenas os endereços que começam exatamente com aquele endereço. Um endereço dentro de um domínio da sua lista aparece logo abaixo dele, desmarcado. Os números do domínio já incluem as visitas a esse endereço. Marque-o também para ver os números dele separadamente. Cada um mantém seus próprios números, então não some os valores.

A lista de sites abre automaticamente depois que você entra. Fechou a lista? No Search Console em **Conexões**, pressione **Escolher sites**. Nenhum dado chega até você escolher os sites.

Já conectou usando seu próprio app do Google? Ele continua funcionando. **Reconectar** muda para **Entrar com o Google**, mantendo seus sites e números, quando você escolhe a mesma Conta do Google.

## Com seu próprio app do Google

Disponível apenas em um computador que não esteja pareado a uma conta. `assistant connect search_console` também faz isso. Mantenha **Trabalho** ou escolha **Pessoal**, pressione **Conectar**, escolha a Conta do Google, pressione **Abrir o Google** e permita o acesso por lá.

Faça isso no app da The Machine, no celular ou computador: depois que você permitir o acesso, tudo continua automaticamente. O mesmo acontece em um navegador no computador da própria Machine.

Em outro navegador, pressione **Abrir no app da The Machine**: a configuração continua por lá, e a página que você deixou aberta prossegue automaticamente. Sem o app, faça tudo ali mesmo: permita o acesso, copie o endereço da página que não abrir e cole no painel. Se o app não abrir, a página mostra estas etapas automaticamente.

Fechou a página do Google ou voltou depois? A configuração continua aberta: pressione **Abrir o Google de novo**.

Se aparecer uma mensagem dizendo que a API do Search Console está desativada no seu projeto do Google Cloud, pressione **Abrir o Google Cloud**. Faça login com a conta que criou seu app do Google, pressione **Ativar**, espere um minuto e pressione **Tentar de novo**. Se o Google encerrar o login mais tarde, o Search Console em **Conexões** vai pedir que você faça login novamente.

Seu site é novo no Search Console? O Google pode levar alguns dias para começar a exibir números. O cartão do site informa isso, e os dados chegam automaticamente.

## Alterar seus sites

Abra o Search Console em **Conexões**, **Detalhes** e pressione **Mudar** ao lado de **Sites**. Você não precisa fazer login de novo. Um site que você desmarcar não recebe novos dados, e os dados que já estão aqui continuam. **Reconectar** serve apenas para fazer login novamente.

## Remover

No painel: **Conexões**, abra o Search Console, **Detalhes** e pressione **Desconectar**. O login é removido da sua Machine. O que já foi importado continua lá.

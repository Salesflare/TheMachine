---
title: Histórico do navegador
area: connections
summary: As páginas que você visita e o que pesquisa no Google, pela extensão de navegador da The Machine. Só para contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 213d6c607baab4f3
---
## O que ela lê

O endereço e o título de cada página que você visita em um navegador com a extensão da The Machine, quando você a visitou e as palavras das suas pesquisas no Google. Ela nunca lê o conteúdo das páginas.

Ela deixa de fora:

- Janelas anônimas e privadas.
- Tudo depois de um `?` em um endereço, exceto os termos das suas pesquisas no Google e alguns IDs, como o de um vídeo do YouTube.
- Partes de um endereço que parecem uma chave, um código ou um ID longo e aleatório, e tudo o que vem depois delas.
- Endereços com nome de usuário ou senha, páginas de login, senha, convite, redefinição, bancos e pagamentos, além de endereços locais.
- Páginas de cobrança, fatura, pagamento e finalização de compra de qualquer site: só o site é registrado, sem título.
- Títulos que contenham um código de uso único.
- As páginas da sua própria Machine.
- Sites que você excluiu e tudo o que acontece enquanto a extensão está pausada.

Esses filtros funcionam da melhor forma possível, mas podem deixar passar algo privado. Se isso acontecer, exclua o site ou remova a página.

As visitas que o navegador sincroniza de outros dispositivos, como o Chrome do seu celular, também são incluídas. Desative **Incluir visitas de outros dispositivos sincronizadas por este navegador** nas configurações da extensão para enviar apenas as visitas deste navegador. Se dois dos seus navegadores enviarem a mesma visita, ela será incluída uma vez.

Ao conectar, os últimos 7 dias são enviados primeiro. Depois, as novas visitas são enviadas a cada poucos minutos.

## O que ela faz com esses dados

As visitas e pesquisas servem de contexto: aparecem na busca, em Perguntar e em Conversar, e em nenhum outro lugar. Elas nunca criam uma tarefa ou uma análise, e nenhum processo em segundo plano as lê.

Elas ficam guardadas na sua Machine, criptografadas, por um ano. Se a sua Machine estiver hospedada, os dados passam pelos nossos servidores na UE durante o envio.

Sua Machine usa esses dados com o provedor de IA que você escolheu somente quando você faz uma busca, usa Perguntar ou Conversar. Eles nunca vão para o Shared Graph da sua equipe ou para um Fleet de Trabalho, sua família ou seus amigos, nem para uma IA conectada. Eles não são incluídos na exportação do Knowledge nem na transferência para outra Machine: conecte a extensão à nova Machine.

O Histórico do navegador é Pessoal. Se você navegar para trabalhar, mude para Trabalho no cartão dele.

## O que ela pode fazer

Nada no seu navegador. Ela só lê seu histórico.

## Conectar

1. Instale a extensão de navegador da The Machine no Chrome, Edge ou Firefox. A primeira página explica o que ela lê. Nada é lido até você concordar. Só então ela pede permissão ao navegador para acessar seu histórico.
2. No painel, abra **Conexões**, depois **Outras**, e escolha Histórico do navegador. A extensão mostra o endereço da sua Machine e um código.
3. Na extensão, digite o endereço e o código. O código vale por 10 minutos e só pode ser usado uma vez.

Antes de conectar, a extensão mostra para qual Machine seu histórico será enviado. Um navegador envia os dados para uma só Machine. Para trocar de Machine, desconecte primeiro.

Uma Machine no seu próprio computador precisa de um endereço `https`. A extensão pede permissão para acessar esse endereço quando você conecta.

## Na extensão

O botão da extensão mostra as páginas mais recentes que ela enviou. **Remover** tira uma página da sua Machine. **Excluir site** impede que as visitas a um site sejam incluídas dali em diante. **Pausar** interrompe a leitura até você ativá-la novamente. As visitas feitas durante a pausa nunca são enviadas.

Quando você apaga o histórico no navegador, as mesmas páginas também são apagadas da sua Machine e não voltam, nem mesmo se você conectar novamente. Uma visita posterior à página será incluída. Se você apagar todo o histórico, ele também será apagado da sua Machine.

## Remover um navegador

No painel: abra **Conexões**, acesse Histórico do navegador e clique em **Remover** ao lado do navegador. O envio é interrompido na hora. O que já foi enviado continua na sua Machine.

Na extensão, **Desconectar** faz o mesmo pelo navegador. Se não for possível acessar sua Machine, a extensão avisa e tenta novamente automaticamente. Se você desconectar o Histórico do navegador pelo cartão dele, todos os navegadores serão desconectados. O mesmo acontece quando você restaura sua Machine a partir de um backup: conecte cada navegador novamente.

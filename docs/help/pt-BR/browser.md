---
title: Histórico do navegador
area: connections
summary: As páginas que você visita e o que pesquisa no Google pela extensão de navegador da The Machine. Só para dar contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e35eb132cafc2148
---
## O que ela lê

O endereço e o título de cada página que você visita em um navegador com a extensão da The Machine, quando você a visitou e os termos das suas pesquisas no Google. Ela nunca lê o conteúdo das páginas.

Ela deixa de fora:

- Janelas anônimas e privadas.
- Tudo que vem depois de um `?` em um endereço, exceto os termos das suas pesquisas no Google e alguns identificadores, como o de um vídeo do YouTube.
- Partes de um endereço que parecem uma chave, um código ou um identificador aleatório longo, e tudo que vem depois delas.
- Endereços com nome de usuário ou senha, páginas de login, senha, convite, redefinição, bancos e pagamentos, além de endereços locais.
- Páginas de cobrança, fatura, pagamento e finalização de compra de qualquer site: só o site é incluído, sem título.
- Títulos que contêm um código de uso único.
- As próprias páginas da sua Machine.
- Sites que você exclui e tudo que é visitado enquanto a extensão está pausada.

Esses filtros funcionam da melhor forma possível, mas podem deixar passar algo privado. Se isso acontecer, exclua o site ou remova a página.

Também são incluídas as visitas que seu navegador sincroniza de outros dispositivos, como o Chrome do seu celular. Desative **Incluir visitas dos meus outros dispositivos sincronizadas por este navegador** nas configurações da extensão para enviar somente as visitas deste navegador. Se duas cópias do seu navegador enviarem a mesma visita, ela será incluída uma só vez.

Quando você conecta a extensão, primeiro são incluídos os últimos 7 dias. Depois, as novas visitas são incluídas a cada poucos minutos.

## O que ela faz com esses dados

As visitas e pesquisas servem de contexto: aparecem na busca, em Ask e Talk, e em nenhum outro lugar. Elas nunca geram tarefas nem revisões, e nenhum processo em segundo plano as lê.

Elas ficam criptografadas na sua Machine por um ano. Em uma Machine hospedada, passam pelos nossos servidores na UE durante o envio.

Sua Machine só usa esses dados com o provedor de IA que você escolheu quando você pesquisa, usa Ask ou Talk. Eles nunca vão para o Graph compartilhado da sua equipe, para um Fleet de Trabalho, para sua família ou seus amigos, nem para uma IA conectada. Também não são incluídos na exportação de conhecimento nem na transferência para outra Machine. Basta conectar a extensão à nova Machine.

O histórico do navegador é Pessoal. Se você navega para trabalhar, altere a categoria para Trabalho no cartão dele.

## O que ela pode fazer

Nada no seu navegador. Ela só lê seu histórico.

## Como conectar

1. Instale a extensão de navegador da The Machine no Chrome, Edge ou Firefox. Até ela estar disponível na loja, consulte “Antes de estar na loja” abaixo. A primeira página da extensão explica o que ela lê. Nada é lido até você concordar. Só então ela pede ao navegador acesso ao seu histórico.
2. No painel, abra **Conexões**, depois **Outras**, e escolha Histórico do navegador. A tela mostra o endereço da sua Machine e um código.
3. Na extensão, informe o endereço e o código. O código vale por 10 minutos e só pode ser usado uma vez.

Antes de conectar, a extensão mostra para qual Machine seu histórico será enviado. Cada navegador envia dados para uma única Machine. Para trocar de Machine, desconecte primeiro.

Uma Machine no seu próprio computador precisa de um endereço `https`. Ao conectar, a extensão pede acesso a esse endereço.

## Antes de estar na loja

Até a extensão estar disponível na Chrome Web Store, instale-a manualmente no Chrome ou Edge:

1. Baixe `the-machine-browser-extension-<version>.zip` da versão mais recente em [GitHub](https://github.com/Salesflare/TheMachine/releases) e descompacte o arquivo.
2. Abra `chrome://extensions` (no Edge, `edge://extensions`) e ative o modo de desenvolvedor.
3. Clique em Load unpacked e selecione a pasta descompactada.

A extensão não será atualizada automaticamente. Então, quando a versão da loja estiver disponível, troque para ela. O Firefox só instala extensões assinadas, então nele a extensão só estará disponível na loja.

## Na extensão

O botão da extensão mostra as páginas mais recentes que ela enviou. **Remover** apaga uma página da sua Machine. **Excluir site** impede que um site seja incluído dali em diante. **Pausar** interrompe a leitura até você reativá-la. As visitas feitas enquanto a extensão está pausada nunca são enviadas.

Quando você apaga o histórico no navegador, as mesmas páginas também são removidas da sua Machine e não voltam, mesmo que você conecte a extensão novamente. Uma nova visita à página será incluída. Se você apagar todo o histórico, ele também será apagado da Machine.

## Remover um navegador

No painel, abra **Conexões**, selecione Histórico do navegador e clique em **Remover** ao lado do navegador. O envio é interrompido na hora. O que já foi incluído continua lá.

Na extensão, **Desconectar** faz o mesmo pelo navegador. Se não for possível acessar sua Machine, a extensão avisa e tenta de novo automaticamente. Desconectar o Histórico do navegador no cartão encerra a conexão de todos os navegadores. Restaurar sua Machine a partir de um backup também faz isso. Conecte cada navegador novamente.

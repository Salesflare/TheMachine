---
title: Histórico do navegador
area: connections
summary: As páginas que você visita e o que pesquisa no Google pela extensão de navegador da The Machine. Só como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: 8b0e59b2c86bae17
---
## O que ela lê

O endereço e o título de cada página que você visita em um navegador com a extensão da The Machine, quando você a visitou e os termos das suas pesquisas no Google. Ela nunca lê o conteúdo das páginas.

Ela não inclui:

- Janelas anônimas e privadas.
- Tudo depois de um `?` no endereço, exceto os termos de pesquisa do Google e alguns identificadores, como o de um vídeo do YouTube.
- Partes de um endereço que parecem uma chave, um código ou um identificador aleatório longo, e tudo depois delas.
- Endereços com nome de usuário ou senha, páginas de login, senha, convite, redefinição de senha, banco e pagamento, além de endereços locais.
- Páginas de cobrança, fatura, pagamento e finalização de compra de qualquer site: só o site é registrado, sem título.
- Títulos que contenham um código de uso único.
- As páginas da sua Machine.
- Os sites que você excluiu e tudo enquanto a extensão está pausada.

Esses filtros funcionam da melhor forma possível, mas podem deixar passar algo privado. Se isso acontecer, exclua o site ou remova a página.

As visitas que o navegador sincroniza de outros dispositivos, como o Chrome do seu celular, também são incluídas. Desative **Incluir visitas de outros dispositivos que este navegador sincroniza** nas configurações da extensão para enviar apenas as visitas deste navegador. Se dois dos seus navegadores enviarem a mesma visita, ela será incluída uma só vez.

Quando você conecta a extensão, primeiro são incluídos os últimos 7 dias. Depois, as novas visitas são incluídas a cada poucos minutos.

## O que ela faz com esses dados

As visitas e pesquisas servem como contexto: aparecem na pesquisa, em Perguntar e em Conversar, e em nenhum outro lugar. Elas nunca criam uma tarefa ou uma revisão, e nenhum processo em segundo plano as lê.

Elas ficam na sua Machine, protegidas, até você removê-las: selecione **Remover** na extensão ou exclua-as do histórico do navegador (veja abaixo). Em uma Machine hospedada, elas passam pelos nossos servidores na UE durante o envio.

Sua Machine usa esses dados com o provedor de IA que você escolheu somente quando você pesquisa, usa Perguntar ou Conversar. Eles nunca vão para o Graph Compartilhado da sua equipe ou para um Fleet de Trabalho, sua família ou seus amigos, nem para uma IA conectada. Eles não são incluídos na exportação de Knowledge nem na transferência para outra Machine. Em vez disso, conecte a extensão à nova Machine.

O histórico do navegador é Pessoal. Se você navega para trabalhar, mude para Trabalho no cartão dele.

## O que ela pode fazer

Nada no seu navegador. Ela só lê o histórico.

## Conectar

1. Instale a extensão de navegador da The Machine no Chrome, Edge ou Firefox (até ela estar na loja, veja “Antes de estar na loja” abaixo). A primeira página informa o que ela lê. Nada é lido até você concordar. Só então a extensão pede acesso ao histórico do navegador.
2. No painel, abra **Conexões**, depois **Outras**, e selecione Histórico do navegador. A tela mostra o endereço da sua Machine e um código.
3. Na extensão, insira o endereço e o código. O código vale por 10 minutos e só pode ser usado uma vez.

Antes de conectar, a extensão mostra para qual Machine seu histórico será enviado. Um navegador envia dados para uma única Machine. Para trocar, desconecte primeiro.

Uma Machine no seu próprio computador precisa de um endereço `https`. Ao conectar, a extensão pede acesso a esse endereço.

## Antes de estar na loja

Até a extensão estar na Chrome Web Store, instale-a manualmente no Chrome ou Edge:

1. Baixe `the-machine-browser-extension-<version>.zip` da versão mais recente em [GitHub](https://github.com/Salesflare/TheMachine/releases) e descompacte o arquivo.
2. Abra `chrome://extensions` (no Edge, `edge://extensions`) e ative o modo de desenvolvedor.
3. Clique em Carregar sem compactação e selecione a pasta descompactada.

A extensão não será atualizada automaticamente. Quando a versão da loja estiver disponível, troque para ela. O Firefox só instala extensões assinadas, então nele a extensão só estará disponível na loja.

## Na extensão

O botão da extensão mostra as páginas mais recentes que ela enviou. **Remover** exclui uma página da sua Machine. **Excluir site** impede que as visitas a um site sejam incluídas dali em diante. **Pausar** interrompe a leitura até você retomar. As visitas feitas enquanto a extensão está pausada nunca são enviadas.

Quando você exclui o histórico no navegador, as mesmas páginas também são removidas da sua Machine e não voltam, nem mesmo se você conectar a extensão novamente. Uma visita futura à página será incluída. Se você limpar todo o histórico, ele também será removido da sua Machine.

## Remover um navegador

No painel: abra **Conexões**, selecione Histórico do navegador e clique em **Remover** ao lado do navegador. O envio é interrompido na hora. O que já foi incluído permanece.

Na extensão, **Desconectar** faz o mesmo pelo navegador. Se não for possível acessar sua Machine, a extensão avisa e tenta de novo automaticamente. Desconectar o Histórico do navegador no cartão encerra a conexão de todos os navegadores. Restaurar sua Machine a partir de um backup também faz isso: conecte cada navegador novamente.

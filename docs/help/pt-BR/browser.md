---
title: Histórico do navegador
area: connections
summary: As páginas que você visita e o que pesquisa no Google pela extensão de navegador da The Machine. Apenas contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: fd2806f76ccce09e
---
## O que é lido

O endereço e o título de cada página que você visita em um navegador com a extensão da The Machine, quando você a visitou e os termos das suas pesquisas no Google. O conteúdo das páginas nunca é lido.

Estes itens são ignorados:

- Janelas anônimas e privadas.
- Tudo o que vem depois de `?` em um endereço, exceto os termos de pesquisa do Google e alguns IDs, como o de um vídeo do YouTube.
- Partes de um endereço que pareçam uma chave, um código ou um ID longo e aleatório, e tudo o que vier depois delas.
- Endereços com nome de usuário ou senha, páginas de login, senha, convite, redefinição de senha, banco e pagamento, além de endereços locais.
- Páginas de cobrança, fatura, pagamento e finalização de compra de qualquer site: só o site é registrado, sem título.
- Títulos que contenham um código de uso único.
- Páginas da sua Machine.
- Sites que você excluir e tudo o que acontecer enquanto a extensão estiver pausada.

Esses filtros funcionam da melhor forma possível, mas podem deixar passar algo privado. Se isso acontecer, exclua o site ou remova a página.

As visitas que o navegador sincroniza de outros dispositivos, como as do Chrome no seu celular, também são incluídas. Desative **Incluir visitas de outros dispositivos que este navegador sincroniza** nas configurações da extensão para enviar apenas as visitas deste navegador. Se dois dos seus navegadores enviarem a mesma visita, ela será incluída uma única vez.

Quando você conecta a extensão, as visitas dos últimos 7 dias são enviadas primeiro. Depois, as novas visitas são enviadas a cada poucos minutos.

## O que acontece com esses dados

As visitas e pesquisas servem como contexto: aparecem na busca, em Perguntar e em Conversar, e em nenhum outro lugar. Nunca criam tarefas ou avaliações, e nenhum processo em segundo plano as lê.

Elas ficam armazenadas na sua Machine, protegidas, até você removê-las: toque em **Remover** na extensão ou apague-as do histórico do navegador (veja abaixo). Em uma Machine hospedada, elas passam pelos nossos servidores na UE durante o envio.

Sua Machine só usa esses dados com o provedor de IA que você escolheu quando você pesquisa, pergunta ou conversa. Eles nunca são enviados para o Graph compartilhado da sua equipe, para um Fleet de Trabalho, para sua família ou seus amigos, nem para uma IA conectada. Eles não são incluídos na exportação da Knowledge nem na transferência para outra Machine. Em vez disso, conecte a extensão à nova Machine.

O histórico do navegador é Pessoal. Se você navegar para o trabalho, mude a categoria para Trabalho no cartão dele.

## O que a extensão pode fazer

Nada no seu navegador. Ela só lê o histórico.

## Conectar a extensão

1. Adicione [The Machine: Histórico do navegador](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) pela Chrome Web Store. O Edge, o Brave e o Arc também instalam a extensão por lá. Ela ainda não está disponível nos complementos do Firefox. A primeira página da extensão informa o que ela lê. Nada é lido até você concordar. Só então ela pede ao navegador acesso ao seu histórico.
2. No painel, abra **Conexões**, depois **Outras** e selecione Histórico do navegador. Você verá o endereço da sua Machine e um código.
3. Na extensão, insira o endereço e o código. O código é válido por 10 minutos e só pode ser usado uma vez.

Antes de conectar, a extensão mostra para qual Machine seu histórico será enviado. Cada navegador envia dados para uma única Machine. Para trocar, desconecte primeiro.

Uma Machine instalada no seu próprio computador precisa de um endereço `https`. Ao conectar, a extensão pede acesso a esse endereço.

Instalou a extensão manualmente por um arquivo zip antes de ela estar disponível na loja? Remova essa cópia e instale a versão da loja. Só a versão da loja é atualizada automaticamente. Depois, conecte-a novamente.

## Na extensão

O botão da extensão mostra as páginas mais recentes que ela enviou. **Remover** apaga uma página da sua Machine. **Excluir site** impede que a extensão envie dados desse site daqui em diante. **Pausar** interrompe a leitura até você ativá-la novamente. As visitas feitas durante a pausa nunca são enviadas.

Quando você apaga o histórico no navegador, as mesmas páginas também são apagadas da sua Machine e nunca voltam, nem mesmo se você conectar a extensão novamente. Uma nova visita à página é incluída. Se você apagar todo o histórico, ele também será apagado da sua Machine.

## Remover um navegador

No painel, abra **Conexões**, selecione Histórico do navegador e toque em **Remover** ao lado do navegador. O envio é interrompido na hora. Os dados que já foram enviados continuam na sua Machine.

Na extensão, **Desconectar** faz a mesma coisa pelo navegador. Se não for possível acessar sua Machine, a extensão avisa e tenta novamente automaticamente. Desconectar o Histórico do navegador pelo cartão da conexão encerra a conexão de todos os navegadores. Restaurar sua Machine de um backup também encerra as conexões. Conecte cada navegador novamente.

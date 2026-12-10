---
title: Histórico do navegador
area: connections
summary: As páginas que você visita e o que pesquisa no Google, pela extensão de navegador da The Machine. Apenas contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing
translated: e6667a69321ac2a6
---
## O que é lido

O endereço e o título de cada página que você visita em um navegador com a extensão da The Machine, quando você a visitou e os termos das suas pesquisas no Google. O conteúdo das páginas nunca é lido.

Estes dados não incluem:

- Janelas anônimas e privadas.
- Tudo o que vem depois de `?` em um endereço, exceto os termos pesquisados no Google e alguns IDs, como o de um vídeo do YouTube.
- Partes de um endereço que pareçam uma chave, um código ou um ID longo e aleatório, e tudo o que vier depois delas.
- Endereços com nome de usuário ou senha, páginas de login, senha, convite, redefinição, banco e pagamento, além de endereços locais.
- Páginas de cobrança, fatura, pagamento e finalização de compra de qualquer site: apenas o site é registrado, sem título.
- Títulos que contenham um código de uso único.
- Páginas da sua Machine.
- Sites que você exclui e tudo o que acontece enquanto a leitura está pausada.

Esses filtros funcionam da melhor forma possível, mas podem deixar passar algo privado. Se isso acontecer, exclua o site ou remova a página.

Também são incluídas as visitas que seu navegador sincroniza de outros dispositivos, como o Chrome do seu celular. Desative **Incluir visitas de outros dispositivos sincronizadas por este navegador** nas configurações da extensão para enviar apenas as visitas deste navegador. Se duas cópias do navegador enviarem a mesma visita, ela será registrada uma só vez.

Quando você conecta a extensão, primeiro são enviados os últimos 7 dias. Depois, as novas visitas são enviadas a cada poucos minutos.

## O que é feito com esses dados

As visitas e pesquisas servem de contexto: aparecem na pesquisa, em Ask e Talk, e em nenhum outro lugar. Nunca geram uma tarefa ou uma revisão, e nenhuma tarefa em segundo plano as lê.

Elas ficam armazenadas e protegidas na sua Machine até você removê-las: toque em **Remover** na extensão ou exclua-as do histórico do navegador (veja abaixo). Em uma Machine hospedada, elas passam pelos nossos servidores na UE durante o envio.

Se uma atualização mudar a forma como sua Machine limpa os endereços, os navegadores precisarão se conectar novamente. Cada um enviará de volta o que ainda tiver, até 90 dias. O histórico que o navegador já não mantém não pode ser recuperado.

Sua Machine só usa esses dados com o provedor de IA escolhido por você quando você pesquisa, usa Ask ou Talk.

O histórico que você compartilha fica na sua Machine. Quando sua Machine navega para realizar uma tarefa, o conteúdo que ela lê nas páginas é enviado à IA que executa essa tarefa. Esses dados nunca vão para o Graph compartilhado da sua equipe, para um Fleet de Trabalho, nem para sua família ou seus amigos. Eles não são incluídos na exportação de Knowledge nem na transferência para outra Machine. Em vez disso, conecte a extensão à nova Machine.

O Histórico do navegador é Pessoal. Se você navegar para trabalhar, mude para Trabalho no cartão dele.

## O que ele pode fazer

Nada no seu navegador. Ele só lê seu histórico.

## Como conectar

1. Adicione [The Machine: Histórico do navegador](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) pela Chrome Web Store. Também é possível instalá-la por lá no Edge, Brave e Arc. Ela ainda não está disponível no Firefox Add-ons. A primeira tela informa o que é lido. Nada é lido até você concordar. Só então a extensão pede acesso ao histórico do navegador.
2. No painel, abra **Conexões**, depois **Outras** e escolha Histórico do navegador. A tela mostra o endereço da sua Machine e um código.
3. Na extensão, informe o endereço e o código. O código só funciona uma vez e por 10 minutos.

Antes de conectar, a extensão mostra para qual Machine seu histórico será enviado. Cada navegador envia dados para uma única Machine. Para trocar de Machine, desconecte primeiro.

Uma Machine instalada no seu computador precisa de um endereço `https`. Ao conectar, a extensão pede acesso a esse endereço.

Instalou manualmente um arquivo zip antes de a extensão estar na loja? Remova essa cópia e instale a versão da loja, que é atualizada automaticamente. Depois, conecte-a novamente.

## Na extensão

O botão da extensão mostra as páginas mais recentes que ela enviou. **Remover** exclui uma página da sua Machine. **Excluir site** impede que os dados de um site sejam enviados dali em diante. **Pausar** interrompe a leitura até você retomá-la. As visitas feitas durante a pausa nunca são enviadas.

Quando você exclui o histórico no navegador, as mesmas páginas também são removidas da sua Machine e não voltam, mesmo que você conecte a extensão novamente. Uma visita posterior à página será registrada. Se você limpar todo o histórico, ele também será apagado da sua Machine.

## Remover um navegador

No painel, abra **Conexões**, acesse Histórico do navegador e toque em **Remover** ao lado do navegador. O envio é interrompido na hora. O que já foi enviado continua na sua Machine.

Na extensão, **Desconectar** faz o mesmo pelo navegador. Se não for possível acessar sua Machine, a extensão avisa e tenta novamente automaticamente. Ao desconectar o Histórico do navegador pelo cartão dele, você desconecta todos os navegadores. Restaurar sua Machine de um backup também faz isso. Nesse caso, conecte cada navegador novamente.

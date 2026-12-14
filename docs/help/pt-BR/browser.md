---
title: Histórico do navegador
area: connections
summary: The Machine para Chrome permite que sua Machine navegue no Chrome e compartilhe as páginas que você acessa como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 825b342f6bd1f8d1
---
## O que ela lê

O histórico do navegador é opcional. Ative **Compartilhar histórico do navegador** nas configurações da extensão para compartilhá-lo. Depois, ela lê o endereço e o título de cada página que você acessa, quando acessou e as palavras das suas pesquisas no Google. Ela nunca lê o conteúdo das páginas.

Ela não inclui:

- Janelas anônimas e privadas.
- Tudo o que vem depois de um `?` no endereço, exceto as palavras das suas pesquisas no Google e alguns IDs, como o de um vídeo do YouTube.
- Partes de um endereço que pareçam uma chave, um código ou um ID longo e aleatório, e tudo o que vem depois delas.
- Endereços com nome de usuário ou senha, páginas de login, senha, convite, redefinição, banco e pagamento, além de endereços locais.
- Páginas de cobrança, fatura, pagamento e finalização de compra de qualquer site: só o site é incluído, sem título.
- Títulos que contenham um código de uso único.
- Páginas da sua própria Machine.
- Sites que você excluir e tudo o que acontecer enquanto o compartilhamento estiver pausado.

Esses filtros funcionam da melhor forma possível, mas podem deixar passar algo privado. Se isso acontecer, exclua o site ou remova a página.

As visitas sincronizadas pelo navegador de outros dispositivos, como o Chrome do seu celular, também são incluídas. Desative **Incluir visitas de outros dispositivos sincronizadas por este navegador** nas configurações da extensão para enviar apenas as visitas deste navegador. Se dois dos seus navegadores enviarem a mesma visita, ela será incluída uma só vez.

Quando você ativa o compartilhamento, primeiro são enviadas as visitas dos últimos 7 dias. Depois, as novas visitas são enviadas a cada poucos minutos. Quando você desativa o compartilhamento, a extensão deixa de ter acesso ao seu histórico. Nada do período em que o compartilhamento ficou desativado é enviado.

## O que ela faz com esses dados

As visitas e pesquisas servem como contexto: aparecem na pesquisa, em Perguntar e em Conversar, e em nenhum outro lugar. Elas nunca criam uma tarefa ou uma revisão, e nenhum processo em segundo plano as lê.

Elas ficam na sua Machine, protegidas, até você removê-las: selecione **Remover** na extensão ou exclua-as do histórico do navegador (veja abaixo). Se você usa uma Machine hospedada, elas passam pelos nossos servidores na UE durante o envio.

Se uma atualização mudar a forma como sua Machine limpa os endereços, seus navegadores precisarão se conectar de novo. Cada um enviará o que ainda tiver, até 90 dias de histórico. Não é possível recuperar o histórico que o navegador já não guarda.

Sua Machine só usa esses dados com o provedor de IA escolhido por você quando você pesquisa, pergunta ou conversa.

O histórico que você compartilha fica na sua Machine. Quando sua Machine navega para realizar uma tarefa, o conteúdo que ela lê nas páginas é enviado à IA que executa essa tarefa. Esses dados nunca vão para o Graph compartilhado da sua equipe, para um Fleet de Trabalho, nem para sua família ou seus amigos. Eles não são incluídos na exportação do Knowledge nem na transferência para outra Machine. Em vez disso, conecte a extensão à nova Machine.

O histórico do navegador é Pessoal. Se você navegar para trabalhar, mude a categoria para Trabalho no cartão dele.

## O que ela pode fazer

Sua Machine pode navegar no Chrome para realizar uma tarefa, com você conectado à sua conta. Veja **Navegação pela sua Machine** abaixo. O histórico do navegador, por si só, apenas lê.

## Conectar

1. Instale [The Machine para Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) pela Chrome Web Store. O Edge, o Brave e o Arc também instalam a extensão por lá. Ela ainda não está disponível nos complementos do Firefox. A primeira página explica como ela funciona. Nada começa até você concordar.
2. No painel, abra **Conexões**, depois **Outras**, e selecione Histórico do navegador. A tela mostra o endereço da sua Machine e um código.
3. Na extensão, informe o endereço e o código. O código vale por 10 minutos e só pode ser usado uma vez.
4. Para compartilhar seu histórico, ative **Compartilhar histórico do navegador** nas configurações da extensão. O navegador pedirá acesso ao seu histórico.

Já tinha compartilhado seu histórico antes de a extensão se chamar The Machine para Chrome? A atualização pedirá uma vez que você aceite a nova permissão de navegação. Até aceitar na página de extensões do Chrome, o Chrome manterá a extensão desativada. Nada será perdido: quando ela voltar a funcionar, enviará as visitas do período em que ficou desativada.

Para também permitir que sua Machine navegue por aqui, selecione **Revisar** no botão da extensão e concorde. Já tinha conectado a extensão apenas para compartilhar seu histórico? Então, informe um novo código de **Conexões** nas configurações da extensão. A navegação tem uma chave própria. A chave do histórico não pode ativá-la.

Antes de conectar, a extensão mostra para qual Machine seu histórico será enviado. Um navegador só envia dados para uma Machine. Para trocar de Machine, desconecte primeiro.

Uma Machine no seu próprio computador precisa de um endereço `https`. Ao conectar, a extensão pedirá acesso a esse endereço.

Instalou a extensão manualmente por um arquivo zip antes de ela estar na loja? Remova essa cópia e instale a versão da loja. Só a versão da loja recebe atualizações automaticamente. Depois, conecte-a novamente.

## Na extensão

O botão da extensão mostra as páginas mais recentes que ela enviou. **Remover** exclui uma página da sua Machine. **Excluir site** impede que um site seja incluído dali em diante. **Pausar** interrompe a leitura até você ativá-la novamente. As visitas feitas enquanto estiver pausada nunca serão enviadas. Se sua Machine for antiga demais para remover páginas, as configurações mostrarão "Sua Machine precisa de uma atualização". As páginas serão removidas assim que ela for atualizada.

Quando você exclui uma página do histórico do navegador, ela também é removida da sua Machine e não volta, nem mesmo depois de uma nova conexão. Uma visita posterior à página será incluída. Se você limpar todo o histórico, ele também será apagado da sua Machine. Limpar apenas um período não apaga tudo da sua Machine: o Chrome só informa as páginas que não têm mais nenhuma visita. Depois, use **Excluir histórico compartilhado**.

Isso funciona enquanto **Compartilhar histórico do navegador** estiver ativado. O histórico excluído enquanto essa opção estiver desativada não será removido da sua Machine. Exclua-o diretamente na sua Machine: abra **Conexões**, selecione Histórico do navegador e depois **Excluir histórico compartilhado**. Tudo o que seus navegadores compartilharam até aquele momento será removido e não poderá ser recuperado. As visitas posteriores ainda serão incluídas.

## Navegação pela sua Machine

Quando sua Machine precisa de um site para realizar uma tarefa, ela pode usar seu Chrome com você conectado à sua conta:

- Sua Machine pode ler e interagir com as páginas nas guias que abrir.
- Ela abre suas próprias guias, em uma janela e um grupo de guias chamados **Sua Machine está usando o Chrome**. Ela usa apenas essas guias, nunca as outras. Arraste uma guia para fora do grupo para voltar a usá-la.
- As páginas abertas por ela não são compartilhadas como parte do seu histórico. Enquanto o compartilhamento do histórico estiver ativado, elas também são removidas do histórico do Chrome, a menos que você mesmo as tenha acessado.
- O que ela vê nas guias, como o texto de uma página, títulos, mensagens e capturas de tela, é enviado à sua Machine para a tarefa e, depois, ao provedor de IA configurado para essa tarefa. Isso também acontece quando o compartilhamento do histórico está desativado. Os endereços da Web nos dados do navegador são abreviados. Esses dados podem incluir tudo o que aparece nas suas contas, como mensagens e informações de saúde ou financeiras.
- Nas guias dela, os sites mantêm as permissões que você já concedeu no Chrome, como acesso a arquivos que um site pode abrir, à câmera ou à sua localização. Ela não pode usar o armazenamento de cookies do Chrome, selecionar arquivos diretamente no seu computador nem mudar as configurações do Chrome. As regras de aprovação são as mesmas do navegador próprio dela.
- Sua Machine nunca abre páginas no seu computador ou na sua rede doméstica.
- Uma solicitação para um endereço público ainda pode chegar a um dispositivo da sua rede antes de o Chrome verificar o endereço. Os dados salvos pelo próprio site e os processos em segundo plano no Chrome ainda podem ser lidos ou usados. As guias da sua Machine não abrem conexões WebSockets nem WebTransport.
- O acesso da extensão a sites precisa estar definido como **Em todos os sites** no Chrome. Se você limitar o acesso, a navegação será desativada na hora e as guias dela serão fechadas até você restaurar essa configuração.
- Ela não pode ler nem alterar sua área de transferência, mesmo em um site ao qual você tenha dado permissão.
- Enquanto ela usa uma guia, o Chrome mostra uma barra informando que The Machine para Chrome começou a depurar o navegador. Isso é esperado. Fechar a barra interrompe sua Machine.
- O selo da extensão mostra ATIVADO. **Parar** no botão interrompe a navegação na hora: as guias dela são fechadas e a tarefa continua no navegador próprio da sua Machine. **Permitir navegação por aqui** ativa a navegação novamente. Desconectar e Revogar também fecham as guias. Quando o Chrome reinicia a extensão, as guias são fechadas e a tarefa continua em uma nova janela.
- A janela dela contém apenas as próprias guias. Qualquer outra guia aberta nela é fechada na hora. Arraste uma guia para fora da janela para mantê-la. Sua Machine não voltará a usá-la.
- **Navegar com** na extensão ou no cartão: **Prefiro este computador** usa seu Chrome sempre que ele estiver aberto. **Prefiro minha Machine** usa o navegador próprio da sua Machine e só usa seu Chrome quando você pedir. Se o Google não aceitar o login da sua Machine, a janela de login oferecerá a opção de tentar pelo seu Chrome. Enquanto sua Machine usar seu Chrome para essa tarefa, qualquer chat que navegar ao mesmo tempo também usará seu Chrome.
- As etapas da tarefa informam quando ela passou de um navegador para o outro.

Funciona no Chrome, no Edge, no Brave e no Arc, mas não no Firefox.

## Remover um navegador

No painel: abra **Conexões**, selecione Histórico do navegador e depois **Remover** ao lado do navegador. O envio para na hora. Os dados que ele já enviou continuam na sua Machine.

Na extensão, **Desconectar** faz o mesmo no navegador. Se não for possível acessar sua Machine, a extensão avisará e tentará novamente automaticamente. Desconectar o Histórico do navegador no cartão encerra a conexão de todos os navegadores. Restaurar sua Machine de um backup também faz isso. Conecte cada navegador novamente.

---
title: Histórico de navegação
area: connections
summary: The Machine para Chrome permite que sua Machine navegue pelo Chrome e compartilhe as páginas que você visita como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: c80495f13e023e09
---
## O que ela lê

O histórico de navegação é opcional. Ative **Compartilhar histórico de navegação** nas configurações da extensão para compartilhá-lo. Depois, ela lê o endereço e o título de cada página que você visita, quando você a visitou e as palavras das suas pesquisas no Google. Ela nunca lê o conteúdo das páginas.

Ela não inclui:

- Janelas anônimas e privadas.
- Tudo depois de um `?` no endereço, exceto os termos de pesquisa do Google e alguns IDs, como o de um vídeo do YouTube.
- Partes de um endereço que pareçam uma chave, um código ou um ID aleatório longo, e tudo o que vier depois delas.
- Endereços com nome de usuário ou senha, páginas de login, senha, convite, redefinição, banco e pagamento, além de endereços locais.
- Páginas de cobrança, fatura, pagamento e finalização de compra de qualquer site: só o site é incluído, sem título.
- Títulos que contenham um código de uso único.
- Páginas da sua própria Machine.
- Sites que você excluiu e tudo o que acontecer enquanto o histórico estiver pausado.

Esses filtros funcionam da melhor forma possível, mas podem deixar passar algo privado. Se isso acontecer, exclua o site ou remova a página.

As visitas sincronizadas pelo navegador de outros dispositivos, como o Chrome do seu celular, também são incluídas. Desative **Incluir visitas de outros dispositivos sincronizadas por este navegador** nas configurações da extensão para enviar apenas as visitas deste navegador. Se duas cópias do navegador enviarem a mesma visita, ela será incluída uma vez.

Quando você ativa o recurso, primeiro são enviadas as visitas dos últimos 7 dias. Depois, as novas visitas são enviadas a cada poucos minutos. Ao desativá-lo, a extensão deixa de ter acesso ao seu histórico. Nada do período em que ela ficou desativada é enviado.

## O que ela faz com esses dados

As visitas e pesquisas servem de contexto: aparecem na busca, em Perguntar e em Conversar, e em nenhum outro lugar. Elas nunca geram uma tarefa ou uma revisão, e nenhum processo em segundo plano as lê.

Elas ficam na sua Machine, protegidas, até você removê-las: toque em **Remover** na extensão ou exclua-as do histórico do navegador (veja abaixo). Em uma Machine hospedada, elas passam pelos nossos servidores na UE durante o envio.

Se uma atualização mudar a forma como sua Machine limpa os endereços, será preciso reconectar os navegadores. Cada um enviará novamente o que ainda tiver, até 90 dias. O histórico que o navegador já não guarda não pode ser recuperado.

Sua Machine só usa esses dados com o provedor de IA que você escolheu quando você faz uma busca, pergunta ou conversa.

O histórico que você compartilha fica na sua Machine. Quando sua Machine navega para realizar uma tarefa, o conteúdo que ela lê nas páginas é enviado para a IA que executa essa tarefa. Esses dados nunca vão para o Graph compartilhado da sua equipe, para um Fleet de Trabalho, nem para sua família ou seus amigos. Eles não são incluídos na exportação do Knowledge nem na transferência para outra Machine. Para isso, conecte a extensão à nova Machine.

O histórico de navegação é Pessoal. Se você navegar a trabalho, altere essa opção para Trabalho no cartão dele.

## O que ela pode fazer

Sua Machine pode navegar pelo seu Chrome para realizar uma tarefa, com você conectado. Veja **Navegação pela sua Machine** abaixo. O histórico de navegação, por si só, apenas lê.

## Conectar

1. Adicione [The Machine para Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) pela Chrome Web Store. O Edge, o Brave e o Arc também instalam a extensão por lá. Ela ainda não está disponível nos Complementos do Firefox. A primeira página explica como ela funciona. Nada começa até você concordar.
2. No painel, abra **Conexões**, depois **Outras** e selecione Histórico de navegação. A tela mostra o endereço da sua Machine e um código.
3. Na extensão, insira o endereço e o código. O código funciona por 10 minutos e pode ser usado uma vez.
4. Para compartilhar seu histórico também, ative **Compartilhar histórico de navegação** nas configurações da extensão. O navegador pedirá acesso ao seu histórico.

Você já compartilhava seu histórico antes de a extensão se chamar The Machine para Chrome? A atualização pedirá uma vez que você aceite a nova permissão para navegação. Até aceitar na página de extensões do Chrome, o navegador manterá a extensão desativada. Nada será perdido: quando ela voltar a funcionar, enviará as visitas do período em que ficou desativada.

Para permitir que sua Machine navegue por aqui também, toque em **Revisar** no botão da extensão e concorde. Se você já tinha conectado a extensão apenas para compartilhar seu histórico, insira um novo código de **Conexões** nas configurações da extensão. A navegação usa uma chave própria. A chave do histórico não pode ativá-la.

Antes de conectar, a extensão mostra para qual Machine seu histórico será enviado. Um navegador envia dados para uma única Machine. Para trocar, desconecte primeiro.

Uma Machine no seu próprio computador precisa de um endereço `https`. Ao conectar, a extensão pedirá acesso a esse endereço.

Você carregou a extensão manualmente de um arquivo zip antes de ela estar na loja? Remova essa cópia e instale a versão da loja: somente essa versão recebe atualizações automaticamente. Depois, conecte-a novamente.

## Na extensão

O botão da extensão mostra as páginas mais recentes que ela enviou. **Remover** exclui uma página da sua Machine. **Excluir site** impede que as páginas de um site sejam incluídas dali em diante. **Pausar** interrompe a leitura até você reativá-la. As visitas feitas enquanto o recurso está pausado nunca são enviadas. Se sua Machine estiver desatualizada demais para remover dados, as configurações mostrarão "Sua Machine precisa de uma atualização". As remoções serão feitas assim que ela for atualizada.

Quando você exclui uma página do histórico do navegador, ela também é removida da sua Machine e não volta, nem mesmo depois de reconectar. Uma visita posterior à página será incluída. Se você limpar todo o histórico, ele também será apagado da sua Machine. Limpar um intervalo de tempo não remove tudo da sua Machine: o Chrome só informa sobre páginas sem nenhuma visita restante. Depois, use **Excluir histórico compartilhado**.

Isso funciona enquanto **Compartilhar histórico de navegação** estiver ativado. O histórico que você excluir enquanto o recurso estiver desativado não será removido da sua Machine. Exclua-o diretamente nela: abra **Conexões**, selecione Histórico de navegação e toque em **Excluir histórico compartilhado**. Todo o histórico enviado pelos seus navegadores até aquele momento será removido e não poderá ser recuperado. As visitas posteriores ainda serão incluídas.

## Navegação pela sua Machine

Quando sua Machine precisa acessar um site para realizar uma tarefa, ela pode usar seu Chrome, com você conectado:

- Sua Machine pode ler e interagir com as páginas nas abas que abrir.
- Ela abre suas próprias abas em uma janela e em um grupo de abas chamado **Sua Machine está usando o Chrome**. Ela só usa essas abas, nunca as outras. Arraste uma aba para fora do grupo para voltar a usá-la.
- As páginas que ela abre não são compartilhadas como parte do seu histórico. Enquanto o compartilhamento do histórico estiver ativado, elas também serão removidas do histórico do Chrome, a menos que você mesmo as tenha visitado.
- O que ela vê nas abas, como o texto das páginas, títulos, mensagens e capturas de tela, é enviado à sua Machine para a tarefa e, de lá, ao provedor de IA configurado para essa tarefa, mesmo quando o compartilhamento do histórico está desativado. Os endereços da Web nos dados do navegador são encurtados. Isso pode incluir qualquer coisa que apareça nas suas contas, como mensagens e informações de saúde ou financeiras.
- Nas abas dela, os sites mantêm as permissões que você já concedeu no Chrome, como o acesso a arquivos, à câmera ou à sua localização. Ela não pode usar o armazenamento de cookies do Chrome, selecionar arquivos no seu computador nem alterar as configurações do Chrome. As regras de aprovação são as mesmas do navegador dela.
- Ela não pode abrir páginas neste computador nem na sua rede local, como as do roteador ou de uma impressora. Ative **Sites privados** nas configurações da extensão para permitir isso. Ela ainda pode acessar dispositivos da sua rede por nomes públicos, e os dados salvos pelos próprios sites e os serviços em segundo plano no Chrome ainda podem ser lidos ou usados. Com Sites privados desativado, as abas dela não abrem WebSockets.
- O acesso da extensão a sites precisa estar definido como **Em todos os sites** no Chrome. Se você limitar o acesso, a navegação será desativada imediatamente e as abas dela serão fechadas até você restaurar a configuração.
- Ela não pode ler nem alterar a área de transferência, nem mesmo em um site ao qual você deu acesso.
- Enquanto ela usa uma aba, o Chrome mostra uma barra informando que The Machine para Chrome começou a depurar este navegador. Isso é normal. Fechar a barra interrompe sua Machine.
- O selo da extensão mostra ON. Toque em **Parar** no botão para interromper o recurso imediatamente: as abas dela serão fechadas e a tarefa continuará no navegador da sua Machine. **Permitir navegação aqui** ativa o recurso novamente. Desconectar e Revogar também fecha as abas. Quando o Chrome reiniciar a extensão, as abas dela serão fechadas e a tarefa continuará em uma nova janela.
- A janela dela contém apenas as abas que ela abriu. Qualquer outra aba nessa janela é fechada imediatamente. Arraste uma aba para fora da janela para mantê-la: sua Machine não voltará a usá-la.
- **Navegar com** na extensão ou no cartão: **Prefiro este computador** usa seu Chrome sempre que ele está aberto. **Prefiro minha Machine** usa o navegador da sua Machine e só usa seu Chrome quando você pede. Se o Google recusar o login da sua Machine, a janela de login oferece a opção de tentar no seu Chrome. Enquanto sua Machine usa seu Chrome para essa tarefa, qualquer chat que navegue ao mesmo tempo também usa seu Chrome.
- As etapas da tarefa mostram quando ela passou de um navegador para o outro.

O recurso funciona no Chrome, Edge, Brave e Arc, mas não no Firefox.

## Remover um navegador

No painel: abra **Conexões**, selecione Histórico de navegação e toque em **Remover** ao lado do navegador. O envio é interrompido imediatamente. O que ele já enviou continua na sua Machine.

Na extensão, **Desconectar** faz o mesmo pelo navegador. Se não for possível acessar sua Machine, a extensão avisa e tenta novamente automaticamente. Desconectar o Histórico de navegação no cartão encerra a conexão de todos os navegadores. Restaurar sua Machine de um backup também faz isso: conecte cada navegador novamente.

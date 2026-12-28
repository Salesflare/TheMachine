---
title: Histórico do navegador
area: connections
summary: The Machine para Chrome permite que sua Machine navegue no seu Chrome e pode compartilhar como contexto as páginas que você visita.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 75277f64ce968e87
---
## O que ela lê

O histórico do navegador é opcional. Ative **Compartilhar histórico do navegador** nas configurações da extensão para compartilhar seu histórico. A extensão lê o endereço e o título de cada página que você visita, quando você a visitou e as palavras das suas pesquisas no Google. Ela nunca lê o conteúdo das páginas.

Ela não inclui:

- Janelas anônimas e privadas.
- Tudo depois de um `?` em um endereço, exceto as palavras da sua pesquisa no Google e alguns IDs, como o de um vídeo do YouTube.
- Partes de um endereço que pareçam uma chave, um código ou um ID longo e aleatório, e tudo depois delas.
- Endereços com nome de usuário ou senha, páginas de login, senha, convite, redefinição, banco e pagamento, além de endereços locais.
- Páginas de cobrança, fatura, pagamento e finalização de compra de qualquer site. Só o site é incluído, sem título.
- Títulos que contenham um código de uso único.
- As próprias páginas da sua Machine.
- Sites que você excluiu e tudo enquanto o compartilhamento estiver pausado.

Esses filtros funcionam da melhor forma possível, mas podem deixar passar algo privado. Se isso acontecer, exclua o site ou remova a página.

As visitas sincronizadas pelo navegador a partir de outros dispositivos, como o Chrome do seu celular, também são incluídas. Desative **Incluir visitas de outros dispositivos sincronizadas por este navegador** nas configurações da extensão para enviar apenas as visitas deste navegador. Se dois dos seus navegadores enviarem a mesma visita, ela será incluída uma só vez.

Quando você ativa o compartilhamento, primeiro são enviadas as visitas dos últimos 7 dias. Depois, as novas visitas são enviadas a cada poucos minutos. Ao desativá-lo, a extensão perde o acesso ao seu histórico. Nada do período em que o compartilhamento estava desativado é enviado.

## O que ela faz com o histórico

As visitas e pesquisas nunca criam tarefas nem entram em revisões.

Elas ficam guardadas na sua Machine, protegidas, até você removê-las: toque em **Remover** na extensão ou exclua-as do histórico do navegador (veja abaixo). Se sua Machine estiver hospedada, elas passam pelos nossos servidores na UE durante o envio.

Se uma atualização mudar a forma como sua Machine limpa os endereços, seus navegadores precisarão se conectar novamente. Cada um enviará o que ainda tiver, até 90 dias de histórico. Não é possível recuperar o histórico que o navegador já não guarda.

Sua Machine usa o histórico compartilhado com o provedor de IA escolhido quando você pesquisa, pergunta ou fala. Depois que você aceita o aviso de privacidade atualizado na extensão do navegador, ela também pode usar o histórico relevante para preparar tarefas em segundo plano. Se você ignorar o aviso, o compartilhamento continua.

Depois que você aceita e compartilha o histórico, a preparação com o histórico fica ativada por padrão. Para desativá-la, abra Histórico do navegador em **Conexões** e desative **Usar para preparar tarefas**. A mudança vale na próxima tentativa, inclusive para tarefas que já estão aguardando ou tentando novamente.

Só páginas e pesquisas relevantes dos últimos 30 dias, na área da própria tarefa, podem ajudar a prepará-la. Elas não aparecem em revisões nem em rascunhos. Se você remover uma página ou excluir o histórico compartilhado, ela não será usada na próxima tentativa.

O histórico compartilhado não vai para o Graph compartilhado da sua equipe, para os Fleets de Trabalho nem para o compartilhamento com familiares e amigos. Ele também não aparece na exportação de conhecimento. Quando sua Machine navega para realizar uma tarefa, o conteúdo que ela lê nas páginas é enviado à IA que executa essa tarefa.

Se você mudar para uma nova Machine, as visitas e pesquisas armazenadas e os pareamentos com os navegadores não serão transferidos. Suas conversas e transcrições serão transferidas e podem conter vestígios de navegações anteriores. Conecte a extensão à sua nova Machine.

O histórico do navegador é Pessoal. Se você navegar para trabalhar, mude-o para Trabalho no cartão.

## O que ela pode fazer

Sua Machine pode navegar no seu Chrome para realizar uma tarefa, com você conectado à sua conta. Veja **Navegação para sua Machine** abaixo. O histórico do navegador, por si só, só lê.

## Conectar

1. Instale [The Machine para Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) pela Chrome Web Store. O Edge, o Brave e o Arc também instalam a extensão por lá. Ela ainda não está disponível nos complementos do Firefox. A primeira página explica como ela funciona. Nada começa até você concordar.
2. No painel, abra **Conexões**, depois **Outras**, e selecione Histórico do navegador. Você verá o endereço da sua Machine e um código.
3. Na extensão, digite o endereço e o código. O código funciona uma vez e expira em 10 minutos.
4. Para compartilhar seu histórico também, ative **Compartilhar histórico do navegador** nas configurações da extensão. O navegador pedirá acesso ao seu histórico.

Você já compartilhava seu histórico antes de a extensão se chamar The Machine para Chrome? A atualização pedirá uma vez que você aceite a nova permissão para navegação. Até aceitar na página de extensões do Chrome, o navegador manterá a extensão desativada. Nada será perdido. Quando ela voltar a funcionar, enviará as visitas do período em que ficou desativada.

Para permitir que sua Machine também navegue por aqui, toque em **Revisar** no botão da extensão e concorde. Já tinha conectado a extensão só para compartilhar o histórico? Então, digite um novo código de **Conexões** nas configurações da extensão. A navegação usa uma chave própria. A chave do histórico não pode ativá-la.

Antes de você conectar, a extensão mostra para qual Machine seu histórico será enviado. Um navegador só envia dados para uma Machine. Para trocar, desconecte primeiro.

Uma Machine no seu próprio computador precisa de um endereço `https`. Quando você conecta, a extensão pede acesso a esse endereço.

Você carregou a extensão manualmente de um arquivo zip antes de ela estar na loja? Remova essa cópia e instale a versão da loja. Só a versão da loja recebe atualizações automaticamente. Depois, faça o pareamento novamente.

## Na extensão

O botão da extensão mostra as páginas mais recentes que ela enviou. **Remover** apaga uma página da sua Machine. **Excluir site** interrompe o compartilhamento desse site e dos subdomínios dele, além de remover todas as visitas e pesquisas que já foram compartilhadas, mesmo as que não aparecem mais na lista.

**Pausar** interrompe a leitura até você ativá-la novamente. As visitas feitas durante a pausa nunca são enviadas. Enquanto estiver conectada, a extensão mantém as remoções que precisam de uma atualização da Machine.

Se você desconectar ou revogar o acesso antes que uma Machine mais antiga consiga excluir um site excluído, o navegador ainda será desconectado. A extensão avisará se algum histórico anterior ainda puder estar lá. Para removê-lo, abra Histórico do navegador em **Conexões** e escolha **Excluir histórico compartilhado**. Isso exclui todo o histórico compartilhado.

Quando você exclui uma página do histórico do navegador, ela também é removida da sua Machine e não volta, nem mesmo depois que você se conecta novamente. Uma visita posterior à página será incluída. Se você limpar todo o histórico, ele também será removido da sua Machine. Limpar o histórico de um período não remove tudo da sua Machine: o Chrome só informa sobre páginas sem nenhuma visita restante. Depois de limpar um período, use **Excluir histórico compartilhado**.

Isso funciona quando **Compartilhar histórico do navegador** está ativado. O histórico que você exclui enquanto essa opção está desativada não é removido da sua Machine. Exclua-o por lá: abra **Conexões**, depois Histórico do navegador, e toque em **Excluir histórico compartilhado**. Tudo que seus navegadores compartilharam até então será removido e não voltará. As visitas posteriores ainda serão incluídas.

## Navegação para sua Machine

Quando sua Machine precisa acessar um site para realizar uma tarefa, ela pode usar seu Chrome com você conectado à sua conta:

- Sua Machine pode ler e interagir com as páginas nas abas que abrir.
- Ela abre as próprias abas em uma janela e um grupo de abas chamados **Sua Machine está usando o Chrome**. Ela só usa essas abas, nunca as outras. Arraste uma aba para fora do grupo para voltar a usá-la.
- Se o Chrome não conseguir preparar uma dessas abas para uma navegação segura, ela será fechada.
- As páginas que ela abre não são compartilhadas como parte do seu histórico. Enquanto o compartilhamento do histórico estiver ativado, elas também serão removidas do histórico do Chrome, a menos que você também as tenha visitado.
- O que ela vê nas abas, como o texto das páginas, títulos, mensagens e capturas de tela, é enviado à sua Machine para a tarefa e, de lá, ao provedor de IA configurado para essa tarefa. Isso também acontece quando o compartilhamento do histórico está desativado. Os endereços da Web nos dados do navegador são abreviados. Eles podem incluir qualquer informação que suas contas mostrem ali, como mensagens, dados de saúde ou informações financeiras.
- Nas abas dela, os sites mantêm as permissões que você já concedeu no Chrome, como acesso a arquivos que um site pode abrir, à câmera ou à sua localização. Ela não pode usar o armazenamento de cookies do Chrome, selecionar arquivos no seu computador nem mudar as configurações do Chrome. As regras de aprovação são as mesmas do navegador próprio dela.
- Sua Machine nunca abre páginas no seu computador nem na sua rede doméstica.
- Uma solicitação para um nome público ainda pode chegar a um dispositivo na sua rede antes que o Chrome verifique o endereço. Os dados que o próprio site salvou e os processos em segundo plano no seu Chrome ainda podem ser lidos ou usados. As abas da sua Machine não abrem conexões WebSockets nem WebTransport.
- O acesso da extensão aos sites precisa estar definido como **Em todos os sites** no Chrome. Se você limitar o acesso, a navegação será desativada na hora e as abas dela serão fechadas até você restaurar a configuração.
- Ela não pode ler nem alterar sua área de transferência, nem mesmo em um site ao qual você deu permissão.
- Enquanto ela usa uma aba, o Chrome mostra uma barra com a mensagem de que The Machine para Chrome começou a depurar este navegador. Isso é esperado. Fechar a barra interrompe sua Machine.
- O selo da extensão mostra ON. **Parar** no botão interrompe a navegação na hora: as abas dela são fechadas e a tarefa continua no navegador próprio da sua Machine. **Permitir que navegue aqui** libera a navegação novamente. **Desconectar** e **Revogar acesso** também fecham as abas. Quando o Chrome reinicia a extensão, as abas dela são fechadas e a tarefa continua em uma nova janela.
- A janela dela mantém apenas as próprias abas. Qualquer outra aba aberta nessa janela será fechada na hora. Arraste uma aba para fora da janela para mantê-la. Sua Machine nunca mais usará essa aba.
- **Navegar com** na extensão ou no cartão: **Prefiro este computador** usa seu Chrome sempre que ele estiver aberto. **Prefiro minha Machine** usa o navegador próprio da sua Machine e só usa seu Chrome quando você pedir. Se o Google recusar o login da sua Machine, a janela de login dará a opção de tentar pelo seu Chrome. Enquanto sua Machine usar seu Chrome para essa tarefa, qualquer chat que navegue ao mesmo tempo também usará seu Chrome.
- As etapas da tarefa indicam quando ela passou de um navegador para o outro.

Funciona no Chrome, Edge, Brave e Arc, mas não no Firefox.

## Remover um navegador

No painel: abra **Conexões**, depois Histórico do navegador, e toque em **Remover** ao lado do navegador. O envio é interrompido na hora. O que já foi enviado continua lá.

Na extensão, **Desconectar** faz o mesmo pelo navegador. Se sua Machine não puder ser acessada, a extensão avisará e tentará novamente automaticamente. Desconectar o Histórico do navegador pelo cartão encerra a conexão de todos os navegadores. Restaurar sua Machine a partir de um backup também. Nesse caso, conecte cada navegador novamente.

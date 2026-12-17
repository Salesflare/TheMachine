---
title: Histórico do navegador
area: connections
summary: The Machine para Chrome permite que sua Machine navegue no Chrome e compartilhe as páginas que você visita como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 94cd1becaf24d4f1
---
## O que ela lê

O histórico do navegador é opcional. Ative **Compartilhar histórico do navegador** nas configurações da extensão para compartilhá-lo. Depois, ela lê o endereço e o título de cada página que você visita, quando você a visitou e os termos das suas pesquisas no Google. Ela nunca lê o conteúdo das páginas.

Ela deixa de fora:

- Janelas anônimas e privadas.
- Tudo o que vem depois de `?` em um endereço, exceto os termos das suas pesquisas no Google e alguns IDs, como o de um vídeo do YouTube.
- Partes de um endereço que pareçam uma chave, um código ou um ID longo e aleatório, e tudo o que vier depois delas.
- Endereços com nome de usuário ou senha, páginas de login, senha, convite, redefinição, banco e pagamento, além de endereços locais.
- Páginas de cobrança, fatura, pagamento e finalização de compra de qualquer site: só o site é incluído, sem o título.
- Títulos que contenham um código de uso único.
- As páginas da sua própria Machine.
- Sites que você excluiu e tudo o que acontecer enquanto o compartilhamento estiver pausado.

Esses filtros funcionam da melhor forma possível, mas podem deixar passar algo privado. Se isso acontecer, exclua o site ou remova a página.

As visitas que o navegador sincroniza de outros dispositivos, como o Chrome do seu celular, também são incluídas. Desative **Incluir visitas de outros dispositivos sincronizadas por este navegador** nas configurações da extensão para enviar apenas as visitas deste navegador. Se dois dos seus navegadores enviarem a mesma visita, ela será incluída uma só vez.

Ao ativar o recurso, os últimos 7 dias são enviados primeiro. Depois, as novas visitas são enviadas a cada poucos minutos. Ao desativá-lo, a extensão deixa de ter acesso ao seu histórico. Nada do período em que o recurso ficou desativado é enviado.

## O que ela faz com esses dados

Visitas e pesquisas nunca criam tarefas nem são usadas nas revisões.

Elas ficam armazenadas na sua Machine, protegidas, até você removê-las: use **Remover** na extensão ou exclua-as do histórico do navegador (veja abaixo). Em uma Machine hospedada, elas passam pelos nossos servidores na UE durante o envio.

Se uma atualização mudar a forma como sua Machine limpa os endereços, será necessário conectar os navegadores novamente. Cada um enviará de volta o que ainda tiver, por até 90 dias. O histórico que o navegador já não guarda não pode ser recuperado.

Sua Machine usa o histórico compartilhado com o provedor de IA que você escolheu para busca, Ask e Talk. Depois que você aceitar o aviso de privacidade atualizado na extensão, ela também pode usar o histórico relevante para preparar tarefas em segundo plano. Se você pular o aviso, o compartilhamento continua.

A preparação com o histórico fica ativada por padrão depois que você aceita e compartilha o histórico. Para desativar, abra Histórico do navegador em **Conexões** e desligue **Usar para preparar tarefas**. A mudança vale a partir da próxima tentativa, inclusive em tarefas na fila ou em nova tentativa.

Só páginas e pesquisas relevantes dos últimos 30 dias na área da tarefa ajudam na preparação. Elas ficam fora de revisões e rascunhos. Páginas removidas e histórico excluído deixam de ser usados na próxima tentativa.

O histórico compartilhado não vai para o Graph da equipe, para um Fleet de Trabalho, nem para familiares ou amigos. Fica fora da exportação de Conhecimento. Quando sua Machine navega para uma tarefa, o que ela lê vai para a IA que executa a tarefa.

Ao mudar de Machine, as visitas e pesquisas armazenadas e os pareamentos dos navegadores ficam para trás. Suas conversas e transcrições são transferidas e podem conter vestígios de navegação anterior. Conecte a extensão à nova Machine.

O histórico do navegador é Pessoal. Se você navegar para trabalhar, mude a categoria para Trabalho no cartão dele.

## O que ela pode fazer

Sua Machine pode navegar no Chrome para realizar uma tarefa, com você conectado à sua conta. Veja **Navegação na sua Machine** abaixo. O histórico do navegador serve apenas para leitura.

## Conectar

1. Adicione [The Machine para Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) pela Chrome Web Store. O Edge, o Brave e o Arc também permitem instalar a extensão por lá. Ela ainda não está nos complementos do Firefox. A primeira página explica como ela funciona. Nada começa até você concordar.
2. No painel, abra **Conexões**, depois **Outras**, e selecione Histórico do navegador. Você verá o endereço da sua Machine e um código.
3. Na extensão, digite o endereço e o código. O código funciona por 10 minutos e pode ser usado uma vez.
4. Para compartilhar também seu histórico, ative **Compartilhar histórico do navegador** nas configurações da extensão. O navegador pedirá acesso ao seu histórico.

Você já compartilhava seu histórico antes de a extensão se chamar The Machine para Chrome? A atualização pedirá que você aceite uma vez a nova permissão de navegação. Até você aceitá-la na página de extensões do Chrome, o Chrome manterá a extensão desativada. Nada será perdido: quando ela voltar a funcionar, enviará as visitas feitas enquanto estava desativada.

Para permitir que sua Machine navegue por aqui também, clique em **Revisar** no botão da extensão e aceite. Já tinha conectado a extensão só para compartilhar seu histórico? Nesse caso, insira nas configurações da extensão um novo código de **Conexões**. A navegação tem uma chave própria. A chave do histórico não pode ativá-la.

Antes de conectar, a extensão mostra para qual Machine seu histórico será enviado. Um navegador só envia dados para uma Machine. Para trocar de Machine, desconecte primeiro.

Uma Machine no seu próprio computador precisa de um endereço `https`. A extensão pedirá acesso a esse endereço quando você conectar.

Você carregou a extensão manualmente por um arquivo zip antes de ela estar na loja? Remova essa cópia e instale a versão da loja: só a versão da loja se atualiza automaticamente. Depois, conecte-a novamente.

## Na extensão

O botão da extensão mostra as últimas páginas enviadas. **Remover** apaga uma página da sua Machine. **Excluir site** interrompe o compartilhamento do site e de seus subdomínios e apaga todas as visitas e pesquisas compartilhadas antes, mesmo que já não apareçam na lista.

**Pausar** interrompe a leitura até você retomá-la. Visitas durante a pausa não são enviadas. Se a Machine ainda não aceitar uma remoção, a extensão a mantém até a atualização.

Quando você exclui uma página do histórico do navegador, ela também é removida da sua Machine e não volta, nem mesmo depois de você conectar novamente. Uma visita posterior à página será incluída. Se você limpar todo o histórico, ele também será apagado da sua Machine. Limpar apenas um período não remove tudo da sua Machine: o Chrome só informa as páginas que não têm mais nenhuma visita. Depois, use **Excluir histórico compartilhado**.

Isso funciona enquanto **Compartilhar histórico do navegador** estiver ativado. O histórico que você excluir enquanto a opção estiver desativada não chega à sua Machine. Exclua-o diretamente nela: abra **Conexões**, selecione Histórico do navegador e depois **Excluir histórico compartilhado**. Todo o histórico enviado pelos seus navegadores até aquele momento será apagado e não poderá ser recuperado. As visitas futuras ainda serão incluídas.

## Navegação na sua Machine

Quando sua Machine precisa acessar um site para realizar uma tarefa, ela pode usar o Chrome com você conectado à sua conta:

- Sua Machine pode ler e interagir com as páginas nas abas que abrir.
- Ela abre abas próprias em uma janela e em um grupo de abas chamado **Sua Machine está usando o Chrome**. Ela só usa essas abas, nunca as outras. Arraste uma aba para fora do grupo para voltar a usá-la.
- Se o Chrome não conseguir preparar uma dessas abas para uma navegação segura, ela será fechada.
- As páginas que ela abre não são compartilhadas como parte do seu histórico. Enquanto o compartilhamento do histórico estiver ativado, elas também serão removidas do histórico do Chrome, a menos que você mesmo também as tenha visitado.
- O que ela vê nas abas, como o texto de uma página, títulos, mensagens e capturas de tela, é enviado à sua Machine para a tarefa e, de lá, ao provedor de IA configurado para essa tarefa, mesmo quando o compartilhamento do histórico está desativado. Os endereços da Web nos dados do navegador são encurtados. Esses dados podem incluir tudo o que suas contas mostram, como mensagens e informações de saúde ou financeiras.
- Nas abas, os sites mantêm as permissões que você já concedeu no Chrome, como abrir arquivos ou acessar sua câmera ou localização. Ela não pode usar o armazenamento de cookies do Chrome, selecionar arquivos diretamente no seu computador nem alterar as configurações do Chrome. As regras de aprovação são as mesmas do navegador próprio da sua Machine.
- Sua Machine nunca abre páginas no seu computador nem na sua rede doméstica.
- Uma solicitação para um nome público ainda pode chegar a um dispositivo da sua rede antes de o Chrome verificar o endereço. Dados salvos pelo próprio site e processos em segundo plano no Chrome ainda podem ser lidos ou usados. As abas da sua Machine não abrem conexões WebSockets nem WebTransport.
- O acesso da extensão aos sites precisa estar definido como **Em todos os sites** no Chrome. Se você limitar o acesso, a navegação será desativada na hora e as abas serão fechadas até você restaurar a configuração.
- Ela não pode ler nem alterar sua área de transferência, nem mesmo em um site ao qual você tenha permitido o acesso.
- Enquanto ela usa uma aba, o Chrome mostra uma barra informando que The Machine para Chrome começou a depurar este navegador. Isso é esperado. Fechar a barra interrompe sua Machine.
- O selo da extensão mostra ATIVADA. **Parar** no botão da extensão interrompe tudo na hora: as abas são fechadas e a tarefa continua no navegador próprio da sua Machine. **Permitir navegação aqui** libera o acesso novamente. Desconectar e Revogar também fecham as abas. Quando o Chrome reiniciar a extensão, as abas serão fechadas e a tarefa continuará em uma nova janela.
- A janela dela contém apenas as abas próprias. Qualquer outra aba aberta nela é fechada na hora. Arraste uma aba para fora da janela para mantê-la: sua Machine nunca mais a usará.
- **Navegar com** na extensão ou no cartão: **Prefiro este computador** usa o Chrome sempre que ele está aberto. **Prefiro minha Machine** usa o navegador próprio da sua Machine e só usa o Chrome quando você pedir. Se o Google não aceitar o login da sua Machine, a janela de login oferecerá a opção de tentar pelo Chrome. Enquanto ela usa o Chrome para essa tarefa, qualquer chat que navegue ao mesmo tempo também usa o Chrome.
- As etapas de uma tarefa indicam quando ela mudou de um navegador para o outro.

O recurso funciona no Chrome, Edge, Brave e Arc, mas não no Firefox.

## Remover um navegador

No painel, abra **Conexões**, selecione Histórico do navegador e clique em **Remover** ao lado do navegador. O envio é interrompido na hora. O que já tiver sido enviado continua lá.

Na extensão, **Desconectar** faz o mesmo pelo navegador. Se não for possível acessar sua Machine, a extensão avisará e tentará novamente automaticamente. Desconectar o Histórico do navegador no cartão encerra a conexão de todos os navegadores. Restaurar sua Machine de um backup também faz isso: conecte cada navegador novamente.

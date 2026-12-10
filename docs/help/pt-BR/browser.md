---
title: Histórico do navegador
area: connections
summary: The Machine para Chrome permite que sua Machine navegue no Chrome e compartilha as páginas que você visita como contexto.
covers: connector:browser
code: machine/sources/browser_history.py, machine/app/browser_history.py, machine/browser_control.py, extension/sanitize.js, extension/sync.js
site: Remove
keywords: chrome, edge, firefox, extension, history, searches, browsing, debugging, stop
translated: 12ab71386ae6aa78
---
## O que é lido

O histórico do navegador é opcional. Ative **Compartilhar histórico do navegador** nas configurações da extensão para compartilhá-lo. Depois, ela lê o endereço e o título de cada página que você visita, quando você a visitou e os termos das suas pesquisas no Google. Ela nunca lê o conteúdo das páginas.

Ela não inclui:

- Janelas anônimas e privadas.
- Tudo o que vem depois de `?` em um endereço, exceto os termos das suas pesquisas no Google e alguns IDs, como o de um vídeo do YouTube.
- Partes de um endereço que parecem uma chave, um código ou um ID longo e aleatório, e tudo o que vem depois delas.
- Endereços com nome de usuário ou senha, páginas de login, senha, convite, redefinição, banco e pagamento, além de endereços locais.
- Páginas de cobrança, fatura, pagamento e finalização de compra de qualquer site: só o site é incluído, sem título.
- Títulos que contenham um código de uso único.
- As páginas da sua própria Machine.
- Sites que você excluiu e tudo durante uma pausa.

Esses filtros funcionam da melhor forma possível, mas podem deixar passar algo privado. Se isso acontecer, exclua o site ou remova a página.

As visitas que o navegador sincroniza de outros dispositivos, como o Chrome do seu celular, também são incluídas. Desative **Incluir visitas de outros dispositivos sincronizadas por este navegador** nas configurações da extensão para enviar apenas as visitas deste navegador. Se dois dos seus navegadores enviarem a mesma visita, ela será incluída uma só vez.

Quando você ativa o recurso, os últimos 7 dias são enviados primeiro. Depois, as novas visitas são enviadas a cada poucos minutos. Ao desativá-lo, a extensão deixa de ter acesso ao seu histórico. Nada do período em que o recurso ficou desativado é enviado.

## O que ela faz com os dados

As visitas e pesquisas servem de contexto: aparecem na busca, em Ask e Talk, e em nenhum outro lugar. Elas nunca viram uma tarefa ou uma revisão, e nenhum processo em segundo plano as lê.

Elas ficam na sua Machine, protegidas, até você removê-las: toque em **Remover** na extensão ou exclua-as do histórico do navegador (veja abaixo). Em uma Machine hospedada, elas passam pelos nossos servidores na UE durante o envio.

Se uma atualização mudar a forma como sua Machine limpa os endereços, seus navegadores precisarão se conectar novamente. Cada um enviará o que ainda tiver, por até 90 dias. Não é possível recuperar o histórico que o navegador já não mantém.

Sua Machine só usa esses dados com o provedor de IA escolhido por você quando você faz uma busca, usa Ask ou Talk.

O histórico que você compartilha fica na sua Machine. Quando sua Machine navega para realizar uma tarefa, o conteúdo que ela lê nas páginas é enviado à IA que executa essa tarefa. Esses dados nunca vão para o Graph compartilhado da sua equipe, para um Fleet de Trabalho, nem para sua família ou seus amigos. Eles não são incluídos na exportação do Knowledge nem na transferência para outra Machine. Em vez disso, conecte a extensão à nova Machine.

O histórico do navegador é pessoal. Se você navegar para trabalhar, mude-o para Trabalho no cartão.

## O que ela pode fazer

Sua Machine pode navegar no seu Chrome para realizar uma tarefa, com você conectado à sua conta. Veja **Navegação na sua Machine** abaixo. O histórico do navegador apenas faz leituras.

## Conectar

1. Adicione [The Machine para Chrome](https://chromewebstore.google.com/detail/the-machine-browser-histo/olikfphbjcnnfhkhebflbepmanicjjja) pela Chrome Web Store. Edge, Brave e Arc também permitem instalar a extensão por lá. Ela ainda não está disponível nos complementos do Firefox. A primeira página explica como ela funciona. Nada começa até você concordar.
2. No painel, abra **Conexões**, depois **Outras**, e escolha Histórico do navegador. A tela mostra o endereço da sua Machine e um código.
3. Na extensão, informe o endereço e o código. O código vale por 10 minutos e só pode ser usado uma vez.
4. Para compartilhar seu histórico também, ative **Compartilhar histórico do navegador** nas configurações da extensão. O navegador pedirá acesso ao seu histórico.

Você já compartilhava seu histórico antes de a extensão se chamar The Machine para Chrome? A atualização pedirá que você aceite uma vez a nova permissão para navegação. Até você aceitar na página de extensões do Chrome, o Chrome manterá a extensão desativada. Nada será perdido: quando ela voltar a funcionar, enviará as visitas do período em que ficou desativada.

Para permitir que sua Machine também navegue nesse navegador, toque em **Revisar** no botão da extensão e aceite. Se você já tinha conectado a extensão apenas para compartilhar o histórico, informe um novo código de **Conexões** nas configurações da extensão. A navegação tem uma chave própria. A chave do histórico não pode ativá-la.

Antes de conectar, a extensão mostra para qual Machine seu histórico será enviado. Um navegador envia dados para uma única Machine. Para trocar, desconecte primeiro.

Uma Machine no seu próprio computador precisa de um endereço `https`. Ao conectar, a extensão pedirá acesso a esse endereço.

Você carregou a extensão manualmente de um arquivo zip antes de ela estar na loja? Remova essa cópia e instale a versão da loja. Só a versão da loja se atualiza automaticamente. Depois, conecte-a novamente.

## Na extensão

O botão da extensão mostra as páginas mais recentes que ela enviou. **Remover** apaga uma página da sua Machine. **Excluir site** impede que os dados de um site sejam incluídos dali em diante. **Pausar** interrompe a leitura até você reativá-la. As visitas durante a pausa nunca são enviadas. Se sua Machine for antiga demais para remover páginas, as configurações mostrarão "Sua Machine precisa de uma atualização". As páginas serão removidas quando ela receber a atualização.

Quando você exclui uma página do histórico do navegador, ela também é removida da sua Machine e não volta, nem mesmo depois que você se conecta novamente. Uma visita posterior à página será incluída. Limpar todo o histórico também o limpa na sua Machine. Limpar o histórico de um período específico não atualiza completamente sua Machine: o Chrome só informa as páginas sem nenhuma visita restante. Depois disso, use **Excluir histórico compartilhado**.

Isso funciona enquanto **Compartilhar histórico do navegador** estiver ativado. O histórico que você excluir enquanto a opção estiver desativada não será removido da sua Machine. Exclua-o nela: abra **Conexões**, escolha Histórico do navegador e toque em **Excluir histórico compartilhado**. Tudo o que seus navegadores compartilharam até então será removido e não voltará. As visitas posteriores ainda serão incluídas.

## Navegação na sua Machine

Quando sua Machine precisar de um site para realizar uma tarefa, ela poderá usar seu Chrome, com você conectado à sua conta:

- Sua Machine pode ler e interagir com as páginas nas abas que abrir.
- Ela abre as próprias abas em uma janela e um grupo de abas chamado **Sua Machine está usando o Chrome**. Ela só usa essas abas, nunca as outras. Arraste uma aba para fora do grupo para voltar a usá-la.
- O que ela vê nas abas, como o texto de uma página, títulos, mensagens e capturas de tela, é enviado à sua Machine para a tarefa e, de lá, ao provedor de IA configurado para essa tarefa. Isso também acontece quando o compartilhamento do histórico está desativado. Os endereços da Web nos dados do navegador são abreviados. Esses dados podem incluir qualquer coisa que apareça nas suas contas, como mensagens e informações de saúde ou financeiras.
- Nas abas dela, os sites mantêm as permissões que você já concedeu no Chrome, como acesso a arquivos que um site pode abrir, à câmera ou à localização. Ela não pode usar o armazenamento de cookies do Chrome, escolher arquivos diretamente no seu computador nem mudar as configurações do Chrome. As regras de aprovação são as mesmas do navegador próprio da sua Machine.
- Ela não pode abrir páginas neste computador ou na sua rede, como as do roteador ou de uma impressora. Ative **Sites privados** nas configurações da extensão para permitir isso. Ainda assim, ela pode acessar dispositivos na sua rede usando nomes públicos, e os dados salvos pelos próprios sites e os processos em segundo plano no seu Chrome ainda podem ser lidos ou usados. Com Sites privados desativado, as abas dela não abrem WebSockets.
- O acesso a sites da extensão precisa estar definido como **Em todos os sites** no Chrome. Se você limitar o acesso, a navegação será desativada na hora e as abas dela serão fechadas até você restaurar a configuração.
- Ela não pode ler nem alterar a área de transferência, mesmo em um site ao qual você tenha dado acesso.
- Enquanto ela usa uma aba, o Chrome mostra uma barra informando que The Machine para Chrome começou a depurar este navegador. Isso é esperado. Fechar a barra interrompe sua Machine.
- O selo da extensão mostra ON. **Parar** no botão da extensão interrompe a navegação na hora: as abas dela são fechadas e a tarefa continua no navegador próprio da sua Machine. **Permitir que navegue aqui** libera o acesso novamente. **Desconectar** e **Revogar acesso** também fecham as abas dela. Quando o Chrome reiniciar a extensão, as abas serão fechadas e a tarefa continuará em uma nova janela.
- A janela dela mantém apenas as próprias abas. Qualquer outra aba nessa janela é fechada na hora. Arraste uma aba para fora da janela para mantê-la. Sua Machine nunca mais usará essa aba.
- **Navegar com**, na extensão ou no cartão: **Prefiro este computador** usa seu Chrome sempre que ele estiver aberto. **Prefiro minha Machine** usa o navegador próprio da sua Machine e só usa seu Chrome quando você pedir. Se o Google não permitir o login da sua Machine, a janela de login oferecerá a opção de tentar pelo seu Chrome. Enquanto sua Machine estiver usando seu Chrome para essa tarefa, qualquer chat que navegue ao mesmo tempo também usará seu Chrome.
- As etapas de uma tarefa indicam quando ela mudou de um navegador para o outro.

Funciona no Chrome, Edge, Brave e Arc, mas não no Firefox.

## Remover um navegador

No painel: abra **Conexões**, escolha Histórico do navegador e toque em **Remover**, ao lado do navegador. O envio é interrompido na hora. O que já foi enviado continua na sua Machine.

Na extensão, **Desconectar** faz o mesmo no navegador. Se não for possível acessar sua Machine, a extensão avisará e tentará novamente automaticamente. Desconectar Histórico do navegador no cartão encerra a conexão de todos os navegadores. Restaurar sua Machine de um backup também faz isso. Conecte cada navegador novamente.

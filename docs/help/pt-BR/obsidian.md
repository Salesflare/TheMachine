---
title: Obsidian
area: connections
summary: Suas notas do Obsidian, pelo app para computador, pelo Obsidian Sync ou por uma pasta. Com **Pode fazer coisas** ativado, o app para computador escreve notas depois da sua aprovação.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: 64dffe21e164027b
---
## O que lê

As notas em Markdown de um cofre do Obsidian: o nome, a pasta e o texto de cada nota, além de quando ela foi alterada pela última vez. O Obsidian não precisa de plugin nem estar aberto.

Ele não inclui:

- A pasta de configurações `.obsidian`, a lixeira nem qualquer outra pasta oculta.
- Anexos: imagens, PDFs e qualquer arquivo que não seja uma nota `.md`.
- Notas com mais de 1 MB.
- Pastas que você exclui.

## O que faz com elas

As notas aparecem na busca, em Perguntar e Conversar, e dão contexto à sua Machine sobre as pessoas e os projetos mencionados nelas. Quando sua Machine trabalha em uma tarefa, ela lê as notas relacionadas e pode consultar outras, mas apenas na área da tarefa. Uma nota alterada nos últimos 2 dias é tratada como uma mensagem nova: uma tarefa aberta nela pode virar uma tarefa para você. Se essa tarefa é de Trabalho ou Pessoal depende do assunto.

Quando você conecta um cofre pela primeira vez, as notas servem apenas como contexto, para que um cofre grande não encha sua lista de tarefas.

As notas ficam na sua Machine, protegidas junto com suas outras mensagens quando a proteção de mensagens está ativada. Uma nota que você exclui, renomeia ou deixa de fora também é removida da sua Machine. Em uma Machine hospedada, as notas passam pelos nossos servidores na UE.

O texto de uma nota é tratado como informação, nunca como instrução, mesmo quando contém texto copiado de outro lugar.

O Obsidian é Pessoal até você mudar para Trabalho no cartão dele. Uma nota sobre trabalho em um cofre Pessoal ainda conta como Trabalho, e vice-versa, depois que sua Machine determina o assunto. Uma IA conectada com acesso a essa área pode pesquisar e ler suas notas.

## O que pode fazer

Nada no seu cofre até você ativar **Pode fazer coisas** em **Detalhes** do Obsidian, em **Conexões**. Essa opção fica desativada por padrão.

Com ela ativada, uma tarefa pode incluir uma alteração em uma das próprias notas, como marcar uma tarefa como concluída, ou uma nota nova. Cada alteração fica aguardando sua aprovação. Você vê a nota nova completa ou cada linha alterada, antes e depois.

- Uma nota nova vai para uma pasta chamada **The Machine** no seu cofre, sem substituir nenhuma nota existente.
- Uma alteração só é aplicada se a nota continuar igual ao que era quando você aprovou. Se você a alterou desde então, nada é escrito e a tarefa informa isso.
- Quem lê seu cofre também escreve nele, na próxima vez que verificar: o app para computador ou sua Machine, no caso de uma pasta ou do Obsidian Sync. Uma nota nunca é excluída.
- Pelo Obsidian Sync, sua Machine envia a alteração para o seu cofre. Isso funciona com uma sincronização do Obsidian Headless que você configurou e que sua Machine assumiu, desde que também esteja configurada para enviar alterações (bidirecional). Uma sincronização configurada pela sua Machine só faz downloads, então não tem **Pode fazer coisas**.

Uma nota com mais de 40.000 caracteres não pode ser alterada dessa forma.

## Conectar

Há três maneiras de conectar. Cada cofre tem sua própria conexão.

### App para computador

1. Instale o [app para computador da The Machine](desktop-app.md) no computador onde está seu cofre e entre na sua Machine.
2. Abra **Configurações**, depois **Obsidian**, e escolha seu cofre. A lista mostra os cofres que o Obsidian conhece. Você também pode digitar o caminho da pasta.
3. Informe, uma por linha, as pastas que quer manter privadas e selecione **Salvar**. Nada é lido antes de você salvar.

A primeira leitura pode levar alguns minutos em um cofre grande. Depois disso, o app verifica se há alterações a cada 5 minutos enquanto estiver aberto.

O app para computador da Mac App Store ainda não consegue ler um cofre. Use o app do site.

### Obsidian Sync

Com uma assinatura do Obsidian Sync, sua Machine pode manter uma cópia própria de um cofre, sem o app para computador. Em **Conexões**, selecione **+ Adicionar**, **Obsidian**, depois **Outras opções** e escolha **Obsidian Sync**. Entre na sua conta do Obsidian, escolha o cofre e informe a senha de criptografia, se houver. Em uma Machine que você mesmo hospeda, indique uma pasta vazia ou nova.

Sua Machine só faz downloads: nada do que ela tem volta para o seu cofre. Os dados da sua conta do Obsidian ficam na sua Machine. Ela verifica se há alterações a cada 5 minutos.

### Uma pasta neste computador

Em uma Machine que você mesmo hospeda, ela pode ler uma pasta de cofre que já esteja no computador, atualizada pelo Obsidian ou por uma sincronização sua. Escolha **Uma pasta neste computador** e informe o caminho. Sua Machine lê a pasta onde ela está e nunca a altera.

Se o Obsidian estiver instalado nesse computador, use esta opção, não o Obsidian Sync. O Obsidian recomenda não usar duas sincronizações no mesmo dispositivo.

## Remover

Selecione **Nenhum** em Obsidian, nas Configurações do app para computador, para parar de ler. Para remover o conteúdo que foi importado, abra o cartão do Obsidian em **Conexões** e desconecte: as notas e as versões anteriores delas serão removidas da sua Machine. No caso do Obsidian Sync, desconectar também encerra a sincronização na sua Machine. Seu cofre permanece como está.

Escolher outro cofre inicia uma nova conexão, como Pessoal. As notas do cofre anterior são removidas da sua Machine.

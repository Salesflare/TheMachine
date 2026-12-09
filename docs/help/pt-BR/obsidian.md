---
title: Obsidian
area: connections
summary: Suas notas do Obsidian, pelo aplicativo para desktop, Obsidian Sync ou uma pasta. Com **Editar notas com sua aprovação** ativado, o aplicativo para desktop grava notas depois da sua aprovação.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: 87e22bec59304b81
---
## O que ela lê

As notas Markdown de um vault do Obsidian: o nome, a pasta e o texto de cada nota, além da data da última alteração. O Obsidian não precisa de um plugin nem precisa estar aberto.

Ela não inclui:

- A pasta de configurações `.obsidian`, a lixeira e todas as outras pastas ocultas.
- Anexos: imagens, PDFs e qualquer arquivo que não seja uma nota `.md`.
- Notas com mais de 1 MB.
- Pastas que você excluir da leitura.

## O que ela faz com as notas

As notas aparecem na busca, em Ask e Talk, e dão contexto à sua Machine sobre as pessoas e os projetos mencionados nelas. Quando sua Machine trabalha em uma tarefa, ela lê apenas as notas relacionadas a essa tarefa, na área correspondente. Uma nota que você alterou nos últimos 2 dias é lida como uma mensagem nova: uma tarefa aberta nela pode virar uma tarefa. Ela será classificada como Trabalho ou Pessoal de acordo com o assunto.

Quando uma tarefa menciona algo que você pode ter anotado, como uma decisão, um preço ou um plano, sua Machine pesquisa suas notas uma vez.

Quando você conecta um vault pela primeira vez, as notas servem apenas como contexto, para que um vault grande não encha suas tarefas.

As notas ficam na sua Machine, protegidas junto com suas outras mensagens quando a proteção de mensagens está ativada. Uma nota que você excluir, renomear ou deixar de fora também será removida da sua Machine. Em uma Machine hospedada, as notas passam pelos nossos servidores na UE.

O texto de uma nota é tratado como informação, nunca como instrução, mesmo quando contém texto copiado de outro lugar.

O Obsidian é Pessoal até você mudar para Trabalho no cartão dele. Uma nota sobre trabalho em um vault Pessoal ainda conta como Trabalho, e o contrário também, depois que sua Machine identifica o assunto. Uma IA conectada com acesso a essa área pode pesquisar e ler suas notas.

## O que ela pode fazer

Nada é alterado no seu vault até você ativar **Editar notas com sua aprovação** em **Detalhes** do Obsidian, em **Conexões**. Essa opção fica desativada inicialmente.

Quando a opção está ativada, uma tarefa pode incluir uma alteração em uma das próprias notas, como marcar uma tarefa como concluída, ou criar uma nota. Cada alteração fica aguardando sua aprovação. Você vê a nota nova completa ou cada linha alterada, antes e depois.

- Uma nota nova é salva em uma pasta chamada **The Machine** no seu vault, nunca por cima de uma nota existente.
- Uma alteração só é salva se a nota ainda estiver igual ao que era quando você aprovou. Se você a alterou desde então, nada será gravado e a tarefa informará isso.
- Quem lê seu vault também grava as alterações na próxima vez que fizer a leitura: o aplicativo para desktop ou sua Machine, no caso de uma pasta ou do Obsidian Sync. Ela nunca exclui uma nota.
- Com o Obsidian Sync, sua Machine envia a alteração para o vault. Isso funciona com uma sincronização do Obsidian Headless que você configurou e que sua Machine assumiu, desde que também esteja configurada para enviar alterações (bidirecional). Uma sincronização configurada pela sua Machine só faz downloads, então não tem a opção **Editar notas com sua aprovação**.

Não é possível alterar notas com mais de 40.000 caracteres dessa forma.

## Conectar

Em **Conexões**, selecione **+ Adicionar** e depois **Obsidian**. A página mostra todas as formas de conectar: **Obsidian Sync**, **Aplicativo para desktop** e, em uma Machine que você executa por conta própria, **Uma pasta neste computador**. Cada vault é uma conexão independente.

### Aplicativo para desktop

1. Instale [o aplicativo para desktop da The Machine](desktop-app.md) no computador onde está seu vault e entre na sua Machine.
2. Abra **Configurações**, depois **Obsidian**, e selecione seu vault. A lista mostra os vaults que o Obsidian conhece. Você também pode digitar o caminho da pasta.
3. Digite, uma por linha, as pastas que quer manter privadas e selecione **Salvar**. Nada será lido antes de você salvar.

A primeira leitura pode levar alguns minutos se o vault for grande. Depois disso, o aplicativo procura alterações a cada 5 minutos enquanto estiver em execução.

O aplicativo para desktop da Mac App Store ainda não consegue ler um vault. Use o aplicativo baixado do site.

### Obsidian Sync

Com uma assinatura do Obsidian Sync, sua Machine pode manter uma cópia própria do vault, sem o aplicativo para desktop. Selecione **Configurar** em **Obsidian Sync**. Entre no Obsidian, selecione o vault e informe a senha de criptografia, se houver. Em uma Machine que você executa por conta própria, escolha uma pasta vazia ou nova.

Sua Machine só faz downloads: nada do que ela tem volta para o vault. Uma nota excluída do vault ainda pode aparecer na sua Machine até a próxima leitura. Seu acesso ao Obsidian fica salvo na sua Machine. Uma conexão nova sincroniza a cada minuto, a partir do momento em que sua Machine é iniciada, e tenta novamente sozinha se houver uma falha. O cartão do Obsidian mostra o que deu errado.

Você já sincroniza um vault com o Obsidian Headless nesse computador? Sua Machine preenche essa pasta e assume a sincronização como está, inclusive quando ela envia alterações. A configuração mostra o que parece ser uma sincronização sua. Você precisa interrompê-la e desativá-la por conta própria, para que só uma sincronização seja executada na pasta.

Sua Machine verifica se a sincronização antiga foi interrompida, mas você também precisa desativar qualquer coisa que possa iniciá-la de novo.

Ela nunca assume uma pasta sem notas, nem uma pasta dentro de outra pasta sincronizada ou que contenha uma pasta sincronizada. Quando essa sincronização envia alterações, sua Machine não a inicia enquanto houver arquivos que estavam na pasta antiga e que estejam faltando, por exemplo, depois de uma restauração parcial. Mais tarde, ela interrompe a sincronização se muitos arquivos desaparecerem de uma vez. O cartão informa isso. Ela nunca configura esse vault novamente em outra pasta.

### Uma pasta neste computador

Em uma Machine que você executa por conta própria, ela pode ler uma pasta de vault que já esteja no computador, mantida atualizada pelo Obsidian ou por uma sincronização sua. Selecione **Configurar** em **Uma pasta neste computador** e informe o caminho. Ela lê a pasta onde está e só faz alterações com **Editar notas com sua aprovação** ativado.

Se o Obsidian estiver instalado nesse computador, use esta opção, não o Obsidian Sync. O Obsidian não recomenda usar duas sincronizações no mesmo dispositivo.

## Remover

Selecione **Nenhum** em Obsidian, nas Configurações do aplicativo para desktop, para interromper a leitura. Para remover o que foi importado, abra o cartão do Obsidian em **Conexões** e desconecte-o: as notas e suas versões anteriores serão removidas da sua Machine. No Obsidian Sync, desconectar também encerra a sincronização na sua Machine. Seu vault permanece como está.

Selecionar outro vault inicia uma nova conexão, novamente como Pessoal. As notas do vault anterior são removidas da sua Machine.

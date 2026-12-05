---
title: Obsidian
area: connections
summary: Acesse suas notas do Obsidian pelo aplicativo para desktop, pelo Obsidian Sync ou por uma pasta. Com **Editar notas com sua aprovação** ativado, o aplicativo para desktop só grava notas depois que você aprova.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: c14d45d853df0b2e
---
## O que ele lê

As notas em Markdown de um cofre do Obsidian: o nome, a pasta e o texto de cada nota, além de quando ela foi alterada pela última vez. O Obsidian não precisa de um plugin nem estar aberto.

Ele não inclui:

- A pasta de configurações `.obsidian`, a lixeira nem qualquer outra pasta oculta.
- Anexos: imagens, PDFs e todos os arquivos que não sejam notas `.md`.
- Notas com mais de 1 MB.
- Pastas que você excluir.

## O que ele faz com elas

As notas ficam disponíveis na Busca, em Perguntar e em Conversar, e ajudam sua Machine a entender as pessoas e os projetos mencionados nelas. Quando sua Machine trabalha em uma tarefa, ela lê as notas relacionadas e pode consultar outras, mas somente na área da tarefa. Uma nota alterada nos últimos 2 dias é lida como uma mensagem nova: uma tarefa em aberto nela pode virar uma tarefa. Se a tarefa é de Trabalho ou Pessoal depende do assunto.

Quando você conecta um cofre pela primeira vez, as notas entram apenas como contexto, para que um cofre grande não encha sua lista de tarefas.

As notas ficam na sua Machine, protegidas junto com suas outras mensagens quando a proteção de mensagens está ativada. Uma nota que você excluir, renomear ou deixar de incluir também será removida da sua Machine. Em uma Machine hospedada, as notas passam pelos nossos servidores na UE.

O texto de uma nota é tratado como informação, nunca como instrução, mesmo quando contém texto copiado de outro lugar.

O Obsidian é Pessoal até você mudar para Trabalho no cartão dele. Uma nota sobre trabalho em um cofre Pessoal ainda conta como Trabalho, e vice-versa, depois que sua Machine identifica o assunto. Uma IA conectada com acesso a essa área pode pesquisar e ler suas notas.

## O que ele pode fazer

Nada no seu cofre muda até você ativar **Editar notas com sua aprovação** em **Detalhes** do Obsidian, em **Conexões**. Essa opção fica desativada por padrão.

Com a opção ativada, uma tarefa pode incluir uma alteração em uma das próprias notas, como marcar uma tarefa como concluída, ou criar uma nota nova. Você precisa aprovar cada alteração. Você vê a nota nova inteira ou cada linha alterada, antes e depois.

- Uma nota nova vai para uma pasta chamada **The Machine** no seu cofre. Ela nunca substitui uma nota existente.
- Uma alteração só é aplicada se a nota ainda estiver igual ao que era quando você aprovou. Se você a alterou depois, nada é gravado e a tarefa informa isso.
- Quem lê o seu cofre também grava as alterações na próxima vez que o verifica: o aplicativo para desktop ou sua Machine, no caso de uma pasta ou do Obsidian Sync. Uma nota nunca é excluída.
- Pelo Obsidian Sync, sua Machine envia a alteração para o seu cofre. Isso funciona com uma sincronização do Obsidian Headless configurada por você e assumida pela sua Machine, desde que também esteja configurada para enviar alterações (bidirecional). Uma sincronização configurada pela sua Machine só baixa arquivos, então não tem a opção **Editar notas com sua aprovação**.

Não é possível alterar uma nota com mais de 40.000 caracteres dessa forma.

## Conectar

Em **Conexões**, selecione **+ Adicionar** e depois **Obsidian**. A página mostra todas as opções: **Obsidian Sync**, o **Aplicativo para desktop** e, em uma Machine que você executa por conta própria, **Uma pasta neste computador**. Cada cofre tem sua própria conexão.

### Aplicativo para desktop

1. Instale o [aplicativo para desktop da The Machine](desktop-app.md) no computador que tem seu cofre e entre na sua Machine.
2. Abra **Configurações**, depois **Obsidian**, e escolha seu cofre. A lista mostra os cofres que o Obsidian conhece. Você também pode digitar o caminho da pasta.
3. Liste, uma por linha, as pastas que quer manter privadas e selecione **Salvar**. Nada é lido antes de salvar.

A primeira leitura pode levar alguns minutos em um cofre grande. Depois disso, o aplicativo procura alterações a cada 5 minutos enquanto estiver aberto.

O aplicativo para desktop da Mac App Store ainda não consegue ler um cofre. Use o aplicativo do site.

### Obsidian Sync

Com uma assinatura do Obsidian Sync, sua Machine pode manter uma cópia própria de um cofre, sem o aplicativo para desktop. Selecione **Configurar** em **Obsidian Sync**. Entre no Obsidian, escolha o cofre e informe a senha de criptografia, se houver. Em uma Machine que você executa por conta própria, indique uma pasta vazia ou nova para o cofre.

Sua Machine só baixa arquivos: nada do que está nela volta para o seu cofre. Uma nota excluída do cofre ainda pode aparecer na sua Machine até a próxima leitura. Seus dados de acesso do Obsidian ficam na sua Machine. Uma conexão nova sincroniza a cada minuto, a partir do momento em que sua Machine é iniciada, e tenta novamente por conta própria se ocorrer uma falha. O cartão do Obsidian mostra o que deu errado.

Você já sincroniza um cofre com o Obsidian Headless nesse computador? Sua Machine preenche essa pasta e assume a sincronização existente, inclusive o envio de alterações. A configuração mostra qual sincronização parece ser a sua. Você precisa interrompê-la e desativá-la por conta própria, para que só uma sincronização seja executada na pasta.

Sua Machine verifica se a sincronização antiga foi interrompida, mas você também precisa desativar tudo que poderia iniciá-la novamente.

Ela nunca assume uma pasta sem notas, nem uma pasta dentro da pasta de outra sincronização ou que contenha uma. Quando essa sincronização envia arquivos, sua Machine não a inicia enquanto faltarem na pasta arquivos que estavam na sincronização antiga, por exemplo, após uma restauração parcial. Mais tarde, ela interrompe a sincronização se muitos arquivos desaparecerem de uma vez. O cartão do Obsidian informa isso. Ela nunca configura esse cofre novamente em outra pasta.

### Uma pasta neste computador

Em uma Machine que você executa por conta própria, ela pode ler uma pasta de cofre que já esteja no computador e que seja mantida atualizada pelo Obsidian ou por uma sincronização sua. Selecione **Configurar** em **Uma pasta neste computador** e informe o caminho. Ela lê a pasta onde está e só a altera quando **Editar notas com sua aprovação** está ativado.

Se o próprio Obsidian estiver rodando nesse computador, use esta opção, não o Obsidian Sync. O Obsidian não recomenda usar duas sincronizações no mesmo dispositivo.

## Remover

No aplicativo para desktop, selecione **Nenhum** em Obsidian, nas **Configurações**, para interromper a leitura. Para remover o conteúdo que foi importado, abra o cartão do Obsidian em **Conexões** e desconecte-o. As notas e versões anteriores são removidas da sua Machine. No caso do Obsidian Sync, a desconexão também encerra a sincronização na sua Machine. Seu cofre permanece como está.

Escolher outro cofre inicia uma nova conexão, classificada como Pessoal novamente. As notas do cofre anterior são removidas da sua Machine.

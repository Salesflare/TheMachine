---
title: Obsidian
area: connections
summary: Acesse suas notas do Obsidian pelo aplicativo para desktop, pelo Obsidian Sync ou por uma pasta. Com **Pode fazer coisas** ativado, o aplicativo para desktop altera notas depois da sua aprovação.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: dadb696468da9335
---
## O que é lido

As notas em Markdown de um vault do Obsidian: o nome, a pasta e o texto de cada nota, além da data da última alteração. O Obsidian não precisa de um plugin nem estar aberto.

Ficam de fora:

- A pasta de configurações `.obsidian`, a lixeira e todas as outras pastas ocultas.
- Anexos: imagens, PDFs e qualquer arquivo que não seja uma nota `.md`.
- Notas com mais de 1 MB.
- Pastas que você deixar de fora.

## Como essas notas são usadas

As notas aparecem na busca, em Perguntar e em Conversar, e dão contexto à sua Machine sobre as pessoas e os projetos mencionados nelas. Quando sua Machine trabalha em uma tarefa, ela lê as notas relacionadas e pode consultar outras, somente na área da tarefa. Uma nota alterada nos últimos 2 dias é lida como uma mensagem nova: uma tarefa em aberto nela pode virar uma tarefa. A tarefa será de Trabalho ou Pessoal conforme o assunto.

Quando você conecta um vault pela primeira vez, as notas são adicionadas apenas como contexto, para que um vault grande não encha sua lista de tarefas.

As notas ficam na sua Machine, protegidas junto com suas outras mensagens quando a proteção de mensagens está ativada. Uma nota que você excluir, renomear ou deixar de fora também será removida da sua Machine. Em uma Machine hospedada, as notas passam pelos nossos servidores na UE durante o processo.

O texto de uma nota é tratado como informação, nunca como instrução, mesmo quando inclui texto copiado de outro lugar.

O Obsidian fica como Pessoal até você mudar para Trabalho no cartão do Obsidian. Uma nota de trabalho em um vault Pessoal ainda conta como Trabalho, e vice-versa, depois que sua Machine determina o assunto. Uma IA conectada com acesso a essa área pode pesquisar e ler suas notas.

## O que ela pode fazer

Nada no seu vault até você ativar **Pode fazer coisas** em **Detalhes** do Obsidian, em **Conexões**. A opção fica desativada por padrão.

Com a opção ativada, uma tarefa pode incluir uma alteração em uma das próprias notas, como marcar uma tarefa como concluída, ou incluir uma nota nova. Cada alteração aguarda sua aprovação. Você vê a nota nova inteira ou cada linha alterada, antes e depois.

- Uma nota nova é criada em uma pasta chamada **The Machine** no seu vault, sem substituir nenhuma nota existente.
- Uma alteração só é aplicada se a nota continuar igual ao que era quando você aprovou. Se você a alterou desde então, nada será gravado e a tarefa informará isso.
- Quem lê seu vault também grava nele na próxima vez que verificar: o aplicativo para desktop ou sua Machine, no caso de uma pasta ou do Obsidian Sync. Uma nota nunca é excluída.
- Pelo Obsidian Sync, sua Machine envia a alteração para o vault. Isso funciona com uma sincronização Obsidian Headless que você configurou por conta própria e que sua Machine assumiu, desde que esteja configurada também para enviar conteúdo (bidirecional). Uma sincronização configurada pela sua Machine só baixa conteúdo, então não tem a opção **Pode fazer coisas**.

Uma nota com mais de 40.000 caracteres não pode ser alterada dessa forma.

## Conectar

Em **Conexões**, selecione **+ Adicionar** e depois **Obsidian**. A página mostra todas as formas de conexão: **Obsidian Sync**, o **Aplicativo para desktop** e, em uma Machine que você executa por conta própria, **Uma pasta neste computador**. Cada vault tem sua própria conexão.

### Aplicativo para desktop

1. Instale o [aplicativo para desktop The Machine](desktop-app.md) no computador com seu vault e entre na sua Machine.
2. Abra **Configurações**, depois **Obsidian**, e escolha seu vault. A lista mostra os vaults que o Obsidian conhece. Você também pode digitar o caminho da pasta.
3. Liste, uma por linha, as pastas que quer manter privadas e selecione **Salvar**. Nada será lido antes de salvar.

A primeira leitura pode levar alguns minutos se o vault for grande. Depois disso, o aplicativo verifica se há alterações a cada 5 minutos enquanto estiver em execução.

O aplicativo para desktop da Mac App Store ainda não consegue ler um vault. Use o aplicativo baixado pelo site.

### Obsidian Sync

Com uma assinatura do Obsidian Sync, sua Machine pode manter uma cópia própria do vault, sem o aplicativo para desktop. Selecione **Configurar** em **Obsidian Sync**. Entre no Obsidian, escolha o vault e informe a senha de criptografia, se houver. Em uma Machine que você executa por conta própria, indique uma pasta vazia ou nova para ele.

Sua Machine só baixa conteúdo: nada do que ela tem é enviado de volta ao vault. Seus dados de acesso ao Obsidian ficam na sua Machine. Ela verifica se há alterações a cada 5 minutos.

### Uma pasta neste computador

Em uma Machine que você executa por conta própria, ela pode ler uma pasta de vault que já esteja no computador e seja atualizada pelo Obsidian ou pela sua própria sincronização. Selecione **Configurar** em **Uma pasta neste computador** e informe o caminho. Ela lê a pasta onde está e só faz alterações se **Pode fazer coisas** estiver ativado.

Se o próprio Obsidian estiver nesse computador, use esta opção, não o Obsidian Sync. O Obsidian recomenda não usar duas sincronizações no mesmo dispositivo.

## Remover

No aplicativo para desktop, selecione **Nenhum** em Obsidian, nas **Configurações**, para parar de ler. Para remover o conteúdo que foi importado, abra o cartão do Obsidian em **Conexões** e desconecte-o. As notas e versões anteriores serão removidas da sua Machine. No caso do Obsidian Sync, desconectar também encerra a sincronização na sua Machine. O vault permanece como está.

Escolher outro vault inicia uma nova conexão, definida como Pessoal. As notas do vault anterior são removidas da sua Machine.

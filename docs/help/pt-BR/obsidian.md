---
title: Obsidian
area: connections
summary: Suas notas do Obsidian, lidas do seu cofre pelo app de computador da The Machine, pelo Obsidian Sync ou de uma pasta no computador da sua Machine. Somente leitura.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: b81df815a7f7de61
---
## O que ela lê

As notas em Markdown de um cofre do Obsidian: o nome, a pasta e o texto de cada nota, além da data da última alteração. O Obsidian não precisa de um plugin nem estar aberto.

Ela não inclui:

- A pasta de configurações `.obsidian`, a lixeira e todas as outras pastas ocultas.
- Anexos: imagens, PDFs e todos os arquivos que não sejam notas `.md`.
- Notas com mais de 1 MB.
- Pastas que você deixar de fora.

## O que ela faz com elas

As notas aparecem na busca, em Perguntar e Conversar, e dão contexto à sua Machine sobre as pessoas e os projetos mencionados nelas. Quando sua Machine trabalha em uma tarefa, ela lê as notas relacionadas e pode consultar outras, somente na área da tarefa. Uma nota alterada nos últimos 2 dias é lida como uma mensagem nova: uma tarefa em aberto nela pode virar uma tarefa. Se essa tarefa é de Trabalho ou Pessoal depende do assunto.

Quando você conecta um cofre pela primeira vez, as notas entram apenas como contexto, para que um cofre grande não encha suas tarefas.

As notas ficam na sua Machine, protegidas junto com suas outras mensagens quando a proteção de mensagens está ativada. Uma nota que você excluir, renomear ou deixar de fora também será removida da sua Machine. Em uma Machine hospedada, elas passam pelos nossos servidores na UE durante o processo.

O texto de uma nota é tratado como informação, nunca como instrução, inclusive quando contém texto copiado de outro lugar.

O Obsidian fica como Pessoal até você mudar para Trabalho no cartão dele. Uma nota sobre trabalho em um cofre Pessoal ainda é considerada Trabalho, e vice-versa, depois que sua Machine identifica o assunto. Uma IA conectada com acesso a essa área pode pesquisar e ler suas notas.

## O que ela pode fazer

Nada no seu cofre. Ela só lê.

## Conecte

Há três maneiras de conectar. Cada cofre é uma conexão independente.

### O app de computador

1. Instale o [app de computador da The Machine](desktop-app.md) no computador que tem seu cofre e entre na sua Machine.
2. Abra **Configurações**, depois **Obsidian**, e escolha seu cofre. A lista mostra os cofres reconhecidos pelo Obsidian. Você também pode digitar o caminho da pasta.
3. Liste, uma por linha, as pastas que quer manter só para você e selecione **Salvar**. Nada é lido antes de você salvar.

A primeira leitura pode levar alguns minutos se o cofre for grande. Depois disso, o app procura alterações a cada 5 minutos enquanto estiver em execução.

O app de computador da Mac App Store ainda não consegue ler um cofre. Use o app baixado do site.

### Obsidian Sync

Com uma assinatura do Obsidian Sync, sua Machine pode manter uma cópia própria de um cofre, sem o app de computador. Em **Conexões**, selecione **+ Adicionar**, **Obsidian** e **Outras opções**. Depois, escolha **Obsidian Sync**. Entre no Obsidian, escolha o cofre e informe a senha de criptografia, se houver. Em uma Machine que você administra, escolha uma pasta vazia ou nova para ele.

Sua Machine só baixa os dados: nada do que ela tem volta para o cofre. Seu acesso ao Obsidian fica na sua Machine. Ela procura alterações a cada 5 minutos.

### Uma pasta neste computador

Em uma Machine que você administra, ela pode ler uma pasta de cofre que já esteja no computador, mantida atualizada pelo Obsidian ou por uma sincronização sua. Escolha **Uma pasta neste computador** e informe o caminho. Ela lê a pasta onde está e nunca a altera.

Se o próprio Obsidian estiver nesse computador, use esta opção, não o Obsidian Sync. O Obsidian recomenda não usar dois serviços de sincronização no mesmo dispositivo.

## Remova

Selecione **Nenhum** em Obsidian, nas Configurações do app de computador, para interromper a leitura. Para remover o conteúdo importado, abra o cartão do Obsidian em **Conexões** e desconecte-o: as notas e versões anteriores delas serão removidas da sua Machine. No caso do Obsidian Sync, a desconexão também encerra a sincronização na sua Machine. Seu cofre não é alterado.

Escolher outro cofre inicia uma nova conexão, definida como Pessoal. As notas do cofre anterior serão removidas da sua Machine.

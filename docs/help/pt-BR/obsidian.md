---
title: Obsidian
area: connections
summary: Suas notas do Obsidian, lidas do seu vault pelo app para computador da The Machine. Somente leitura.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app
translated: fc7199f792987282
---
## O que ela lê

As notas em Markdown de um vault do Obsidian no seu computador: o nome, a pasta e o texto de cada nota, além de quando ela foi alterada pela última vez. O app para computador da The Machine lê as notas diretamente no computador, então não é preciso instalar um plugin nem deixar o Obsidian aberto.

Ela ignora:

- A pasta de configurações `.obsidian`, a lixeira e todas as outras pastas ocultas.
- Anexos: imagens, PDFs e todos os arquivos que não sejam notas `.md`.
- Notas com mais de 1 MB.
- Pastas que você excluir nas **Configurações** do app para computador.

## O que ela faz com elas

As notas ficam disponíveis na busca, no Ask e no Talk, e dão contexto à sua Machine sobre as pessoas e os projetos mencionados nelas. Quando sua Machine trabalha em uma tarefa, ela lê as notas relacionadas e pode consultar outras, mas somente na área da tarefa. Uma nota alterada nos últimos 2 dias é lida como uma mensagem nova: uma tarefa em aberto nela pode virar uma tarefa. O que define se essa tarefa é Trabalho ou Pessoal é o assunto dela.

Quando você conecta um vault pela primeira vez, as notas são adicionadas apenas como contexto, para que um vault grande não encha suas tarefas.

As notas ficam na sua Machine, protegidas junto com as outras mensagens quando a proteção de mensagens está ativada. Uma nota que você excluir, renomear ou deixar de fora também sai da sua Machine. Se sua Machine estiver hospedada, as notas passam pelos nossos servidores na UE.

O texto de uma nota é tratado como informação, nunca como instrução, inclusive quando contém texto copiado de outro lugar.

O Obsidian é Pessoal até você mudar para Trabalho no cartão dele. Uma nota sobre trabalho em um vault Pessoal ainda conta como Trabalho, e o mesmo vale no sentido contrário, depois que sua Machine avalia o assunto. Uma IA conectada com acesso a essa área pode pesquisar e ler suas notas.

## O que ela pode fazer

Nada no seu vault. Ela só lê.

## Conectar

1. Instale [o app para computador da The Machine](desktop-app.md) no computador onde está seu vault e entre na sua Machine.
2. Abra **Configurações**, depois **Obsidian**, e escolha seu vault. A lista mostra os vaults que o Obsidian conhece. Você também pode digitar o caminho da pasta.
3. Liste, uma por linha, as pastas que quer manter só para você e selecione **Salvar**. Nada será lido antes de salvar.

A primeira leitura pode levar alguns minutos se o vault for grande. Depois disso, o app procura alterações a cada 5 minutos enquanto estiver em execução.

A versão do app para computador da Mac App Store ainda não consegue ler um vault. Use a versão do site.

## Remover

Em **Configurações** do app para computador, escolha **Nenhum** em Obsidian para parar a leitura. Para remover o conteúdo importado, abra o cartão do Obsidian em **Conexões** e desconecte-o. As notas e versões anteriores delas serão removidas da sua Machine.

Escolher outro vault inicia uma nova conexão, novamente como Pessoal. As notas do vault anterior serão removidas da sua Machine.

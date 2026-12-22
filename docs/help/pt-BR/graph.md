---
title: Graph
area: graph
summary: As pessoas, organizações e projetos nas suas mensagens, sempre atualizados automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 80625f5749ca55d8
---
Sua Machine cria um mapa de com quem você se relaciona e do que está acontecendo, com base nas suas mensagens, reuniões e decisões. Não precisa configurar nada, e tudo fica na sua Machine.

- [Pessoas](people.md): todas as pessoas com quem você mantém contato, com um resumo e uma linha do tempo para cada uma.
- [Organizações](organizations.md): as empresas onde elas trabalham, com suas pessoas e projetos.
- [Projetos](projects.md): o que está acontecendo em quadros com etapas, como negócios em um CRM.

Suas alterações aparecem na hora. Novas pessoas, mensagens nas linhas do tempo e detalhes pesquisados aparecem em até 30 minutos.

## Voltar para onde você estava

A página de uma pessoa tem um link para voltar, tanto no computador quanto no celular: **‹ Caixa de entrada** se você a abriu de uma conversa da Caixa de entrada, ou **‹ Pessoas** para voltar à lista de pessoas.

**‹ Caixa de entrada** leva você de volta ao mesmo filtro, à conversa aberta e ao mesmo ponto da lista. O botão Voltar do navegador faz o mesmo. Uma organização, um projeto ou uma promessa leva você de volta à aba de onde abriu, como **‹ Tarefas** ou **‹ Calendário**, ou então à lista correspondente.

## Pesquisar

O campo de pesquisa em Pessoas, Organizações ou Projetos busca em todo o seu Graph. Os resultados da página aparecem primeiro, e os demais ficam em **Em outras partes do seu Graph**.

## Atualizado hoje

Uma linha discreta no topo de cada lista mostra o que sua Machine atualizou hoje, como **4 pessoas atualizadas hoje**. Toque nela para ver quem e o que mudou. Ao tocar em um nome, a página da pessoa abre com **Mudanças recentes** abertas. Um ponto pequeno marca cada linha e bloco do quadro alterado hoje. A contagem inclui apenas as alterações feitas pela sua Machine, desde a meia-noite.

## Filtrar e ordenar

**Filtrar**, ao lado das abas, restringe a lista. Cada lista tem seus próprios filtros. Pessoas: proximidade, último contato, organização, proprietário, tag e **Tem um projeto aberto**. Organizações: setor, especialidade, tamanho, país, último contato, proprietário, tag e **Tem um projeto aberto**. Projetos: proprietário, quadro, etapa, tag, organização, valor, data prevista de fechamento e **Sem resposta há mais de 10 dias**.

Os filtros selecionados aparecem acima da lista, com **Limpar**. Em Projetos, a lista e o quadro compartilham o mesmo filtro. No celular, os filtros abrem em uma tela deslizante.

O menu de ordenação organiza a lista. Pessoas e Organizações podem ser ordenadas por proximidade, contato mais recente ou mais antigo e nome. Organizações também podem ser ordenadas por tamanho. Projetos podem ser ordenados por atividade mais recente, nome, etapa, **Valor** e **Data de fechamento**. **Baixar CSV**, abaixo do menu de ordenação, salva a aba atual como uma planilha.

## Campos e tags

Em Campos, na página de uma pessoa, organização ou projeto, clique em um valor para alterá-lo: **Salvar** ou Enter confirma, **Cancelar** ou Escape cancela, e **Remover** apaga o valor.

**Gerenciar campos** (**Adicionar um campo** quando não houver nenhum) adiciona ou remove campos de todos os registros daquele tipo. **Novo campo** adiciona um campo de texto, número, data ou opção de uma lista.

**+ Tag** adiciona uma tag, como VIP ou parceiro. **×** remove a tag. As tags aparecem nas listas. No celular, as tags de uma pessoa aparecem na página dela. **Filtrar** permite encontrar registros por tag.

## Aniversário

O aniversário de uma pessoa aparece em Contato, junto com a origem: o contato dela no Google, um aniversário no Google Calendar (a rotina de aniversários salva essa informação para contatos próximos), uma importação do Facebook, suas anotações ou você. **Editar** permite adicionar ou corrigir o aniversário: mês e dia, e o ano, se você souber. Nesse caso, a idade também aparece.

O valor que você informa tem prioridade sobre todas as fontes e permanece salvo. **Remover** apaga o aniversário. Ele não volta a aparecer por meio de um contato ou uma importação.

Se não houver um aniversário, **Adicionar aniversário**, em Campos, permite adicioná-lo. A rotina de aniversários usa o mesmo aniversário que aparece na página. O aniversário é uma informação pessoal: nunca é compartilhado com sua equipe, nem mesmo em um registro compartilhado.

## Importar uma planilha

**Importar CSV…**, abaixo do menu de ordenação em Pessoas, Organizações ou Projetos, adiciona uma planilha salva como CSV.

1. Confira as colunas. Sua Machine tenta identificar cada coluna pelos cabeçalhos e pelo conteúdo. Você pode alterar qualquer identificação. Quando seu modelo puder ser executado, ele também confere as colunas e dá um breve motivo quando não tem certeza. Ele só vê os cabeçalhos, alguns valores de cada coluna e as células que as regras não conseguiram ler.
2. Confira as correções. **Revisar** mostra cada alteração antes e depois: espaços extras, nomes em maiúsculas, números de telefone no formato internacional, erros de digitação em e-mails (gmial.com), sites convertidos para o domínio, datas e valores em qualquer formato ("€12k" é 12000), várias tags em uma célula, uma etapa escrita de outro jeito e linhas repetidas. Desmarque um tipo ou uma linha para deixá-la como está.
3. Confira a prévia. Cada linha é nova, corresponde a uma já existente no seu Graph ou é ignorada, com uma explicação. Uma pessoa é identificada pelo e-mail (ou, se não houver, pelo nome e pela organização), uma organização pelo site ou nome, e um projeto pelo nome.
4. **Importar** adiciona os novos registros e preenche os existentes correspondentes. Uma célula vazia não altera nada.

Use **Desfazer** logo após a importação ou **Desfazer última importação**, abaixo do menu de ordenação, para reverter a última importação, desde que os registros não tenham sido alterados desde então. Se a reversão substituir uma correção feita depois, a Machine explica o motivo. O arquivo fica na sua Machine.

## Proprietário

Em um Fleet de Trabalho, cada pessoa, organização e projeto tem um proprietário: **Proprietário**, em Com você, na página do registro. O proprietário é você, a menos que escolha alguém do seu Fleet de Trabalho. **Proprietário** em Filtrar mostra apenas os registros seus. Cada alteração aparece na linha do tempo do registro.

## Equipe

**Equipe**, ao lado de Meus, mostra o que seus colegas de equipe compartilham, com as mesmas abas e o mesmo menu de ordenação. **Filtrar** restringe os resultados por quem compartilhou, por organização (Pessoas) ou por estado (Projetos). O que você adicionar ali é seu.

O trabalho com clientes é compartilhado com as Machines dos seus colegas de equipe, junto com o proprietário, os campos e as tags. O que eles compartilharem aparece na sua Machine. Cada conversa mostra **Equipe** ou **Só você**. Saiba mais em [Graph da equipe](team-graph.md).

Na **Linha do tempo** de um registro, **Equipe** adiciona mensagens compartilhadas às suas. Quando várias Machines têm a mesma mensagem, a linha do tempo e seus filtros contam essa mensagem uma vez só. Passe o cursor ou toque na lista reduzida de **via** para ver quem compartilhou cada mensagem.

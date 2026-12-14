---
title: O Graph
area: graph
summary: As pessoas, organizações e projetos nas suas mensagens, sempre atualizados automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 00ee684c14d5ed2f
---
Sua Machine cria um mapa de quem você conhece e do que está acontecendo, com base nas suas mensagens, reuniões e decisões. Não precisa configurar nada, e tudo fica na sua Machine.

- [Pessoas](people.md): todas as pessoas com quem você mantém contato, com um resumo e uma linha do tempo para cada uma.
- [Organizações](organizations.md): as empresas onde elas trabalham, com as respectivas pessoas e projetos.
- [Projetos](projects.md): o que está acontecendo, em quadros com etapas, como negócios em um CRM.

As alterações feitas por você aparecem na hora. Novas pessoas, mensagens nas linhas do tempo e informações pesquisadas aparecem em até 30 minutos.

## Voltar para onde você estava

A página de uma pessoa tem um link para voltar, tanto no computador quanto no celular: **‹ Caixa de entrada** se você a abriu de uma conversa da Caixa de entrada, ou **‹ Pessoas** para voltar à lista de pessoas.

**‹ Caixa de entrada** leva você de volta ao mesmo filtro, à conversa aberta e ao mesmo ponto da lista. O botão Voltar do navegador faz o mesmo. Outros registros do Graph também podem levar você de volta à aba de onde foram abertos, como **‹ Tarefas** ou **‹ Calendário**.

## Atualizado hoje

Uma linha discreta no topo de cada lista informa o que sua Machine atualizou hoje, como **4 pessoas atualizadas hoje**. Toque nela para ver quem e o que mudou. Ao abrir um nome, você verá a página da pessoa com **Mudanças recentes** aberta. Um ponto pequeno marca cada linha e bloco do quadro alterado hoje. A contagem inclui apenas as alterações feitas pela sua Machine, desde a meia-noite.

## Filtrar e ordenar

**Filtrar**, ao lado das abas, restringe a lista. Cada lista tem seus próprios filtros. Pessoas: proximidade, último contato, organização, proprietário, tag e **Tem um projeto aberto**. Organizações: setor, especialidade, tamanho, país, último contato, proprietário, tag e **Tem um projeto aberto**. Projetos: proprietário, quadro, etapa, tag, organização, valor, data prevista de fechamento e **Sem resposta há mais de 10 dias**.

Os filtros selecionados aparecem acima da lista, com **Limpar**. Em Projetos, a lista e o quadro compartilham o mesmo filtro. No celular, os filtros abrem em uma janela deslizante.

O menu de ordenação organiza a lista. Pessoas e Organizações podem ser ordenadas por proximidade, contato mais recente ou mais antigo e nome. Organizações também podem ser ordenadas por tamanho. Projetos podem ser ordenados por atividade mais recente, nome, etapa, **Valor** e **Data de fechamento**. **Baixar CSV**, abaixo do menu de ordenação, salva a aba aberta como uma planilha.

## Campos e tags

Em Campos, na página de uma pessoa, organização ou projeto, clique em um valor para alterá-lo: **Salvar** ou Enter confirma, **Cancelar** ou Escape descarta e **Remover** apaga o valor.

**Gerenciar campos** (ou **Adicionar um campo**, quando não houver nenhum) adiciona ou remove campos de todos os registros daquele tipo. **Novo campo** adiciona um campo de texto, número, data ou opção de uma lista.

**+ Tag** adiciona uma tag, como VIP ou parceiro; **×** remove a tag. As tags aparecem nas listas (no celular, as tags de uma pessoa aparecem na página dela) e você pode encontrá-las com **Filtrar**.

## Aniversário

O aniversário de uma pessoa aparece em Contato, junto com a origem da informação: o contato dela no Google, um aniversário no Google Calendar (a rotina de Aniversários salva a data para contatos próximos), uma importação do Facebook, suas anotações ou você. **Editar** permite definir ou corrigir o aniversário: mês e dia, e o ano, se você souber (nesse caso, a idade também aparece).

O valor informado por você prevalece sobre todas as outras fontes e permanece salvo. **Remover** apaga o aniversário; ele não volta a aparecer se estiver em um contato ou em uma importação.

Se não houver um aniversário, **Adicionar aniversário**, em Campos, permite incluí-lo. A rotina de Aniversários usa a mesma data que aparece na página. O aniversário é uma informação pessoal: nunca é compartilhado com a equipe, nem mesmo em um registro compartilhado.

## Importar uma planilha

**Importar CSV…**, no menu de ordenação de Pessoas, Organizações ou Projetos, adiciona uma planilha salva como CSV.

1. Confira as colunas. Sua Machine tenta identificar cada uma pelos títulos e pelo conteúdo. Você pode alterar qualquer identificação. Quando o modelo estiver disponível, ele também verifica as colunas e explica brevemente quando não tiver certeza. Ele vê apenas os títulos, alguns valores de cada coluna e as células que as regras não conseguiram ler.
2. Confira as correções. **Revisar** mostra os valores antes e depois: espaços extras, nomes em letras maiúsculas, números de telefone no formato internacional, erros de digitação em e-mails (gmial.com), sites convertidos em domínio, datas e valores em qualquer formato ("€12k" é 12000), várias tags em uma célula, uma etapa com grafia diferente e linhas repetidas. Desmarque um tipo de correção ou uma linha para mantê-la como está.
3. Confira a prévia. Cada linha é nova, corresponde a um registro que já está no seu Graph ou será ignorada, com o motivo. Uma pessoa corresponde pelo e-mail (ou pelo nome e pela organização, se não houver e-mail), uma organização pelo site ou nome e um projeto pelo nome.
4. **Importar** adiciona os novos registros e preenche os correspondentes. Uma célula vazia não altera nada.

Use **Desfazer** logo após a importação ou **Desfazer última importação**, no menu de ordenação, para reverter a última importação, desde que esses registros não tenham sido alterados. Se a reversão substituir uma correção posterior, você verá o motivo. O arquivo permanece na sua Machine.

## Proprietário

Em um Fleet de Trabalho, cada pessoa, organização e projeto tem um proprietário: **Proprietário**, em Com você, na página do registro. O proprietário é você, a menos que escolha alguém do seu Fleet de Trabalho. **Proprietário** em Filtrar mostra apenas os seus registros. Cada alteração aparece na linha do tempo.

## Equipe

**Equipe**, ao lado de Meus, mostra o que seus colegas de equipe compartilharam, com as mesmas abas e o mesmo menu de ordenação. **Filtrar** permite restringir por quem compartilhou, por organização (Pessoas) ou por status (Projetos). O que você adiciona ali é seu.

O trabalho com clientes é compartilhado com as Machines dos seus colegas de equipe, incluindo o proprietário, os campos e as tags. O que eles compartilham também aparece na sua Machine. Cada conversa mostra **Equipe** ou **Só você**. Saiba mais em [Graph da equipe](team-graph.md).

Em **Linha do tempo** de um registro, **Equipe** adiciona as mensagens compartilhadas às suas mensagens. Quando várias Machines têm a mesma mensagem, ela aparece uma só vez na linha do tempo e nos filtros. Passe o cursor ou toque na lista abreviada de pessoas em **via** para ver quem compartilhou.

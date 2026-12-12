---
title: O Graph
area: graph
summary: As pessoas, organizações e projetos nas suas mensagens, sempre atualizados automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: a77335451c4a0391
---
Sua Machine cria um mapa das pessoas com quem você se relaciona e do que está acontecendo, com base nas suas mensagens, reuniões e decisões. Não é preciso configurar nada, e tudo fica na sua Machine.

- [Pessoas](people.md): todas as pessoas com quem você mantém contato, com um resumo e uma linha do tempo de cada uma.
- [Organizações](organizations.md): as empresas onde elas trabalham, com suas pessoas e projetos.
- [Projetos](projects.md): o que está acontecendo, em quadros com etapas, como negociações em um CRM.

Suas próprias alterações aparecem na hora. Novas pessoas, novas mensagens nas linhas do tempo e detalhes pesquisados aparecem em até 30 minutos.

## Volte para onde estava

A página de uma pessoa tem um link para voltar, tanto no computador quanto no celular: **‹ Caixa de entrada** se você a abriu em uma conversa da Caixa de entrada, ou **‹ Pessoas** para voltar à lista de pessoas.

**‹ Caixa de entrada** leva você de volta ao mesmo filtro, à conversa aberta e ao mesmo ponto da lista. O botão Voltar do navegador faz o mesmo. Outros registros do Graph também podem ter um link para a aba de onde você os abriu, como **‹ Tarefas** ou **‹ Calendário**.

## Atualizado hoje

Uma linha discreta no topo de cada lista informa o que sua Machine atualizou hoje, como **4 pessoas atualizadas hoje**. Toque nela para ver quem e o que mudou. Ao tocar em um nome, a página da pessoa abre com **Mudanças recentes** à mostra. Um pequeno ponto marca cada linha e cartão do quadro que mudou hoje. A contagem considera apenas as alterações feitas pela sua Machine desde a meia-noite.

## Filtrar e ordenar

**Filtrar**, ao lado das abas, reduz a lista. Cada lista tem seus próprios filtros. Pessoas: proximidade, último contato, organização, proprietário, tag e **Tem um projeto aberto**. Organizações: setor, especialidade, tamanho, país, último contato, proprietário, tag e **Tem um projeto aberto**. Projetos: proprietário, quadro, etapa, tag, organização, valor, data prevista de fechamento e **Sem resposta há mais de 10 dias**.

Os filtros escolhidos aparecem acima da lista, junto de **Limpar**. Em Projetos, a lista e o quadro compartilham o mesmo filtro. No celular, os filtros abrem em uma folha.

O menu de ordenação organiza a lista. Pessoas e Organizações podem ser ordenadas por proximidade, contato mais recente ou mais antigo e nome. Organizações também podem ser ordenadas por tamanho. Projetos podem ser ordenados por atividade mais recente, nome, etapa, **Valor** e **Data de fechamento**. **Baixar CSV**, no menu de ordenação, salva a aba aberta como uma planilha.

## Campos e tags

Em Campos, na página de uma pessoa, organização ou projeto, clique em um valor para alterá-lo: **Salvar** ou Enter confirma, **Cancelar** ou Escape descarta, e **Remover** apaga o valor.

**Gerenciar campos** (**Adicionar um campo** quando ainda não houver nenhum) adiciona ou remove campos de todos os registros daquele tipo. **Novo campo** adiciona um campo de texto, número, data ou escolha em uma lista.

**+ Tag** adiciona uma tag, como VIP ou parceiro. **×** remove a tag. As tags aparecem nas listas. No celular, as tags de uma pessoa aparecem na página dela. Use **Filtrar** para encontrá-las.

## Aniversário

O aniversário de uma pessoa aparece em Contato, junto da origem da informação: o contato do Google, um aniversário no Google Calendar (a rotina de aniversários salva essa informação para pessoas próximas), uma importação do Facebook, suas anotações ou você. **Editar** permite adicionar ou corrigir o aniversário: informe o mês e o dia, e o ano, se souber. Nesse caso, a idade também aparece.

O que você informa tem prioridade sobre todas as fontes e não é substituído. **Remover** apaga o aniversário. Ele não volta a aparecer com base em um contato ou uma importação.

Se ainda não houver um aniversário, **Adicionar aniversário**, em Campos, permite incluí-lo. A rotina de aniversários usa o mesmo aniversário que aparece na página. O aniversário é uma informação pessoal: nunca é compartilhado com sua equipe, mesmo em um registro compartilhado.

## Importar uma planilha

**Importar CSV…**, no menu de ordenação de Pessoas, Organizações ou Projetos, adiciona uma planilha salva como CSV.

1. Confira as colunas. Sua Machine tenta identificar cada uma pelos cabeçalhos e pelo conteúdo. Você pode alterar qualquer identificação. Quando o modelo puder ser executado, ele também verifica as colunas e explica brevemente os casos em que não tem certeza. Ele vê apenas os cabeçalhos, alguns valores de cada coluna e as células que as regras não conseguiram ler.
2. Confira as correções. **Revisar** mostra cada valor original e o corrigido: espaços extras, nomes em maiúsculas, números de telefone no formato internacional, erros de digitação em e-mails (gmial.com), sites convertidos para o domínio, datas e valores em qualquer formato ("€12k" vira 12000), várias tags na mesma célula, etapas escritas de outra forma e linhas repetidas. Desmarque um tipo de correção ou uma linha para deixá-la como está.
3. Confira a prévia. Cada linha é identificada como nova, correspondente a um registro que já existe no seu Graph ou ignorada, com o motivo. Uma pessoa é identificada pelo e-mail (ou, se não houver, pelo nome e pela organização); uma organização, pelo site ou pelo nome; e um projeto, pelo nome.
4. **Importar** adiciona os novos registros e preenche os correspondentes. Células vazias não alteram nada.

Use **Desfazer** logo após a importação ou **Desfazer última importação**, no menu de ordenação, para reverter a última importação, desde que esses registros não tenham mudado desde então. Se a reversão substituir uma correção feita depois, a mensagem explica o motivo. O arquivo fica na sua Machine.

## Proprietário

Em um Fleet de Trabalho, cada pessoa, organização e projeto tem um proprietário. A informação aparece em **Proprietário**, em Com você, na página do registro. O proprietário é você, a menos que escolha alguém do seu Fleet de Trabalho. **Proprietário** em Filtrar mostra apenas os seus registros. Cada alteração aparece na linha do tempo.

## Equipe

**Equipe**, ao lado de Meu, mostra o que as pessoas da sua equipe compartilham, com as mesmas abas e o mesmo menu de ordenação. **Filtrar** permite restringir os resultados por quem compartilhou, por organização (Pessoas) ou por estado (Projetos). O que você adicionar ali será seu.

O trabalho com clientes é compartilhado com as Machines das pessoas da sua equipe, incluindo o proprietário, os campos e as tags. O que elas compartilharem também aparece na sua. Cada conversa mostra **Equipe** ou **Só você**. Veja [Graph da equipe](team-graph.md).

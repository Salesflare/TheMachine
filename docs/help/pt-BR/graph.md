---
title: O Graph
area: graph
summary: As pessoas, organizações e projetos nas suas mensagens, sempre atualizados automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07c7a3fd396c86a1
---
Sua Machine cria um mapa de quem você conhece e do que está acontecendo, com base nas suas mensagens, reuniões e decisões. Não precisa configurar nada, e tudo fica na sua Machine.

- [Pessoas](people.md): todas as pessoas com quem você mantém contato, com um resumo e uma linha do tempo para cada uma.
- [Organizações](organizations.md): as empresas onde elas trabalham, com suas pessoas e projetos.
- [Projetos](projects.md): o que está acontecendo, em quadros com etapas, como negociações em um CRM.

As mudanças que você faz aparecem na hora. Novas pessoas, novas mensagens nas linhas do tempo e detalhes pesquisados aparecem em até 30 minutos.

## Voltar para onde você estava

A página de uma pessoa, organização, projeto ou promessa tem um único link para voltar, tanto no computador quanto no celular. Ele leva à aba de onde você abriu a página, como **Caixa de entrada**, **Tarefas** ou **Calendário**, ou à lista correspondente, como **‹ Pessoas**.

**‹ Caixa de entrada** leva você de volta ao mesmo filtro, à conversa aberta e ao mesmo ponto da lista. O botão Voltar do navegador faz o mesmo.

## Buscar

O campo de busca em Pessoas, Organizações ou Projetos pesquisa todo o seu Graph. Os resultados da página aparecem primeiro; os demais ficam em **Em outras partes do seu Graph**.

## Atualizado hoje

Uma linha discreta no topo de cada lista informa o que sua Machine atualizou hoje, como **4 pessoas atualizadas hoje**. Toque nela para ver quem e o que mudou. Toque em um nome para abrir a página da pessoa com **Mudanças recentes** abertas. Um ponto pequeno marca cada linha e bloco do quadro que mudou hoje. A contagem inclui apenas as mudanças feitas pela sua Machine, desde a meia-noite.

## Filtrar e ordenar

**Filtrar**, ao lado das abas, restringe a lista. Cada lista tem seus próprios filtros. Pessoas: proximidade, contato mais recente, organização, proprietário, tag e **Tem um projeto aberto**. Organizações: setor, especialidade, tamanho, país, contato mais recente, proprietário, tag e **Tem um projeto aberto**. Projetos: proprietário, quadro, etapa, tag, organização, valor, data prevista de fechamento e **Sem resposta há mais de 10 dias**.

Os filtros selecionados aparecem acima da lista, junto com **Limpar**. Em Projetos, a lista e o quadro usam o mesmo filtro. No celular, os filtros abrem em uma janela deslizante.

O menu de ordenação organiza a lista. Pessoas e Organizações podem ser ordenadas por proximidade, contato mais recente ou mais antigo e nome. Organizações também podem ser ordenadas por tamanho. Projetos podem ser ordenados por atividade mais recente, nome, etapa, **Valor** e **Data de fechamento**. **Baixar CSV**, abaixo do menu de ordenação, salva a aba aberta como uma planilha.

## Campos e tags

Em Campos, na página de uma pessoa, organização ou projeto, clique em um valor para alterá-lo: **Salvar** ou Enter mantém a alteração; **Cancelar** ou Escape descarta; **Remover** apaga o valor.

**Gerenciar campos** (**Adicionar um campo** quando não houver nenhum) adiciona ou remove campos de todos os registros desse tipo. **Novo campo** adiciona um campo de texto, número, data ou com opções de uma lista.

**+ Tag** adiciona uma tag, como VIP ou parceiro; **×** remove a tag. As tags aparecem nas listas. No celular, as tags de uma pessoa aparecem na página dela. **Filtrar** permite encontrar registros por tag.

## Aniversário

O aniversário de uma pessoa aparece em Contato, junto com a origem: contato do Google, aniversário no Google Calendar (a rotina de aniversários salva a data para contatos próximos), importação do Facebook, suas anotações ou você. **Editar** permite adicionar ou corrigir a data: mês e dia, e o ano se você souber. Nesse caso, a idade também aparece.

A data que você informa tem prioridade sobre todas as outras fontes e permanece salva. **Remover** apaga a data; ela não volta por meio de um contato ou importação.

Se ainda não houver uma data, **Adicionar aniversário**, em Campos, permite adicioná-la. A rotina de aniversários usa a mesma data que aparece na página. O aniversário é pessoal: nunca é compartilhado com sua equipe, mesmo em um registro compartilhado.

## Importar uma planilha

**Importar CSV…**, no menu de ordenação de Pessoas, Organizações ou Projetos, adiciona uma planilha salva como CSV.

1. Confira as colunas. Sua Machine tenta identificar cada uma pelos cabeçalhos e pelo conteúdo. Você pode alterar qualquer identificação. Quando seu modelo puder ser executado, ele também verifica as colunas e explica brevemente quando não tem certeza. Ele vê apenas os cabeçalhos, alguns valores por coluna e as células que as regras não conseguiram ler.
2. Confira as correções. **Revisar** mostra cada alteração, com o antes e o depois: espaços extras, nomes em maiúsculas, números de telefone no formato internacional, erros de digitação em e-mails (gmial.com), sites substituídos pelo domínio, datas e valores em qualquer formato ("€12k" equivale a 12000), várias tags em uma célula, etapas escritas de outro jeito e linhas duplicadas. Desmarque um tipo de correção ou uma linha para mantê-la como está.
3. Confira a prévia. Cada linha é identificada como nova, correspondente a um registro já existente no seu Graph ou ignorada, com o motivo. Uma pessoa é identificada pelo e-mail (ou pelo nome e pela organização, se não houver e-mail); uma organização, pelo site ou nome; um projeto, pelo nome.
4. **Importar** adiciona os registros novos e preenche os correspondentes. Células vazias não alteram nada.

**Desfazer**, logo após a importação, ou **Desfazer última importação**, no menu de ordenação, reverte a importação mais recente, desde que os registros não tenham sido alterados desde então. Se isso substituir uma correção feita depois, a Machine explica o motivo. O arquivo fica na sua Machine.

## Proprietário

Em um Fleet de Trabalho, cada pessoa, organização e projeto tem um proprietário. Você encontra **Proprietário** em Com você, na página do registro. O proprietário é você, a menos que escolha alguém do seu Fleet de Trabalho. **Proprietário**, em Filtrar, mostra apenas os registros seus. Cada alteração aparece na linha do tempo do registro.

## Equipe

**Equipe**, ao lado de Minha, mostra o que as pessoas da sua equipe compartilharam, com as mesmas abas e o mesmo menu de ordenação. **Filtrar** permite restringir os resultados por quem compartilhou, por organização (em Pessoas) ou por estado (em Projetos). O que você adicionar nessa seção é seu.

O trabalho com clientes é compartilhado com as Machines das pessoas da sua equipe, incluindo o proprietário, os campos e as tags. O que elas adicionarem também aparece na sua Machine. Cada conversa mostra **Equipe** ou **Só você**. Saiba mais em [Graph da equipe](team-graph.md).

Na **Linha do tempo** de um registro, **Equipe** adiciona as mensagens compartilhadas às suas próprias mensagens. Quando várias Machines têm a mesma mensagem, a linha do tempo e os filtros contam essa mensagem uma única vez. Passe o cursor ou toque na lista abreviada de pessoas **via** para ver quem compartilhou a mensagem.

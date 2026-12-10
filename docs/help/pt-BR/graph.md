---
title: O Graph
area: graph
summary: As pessoas, organizações e projetos das suas mensagens, sempre atualizados automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07715408eb296907
---
Sua Machine cria um mapa das pessoas com quem você se relaciona e do que está acontecendo, a partir das suas mensagens, reuniões e decisões. Não precisa configurar nada, e tudo fica na sua Machine.

- [Pessoas](people.md): todas as pessoas com quem você mantém contato, com um resumo e uma linha do tempo de cada uma.
- [Organizações](organizations.md): as empresas onde elas trabalham, com as respectivas pessoas e projetos.
- [Projetos](projects.md): o que está acontecendo, em quadros com etapas, como negócios em um CRM.

Suas próprias alterações aparecem na hora. Novas pessoas, novas mensagens nas linhas do tempo e detalhes consultados aparecem em até 30 minutos.

## Volte para onde estava

No computador, uma página aberta a partir de outro lugar, como um nome em uma conversa da Caixa de entrada, tem **‹ Caixa de entrada** (ou **‹ Tarefas**, **‹ Calendário**) no canto superior esquerdo. Ela leva você de volta ao mesmo lugar: com o mesmo filtro, a conversa ainda aberta e a lista do ponto em que você parou. Os botões Voltar do navegador e do mouse fazem o mesmo.

Uma página aberta pelo próprio Graph mostra o caminho do Graph. No celular, use **‹ Pessoas** ou o botão Voltar do celular.

## Atualizado hoje

Uma linha discreta no início de cada lista mostra o que sua Machine atualizou hoje, como **4 pessoas atualizadas hoje**. Toque nela para ver quem e o que mudou. Ao tocar em um nome, a página dessa pessoa abre com **Mudanças recentes** aberto. Um ponto pequeno marca cada linha e cartão do quadro que mudou hoje. A contagem inclui apenas as alterações feitas pela sua Machine, desde a meia-noite.

## Filtrar e ordenar

**Filtrar**, ao lado das abas, restringe a lista. Cada lista tem seus próprios filtros. Pessoas: proximidade, último contato, organização, proprietário, tag e **Tem um projeto aberto**. Organizações: setor, especialidade, porte, país, último contato, proprietário, tag e **Tem um projeto aberto**. Projetos: proprietário, quadro, etapa, tag, organização, valor, data prevista de fechamento e **Sem resposta há mais de 10 dias**.

Os filtros escolhidos aparecem acima da lista, junto de **Limpar**. Em Projetos, a lista e o quadro compartilham o mesmo filtro. No celular, os filtros abrem em uma tela.

O menu de ordenação organiza a lista. Pessoas e Organizações podem ser ordenadas por proximidade, contato mais recente ou mais antigo e nome. Organizações também podem ser ordenadas por porte. Projetos podem ser ordenados por atividade mais recente, nome, etapa, **Valor** e **Data de fechamento**. **Baixar CSV**, abaixo do menu de ordenação, salva a aba aberta como planilha.

## Campos e tags

Em Campos, em uma pessoa, organização ou projeto, clique em um valor para alterá-lo: **Salvar** ou Enter confirma, **Cancelar** ou Escape cancela, e **Remover** apaga o valor.

**Gerenciar campos** (ou **Adicionar um campo** quando não há nenhum) adiciona ou remove campos de todos os registros desse tipo. **Novo campo** adiciona um campo de texto, número, data ou escolha em uma lista.

**+ Tag** adiciona uma tag, como VIP ou parceiro. **×** remove a tag. As tags aparecem nas listas. No celular, as tags de uma pessoa aparecem na página dela. **Filtrar** permite encontrar registros pelas tags.

## Aniversário

O aniversário de uma pessoa aparece em Contato, junto da origem da informação: contato do Google, aniversário no Google Calendar (a rotina de Aniversários salva a data para contatos próximos), importação do Facebook, suas anotações ou você. **Editar** permite definir ou corrigir o aniversário: mês e dia, e o ano, se você souber. Nesse caso, a idade também aparece.

A informação que você inserir tem prioridade sobre todas as fontes e permanece salva. **Remover** apaga o aniversário. Ele não volta a aparecer por meio de um contato ou de uma importação.

Se a pessoa não tiver aniversário, **Adicionar aniversário**, em Campos, permite incluí-lo. A rotina de Aniversários lê a mesma data que aparece na página. O aniversário é uma informação pessoal: nunca é compartilhado com a equipe, mesmo em um registro compartilhado.

## Importar uma planilha

**Importar CSV…**, abaixo do menu de ordenação em Pessoas, Organizações ou Projetos, adiciona uma planilha salva como CSV.

1. Confira as colunas. Sua Machine tenta identificar cada uma pelos cabeçalhos e pelo conteúdo. Você pode alterar qualquer identificação. Quando o modelo pode ser executado, ele também confere as colunas e explica brevemente quando não tem certeza. Ele só vê os cabeçalhos, alguns valores de cada coluna e as células que as regras não conseguiram ler.
2. Confira as correções. **Revisar** mostra cada uma com o antes e o depois: espaços extras, nomes em letras maiúsculas, números de telefone no formato internacional, erros de digitação em e-mails (gmial.com), sites convertidos para o domínio, datas e valores em qualquer formato ("€12k" equivale a 12000), várias tags em uma célula, uma etapa escrita de outro jeito e linhas duplicadas. Desmarque um tipo ou uma linha para mantê-los como estão.
3. Confira a prévia. Cada linha aparece como nova, correspondente a um registro existente no Graph ou ignorada, com o motivo. Uma pessoa corresponde pelo e-mail (ou, se não houver, pelo nome e pela organização); uma organização, pelo site ou nome; um projeto, pelo nome.
4. **Importar** adiciona os novos registros e preenche os correspondentes. Uma célula vazia não altera nada.

Use **Desfazer** logo após a importação ou **Desfazer última importação**, abaixo do menu de ordenação, para reverter a última importação, desde que os registros não tenham sido alterados desde então. Se a reversão substituir uma correção feita depois, a Machine explica o motivo. O arquivo permanece na sua Machine.

## Proprietário

Em um Fleet de Trabalho, cada pessoa, organização e projeto tem um proprietário: **Proprietário**, em Com você, na página do registro. O proprietário é você, a menos que escolha alguém do seu Fleet de Trabalho. **Proprietário** em Filtrar mostra apenas os seus registros. Cada alteração aparece na linha do tempo.

## Equipe

**Equipe**, ao lado de Minhas, mostra o que seus colegas de equipe compartilham, com as mesmas abas e o mesmo menu de ordenação. **Filtrar** restringe os resultados por quem compartilhou, por organização (Pessoas) ou por estado (Projetos). O que você adiciona ali é seu.

O trabalho com clientes é compartilhado com as Machines dos seus colegas de equipe, junto com o proprietário, os campos e as tags. O que eles compartilham também aparece na sua. Cada conversa mostra **Equipe** ou **Só você**. Veja [Graph da equipe](team-graph.md).

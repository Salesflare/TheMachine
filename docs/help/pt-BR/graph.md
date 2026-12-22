---
title: O Graph
area: graph
summary: As pessoas, organizações e projetos das suas mensagens, sempre atualizados automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: bb3d6a1e45eff3a8
---
Sua Machine cria um mapa das pessoas com quem você se relaciona e do que está acontecendo, com base nas suas mensagens, reuniões e decisões. Não é preciso configurar nada, e tudo fica na sua Machine.

- [Pessoas](people.md): todas as pessoas com quem você está em contato, com um resumo e uma linha do tempo para cada uma.
- [Organizações](organizations.md): as empresas onde elas trabalham, com as pessoas e os projetos de cada empresa.
- [Projetos](projects.md): o que está acontecendo, em quadros com etapas, como negócios em um CRM.

Suas próprias alterações aparecem na hora. Novas pessoas, novas mensagens nas linhas do tempo e detalhes pesquisados aparecem em até 30 minutos.

## Volte para onde estava

A página de uma pessoa, organização, projeto ou promessa tem um link para voltar, tanto no computador quanto no celular. Ele leva à aba de onde você abriu a página, como **Caixa de entrada**, **Tarefas** ou **Calendário**, ou à lista correspondente, como **‹ Pessoas**.

**‹ Caixa de entrada** leva você de volta ao mesmo filtro, à conversa aberta e ao mesmo ponto da lista. O botão Voltar do navegador faz o mesmo.

## Buscar

O campo de busca em Pessoas, Organizações ou Projetos pesquisa todo o seu Graph. Os resultados da página aparecem primeiro; os demais ficam em **Em outras partes do seu Graph**.

Ou descreva, no seu idioma, quem ou o que você está procurando: *fundadores de empresas de software na Bélgica com quem não falo desde o verão*. Se não encontrar nada com esse nome, pressione Enter ou **Filtrar pessoas por “…”**, e sua Machine configura os filtros para você. Eles aparecem acima da lista, como qualquer filtro, para você conferir o que ela entendeu.

Se não for possível filtrar pelo que você descreveu ou não houver resultados no seu Graph, sua Machine avisa em uma linha e aplica os outros filtros. Uma nova descrição substitui os filtros que você já tinha. Em **Equipe**, sem um modelo, o campo só faz buscas.

Seu modelo recebe a frase e os valores dos filtros, como setores, tags e quadros. Ele nunca recebe as pessoas, organizações ou projetos da lista.

## Atualizado hoje

Uma linha discreta no alto de cada lista mostra o que sua Machine atualizou hoje, como **Atualizou 4 pessoas hoje**. Toque nela para ver quem e o que mudou. O nome abre a página da pessoa com **Mudanças recentes** abertas. Um pequeno ponto marca cada linha e bloco do quadro que sua Machine alterou hoje. A contagem inclui apenas as alterações feitas pela sua Machine desde a meia-noite.

## Filtrar e ordenar

**Filtrar**, ao lado das abas, reduz os resultados da lista. Cada lista tem seus próprios filtros.

- Pessoas: cargo, o que essa pessoa é para você, organização, setor, país, cidade, proximidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Organizações: setor, especialidade, o que essa organização é para você, porte, país, cidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Projetos: proprietário, quadro, etapa, tag, organização, valor, data de fechamento prevista e **Sem resposta há mais de 10 dias**.

**Cargo**, **O que essa pessoa é para você** e **Cidade** aceitam várias palavras separadas por vírgulas, como *fundador, CEO*. O setor de uma pessoa é o da organização onde ela trabalha. O mesmo vale para o país e a cidade, quando essas informações não são conhecidas sobre a pessoa. **Em contato desde** e **Sem contato desde** aceitam uma data.

Os filtros escolhidos aparecem acima da lista. Toque em um para alterá-lo, em **×** para removê-lo ou em **Limpar** para remover todos. Em Projetos, a lista e o quadro compartilham o mesmo filtro. No celular, os filtros abrem em uma folha.

O menu de ordenação organiza a lista. Pessoas e Organizações podem ser ordenadas por proximidade, contato mais recente ou mais antigo e nome. Organizações também podem ser ordenadas por porte. Projetos podem ser ordenados por atividade mais recente, nome, etapa, **Valor** e **Data de fechamento**. **Baixar CSV**, abaixo do menu de ordenação, salva a aba aberta como uma planilha.

## Campos e tags

Em Campos, na página de uma pessoa, organização ou projeto, clique em um valor para alterá-lo. **Salvar** ou Enter confirma a alteração; **Cancelar** ou Escape descarta; **Remover** apaga o valor.

**Gerenciar campos** (**Adicionar um campo** quando ainda não houver campos) adiciona ou remove campos de todos os registros daquele tipo. **Novo campo** adiciona um campo de texto, número, data ou seleção de uma lista.

**+ Tag** adiciona uma tag, como VIP ou parceiro. **×** remove a tag. As tags aparecem nas listas. No celular, as tags de uma pessoa aparecem na página dela. **Filtrar** permite encontrá-las.

## Aniversário

O aniversário de uma pessoa aparece em Contato, junto com a origem da informação: contato do Google, aniversário no Google Calendar (a rotina de aniversários salva a data para contatos próximos), importação do Facebook, suas anotações ou você. **Editar** permite definir ou corrigir a data: mês e dia e, se souber, o ano. Nesse caso, a idade também aparece.

A data que você informar tem prioridade sobre todas as outras fontes e é mantida. **Remover** apaga a data. Ela não volta a aparecer a partir de um contato ou de uma importação.

Se não houver uma data, **Adicionar aniversário**, em Campos, permite incluí-la. A rotina de aniversários usa a mesma data que aparece na página. O aniversário é uma informação pessoal: nunca é compartilhado com sua equipe, mesmo em um registro compartilhado.

## Importar uma planilha

**Importar CSV…**, no menu de ordenação de Pessoas, Organizações ou Projetos, adiciona uma planilha salva como CSV.

1. Confira as colunas. Sua Machine tenta identificá-las pelos cabeçalhos e pelo conteúdo. Você pode alterar qualquer identificação. Quando seu modelo estiver disponível, ele também confere as colunas e explica brevemente quando não tiver certeza. Ele só vê os cabeçalhos, alguns valores de cada coluna e as células que as regras não conseguiram ler.
2. Confira as correções. **Revisar** mostra os valores originais e os corrigidos: espaços extras, nomes em letras maiúsculas, números de telefone no formato internacional, erros de digitação em e-mails (gmial.com), sites convertidos para o domínio, datas e valores em qualquer formato ("€12k" corresponde a 12000), várias tags em uma célula, etapas com grafia diferente e linhas duplicadas. Desmarque um tipo de correção ou uma linha para mantê-la como está.
3. Confira a prévia. Cada linha será adicionada, corresponde a algo que já está no seu Graph ou será ignorada, com o motivo. Uma pessoa corresponde a um registro pelo e-mail (ou, se não houver, pelo nome e pela organização); uma organização, pelo site ou pelo nome; um projeto, pelo nome.
4. **Importar** adiciona os novos registros e preenche os correspondentes. Uma célula vazia não altera nada.

**Desfazer** logo após a importação, ou **Desfazer última importação** no menu de ordenação, reverte a última importação, desde que esses registros não tenham mudado. Se isso substituir uma correção feita depois, sua Machine explica o motivo. O arquivo permanece na sua Machine.

## Proprietário

Em um Fleet de Trabalho, cada pessoa, organização e projeto tem um proprietário: **Proprietário**, em Com você, na página do registro. O proprietário é você, a menos que escolha alguém do seu Fleet de Trabalho. **Proprietário** em Filtrar mostra apenas os registros seus. Cada alteração aparece na linha do tempo.

## Equipe

**Equipe**, ao lado de Minha, mostra o que seus colegas compartilham, com as mesmas abas e o mesmo menu de ordenação. **Filtrar** reduz os resultados por quem compartilhou, por organização (Pessoas) ou por situação (Projetos). O que você adicionar nessa área será seu.

O trabalho com clientes é compartilhado com as Machines dos seus colegas, junto com o proprietário, os campos e as tags. O conteúdo deles também aparece na sua Machine. Cada conversa mostra **Equipe** ou **Só você**. Consulte [Graph da equipe](team-graph.md).

Em **Linha do tempo** de um registro, **Equipe** adiciona as mensagens compartilhadas às suas. Quando várias Machines têm a mesma mensagem, ela aparece uma vez na linha do tempo e nos filtros. Passe o cursor ou toque na lista **via** abreviada para ver quem compartilhou.

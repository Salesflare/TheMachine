---
title: O Graph
area: graph
summary: Pessoas, organizações e projetos das suas mensagens, sempre atualizados automaticamente.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: d6cc83122e111b92
---
Sua Machine cria um mapa das pessoas com quem você se relaciona e do que está acontecendo, com base nas suas mensagens, reuniões e decisões. Não é preciso configurar nada, e tudo fica na sua Machine.

- [Pessoas](people.md): todas as pessoas com quem você mantém contato, com um resumo e uma linha do tempo de cada uma.
- [Organizações](organizations.md): as empresas onde elas trabalham, com as pessoas e os projetos de cada uma.
- [Projetos](projects.md): o que está acontecendo, organizado em quadros com etapas, como negócios em um CRM.

As alterações que você faz aparecem na hora. Novas pessoas, novas mensagens nas linhas do tempo e detalhes pesquisados aparecem em até 30 minutos.

## Voltar para onde você estava

A página de uma pessoa, organização, projeto ou promessa tem um único link para voltar, tanto no computador quanto no celular. Ele leva à aba de onde você abriu a página, como **Caixa de entrada**, **Tarefas** ou **Calendário**, ou à lista correspondente, como **‹ Pessoas**.

**‹ Caixa de entrada** leva você de volta ao mesmo filtro, à conversa aberta e ao mesmo ponto da lista. O botão Voltar do navegador faz o mesmo.

## Buscar

O campo de busca em Pessoas, Organizações ou Projetos pesquisa todo o seu Graph. Os resultados da página aparecem primeiro, e os demais ficam em **Em outras partes do seu Graph**.

Ou descreva quem ou o que você está procurando, no seu idioma: *fundadores de empresas de software na Bélgica com quem não falo desde o verão*. Se nada corresponder à busca, pressione Enter ou **Filtrar pessoas por “…”**, e sua Machine configura os filtros para você. Eles aparecem acima da lista como qualquer outro filtro, para você ver o que ela entendeu.

Se não for possível filtrar pelo que você descreveu, ou se nada no seu Graph corresponder, sua Machine informa isso em uma linha e aplica os outros filtros. Uma nova descrição substitui os filtros que você já tinha. Em **Equipe**, sem um modelo, o campo serve apenas para buscar.

Seu modelo recebe a frase e os valores dos filtros que você tem, como setores, tags e quadros. Ele nunca recebe as pessoas, organizações ou projetos da lista.

## Atualizado hoje

Uma linha discreta no alto de cada lista informa o que sua Machine atualizou hoje, como **4 pessoas atualizadas hoje**. Toque nela para ver quem e o que mudou. Ao tocar em um nome, você abre a página da pessoa com **Mudanças recentes** abertas. Um pequeno ponto marca cada linha e cartão de quadro que sua Machine alterou hoje. A contagem inclui apenas as alterações feitas pela sua Machine desde a meia-noite.

## Filtrar e ordenar

**Filtrar**, ao lado das abas, reduz a lista. Cada lista tem seus próprios filtros.

- Pessoas: cargo, o que essa pessoa é para você, organização, setor, país, cidade, proximidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Organizações: setor, especialidade, o que essa pessoa é para você, tamanho, país, cidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Projetos: proprietário, quadro, etapa, tag, organização, valor, data prevista de fechamento e **Sem resposta há mais de 10 dias**.

**Cargo**, **O que essa pessoa é para você** e **Cidade** aceitam várias palavras separadas por vírgulas, como *fundador, CEO*. O setor de uma pessoa é o da organização onde ela trabalha. O mesmo vale para o país e a cidade quando não sabemos os dados da própria pessoa. **Em contato desde** e **Sem contato desde** aceitam uma data.

Os filtros escolhidos aparecem acima da lista. Toque em um para alterá-lo, em **×** para removê-lo ou em **Limpar** para limpar todos. Em Projetos, a lista e o quadro usam o mesmo filtro. No celular, os filtros abrem em uma janela deslizante.

O menu de ordenação organiza a lista. Pessoas e Organizações podem ser ordenadas por proximidade, contato mais recente ou mais antigo e nome. Organizações também podem ser ordenadas por tamanho. Projetos podem ser ordenados por atividade mais recente, nome, etapa, **Valor** e **Data de fechamento**. **Baixar CSV**, abaixo do menu de ordenação, salva a aba aberta como uma planilha.

## Campos e tags

Em Campos, na página de uma pessoa, organização ou projeto, clique em um valor para alterá-lo: **Salvar** ou Enter confirma, **Cancelar** ou Escape descarta, e **Remover** apaga o valor.

**Gerenciar campos** (ou **Adicionar um campo** quando ainda não há nenhum) adiciona ou remove campos de todos os registros daquele tipo. **Novo campo** adiciona um campo de texto, número, data ou escolha em uma lista.

**+ Tag** adiciona uma tag, como VIP ou parceiro. **×** remove a tag. As tags aparecem nas listas. No celular, as tags de uma pessoa aparecem na página dela. **Filtrar** permite encontrá-las.

## Aniversário

O aniversário de uma pessoa aparece em Contato, junto da origem: contato do Google, aniversário no Google Calendar (a rotina de aniversários salva a data para contatos próximos), importação do Facebook, suas anotações ou você. **Editar** permite definir ou corrigir o aniversário: informe o mês e o dia e, se souber, o ano. Nesse caso, a idade também aparece.

A data informada por você tem prioridade sobre todas as outras fontes e não é removida. **Remover** apaga a data. Ela não volta a ser adicionada por um contato ou uma importação.

Se não houver um aniversário, **Adicionar aniversário**, em Campos, permite adicioná-lo. A rotina de aniversários usa a mesma data que aparece na página. O aniversário é pessoal: nunca é compartilhado com sua equipe, mesmo em um registro compartilhado.

## Importar uma planilha

**Importar CSV…**, no menu de ordenação de Pessoas, Organizações ou Projetos, adiciona uma planilha salva como CSV.

1. Confira as colunas. Sua Machine tenta identificá-las pelos cabeçalhos e pelo conteúdo. Você pode alterar qualquer uma delas. Quando o modelo está disponível, ele também verifica as colunas e dá uma breve explicação quando não tem certeza. Ele só vê os cabeçalhos, alguns valores de cada coluna e as células que as regras não conseguiram ler.
2. Confira as correções. **Revisar** mostra cada valor original e o corrigido: espaços extras, nomes em maiúsculas, números de telefone no formato internacional, erros de digitação em e-mails (gmial.com), sites convertidos para o domínio, datas e valores em qualquer formato ("€12k" vira 12000), várias tags em uma célula, nomes de etapas escritos de formas diferentes e linhas duplicadas. Desmarque um tipo de correção ou uma linha para mantê-los como estão.
3. Confira a prévia. Cada linha é identificada como nova, correspondente a um registro do seu Graph ou ignorada, com o motivo. Uma pessoa corresponde pelo e-mail ou, se não houver, pelo nome e pela organização. Uma organização corresponde pelo site ou pelo nome. Um projeto corresponde pelo nome.
4. **Importar** adiciona os novos registros e preenche os que correspondem a registros existentes. Uma célula vazia não altera nada.

**Desfazer**, logo após a importação, ou **Desfazer última importação**, no menu de ordenação, reverte a última importação se esses registros não tiverem mudado desde então. Se isso substituir uma correção feita depois, sua Machine explica o motivo. O arquivo permanece na sua Machine.

## Proprietário

Em um Fleet de Trabalho, cada pessoa, organização e projeto tem um proprietário. Você encontra **Proprietário** em Com você, na página do registro. O proprietário é você, a menos que escolha alguém do seu Fleet de Trabalho. **Proprietário** em Filtrar mostra apenas os registros que pertencem a você. Cada alteração aparece na linha do tempo.

## Equipe

**Equipe**, ao lado de Minha, mostra o que seus colegas compartilham, com as mesmas abas e o mesmo menu de ordenação. **Filtrar** permite limitar os resultados por quem compartilhou, por organização (em Pessoas) ou por estado (em Projetos). O que você adiciona ali pertence a você.

O trabalho com clientes é compartilhado com as Machines dos seus colegas, incluindo proprietário, campos e tags. O que eles compartilham aparece na sua Machine. Cada conversa mostra **Equipe** ou **Só você**. Consulte [Graph da equipe](team-graph.md).

Na **Linha do tempo** de um registro, **Equipe** adiciona as mensagens compartilhadas às suas próprias mensagens. Quando várias Machines têm a mesma mensagem, a linha do tempo e os filtros contam essa mensagem uma só vez. Passe o cursor ou toque na lista abreviada de **por** para ver quem compartilhou a mensagem.

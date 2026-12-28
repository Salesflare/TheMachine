---
title: O Graph
area: graph
summary: As pessoas, organizações e projetos das suas mensagens, sempre atualizados automaticamente.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 20f15968a3d7574b
---
Sua Machine cria um mapa de com quem você se relaciona e do que está acontecendo, com base nas suas mensagens, reuniões e decisões. Não precisa configurar nada, e tudo fica na sua Machine.

- [Pessoas](people.md): todas as pessoas com quem você mantém contato, com um resumo e uma linha do tempo para cada uma.
- [Organizações](organizations.md): as empresas onde elas trabalham, com as pessoas e os projetos de cada uma.
- [Projetos](projects.md): o que está acontecendo, em quadros com etapas, como negócios em um CRM.

Suas próprias alterações aparecem na hora. Novas pessoas, novas mensagens nas linhas do tempo e detalhes pesquisados aparecem em até 30 minutos.

## Voltar para onde você estava

A página de uma pessoa, organização, projeto ou promessa tem um link para voltar, tanto no computador quanto no celular. Ele leva à aba de onde você abriu a página, como **Caixa de entrada**, **Tarefas** ou **Calendário**, ou à lista correspondente, como **‹ Pessoas**.

**‹ Caixa de entrada** leva você de volta ao mesmo filtro, à conversa aberta e ao mesmo ponto da lista. O botão Voltar do navegador faz o mesmo.

## Buscar

O campo de busca em Pessoas, Organizações ou Projetos pesquisa todo o seu Graph. Os resultados da página aparecem primeiro; os demais ficam em **Em outras partes do seu Graph**.

Você também pode descrever quem ou o que está procurando no seu idioma: *fundadores de software na Bélgica com quem não falo desde o verão*. Se nada tiver esse nome, pressione Enter ou **Filtrar pessoas por “…”**, e sua Machine configura os filtros para você. Eles aparecem acima da lista, como qualquer outro filtro, para você ver o que ela entendeu.

Se não for possível filtrar pelo que você escreveu, ou se não houver correspondências no seu Graph, sua Machine avisa em uma linha e aplica o restante. Uma nova descrição substitui os filtros anteriores. Em **Equipe**, e sem um modelo, o campo serve apenas para buscar.

Seu modelo recebe a frase e os valores dos filtros que você definiu, como setores, tags e quadros. Ele nunca recebe as pessoas, organizações ou projetos da lista.

## Atualizado hoje

Uma linha discreta no início de cada lista informa o que sua Machine atualizou hoje, como **4 pessoas atualizadas hoje**. Toque nela para ver o que mudou e para quem. Ao abrir um nome, você acessa a página da pessoa com **Mudanças recentes** aberto. Um ponto pequeno marca cada linha e cartão de quadro alterado hoje. A contagem inclui apenas as alterações feitas pela sua Machine desde a meia-noite.

## Filtrar e ordenar

**Filtrar**, ao lado das abas, reduz os resultados da lista. Cada lista tem seus próprios filtros.

- Pessoas: cargo, o que essa pessoa é para você, organização, setor, país, cidade, proximidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Organizações: setor, especialidade, o que a organização é para você, porte, país, cidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Projetos: proprietário, quadro, etapa, tag, organização, valor, data de fechamento prevista e **Sem resposta há mais de 10 dias**.

**Cargo**, **O que essa pessoa é para você** e **Cidade** aceitam várias palavras separadas por vírgulas, como *fundador, CEO*. O setor de uma pessoa é o mesmo da organização onde ela trabalha. O país e a cidade também são os da organização, se os dados da pessoa não forem conhecidos. **Em contato desde** e **Sem contato desde** aceitam uma data.

Os filtros escolhidos aparecem acima da lista. Toque em um deles para alterá-lo, em **×** para removê-lo ou em **Limpar** para remover todos. Em Projetos, a lista e o quadro compartilham o mesmo filtro. No celular, os filtros abrem em uma janela deslizante.

O menu de ordenação organiza a lista. Pessoas e Organizações podem ser ordenadas por proximidade, contato mais recente ou mais antigo e nome. Organizações também podem ser ordenadas por porte. Projetos podem ser ordenados por atividade mais recente, nome, etapa, **Valor** e **Data de fechamento**. **Baixar CSV**, no menu de ordenação, salva a aba aberta como uma planilha.

## Campos e tags

Em Campos, na página de uma pessoa, organização ou projeto, clique em um valor para alterá-lo. **Salvar** ou Enter confirma a alteração; **Cancelar** ou Escape descarta; **Remover** apaga o valor.

**Gerenciar campos** (**Adicionar um campo**, quando ainda não houver nenhum) adiciona ou remove campos de todos os registros daquele tipo. **Novo campo** adiciona um campo de texto, número, data ou escolha em uma lista.

**+ Tag** adiciona uma tag, como VIP ou parceiro; **×** remove. As tags aparecem nas listas. No celular, as tags de uma pessoa aparecem na página dela. **Filtrar** permite encontrar tags.

## Aniversário

O aniversário de uma pessoa aparece em Contato, junto com a origem: contato do Google, aniversário no Google Agenda (a rotina de Aniversários salva essa informação para contatos próximos), importação do Facebook, suas anotações ou você. **Editar** permite definir ou corrigir a data: mês e dia, e o ano, se você souber. Nesse caso, a idade também aparece.

A data que você informa tem prioridade sobre todas as fontes e é mantida. **Remover** apaga a data. Ela não volta a aparecer a partir de um contato ou de uma importação.

Quando duas fontes indicam dias diferentes, as duas datas podem aparecer com suas respectivas origens. Toque na data certa. Se não houver nenhuma, **Adicionar aniversário**, em Campos, permite incluir uma. A rotina de Aniversários lê a mesma data que aparece na página. O aniversário é pessoal e nunca é compartilhado com a equipe, mesmo em um registro compartilhado.

## Importar uma planilha

**Importar CSV…**, no menu de ordenação de Pessoas, Organizações ou Projetos, adiciona uma planilha salva como CSV.

1. Confira as colunas. Sua Machine tenta identificar cada uma pelos cabeçalhos e pelo conteúdo. Você pode alterar qualquer identificação. Quando o modelo estiver disponível, ele também verifica as colunas e explica brevemente quando não tiver certeza. Ele vê apenas os cabeçalhos, alguns valores por coluna e as células que as regras não conseguiram ler.
2. Confira as correções. **Revisar** mostra o antes e o depois: espaços extras, nomes em maiúsculas, números de telefone no formato internacional, erros em e-mails (gmial.com), sites no formato de domínio, datas e valores em qualquer formato ("€12k" equivale a 12000), várias tags na mesma célula, uma etapa escrita de outra forma e linhas duplicadas. Desmarque um tipo de correção ou uma linha para mantê-la como está.
3. Confira a prévia. Cada linha será adicionada, corresponde a um registro existente no seu Graph ou será ignorada, com uma explicação. Uma pessoa corresponde pelo e-mail (ou, se não houver, pelo nome e pela organização); uma organização, pelo site ou pelo nome; um projeto, pelo nome.
4. **Importar** adiciona os novos registros e preenche os que correspondem aos existentes. Células vazias não alteram nada.

**Desfazer**, logo após a importação, ou **Desfazer última importação**, no menu de ordenação, desfaz a importação mais recente, desde que os registros não tenham sido alterados desde então. Se isso substituir uma correção posterior, sua Machine explica o motivo. O arquivo fica na sua Machine.

## Proprietário

Em um Fleet de Trabalho, cada pessoa, organização e projeto tem um proprietário: **Proprietário**, em Com você, na página do registro. O proprietário é você, a menos que escolha alguém do seu Fleet de Trabalho. **Proprietário**, em Filtrar, mostra apenas os seus registros. Cada alteração aparece na linha do tempo.

## Equipe

**Equipe**, ao lado de Meus, mostra o que seus colegas compartilham, com as mesmas abas e o mesmo menu de ordenação. **Filtrar** reduz a lista por quem compartilhou, por organização (Pessoas) ou por status (Projetos). O que você adicionar aqui será seu.

O trabalho com clientes é compartilhado com as Machines dos seus colegas, junto com o proprietário, os campos e as tags. O que eles compartilham aparece na sua Machine. Cada conversa indica **Equipe** ou **Só você**. Consulte [Graph da equipe](team-graph.md).

Em **Linha do tempo**, no registro, **Equipe** mostra as mensagens compartilhadas junto com as suas. Quando várias Machines têm a mesma mensagem, a linha do tempo e os filtros contam apenas uma ocorrência. Passe o cursor ou toque na lista abreviada de **via** para ver quem compartilhou.

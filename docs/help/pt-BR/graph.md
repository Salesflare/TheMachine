---
title: O Graph
area: graph
summary: As pessoas, organizações e projetos das suas mensagens, sempre atualizados automaticamente.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 7ff4a3b1ce8b34b2
---
Sua Machine cria um mapa das pessoas com quem você se relaciona e do que está acontecendo, com base nas suas mensagens, reuniões e decisões. Não precisa configurar nada, e tudo fica na sua Machine.

- [Pessoas](people.md): todas as pessoas com quem você está em contato, com um resumo e uma linha do tempo de cada uma.
- [Organizações](organizations.md): as empresas onde elas trabalham, com as pessoas e os projetos de cada uma.
- [Projetos](projects.md): o que está acontecendo, em quadros com etapas, como negócios em um CRM.

Suas próprias alterações aparecem na hora. Novas pessoas, novas mensagens nas linhas do tempo e detalhes pesquisados aparecem em até 30 minutos.

## Voltar para onde você estava

A página de uma pessoa, organização, projeto ou promessa tem um link para voltar, tanto no computador quanto no celular. Ele leva à aba de onde você abriu a página, como **Caixa de entrada**, **Tarefas** ou **Calendário**, ou à lista correspondente, como **‹ Pessoas**.

**‹ Caixa de entrada** leva você de volta ao mesmo filtro, à conversa aberta e ao mesmo ponto da lista. O botão Voltar do navegador faz o mesmo.

## Buscar

O campo de busca em Pessoas, Organizações ou Projetos pesquisa todo o seu Graph. Os resultados da página aparecem primeiro, e o restante em **Em outras partes do seu Graph**.

Ou descreva quem ou o que você está procurando, no seu idioma: *fundadores de empresas de software na Bélgica com quem não falo desde o verão*. Se nada tiver esse nome, pressione Enter ou **Filtrar pessoas por “…”**, e sua Machine configura os filtros para você. Eles aparecem acima da lista, como qualquer filtro, para você ver o que ela entendeu.

Se não for possível filtrar pelo que você pediu, ou se nada no seu Graph corresponder, sua Machine informa isso em uma linha e aplica o restante. Uma nova descrição substitui os filtros anteriores. Em **Equipe**, sem um modelo, o campo serve apenas para buscar.

Seu modelo recebe a frase e os valores dos filtros que você escolheu, como setores, tags e quadros. Ele nunca recebe as pessoas, organizações ou projetos da lista.

## Atualizado hoje

Uma linha discreta no topo de cada lista informa o que sua Machine atualizou hoje, como **4 pessoas atualizadas hoje**. Toque nela para ver quem e o que mudou. Ao abrir um nome, a página mostra **Mudanças recentes**. Um ponto pequeno marca cada linha ou cartão do quadro alterado hoje. A contagem inclui apenas as alterações feitas pela sua Machine desde a meia-noite.

## Filtrar e ordenar

**Filtrar**, ao lado das abas, restringe a lista. Cada lista tem seus próprios filtros.

- Pessoas: cargo, o que essa pessoa é para você, organização, setor, país, cidade, proximidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Organizações: setor, especialidade, o que essa pessoa é para você, tamanho, país, cidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Projetos: proprietário, quadro, etapa, tag, organização, valor, data prevista de fechamento e **Sem resposta há mais de 10 dias**.

**Cargo**, **O que essa pessoa é para você** e **Cidade** aceitam várias palavras separadas por vírgulas, como *fundador, CEO*. O setor de uma pessoa é o da organização onde trabalha. O mesmo vale para o país e a cidade, quando essas informações não estão disponíveis para a pessoa. **Em contato desde** e **Sem contato desde** aceitam uma data.

Os filtros escolhidos aparecem acima da lista. Toque em um deles para alterar, em **×** para removê-lo ou em **Limpar** para remover todos. Em Projetos, a lista e o quadro usam o mesmo filtro. No celular, os filtros abrem em uma tela sobreposta.

O menu de ordenação organiza a lista. Pessoas e Organizações podem ser ordenadas por proximidade, contato mais recente ou mais antigo e nome. Organizações também podem ser ordenadas por tamanho. Projetos podem ser ordenados por atividade recente, nome, etapa, **Valor** e **Data de fechamento**. **Baixar CSV**, abaixo do menu de ordenação, salva a aba aberta como planilha.

## Campos e tags

Em Campos, na página de uma pessoa, organização ou projeto, clique em um valor para alterá-lo: **Salvar** ou Enter confirma, **Cancelar** ou Escape descarta, e **Remover** apaga o valor.

**Gerenciar campos** (**Adicionar um campo** quando ainda não houver campos) adiciona ou remove campos de todos os registros desse tipo. **Novo campo** adiciona um campo de texto, número, data ou opções de uma lista.

**+ Tag** adiciona uma tag, como VIP ou parceiro. **×** remove a tag. As tags aparecem nas listas. No celular, as tags de uma pessoa aparecem na página dela. **Filtrar** permite encontrar registros pelas tags.

## Aniversário

O aniversário de uma pessoa aparece em Contato, junto com a origem da informação: o contato do Google, um aniversário no Google Calendar (a rotina de aniversários salva a data para contatos próximos), uma importação do Facebook, suas anotações ou você. **Editar** permite definir ou corrigir a data: mês e dia, e o ano, se você souber. Nesse caso, a idade também aparece.

A data informada por você tem prioridade sobre todas as outras fontes e permanece salva. **Remover** apaga a data. Ela não volta a ser adicionada por um contato ou uma importação.

Se ainda não houver uma data, **Adicionar aniversário**, em Campos, permite incluí-la. A rotina de aniversários usa a mesma data que aparece na página. O aniversário é uma informação pessoal: nunca é compartilhado com a equipe, mesmo em um registro compartilhado.

## Importar uma planilha

**Importar CSV…**, no menu de ordenação de Pessoas, Organizações ou Projetos, adiciona uma planilha salva como CSV.

1. Confira as colunas. Sua Machine tenta identificar cada uma pelos cabeçalhos e pelo conteúdo. Você pode alterar qualquer identificação. Quando seu modelo pode ser executado, ele também verifica as colunas e explica brevemente os casos em que não tem certeza. Ele vê apenas os cabeçalhos, alguns valores de cada coluna e as células que as regras não conseguiram ler.
2. Confira as correções. **Revisar** mostra cada alteração antes e depois: espaços extras, nomes em maiúsculas, números de telefone no formato internacional, erros de digitação em e-mails (gmial.com), sites convertidos em domínio, datas e valores em qualquer formato ("€12k" vira 12000), várias tags em uma célula, uma etapa escrita de outra forma e linhas duplicadas. Desmarque um tipo de correção ou uma linha para deixá-la como está.
3. Confira a prévia. Cada linha será adicionada como nova, corresponde a um registro existente no seu Graph ou será ignorada, com o motivo. Uma pessoa corresponde pelo e-mail (ou pelo nome e pela organização, se não houver e-mail); uma organização, pelo site ou pelo nome; um projeto, pelo nome.
4. **Importar** adiciona os novos registros e preenche os existentes. Uma célula vazia não altera nada.

Use **Desfazer** logo após a importação ou **Desfazer última importação**, no menu de ordenação, para reverter a última importação, desde que os registros não tenham sido alterados desde então. Se isso sobrescrever uma correção feita depois, sua Machine explica o motivo. O arquivo permanece na sua Machine.

## Proprietário

Em um Fleet de Trabalho, cada pessoa, organização e projeto tem um proprietário. Você encontra **Proprietário** em Com você, na página do registro. O proprietário é você, a menos que escolha alguém do seu Fleet de Trabalho. **Proprietário**, em Filtrar, mostra apenas os registros seus. Cada alteração aparece na linha do tempo.

## Equipe

**Equipe**, ao lado de Minha, mostra o que as pessoas da sua equipe compartilharam, com as mesmas abas e o mesmo menu de ordenação. **Filtrar** permite restringir a lista por quem compartilhou, por organização (Pessoas) ou por estado (Projetos). O que você adicionar aqui será seu.

O trabalho com clientes é compartilhado com as Machines das pessoas da sua equipe, incluindo o proprietário, os campos e as tags. O que elas compartilham também aparece na sua. Cada conversa mostra **Equipe** ou **Só você**. Veja [Graph da equipe](team-graph.md).

Na **Linha do tempo** de um registro, **Equipe** inclui as mensagens compartilhadas junto com as suas. Quando várias Machines têm a mesma mensagem, a linha do tempo e os filtros contam essa mensagem uma só vez. Passe o cursor ou toque na lista **via**, quando ela estiver abreviada, para ver quem compartilhou a mensagem.

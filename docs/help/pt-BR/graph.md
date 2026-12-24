---
title: O Graph
area: graph
summary: As pessoas, organizações e projetos das suas mensagens, sempre atualizados.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 9477221e7cf2bbb4
---
Sua Machine cria um mapa de quem você contata e do que está acontecendo, com base nas suas mensagens, reuniões e decisões. Não precisa configurar nada, e tudo fica na sua Machine.

- [Pessoas](people.md): todas as pessoas com quem você mantém contato, com um resumo e uma linha do tempo de cada uma.
- [Organizações](organizations.md): as empresas onde elas trabalham, com as pessoas e os projetos de cada uma.
- [Projetos](projects.md): o que está acontecendo, em quadros com etapas, como negócios em um CRM.

As mudanças que você faz aparecem na hora. Novas pessoas, novas mensagens nas linhas do tempo delas e detalhes pesquisados aparecem em até 30 minutos.

## Voltar para onde você estava

A página de uma pessoa, organização, projeto ou promessa tem um único link para voltar, tanto no computador quanto no celular. Ele leva à aba de onde você abriu a página, como **Caixa de entrada**, **Tarefas** ou **Calendário**, ou à lista correspondente, como **‹ Pessoas**.

**‹ Caixa de entrada** leva você de volta ao mesmo filtro, à conversa aberta e ao mesmo ponto da lista. O botão Voltar do navegador faz a mesma coisa.

## Buscar

O campo de busca em Pessoas, Organizações ou Projetos pesquisa em todo o seu Graph. O que aparece na página vem primeiro, e o restante aparece em **Em outras partes do seu Graph**.

Você também pode descrever quem ou o que está procurando, no seu idioma: *fundadores de empresas de software na Bélgica com quem não falo desde o verão*. Se não houver nada com esse nome, pressione Enter ou **Filtrar pessoas por “…”**, e sua Machine configura os filtros para você. Eles aparecem acima da lista, como qualquer outro filtro, para você ver o que ela entendeu.

Se não for possível filtrar pelo que você escreveu, ou se nada no seu Graph corresponder, sua Machine avisa em uma linha e aplica o restante. Uma nova descrição substitui os filtros que você já tinha. Em **Equipe**, e sem um modelo, o campo serve apenas para buscar.

Seu modelo recebe a frase e os valores dos filtros que você selecionou, como setores, tags e quadros. Ele nunca recebe as pessoas, organizações ou projetos da lista.

## Atualizado hoje

Uma linha discreta no topo de cada lista informa o que sua Machine atualizou hoje, como **4 pessoas atualizadas hoje**. Toque nela para ver quem e o que mudou. Ao tocar em um nome, você abre a página da pessoa com **Mudanças recentes** aberto. Um ponto pequeno marca cada linha e bloco do quadro que mudou hoje. A contagem inclui apenas mudanças feitas pela sua Machine desde a meia-noite.

## Filtrar e ordenar

**Filtrar**, ao lado das abas, reduz a lista. Cada lista tem seus próprios filtros.

- Pessoas: cargo, o que essa pessoa é para você, organização, setor, país, cidade, proximidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Organizações: setor, especialidade, o que essa pessoa é para você, tamanho, país, cidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Projetos: proprietário, quadro, etapa, tag, organização, valor, data de fechamento prevista e **Sem resposta há mais de 10 dias**.

**Cargo**, **O que essa pessoa é para você** e **Cidade** aceitam várias palavras separadas por vírgulas, como *fundador, CEO*. O setor de uma pessoa é o da organização dela, assim como o país e a cidade, quando essas informações não são conhecidas sobre a própria pessoa. **Em contato desde** e **Sem contato desde** aceitam uma data.

Os filtros selecionados aparecem acima da lista. Toque em um deles para alterá-lo, em **×** para removê-lo ou em **Limpar** para remover todos. Em Projetos, a lista e o quadro usam o mesmo filtro. No celular, os filtros abrem em uma janela deslizante.

O menu de ordenação organiza a lista. Pessoas e Organizações podem ser ordenadas por proximidade, contato mais recente ou mais antigo e nome. Organizações também podem ser ordenadas por tamanho. Projetos podem ser ordenados por atividade mais recente, nome, etapa, **Valor** e **Data de fechamento**. **Baixar CSV**, abaixo do menu de ordenação, salva a aba aberta como uma planilha.

## Campos e tags

Em Campos, na página de uma pessoa, organização ou projeto, clique em um valor para alterá-lo: **Salvar** ou Enter confirma, **Cancelar** ou Escape sai sem salvar e **Remover** apaga o valor.

**Gerenciar campos** (**Adicionar um campo** quando ainda não houver nenhum) adiciona ou remove campos de todos os registros daquele tipo. **Novo campo** adiciona um campo de texto, número, data ou escolha de uma lista.

**+ Tag** adiciona uma tag, como VIP ou parceiro. **×** remove a tag. As tags aparecem nas listas. No celular, as tags de uma pessoa aparecem na página dela. **Filtrar** permite encontrá-las.

## Aniversário

O aniversário de uma pessoa aparece em Contato, junto com a origem da informação: contato do Google, aniversário no Google Calendar (a rotina de aniversários salva essa data para contatos próximos), importação do Facebook, suas anotações ou você. **Editar** permite definir ou corrigir a data: mês e dia, e o ano, se você souber. Nesse caso, a idade também aparece.

A data que você informa tem prioridade sobre todas as fontes e não é removida. **Remover** apaga a data. Ela não volta a aparecer se estiver em um contato ou em uma importação.

Se ainda não houver uma data, **Adicionar aniversário**, em Campos, permite incluí-la. A rotina de aniversários lê a mesma data que aparece na página. O aniversário é uma informação pessoal: nunca é compartilhado com sua equipe, mesmo em um registro compartilhado.

## Importar uma planilha

**Importar CSV…**, no menu de ordenação de Pessoas, Organizações ou Projetos, adiciona uma planilha salva como CSV.

1. Confira as colunas. Sua Machine tenta identificar cada coluna pelos cabeçalhos e pelo conteúdo. Você pode alterar qualquer uma delas. Quando o modelo estiver disponível, ele também confere as colunas e apresenta uma justificativa curta quando não tem certeza. Ele só vê os cabeçalhos, alguns valores de cada coluna e as células que as regras não conseguiram ler.
2. Confira as correções. **Revisar** mostra cada alteração, antes e depois: espaços extras, nomes em maiúsculas, números de telefone no formato internacional, erros de digitação em e-mails (gmial.com), sites convertidos em domínio, datas e valores em qualquer formato ("€12k" vira 12000), várias tags em uma célula, etapas escritas de outro jeito e linhas duplicadas. Desmarque um tipo de correção ou uma linha para mantê-los como estão.
3. Confira a prévia. Cada linha é nova, corresponde a um registro que já está no seu Graph ou será ignorada, com o motivo. Uma pessoa corresponde por e-mail (ou, se não houver, por nome e organização); uma organização, por site ou nome; um projeto, por nome.
4. **Importar** adiciona os novos registros e preenche os que já existem. Uma célula vazia não altera nada.

Use **Desfazer** logo após a importação ou **Desfazer última importação**, no menu de ordenação, para reverter a última importação, desde que esses registros não tenham mudado. Se a reversão substituir uma correção feita depois, sua Machine explica o motivo. O arquivo permanece na sua Machine.

## Proprietário

Em um Fleet de Trabalho, cada pessoa, organização e projeto tem um proprietário: **Proprietário**, em Com você, na página do registro. O proprietário é você, a menos que escolha alguém do seu Fleet de Trabalho. **Proprietário** em Filtrar mostra apenas os seus registros. Cada alteração aparece na linha do tempo.

## Equipe

**Equipe**, ao lado de Minha, mostra o que seus colegas de equipe compartilham, com as mesmas abas e o mesmo menu de ordenação. **Filtrar** permite restringir por quem compartilhou, por organização (em Pessoas) ou por estado (em Projetos). O que você adicionar ali será seu.

O trabalho com clientes é compartilhado com as Machines dos seus colegas de equipe, junto com o proprietário, os campos e as tags. O que eles compartilham também aparece na sua. Cada conversa mostra **Equipe** ou **Só você**. Saiba mais em [Graph da equipe](team-graph.md).

Na **Linha do tempo** de um registro, **Equipe** adiciona as mensagens compartilhadas às suas. Quando várias Machines têm a mesma mensagem, a linha do tempo e seus filtros contam essa mensagem uma vez só. Passe o cursor ou toque na lista abreviada de **via** para ver quem compartilhou cada mensagem.

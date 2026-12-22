---
title: O Graph
area: graph
summary: As pessoas, organizações e projetos das suas mensagens, sempre atualizados automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, machine/people/crm_import.py, crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 4a4a2a634b015461
---
Sua Machine cria um mapa de com quem você se relaciona e do que está acontecendo, com base nas suas mensagens, reuniões e decisões. Não é preciso configurar nada, e tudo fica na sua Machine.

- [Pessoas](people.md): todas as pessoas com quem você mantém contato, com um resumo e uma linha do tempo para cada uma.
- [Organizações](organizations.md): as empresas onde elas trabalham, com as pessoas e os projetos de cada uma.
- [Projetos](projects.md): o que está acontecendo, em quadros com etapas, como negócios em um CRM.

Suas alterações aparecem na hora. Novas pessoas, novas mensagens nas linhas do tempo e informações pesquisadas aparecem em até 30 minutos.

## Voltar para onde você estava

A página de uma pessoa, organização, projeto ou promessa tem um link para voltar, tanto no computador quanto no celular. Ele leva à aba de onde você abriu a página, como **Caixa de entrada**, **Tarefas** ou **Calendário**, ou à lista correspondente, como **‹ Pessoas**.

**‹ Caixa de entrada** leva você de volta ao mesmo filtro, à conversa aberta e ao mesmo ponto da lista. O botão Voltar do navegador faz o mesmo.

## Buscar

O campo de busca em Pessoas, Organizações ou Projetos pesquisa todo o seu Graph. Os resultados da página aparecem primeiro, e os demais ficam em **Em outras partes do seu Graph**.

Ou descreva quem ou o que você está procurando, no seu idioma: *fundadores de software na Bélgica com quem não falo desde o verão*. Se nada corresponder à descrição, pressione Enter ou **Filtrar pessoas por “…”** para sua Machine definir os filtros. Eles aparecem acima da lista como qualquer outro filtro, para você ver o que ela entendeu.

Se algo não puder ser usado como filtro, ou se nada no seu Graph corresponder, sua Machine informa isso em uma linha e aplica o restante. Uma nova descrição substitui os filtros atuais. Em **Equipe**, sem um modelo, o campo só faz buscas.

Seu modelo recebe a frase e os valores dos filtros atuais, como setores, tags e quadros. Ele nunca recebe as pessoas, organizações ou projetos da lista.

## Atualizado hoje

Uma linha discreta no alto de cada lista mostra o que sua Machine atualizou hoje, como **4 pessoas atualizadas hoje**. Toque nela para ver quem e o que mudou. Ao abrir um nome, a página da pessoa aparece com **Mudanças recentes** abertas. Um ponto indica cada linha e bloco do quadro que mudou hoje. A contagem inclui apenas as alterações feitas pela sua Machine desde a meia-noite.

## Filtrar e ordenar

**Filtrar**, ao lado das abas, restringe a lista. Cada lista tem seus próprios filtros.

- Pessoas: cargo, o que essa pessoa é para você, organização, setor, país, cidade, proximidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Organizações: setor, especialidade, o que essa organização é para você, porte, país, cidade, último contato, proprietário, tag e **Tem um projeto aberto**.
- Projetos: proprietário, quadro, etapa, tag, organização, valor, data prevista de fechamento e **Sem resposta há mais de 10 dias**.

**Cargo**, **O que essa pessoa é para você** e **Cidade** aceitam várias palavras separadas por vírgulas, como *fundador, CEO*. O setor de uma pessoa é o da organização onde trabalha. O mesmo vale para o país e a cidade quando essas informações não são conhecidas para a pessoa. **Em contato desde** e **Sem contato desde** aceitam uma data.

Os filtros selecionados aparecem acima da lista. Toque em um para alterá-lo, em **×** para removê-lo ou em **Limpar** para remover todos. Em Projetos, a lista e o quadro compartilham o mesmo filtro. No celular, os filtros abrem em uma janela deslizante.

O menu de ordenação organiza a lista. Pessoas e Organizações podem ser ordenadas por proximidade, contato mais recente ou mais antigo e nome. Organizações também podem ser ordenadas por porte. Projetos podem ser ordenados por atividade mais recente, nome, etapa, **Valor** e **Data de fechamento**. **Baixar CSV**, no menu de ordenação, salva a aba atual como uma planilha.

## Campos e tags

Em Campos, na página de uma pessoa, organização ou projeto, clique em um valor para alterá-lo: **Salvar** ou Enter confirma, **Cancelar** ou Escape cancela e **Remover** apaga o valor.

**Gerenciar campos** (ou **Adicionar um campo** quando não há nenhum) adiciona ou remove campos de todos os registros daquele tipo. **Novo campo** adiciona um campo de texto, número, data ou escolha em uma lista.

**+ Tag** adiciona uma tag, como VIP ou parceiro. **×** remove a tag. As tags aparecem nas listas (no celular, as tags de uma pessoa aparecem na página dela) e você pode encontrá-las com **Filtrar**.

## Aniversário

O aniversário de uma pessoa aparece em Contato, junto com a origem da informação: contato do Google, aniversário no Google Agenda (a rotina de aniversários salva a data para contatos próximos), importação do Facebook, suas notas ou você. **Editar** permite definir ou corrigir a data: mês e dia, e o ano, se você souber. Nesse caso, a idade também aparece.

A informação que você adiciona tem prioridade sobre todas as fontes e é mantida. **Remover** apaga a data. Um contato ou uma importação não a adiciona de novo.

Se não houver aniversário, **Adicionar aniversário** em Campos permite adicioná-lo. A rotina de aniversários usa a mesma data que aparece na página. O aniversário é uma informação pessoal: nunca é compartilhado com sua equipe, mesmo em um registro compartilhado.

## Importar uma planilha

**Importar CSV…**, no menu de ordenação de Pessoas, Organizações ou Projetos, adiciona uma planilha salva como CSV.

1. Confira as colunas. Sua Machine tenta identificar cada coluna pelos cabeçalhos e pelo conteúdo. Você pode alterar qualquer identificação. Quando seu modelo estiver disponível, ele também confere as colunas e explica brevemente quando tiver dúvidas. Ele só vê os cabeçalhos, alguns valores por coluna e as células que as regras não conseguiram ler.
2. Confira as correções. **Revisar** mostra os valores antes e depois: espaços extras, nomes em letras maiúsculas, números de telefone no formato internacional, erros de digitação em e-mails (gmial.com), sites no formato de domínio, datas e valores em qualquer formato ("€12k" é convertido em 12000), várias tags em uma célula, etapas escritas de formas diferentes e linhas duplicadas. Desmarque um tipo de correção ou uma linha para mantê-los como estão.
3. Confira a prévia. Cada linha aparece como nova, correspondente a um registro no seu Graph ou ignorada, com o motivo. Uma pessoa corresponde a um registro por e-mail (ou, se não houver, por nome e organização), uma organização por site ou nome e um projeto por nome.
4. **Importar** adiciona os novos registros e preenche os que já existem. Células vazias não alteram nada.

Use **Desfazer** logo após a importação ou **Desfazer última importação** no menu de ordenação para revertê-la, desde que esses registros não tenham sido alterados. Se uma alteração posterior seria substituída, sua Machine explica o motivo. O arquivo fica na sua Machine.

## Proprietário

Em um Fleet de Trabalho, cada pessoa, organização e projeto tem um proprietário: **Proprietário**, em Com você, na página do registro. O proprietário é você, a menos que escolha alguém do seu Fleet de Trabalho. **Proprietário**, em Filtrar, mostra apenas os seus registros. Cada alteração aparece na linha do tempo.

## Equipe

**Equipe**, ao lado de **Meu**, mostra o que seus colegas compartilham, com as mesmas abas e o mesmo menu de ordenação. **Filtrar** restringe a lista por quem compartilhou, por organização (Pessoas) ou por estado (Projetos). O que você adicionar ali é seu.

O trabalho com clientes é compartilhado com as Machines dos seus colegas, incluindo o proprietário, os campos e as tags. O que eles adicionam também aparece na sua. Cada conversa indica **Equipe** ou **Só você**. Consulte [Graph da equipe](team-graph.md).

Na **Linha do tempo** de um registro, **Equipe** adiciona as mensagens compartilhadas às suas. Quando várias Machines têm a mesma mensagem, ela aparece uma só vez na linha do tempo e nos filtros. Passe o cursor ou toque na lista **via** abreviada para ver quem compartilhou cada mensagem.

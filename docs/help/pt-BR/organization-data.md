---
title: Dados da organização
area: graph
summary: Setor, porte, localização e um logotipo ao lado de cada organização, consultados pelo endereço do site.
covers: enrichment
code: machine/sources/enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 2e38f4609fd17456
---
## De onde vêm esses dados

- Em uma Machine hospedada, os dados das organizações são consultados para você, sem custo.
- No seu próprio computador, esse recurso fica desativado até você adicionar uma chave de um serviço de busca, como Apollo, People Data Labs ou Hunter. Consulte o [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Só o endereço do site da organização é enviado, nunca suas mensagens nem quem você conhece por lá. Uma Machine hospedada ou conectada à The Machine Network consulta até 1.000 organizações por dia. Nos outros casos, são até 50. Os dados de cada organização são atualizados a cada 90 dias. Sites compartilhados e provedores de e-mail, como gmail.com, nunca são consultados. A busca de dados de pessoas é feita separadamente. Consulte [Cargo e foto](people.md#job-title-and-photo).

Se a busca não encontrar um logotipo, a The Machine usa o ícone indicado pelo site da organização, salvo na sua Machine. Nenhum serviço de logotipos fica sabendo com quem você se relaciona. Quando há os dois, espaços pequenos, como a linha de uma tarefa, mostram o ícone quadrado.

Quando a busca encontra esses dados, até 5 especialidades da organização aparecem abaixo da descrição, e dá para filtrar a lista de organizações por uma delas: **Filtrar** e depois **Especialidade**. Quando a busca de uma pessoa também traz os dados da empresa, eles preenchem os dados da organização, que não precisa de uma busca própria. Os dados consultados nos últimos 90 dias não são atualizados.

## Corrigir uma organização

Na página da organização:

- **Editar** para mudar o nome, setor, porte, localização, ano de fundação, descrição, site, LinkedIn, observações e sua relação com ela. Suas alterações são mantidas. Apague o conteúdo de um campo para voltar a usar o valor encontrado na busca.
- Se a empresa selecionada estiver errada, toque em **Empresa errada, apagar detalhes**, em **Editar**.
- **Buscar de novo**, exibido depois que os dados forem apagados, busca dados atualizados.

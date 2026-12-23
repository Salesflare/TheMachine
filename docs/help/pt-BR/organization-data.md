---
title: Detalhes da organização
area: graph
summary: Setor, porte, localização e um logo para cada organização, consultados pelo endereço do site.
covers: enrichment
code: enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 5d8d83739f6bbe60
---
## De onde vêm os dados

- Em uma Machine hospedada, os detalhes da organização são consultados para você, sem custo.
- No seu próprio computador, a consulta fica desativada até você adicionar uma chave de um serviço de consulta, como Apollo, People Data Labs ou Hunter. Consulte o [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Só o endereço do site da organização é enviado, nunca suas mensagens nem quem você conhece lá. Uma Machine hospedada ou uma na The Machine Network consulta até 1.000 organizações por dia; nos outros casos, até 50. Os dados de cada organização são atualizados a cada 90 dias. Sites compartilhados e provedores de e-mail, como gmail.com, nunca são consultados. As pessoas têm uma consulta própria. Consulte [Cargo e foto](people.md#job-title-and-photo).

Se a consulta não encontrar um logo, The Machine usa o ícone indicado pelo site da organização e o salva na sua Machine. Nenhum serviço de logo fica sabendo com quais organizações você se relaciona. Quando os dois estão disponíveis, em espaços pequenos, como na linha de uma tarefa, aparece o ícone quadrado.

Quando a consulta encontra especialidades da organização, até 5 aparecem abaixo da descrição. A lista de organizações pode ser filtrada por especialidade: **Filtrar** e, depois, **Especialidade**. Quando a consulta de uma pessoa também traz os dados da empresa dela, esses dados preenchem a organização, que não precisa de uma consulta própria. Os detalhes consultados nos últimos 90 dias permanecem como estão.

## Corrigir uma organização errada

Na página da organização:

- Use **Editar** para mudar o nome, o setor, o porte, a localização, o ano de fundação, a descrição, o site, o LinkedIn, as notas e o que ela representa para você. Suas alterações são mantidas. Apague o conteúdo de um campo para usar novamente o valor consultado.
- Use **Empresa errada, apagar detalhes**, em **Editar**, se a consulta encontrou a empresa errada.
- **Buscar de novo**, exibido depois que os detalhes são apagados, busca dados atualizados.

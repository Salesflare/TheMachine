---
title: Fleets
area: fleet
summary: Um Fleet de Trabalho para sua equipe e um Fleet da Família para sua casa. Machines que ajudam umas às outras, de acordo com suas regras de compartilhamento.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c4daf06cbaa88e9d
---
Uma Fleet permite que sua Machine trabalhe com as Machines da sua equipe, da sua família ou dos seus amigos pela The Machine Network. Tudo o que elas compartilham é criptografado de ponta a ponta, e sua Machine só responde de acordo com suas regras.

## Tipos de Fleet

- **Fleet de Trabalho**: sua equipe. Passe tarefas adiante, pergunte quem conhece alguém, peça apresentações e receba um resumo da equipe.
- **Fleet da Família**: até 6 pessoas. Veja quando todos estão livres, compartilhe tarefas e planos e faça perguntas à Machine de outra pessoa. É grátis. As Machines hospedadas nela têm preço para famílias. Veja [Família](family.md).
- **Amigos**: qualquer pessoa na The Machine, individualmente. É grátis. Veja [Amigos](friends.md).

## A aba Fleet

Ela aparece quando você entra em um Fleet, com uma aba para cada Fleet e, depois, **Amigos**, **Network**, **Compartilhamento** e **Atividade**. Proprietários e admins também veem **Gerenciar**, e um Fleet de Trabalho que compartilha seu Graph também mostra **O que é compartilhado**.

## Quanto custa, como sair e como criar um Fleet

Abaixo do nome de cada Fleet, **Quanto custa** mostra as vagas, quem paga pela sua Machine e, para o proprietário, o cartão e as faturas do Fleet. **Sair deste Fleet** faz você sair dele. Se você for o proprietário, primeiro precisa passar a propriedade para outra pessoa. **Criar outro Fleet** cria um novo Fleet.

Cada opção abre essa etapa da sua conta, e uma mudança de preço mostra o valor para você confirmar antes. Em uma Machine hospedada por você, elas abrem sua conta em uma nova aba, onde você faz login.

Quando você sai de um Fleet de Trabalho, sua Machine remove os dados de trabalho daquela empresa e o que aprendeu com eles. Aprendizados apenas sobre como você trabalha, sem mencionar o nome da empresa, ficam em **De trabalhos que você deixou**, em Aprendizado, por 7 dias. Você pode mantê-los ou removê-los. Os que geram dúvida são excluídos junto com o restante.

## Pergunte ao seu Fleet

Pergunte “quem conhece alguém na Acme?” na aba Fleet ou use **Perguntar ao Fleet** em uma organização no [Graph](graph.md). A Machine de cada colega responde de acordo com as próprias regras de compartilhamento e pergunta antes quando as regras exigem.

Para qualquer outra coisa, use **Pergunte qualquer coisa** na aba do seu Fleet de Trabalho. Cada colega recebe uma resposta em rascunho, feita com as próprias contas de trabalho, e nada é compartilhado até que a pessoa envie. O rascunho considera apenas o que ela escreveu ou discutiu em reuniões. E-mails que só chegaram, como newsletters ou mensagens em cópia, aparecem como encontrados, mas não geram rascunhos.

## Respostas automáticas em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, sua Machine responde automaticamente a três tipos de perguntas dos colegas: **quem conhece alguém**, **contexto de reunião** (“quem é essa pessoa convidada?”) e **quem cuida dos e-mails compartilhados**. Ela usa apenas o que o [Graph da equipe](team-graph.md) já compartilha com sua equipe, nunca conversas privadas, pessoais ou confidenciais. Cada resposta aparece na aba Fleet, em **Atividade**.

Para interromper uma delas, escolha **Nunca** em **Compartilhamento**. Uma regra definida como **Perguntar antes** funciona como **Sempre**, exceto depois de restaurar um backup sem um registro confiável para a Machine. Nesse caso, ela continua em **Perguntar antes** até você escolher **Manter** ou **Restaurar** em **Backup**. Enquanto o compartilhamento do Graph da equipe estiver desativado, as perguntas sobre quem conhece alguém e o contexto de reuniões são encaminhadas a você primeiro.

Fleets de Trabalho no modo cuidadoso, Amigos e Fleets da Família sempre perguntam antes. Apresentações, repasses e perguntas gratuitas seguem suas próprias regras.

## Aprendizados da equipe

Sua Machine registra como sua equipe trabalha, com base em conversas com clientes que o Graph da equipe já compartilha, no máximo uma vez por dia. Por exemplo: “Os pedidos de reembolso são respondidos pela caixa de entrada do suporte usando o modelo de reembolso.” Eles aparecem na aba do seu Fleet de Trabalho, em **Aprendizados da equipe**, para todos no Fleet, e cada um é registrado em **Atividade**. Ninguém precisa aprovar antes.

- Apenas conversas em que alguém da sua equipe participou. Nunca conversas privadas, pessoais ou confidenciais.
- Apenas informações que se aplicam a vários clientes: um processo, uma ferramenta, um estilo de escrita ou quem cuida de cada coisa. Nunca algo sobre um único cliente, opiniões sobre seu próprio produto, nomes, endereços, números ou citações.
- Aprendizados que geram dúvida são descartados.

Sua Machine usa os aprendizados relevantes ao preparar uma tarefa de trabalho para essa empresa. Suas informações, regras e habilidades vêm primeiro, e tarefas pessoais nunca usam esses aprendizados. Uma tarefa que usou um aprendizado indica isso, por exemplo: “Usou um aprendizado da equipe: os reembolsos são enviados pela caixa de entrada do suporte.” Toque em **Remover** para excluí-lo de todo o Fleet.

Qualquer pessoa no Fleet pode **Remover** um aprendizado. Ele desaparece para todos e não é criado novamente. Para impedir isso, desative **Oferecer para compartilhar aprendizados** em Configurações, Segurança. Fleets de Trabalho no modo cuidadoso não recebem aprendizados.

## Resumo da equipe

Escolha **Diário** ou **Semanal** para **Resumo da equipe** na aba Fleet, em **Compartilhamento**. Sua Machine então pede às Machines dos colegas contagens e datas. O que precisa da sua atenção aparece em Tarefas, em Trabalho: um cliente esperando um colega, uma empresa sem atividade há duas semanas ou mais, duas pessoas da equipe escrevendo para as mesmas pessoas ou uma reunião compartilhada.

- Uma tarefa informa quem precisa agir, desde quando, o que foi pedido e o que está em jogo, como um projeto aberto. Se não houver nada específico a dizer, ela aparece apenas como um item do resumo, não como tarefa.
- A empresa e os colegas têm links para suas páginas. **Detalhes** mostra o que escreveram (toque para ler), o que está em jogo, quem da equipe está em contato e as conversas mais recentes, apenas o que o [Graph da equipe](team-graph.md) compartilha.
- Quando o que escreveram está apenas no e-mail de um colega, a tarefa informa quem você deve consultar.
- **Perguntar à equipe** envia uma pergunta pré-preenchida sobre o assunto. As respostas aparecem na tarefa.
- **Não precisa** encerra a tarefa e o resumo aprende com isso. Ela só volta a aparecer se houver algo novo.
- Quando alguém responde ou assume a tarefa, ela é encerrada automaticamente. Uma tarefa sobre uma empresa para a qual você já tem uma tarefa é adicionada a ela.

## Pedidos de resumo

Um colega que ativou o resumo da equipe pede à sua Machine contagens e datas todas as manhãs. Em um Fleet de Trabalho, sua Machine responde automaticamente, usando apenas o que o [Graph da equipe](team-graph.md) já compartilha, e não responde quando o compartilhamento do Graph da equipe está desativado. Cada resposta aparece na aba Fleet, em **Atividade**, nunca como tarefa ou notificação.

Para parar, desative **Compartilhar meus dados do resumo com a equipe** na aba Fleet, em **Compartilhamento**. Aí, seu nome aparece no resumo como alguém que não respondeu.

Em um Fleet no modo cuidadoso, os pedidos ficam na aba Fleet, em **Pedidos de resumo da equipe**. Escolha **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca**. Nada é compartilhado até você escolher, e os pedidos sem resposta expiram.

## Graph da equipe

Em um Fleet de Trabalho, o trabalho com clientes é compartilhado com sua equipe depois que você o revisa. Veja [Graph da equipe](team-graph.md).

## Conexões compartilhadas

Um proprietário ou admin pode conectar Stripe ou Intercom uma vez e compartilhar com a equipe, em **Conexões compartilhadas** na aba Fleet. Os colegas podem consultar a conexão, mas não alterá-la, e veem quem a compartilhou. Somente admins podem alterá-la ou interromper o compartilhamento. Veja [Stripe](stripe.md) e [Intercom](intercom.md).

## O que sua Machine responde

Defina as regras para cada Fleet, na aba Compartilhamento. Veja [Regras de compartilhamento](sharing-rules.md). **Configurações** tem um atalho: **Regras do Fleet**.

## Login da empresa

Permita que os colegas entrem com a conta da empresa. Em um Fleet de Trabalho hospedado, um proprietário ou admin conectado com Google Workspace ou Microsoft 365 pode ativar **Login da empresa** na página Conta.

Os colegas que entrarem com o domínio da empresa veem **Pedir para entrar**, e um proprietário ou admin precisa **Aprovar** cada pedido. Contas pessoais do Gmail e do Outlook.com não são aceitas.

Quando alguém é removido do Fleet, essa pessoa sai de todas as sessões.

Para entrar em um Fleet, criar um ou parear uma Machine no seu computador, veja [Planos e cobrança](plans-and-billing.md) e [Amigos e a Network](friends.md).

## Para proprietários e admins

**Gerenciar** na aba Fleet lista cada Fleet que você administra, com as pessoas, suas funções e os convites. Em uma Machine hospedada, você pode convidar pessoas, alterar funções, removê-las e responder a pedidos para entrar ali mesmo. Se uma mudança afetar o preço, sua conta será aberta para você confirmar antes. Em uma Machine hospedada por você, a lista mostra quem está no Fleet e inclui um link para as configurações desse Fleet na sua conta, onde você administra as pessoas e os convites.

**Configurações do Fleet**, abaixo do nome de cada Fleet na aba correspondente e em Gerenciar, abre as configurações desse Fleet na sua conta: conexões compartilhadas, segurança, login da empresa, qual Machine responde e estas duas opções:

- **Removidos recentemente**: cada pessoa removida ou que saiu. “Removido, confirmado” significa que a Machine da pessoa excluiu os dados de trabalho e que ela saiu de todas as sessões. Até lá, aparece **Pendente** e o motivo.
- **Atividade**: quem fez o quê e quando: convites, entradas, remoções, funções, Machines hospedadas, cobrança, conexões compartilhadas e aprovações. Também registra cada vez que nossa equipe de suporte leu o relatório da Machine de um membro ou os registros dela. Nunca inclui o conteúdo das mensagens. **Baixar CSV** exporta os dados. Eles ficam armazenados por 12 meses.

**Perguntar antes de iniciar a Machine de um membro**, para o proprietário: ativado, a Machine de um novo membro aguarda sua aprovação, mesmo em um Fleet grátis. Desativado, em um Fleet grátis, ela inicia na hora e você recebe um aviso. Uma Machine paga sempre aguarda sua confirmação do valor.

Depois de **Parar de compartilhar**, uma conexão compartilhada mostra “Removido, confirmado” quando todas as Machines perdem o acesso.

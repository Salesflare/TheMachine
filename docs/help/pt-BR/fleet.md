---
title: Fleets
area: fleet
summary: Um Fleet de Trabalho para sua equipe, um Fleet da Família para sua casa. Machines que ajudam umas às outras, seguindo suas regras de compartilhamento.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c8c567c70df23b40
---
Um Fleet permite que sua Machine trabalhe com as Machines da sua equipe, família ou amigos pela The Machine Network. O que elas compartilham é criptografado de ponta a ponta, e sua Machine só responde de acordo com suas regras.

## Tipos de Fleet

- **Fleet de Trabalho**: sua equipe. Passe tarefas, pergunte quem conhece alguém, consiga apresentações e receba um resumo da equipe.
- **Fleet da Família**: até 6 pessoas. Quando todo mundo estiver disponível, compartilhe tarefas e planos e faça perguntas à Machine de outras pessoas. É gratuito. Machines hospedadas nele têm preço familiar. Veja [Família](family.md).
- **Amigos**: qualquer pessoa na The Machine, uma por vez. É gratuito. Veja [Amigos](friends.md).

## A guia Fleet

Ela aparece quando você entra em um Fleet, com uma seção para cada Fleet, além de Amigos, Network, Compartilhamento e Atividade. Proprietários e administradores também têm **Gerenciar**, e um Fleet de Trabalho que compartilha o Graph tem **O que é compartilhado**.

## Quanto custa, como sair e como criar um Fleet

Abaixo do nome de cada Fleet, **Quanto custa** mostra suas vagas, quem paga pela sua Machine e, para o proprietário, o cartão e as faturas do Fleet. **Sair deste Fleet** encerra sua participação. O proprietário precisa primeiro passar essa função para outra pessoa. **Criar outro Fleet** inicia um novo Fleet.

Cada opção abre a etapa correspondente da sua conta, e uma mudança de preço mostra o valor para você confirmar antes. Em uma Machine hospedada por você, elas abrem sua conta em uma nova guia, onde você entra.

Quando você sai de um Fleet de Trabalho, sua Machine remove os dados de trabalho daquela empresa e o que aprendeu com eles. Aprendizados que dizem respeito apenas ao seu jeito de trabalhar, sem mencionar a empresa, ficam por 7 dias em **De trabalhos que você deixou**, em Aprendizado. Você pode mantê-los ou removê-los. Os que gerarem dúvida são excluídos junto com o restante.

## Pergunte ao seu Fleet

Pergunte “quem conhece alguém na Acme?” na guia Fleet ou use **Perguntar ao Fleet** em uma organização no [Graph](graph.md). A Machine de cada colega responde de acordo com as próprias regras de compartilhamento e pergunta antes se a regra exigir.

Para qualquer outra coisa, use **Pergunte qualquer coisa** na seção do seu Fleet de Trabalho. Cada colega recebe um rascunho de resposta com base nas próprias contas de trabalho, e nada é compartilhado até que a pessoa envie. O rascunho considera apenas o que ela escreveu ou discutiu em reuniões. E-mails que só chegaram, como newsletters ou mensagens em cópia, aparecem como encontrados, mas não geram rascunhos.

## Respostas automáticas em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, sua Machine responde automaticamente a três tipos de perguntas dos colegas: **quem conhece alguém**, **contexto de reunião** (“quem é essa pessoa convidada?”) e **quem cuida dos e-mails compartilhados**. Ela usa apenas o que o [Graph da equipe](team-graph.md) já compartilha com sua equipe, nunca conversas privadas, pessoais ou confidenciais. Cada resposta aparece na guia Fleet, em **Atividade**.

Para parar uma dessas respostas, escolha **Nunca** em **Compartilhamento**. Uma regra salva como **Perguntar antes** funciona como **Sempre**, exceto depois de uma restauração sem um registro em que a Machine possa confiar. Nesse caso, ela continua em **Perguntar antes** até você escolher **Manter** ou **Restaurar** em **Backup**. Enquanto o compartilhamento do Graph da equipe estiver desativado, as perguntas sobre quem conhece alguém e contexto de reunião serão feitas a você primeiro.

Fleets de Trabalho Cautelosos, Amigos e Fleets da Família continuam perguntando antes. Apresentações, repasses e perguntas gratuitas continuam seguindo as próprias regras.

## Aprendizados da equipe

Sua Machine registra como sua equipe trabalha com base em conversas com clientes que o Graph da equipe já compartilha, no máximo uma vez por dia. Por exemplo: “Os pedidos de reembolso são respondidos pela caixa de entrada de suporte com o modelo de reembolso”. Os aprendizados aparecem na seção do seu Fleet de Trabalho, em **Aprendizados da equipe**, para todas as pessoas no Fleet. Cada um também fica registrado em **Atividade**. Ninguém é consultado antes.

- Apenas conversas em que alguém da equipe escreveu. Nunca conversas privadas, pessoais ou confidenciais.
- Apenas informações válidas para vários clientes: um processo, uma ferramenta, um estilo de escrita ou quem cuida de cada coisa. Nunca informações sobre um único cliente, feedback sobre seu próprio produto, nomes, endereços, números ou citações.
- Aprendizados incertos são descartados.

Sua Machine usa os aprendizados pertinentes ao preparar uma tarefa de trabalho para essa empresa. Suas informações, regras e habilidades vêm primeiro, e tarefas pessoais nunca usam esses aprendizados. Uma tarefa que usou um deles informa isso, por exemplo: “Usou um aprendizado da equipe: os reembolsos são enviados pela caixa de entrada de suporte”. Toque em **Remover** para excluir o aprendizado de todo o Fleet.

Qualquer pessoa no Fleet pode **Remover** um aprendizado. Ele desaparece para todas as pessoas e não é criado novamente. Para impedir isso, desative **Oferecer para compartilhar aprendizados** em Configurações, Segurança. Fleets de Trabalho Cautelosos não recebem aprendizados.

## Resumo da equipe

Escolha **Diário** ou **Semanal** para **Resumo da equipe** na guia Fleet, em **Compartilhamento**. Sua Machine pedirá às Machines dos colegas números e datas. O que precisar de você aparecerá em Tarefas, em Trabalho: um cliente aguardando um colega, uma empresa sem contato há duas semanas ou mais, duas pessoas da equipe escrevendo para as mesmas pessoas ou uma reunião compartilhada.

- A tarefa informa quem precisa responder, desde quando, o que foi pedido e o que está em jogo, como um projeto em andamento. Se não houver algo específico a dizer, o item fica no resumo, sem virar uma tarefa.
- A empresa e os colegas têm links para suas páginas. **Detalhes** mostra o que escreveram (toque para ler), o que está em jogo, quem da equipe está em contato e as conversas mais recentes, apenas o que o [Graph da equipe](team-graph.md) compartilha.
- Se o que escreveram estiver apenas no e-mail de um colega, a tarefa informa a quem perguntar.
- **Perguntar à equipe** envia uma pergunta já preenchida sobre o assunto. As respostas aparecem na tarefa.
- **Não precisa** encerra a tarefa, e o resumo aprende com isso. Ela só volta se houver algo novo.
- Quando alguém responde ou assume a tarefa, ela é encerrada automaticamente. Se uma tarefa for sobre uma empresa para a qual você já tem outra tarefa, ela é adicionada à tarefa existente.

## Pedidos de resumo da equipe

Todas as manhãs, um colega com o resumo da equipe ativado pede à sua Machine números e datas. Em um Fleet de Trabalho, sua Machine responde automaticamente, usando apenas o que o [Graph da equipe](team-graph.md) já compartilha, e não responde enquanto o compartilhamento do Graph da equipe estiver desativado. Cada resposta aparece na guia Fleet, em **Atividade**, nunca como tarefa ou notificação.

Para parar, desative **Compartilhar meus dados do resumo com a equipe** na guia Fleet, em **Compartilhamento**. A partir daí, o resumo dos colegas indicará que você não respondeu.

Em um Fleet Cauteloso, os pedidos ficam na guia Fleet, em **Pedidos de resumo da equipe**. Você pode escolher **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca**. Nada é compartilhado até você escolher, e os pedidos sem resposta expiram.

## Graph da equipe

Em um Fleet de Trabalho, o trabalho com clientes é compartilhado com sua equipe depois que você o revisa. Veja [Graph da equipe](team-graph.md).

## Conexões compartilhadas

Um proprietário ou administrador pode conectar Stripe ou Intercom uma vez e compartilhar a conexão com a equipe em **Conexões compartilhadas**, na guia Fleet. Os colegas podem consultar a conexão, mas não alterá-la, e conseguem ver quem a compartilhou. Apenas administradores podem alterá-la ou interromper o compartilhamento. Veja [Stripe](stripe.md) e [Intercom](intercom.md).

## O que sua Machine responde

Configure por Fleet, no painel Compartilhamento. Veja [Regras de compartilhamento](sharing-rules.md). **Configurações** tem um atalho: **Regras do Fleet**.

## Login corporativo

Permita que seus colegas entrem com a conta da empresa. Em um Fleet de Trabalho hospedado, um proprietário ou administrador conectado com Google Workspace ou Microsoft 365 pode ativar **Login corporativo** na página Conta.

Colegas que entrarem com o domínio da empresa verão **Pedir para entrar**, e um proprietário ou administrador precisará **Aprovar** cada pedido. Contas pessoais do Gmail e do Outlook.com não são aceitas.

Quando você remove alguém do Fleet, essa pessoa sai de todas as sessões.

Para entrar em um Fleet, criar um ou parear uma Machine no seu próprio computador, veja [Planos e cobrança](plans-and-billing.md) e [Amigos e a Network](friends.md).

## Para proprietários e administradores

**Gerenciar**, na guia Fleet, lista cada Fleet que você administra, com as pessoas, as funções e os convites. Em uma Machine hospedada, você pode convidar pessoas, alterar funções, removê-las e responder a pedidos para entrar ali mesmo. Uma mudança que afete o preço abre sua conta para você confirmá-la primeiro. Em uma Machine hospedada por você, a lista mostra quem está no Fleet e tem um link para as configurações dele na sua conta, onde você gerencia as pessoas e os convites.

**Configurações do Fleet**, abaixo do nome de cada Fleet na seção correspondente e também em Gerenciar, abre as configurações do Fleet na sua conta: conexões compartilhadas, segurança, login corporativo, qual Machine responde e estas duas opções:

- **Removidos recentemente**: cada pessoa removida ou que saiu. “Removido, confirmado” significa que a Machine da pessoa excluiu os dados de trabalho e que ela saiu de todas as sessões. Até isso acontecer, aparece **Pendente** e o motivo.
- **Atividade**: quem fez o quê e quando: convites, entradas, remoções, funções, Machines hospedadas, cobrança, conexões compartilhadas e aprovações. Também registra todas as vezes que nossa equipe de suporte leu o relatório da Machine de um membro ou os registros dela. Nunca inclui o conteúdo das mensagens. **Baixar CSV** exporta os dados. Eles são mantidos por 12 meses.

**Perguntar antes de iniciar a Machine de um membro**, para o proprietário: ativado, a Machine de um novo membro aguarda sua aprovação, mesmo em um Fleet gratuito. Desativado, ela inicia imediatamente em um Fleet gratuito, e você recebe um aviso. Uma Machine paga sempre aguarda sua confirmação do valor.

Depois de **Parar de compartilhar**, uma conexão compartilhada mostra “Removido, confirmado” quando todas as Machines perdem acesso a ela.

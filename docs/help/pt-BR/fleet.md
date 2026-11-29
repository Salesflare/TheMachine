---
title: Fleets
area: fleet
summary: Um Fleet de Trabalho para sua equipe, um Fleet da Família para sua casa. Machines que ajudam umas às outras, seguindo suas regras de compartilhamento.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 7e96b4c09dbccb4b
---
Um Fleet permite que sua Machine trabalhe com as Machines da sua equipe, família ou amigos pela The Machine Network. O que elas compartilham é criptografado de ponta a ponta, e sua Machine só responde de acordo com suas regras.

## Tipos de Fleet

- **Fleet de Trabalho**: sua equipe. Passe tarefas, pergunte quem conhece alguém, consiga apresentações e receba um resumo da equipe.
- **Fleet da Família**: até 6 pessoas. Quando todos estiverem livres, compartilhe tarefas e planos e faça perguntas à Machine de cada pessoa. É grátis, mas as Machines hospedadas nele têm preço familiar. Veja [Família](family.md).
- **Amigos**: qualquer pessoa no The Machine, individualmente. É grátis. Veja [Amigos](friends.md).

## A aba Fleet

Ela aparece quando você entra em um Fleet, com uma seção para cada Fleet, além de Amigos, Network, Compartilhamento e Atividade. Os proprietários e administradores também têm **Gerenciar**, e um Fleet de Trabalho que compartilha o Graph tem **O que é compartilhado**.

## Quanto custa, como sair e como criar um Fleet

Abaixo do nome de cada Fleet, **Quanto custa** mostra as vagas, quem paga pela sua Machine e, para o proprietário, o cartão e as faturas do Fleet. **Sair deste Fleet** faz você sair dele. Primeiro, o proprietário precisa passar o Fleet para outra pessoa. **Criar outro Fleet** inicia um novo Fleet.

Cada opção abre a etapa correspondente da sua conta, e uma mudança de preço mostra o valor para você confirmar antes. Em uma Machine hospedada por você, elas abrem sua conta em uma nova aba, onde você faz login.

Quando você sai de um Fleet de Trabalho, sua Machine remove os dados de trabalho daquela empresa e o que aprendeu com eles. Aprendizados apenas sobre como você trabalha, sem citar nada sobre a empresa, ficam em **De trabalhos que você deixou**, em Aprendizado, por 7 dias. Você pode mantê-los ou removê-los. Os que não forem claros são excluídos junto com o restante.

## Pergunte ao seu Fleet

Pergunte "quem conhece alguém na Acme?" na aba Fleet ou selecione **Perguntar ao Fleet** em uma organização no [Graph](graph.md). A Machine de cada colega responde de acordo com as próprias regras de compartilhamento e pergunta antes quando a regra exigir.

Para qualquer outra coisa, use **Pergunte qualquer coisa** na seção do seu Fleet de Trabalho. Cada colega recebe um rascunho de resposta baseado nas próprias contas de trabalho, e nada é enviado até que a pessoa envie. O rascunho considera apenas o que ela escreveu ou as reuniões de que participou. E-mails que só foram recebidos, como uma newsletter ou uma cópia, aparecem como encontrados, mas não geram rascunhos.

## Respostas automáticas em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, sua Machine responde automaticamente a três tipos de perguntas dos colegas: **quem conhece alguém**, **contexto de reunião** ("quem é essa pessoa convidada?") e **quem cuida dos e-mails compartilhados**. Ela usa apenas o que o [Graph da equipe](team-graph.md) já compartilha com a equipe, nunca conversas privadas, pessoais ou confidenciais. Cada resposta aparece na aba Fleet, em **Atividade**.

Para desativar uma delas, escolha **Nunca** em **Compartilhamento**. Uma regra definida como **Perguntar antes** funciona como **Sempre**. Enquanto o compartilhamento do Graph da equipe estiver desativado, as perguntas sobre quem conhece alguém e sobre contexto de reunião pedem sua autorização primeiro.

Fleets de Trabalho cuidadosos, Amigos e Fleets da Família ainda pedem sua autorização primeiro. Apresentações, repasses e perguntas gratuitas continuam seguindo suas próprias regras.

## Aprendizados da equipe

Sua Machine registra como a equipe trabalha, com base nas conversas com clientes que o Graph da equipe já compartilha, no máximo uma vez por dia. Por exemplo: "As solicitações de reembolso são respondidas pela caixa de entrada do suporte usando o modelo de reembolso." Eles aparecem na seção do seu Fleet de Trabalho, em **Aprendizados da equipe**, para todos no Fleet, e cada um é registrado em **Atividade**. Ninguém precisa autorizar antes.

- Apenas conversas em que alguém da equipe escreveu. Nunca conversas privadas, pessoais ou confidenciais.
- Apenas o que se aplica a vários clientes: um processo, uma ferramenta, um estilo de escrita ou quem cuida de cada assunto. Nunca algo sobre um único cliente, feedback sobre seu próprio produto, nomes, endereços, números ou citações.
- Aprendizados que não forem claros são descartados.

Sua Machine usa os aprendizados relevantes ao preparar uma tarefa de Trabalho para esta empresa. Seus próprios dados, regras e habilidades têm prioridade, e tarefas pessoais nunca usam esses aprendizados. Uma tarefa que usou um deles informa isso, por exemplo: "Aprendizado da equipe usado: os reembolsos são enviados pela caixa de entrada do suporte." Toque em **Remover** para excluir esse aprendizado de todo o Fleet.

Qualquer pessoa no Fleet pode **Remover** um aprendizado. Ele desaparece para todos e não é criado novamente. Para impedir que novos aprendizados sejam compartilhados, desative **Oferecer para compartilhar aprendizados** em Configurações, Segurança. Fleets de Trabalho cuidadosos não recebem aprendizados.

## Resumo da equipe

Escolha **Diário** ou **Semanal** para **Resumo da equipe** na aba Fleet, em **Compartilhamento**. Sua Machine passa a pedir números e datas às Machines dos colegas. O que precisa da sua atenção aparece em Tarefas, em Trabalho: um cliente esperando a resposta de um colega, uma empresa sem novidades há duas semanas ou mais, duas pessoas da equipe escrevendo para os mesmos contatos ou uma reunião compartilhada.

- Uma tarefa informa quem precisa responder, desde quando, o que a pessoa pediu e o que está em jogo, como um projeto em andamento. Se não houver algo específico a dizer, ela fica no resumo, sem virar uma tarefa.
- A empresa e os colegas têm links para suas páginas. **Detalhes** mostra o que escreveram, toque para ler, o que está em jogo, quem da equipe está em contato e as conversas mais recentes, apenas o que o [Graph da equipe](team-graph.md) compartilha.
- Quando o que escreveram estiver apenas no e-mail de um colega, a tarefa diz a quem perguntar.
- **Perguntar à equipe** envia uma pergunta sobre o assunto, já preenchida. As respostas aparecem na tarefa.
- **Não precisa** fecha a tarefa e ajuda o resumo a aprender. Ela só volta se houver algo novo.
- Quando alguém responde ou assume a tarefa, ela é fechada automaticamente. Uma tarefa sobre uma empresa para a qual você já tem uma tarefa é adicionada a essa tarefa.

## Pedidos de resumo da equipe

Todas as manhãs, um colega com o resumo da equipe ativado pede números e datas à sua Machine. Em um Fleet de Trabalho, sua Machine responde automaticamente usando apenas o que o [Graph da equipe](team-graph.md) já compartilha, e não responde enquanto o compartilhamento do Graph da equipe estiver desativado. Cada resposta aparece na aba Fleet, em **Atividade**, nunca como tarefa ou notificação.

Para parar, desative **Compartilhar meus dados do resumo com a equipe** na aba Fleet, em **Compartilhamento**. O resumo dos colegas passa a indicar que você não respondeu.

Em um Fleet cuidadoso, os pedidos ficam aguardando sua resposta na aba Fleet, em **Pedidos de resumo da equipe**: **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca**. Nada é compartilhado até você escolher, e os pedidos sem resposta expiram.

## Graph da equipe

Em um Fleet de Trabalho, o trabalho com clientes é compartilhado com a equipe depois que você revisa o conteúdo. Veja [Graph da equipe](team-graph.md).

## Conexões compartilhadas

Um proprietário ou administrador pode conectar Stripe ou Intercom uma vez e compartilhar a conexão com a equipe em **Conexões compartilhadas**, na aba Fleet. Os colegas podem consultar a conexão, mas não alterá-la, e podem ver quem a compartilhou. Só os administradores podem alterá-la ou interromper o compartilhamento. Veja [Stripe](stripe.md) e [Intercom](intercom.md).

## O que sua Machine responde

Defina isso para cada Fleet, na seção Compartilhamento. Veja [Regras de compartilhamento](sharing-rules.md). **Configurações** tem um atalho: **Regras do Fleet**.

## Login da empresa

Permita que os colegas entrem com a conta da empresa. Em um Fleet de Trabalho hospedado, um proprietário ou administrador conectado com Google Workspace ou Microsoft 365 pode ativar **Login da empresa** na página Conta.

Os colegas que entrarem com o domínio da empresa verão **Pedir para entrar**, e um proprietário ou administrador precisará **Aprovar** cada pedido. Contas pessoais do Gmail e do Outlook.com nunca são aceitas.

Remover alguém do Fleet desconecta essa pessoa de todos os lugares.

Para entrar em um Fleet, criar um ou parear uma Machine no seu próprio computador, veja [Planos e cobrança](plans-and-billing.md) e [Amigos e a Network](friends.md).

## Para proprietários e administradores

**Gerenciar**, na aba Fleet, lista cada Fleet que você administra, com as pessoas, as funções e os convites. Em uma Machine hospedada, você pode convidar pessoas, alterar funções, removê-las e responder a pedidos para entrar ali mesmo. Uma mudança que afete o preço abre sua conta para você confirmar antes. Em uma Machine hospedada por você, a lista mostra quem está no Fleet e inclui um link para as configurações dele na sua conta, onde você gerencia as pessoas e os convites.

**Configurações do Fleet**, abaixo do nome de cada Fleet na seção dele e em Gerenciar, abre as configurações desse Fleet na sua conta: conexões compartilhadas, segurança, login da empresa, qual Machine responde e estes dois itens:

- **Removidos recentemente**: cada pessoa removida ou que saiu. "Removido, confirmado" significa que a Machine da pessoa excluiu os dados de trabalho e que ela foi desconectada de todos os lugares. Até isso acontecer, aparece **Pendente** e o motivo.
- **Atividade**: quem fez o quê e quando: convites, entradas, remoções, funções, Machines hospedadas, cobrança, conexões compartilhadas e aprovações. Também registra cada vez que nossa equipe de suporte leu o relatório de uma Machine de membro ou os registros dela. Nunca inclui o conteúdo das mensagens. **Baixar CSV** exporta os dados. Eles ficam disponíveis por 12 meses.

**Perguntar antes de iniciar a Machine de um membro**, para o proprietário: quando está ativado, a Machine de um novo membro aguarda sua autorização, mesmo em um Fleet gratuito. Quando está desativado, a Machine inicia imediatamente em um Fleet gratuito e você recebe uma notificação. Uma Machine que tem custo sempre aguarda sua confirmação do valor.

Depois de **Parar de compartilhar**, uma conexão compartilhada mostra "Removido, confirmado" quando todas as Machines perdem acesso a ela.

---
title: Fleets
area: fleet
summary: Um Fleet de Trabalho para sua equipe, um Fleet da Família para sua casa. Machines que ajudam umas às outras, seguindo suas regras de compartilhamento.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 5fd397e948d97541
---
Um Fleet permite que sua Machine trabalhe com as Machines da sua equipe, da sua família ou dos seus amigos pela The Machine Network. Tudo o que elas compartilham é criptografado de ponta a ponta, e sua Machine só responde de acordo com suas regras.

Com a versão 2 do formato de mensagens da Network, as Machines usam troca híbrida de chaves pós-quântica (X25519 + ML-KEM-768) para proteger novas mensagens caso alguém as salve para tentar descriptografá-las mais tarde. Machines mais antigas ainda podem receber mensagens com a versão 1, que usa apenas X25519.

## Tipos de Fleet

- **Fleet de Trabalho**: sua equipe. Passe tarefas adiante, pergunte quem conhece alguém, consiga apresentações e receba um resumo da equipe.
- **Fleet da Família**: até 6 pessoas. Quando todos estiverem disponíveis, compartilhem tarefas e planos e façam perguntas à Machine uns dos outros. É grátis. Machines hospedadas nele têm preço para famílias. Consulte [Família](family.md).
- **Amigos**: qualquer pessoa na The Machine, uma de cada vez. É grátis. Consulte [Amigos](friends.md).

## A aba Fleet

Ela aparece quando você entra em um Fleet, com um painel para cada Fleet e, em seguida, Amigos, Network, Compartilhamento e Atividade. Proprietários e administradores também veem **Gerenciar**, e um Fleet de Trabalho que compartilha seu Graph também mostra **O que é compartilhado**.

## Custos, saída e criação de um Fleet

Abaixo do nome de cada Fleet, **Quanto custa** mostra as vagas, quem paga pela sua Machine e, para o proprietário, o cartão e as faturas do Fleet. **Sair deste Fleet** faz você sair dele; antes disso, o proprietário precisa passar a propriedade para outra pessoa. **Criar outro Fleet** inicia um novo Fleet.

Cada opção abre a etapa correspondente da sua conta, e qualquer mudança de preço mostra o valor para você confirmar primeiro. Em uma Machine auto-hospedada, elas abrem sua conta em uma nova aba, onde você entra.

Ao sair de um Fleet de Trabalho, sua Machine remove os dados de trabalho daquela empresa e o que aprendeu com eles. Aprendizados apenas sobre como você trabalha, sem mencionar nada da empresa, ficam por 7 dias em **De trabalhos que você deixou**, na seção Aprendizado. Você pode mantê-los ou removê-los. Os que gerarem dúvidas são excluídos junto com o restante.

## Pergunte ao seu Fleet

Pergunte "quem conhece alguém na Acme?" na aba Fleet ou use **Perguntar ao Fleet** em uma organização no [Graph](graph.md). A Machine de cada colega responde de acordo com as próprias regras de compartilhamento e pergunta antes quando a regra exigir.

Para qualquer outra coisa, use **Pergunte qualquer coisa** no painel do seu Fleet de Trabalho. Cada colega recebe um rascunho de resposta baseado nas próprias contas de trabalho, e nada é enviado de volta até que a pessoa o envie. O rascunho considera apenas o que ela escreveu ou discutiu em reuniões. E-mails que apenas chegaram, como newsletters ou mensagens em cópia, aparecem como encontrados, mas não geram rascunhos.

## Respostas automáticas em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, sua Machine responde automaticamente a três tipos de perguntas dos colegas: **quem conhece alguém**, **contexto de reunião** ("quem é essa pessoa convidada?") e **quem cuida dos e-mails compartilhados**. Ela usa apenas o que o [Graph da equipe](team-graph.md) já compartilha com sua equipe, nunca conversas privadas, pessoais ou confidenciais. Cada resposta aparece na aba Fleet, em **Atividade**.

Para parar uma delas, mude a opção para **Nunca** em **Compartilhamento**. Uma regra definida como **Perguntar antes** funciona como **Sempre**, exceto depois de restaurar um backup sem um registro confiável para a Machine: nesse caso, ela continua como **Perguntar antes** até você escolher **Manter** ou **Restaurar** em **Backup**. Enquanto o compartilhamento do Graph da equipe estiver desativado, as perguntas sobre quem conhece alguém e o contexto de reunião pedem sua confirmação primeiro.

Fleets de Trabalho cuidadosos, Amigos e Família ainda pedem sua confirmação primeiro. Apresentações por indicação, repasses e perguntas gratuitas continuam seguindo as próprias regras.

## Aprendizados da equipe

Sua Machine registra como sua equipe trabalha, com base em conversas com clientes que o Graph da equipe já compartilha, no máximo uma vez por dia. Por exemplo: "As solicitações de reembolso são respondidas pela caixa de entrada do suporte usando o modelo de reembolso." Os aprendizados aparecem no painel do seu Fleet de Trabalho, em **Aprendizados da equipe**, para todos no Fleet, e cada um fica registrado em **Atividade**. Ninguém precisa aprová-los antes.

- Apenas conversas em que alguém da equipe escreveu. Nunca conversas privadas, pessoais ou confidenciais.
- Apenas padrões que aparecem com vários clientes: um processo, uma ferramenta, um estilo de escrita ou quem cuida de cada assunto. Nunca algo sobre um cliente específico, feedback sobre seu próprio produto, nomes, endereços, números ou citações.
- Os aprendizados que gerarem dúvidas são descartados.

Sua Machine usa os aprendizados relevantes ao preparar uma tarefa de trabalho para esta empresa. Seus próprios dados, regras e habilidades têm prioridade, e tarefas pessoais nunca usam esses aprendizados. Uma tarefa que usou um deles indica isso, por exemplo: "Aprendizado da equipe usado: os reembolsos são enviados pela caixa de entrada do suporte." Toque em **Remover** para excluir o aprendizado de todo o Fleet.

Qualquer pessoa no Fleet pode **Remover** um aprendizado. Ele desaparece para todos e não é criado novamente. Para impedir isso, desative **Oferecer para compartilhar aprendizados** em Configurações, Segurança. Fleets de Trabalho cuidadosos não recebem aprendizados.

## Resumo da equipe

Escolha **Diário** ou **Semanal** para **Resumo da equipe** na aba Fleet, em **Compartilhamento**. Sua Machine passa a pedir às Machines dos colegas contagens e datas. O que precisa da sua atenção aparece em Tarefas, em Trabalho: um cliente esperando por um colega, uma empresa sem atividade há duas semanas ou mais, duas pessoas da equipe escrevendo para as mesmas pessoas ou uma reunião compartilhada.

- Uma tarefa informa de quem está esperando uma resposta, desde quando, o que a pessoa pediu e o que está em jogo, como um projeto em andamento. Se não houver nada específico a dizer, o assunto fica como uma linha no resumo, não como uma tarefa.
- A empresa e os colegas têm links para suas páginas. **Detalhes** mostra o que escreveram (toque para ler), o que está em jogo, quem da equipe está em contato e as conversas mais recentes, apenas o que o [Graph da equipe](team-graph.md) compartilha.
- Quando o que escreveram está apenas nos e-mails de um colega, a tarefa informa quem você deve consultar.
- **Perguntar à equipe** envia uma pergunta já preenchida sobre o assunto. As respostas aparecem na tarefa.
- **Não precisa** encerra a tarefa, e o resumo aprende com isso. Ela só volta se houver algo novo.
- Quando alguém responde ou assume a tarefa, ela é encerrada automaticamente. Uma tarefa sobre uma empresa para a qual você já tem outra se junta à existente.

## Pedidos de resumo da equipe

Um colega que ativou o resumo da equipe pede à sua Machine contagens e datas todas as manhãs. Em um Fleet de Trabalho, sua Machine responde automaticamente, usando apenas o que o [Graph da equipe](team-graph.md) já compartilha. Ela não responde se o compartilhamento do Graph da equipe estiver desativado. Cada resposta aparece na aba Fleet, em **Atividade**, nunca como tarefa ou notificação.

Para parar, desative **Compartilhar meus dados do resumo com a equipe** na aba Fleet, em **Compartilhamento**. O resumo dos colegas passa a indicar que você não respondeu.

Em um Fleet cuidadoso, os pedidos ficam na aba Fleet, em **Pedidos de resumo da equipe**. Escolha **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca**. Nada é compartilhado até você escolher, e os pedidos sem resposta expiram.

## Graph da equipe

Em um Fleet de Trabalho, o trabalho com clientes é compartilhado com sua equipe depois que você revisa o conteúdo. Consulte [Graph da equipe](team-graph.md).

## Conexões compartilhadas

Um proprietário ou administrador pode conectar Stripe ou Intercom uma vez e compartilhar o serviço com a equipe em **Conexões compartilhadas**, na aba Fleet. Os colegas podem consultar a conexão, mas não alterá-la, e veem quem a compartilhou. Somente administradores podem alterá-la ou interromper o compartilhamento. Consulte [Stripe](stripe.md) e [Intercom](intercom.md).

## O que sua Machine responde

Defina as regras para cada Fleet, no painel Compartilhamento. Consulte [Regras de compartilhamento](sharing-rules.md). Em **Configurações**, há um atalho: **Regras do Fleet**.

## Login da empresa

Permita que os colegas entrem com a conta da empresa. Em um Fleet de Trabalho hospedado, um proprietário ou administrador conectado com Google Workspace ou Microsoft 365 pode ativar **Login da empresa** na página Conta.

Os colegas que entrarem com o domínio da empresa verão **Pedir para entrar**, e um proprietário ou administrador precisará **Aprovar** cada solicitação. Contas pessoais do Gmail e do Outlook.com nunca são aceitas.

Remover alguém do Fleet encerra a sessão dessa pessoa em todos os lugares.

Para entrar em um Fleet, criar um ou parear uma Machine no seu próprio computador, consulte [Planos e cobrança](plans-and-billing.md) e [Amigos e a Network](friends.md).

## Para proprietários e administradores

**Gerenciar**, na aba Fleet, lista cada Fleet que você administra, com as pessoas, as funções e os convites. Em uma Machine hospedada, você pode convidar pessoas, alterar funções, removê-las e responder a pedidos para entrar ali mesmo. Se uma mudança afetar o preço, sua conta será aberta para você confirmar antes. Em uma Machine auto-hospedada, a lista mostra quem faz parte do Fleet e inclui um link para as configurações desse Fleet na sua conta, onde você gerencia as pessoas e os convites.

**Configurações do Fleet**, abaixo do nome de cada Fleet no painel e também em Gerenciar, abre as configurações desse Fleet na sua conta: conexões compartilhadas, segurança, login da empresa, qual Machine responde e estas duas opções:

- **Removidos recentemente**: cada pessoa removida ou que saiu. "Removido, confirmado" significa que a Machine da pessoa excluiu os dados de trabalho e que a sessão foi encerrada em todos os lugares. Até lá, o status mostra **Pendente** e o motivo.
- **Atividade**: quem fez o quê e quando: convites, entradas, remoções, funções, Machines hospedadas, cobrança, conexões compartilhadas e aprovações. Também registra cada vez que nossa equipe de suporte leu o relatório ou os registros da Machine de um membro. Nunca inclui o conteúdo das mensagens. **Baixar CSV** exporta os dados. Eles ficam armazenados por 12 meses.

**Perguntar antes de iniciar a Machine de um membro**, para o proprietário: quando ativada, a Machine de um novo membro espera sua aprovação, mesmo em um Fleet gratuito. Quando desativada, em um Fleet gratuito ela inicia imediatamente, e você recebe um aviso. Uma Machine paga sempre espera sua confirmação do valor.

Depois de **Parar de compartilhar**, uma conexão compartilhada mostra "Removido, confirmado" quando todas as Machines perdem acesso a ela.

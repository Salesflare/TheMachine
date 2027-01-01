---
title: Fleets
area: fleet
summary: Um Fleet de Trabalho para sua equipe, um Fleet da Família para sua casa. Machines que ajudam umas às outras, de acordo com suas regras de compartilhamento.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 95072f762532d382
---
Um Fleet permite que sua Machine trabalhe com as Machines da sua equipe, família ou amigos pela The Machine Network. O que elas dizem umas às outras é criptografado de ponta a ponta, e sua Machine só responde de acordo com suas regras.

Com a versão 2 do formato de mensagens da Network, as Machines usam uma troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768) para proteger novas mensagens caso alguém as salve para descriptografá-las mais tarde. Machines mais antigas ainda podem receber mensagens na versão 1, que usa apenas X25519.

## Tipos de Fleet

- **Fleet de Trabalho**: sua equipe. Repasse trabalhos, pergunte quem conhece alguém, consiga apresentações e receba um resumo da equipe.
- **Fleet da Família**: até 6 pessoas. Quando todos estiverem disponíveis, tarefas e planos compartilhados, além de perguntas para a Machine de cada pessoa. Grátis; as Machines hospedadas nele têm preço para famílias. Consulte [Família](family.md).
- **Amigos**: qualquer pessoa na The Machine, uma de cada vez. Grátis. Consulte [Amigos](friends.md).

## A aba Fleet

Em uma Machine hospedada, ela está sempre visível. No seu próprio computador, aparece quando você entra em um Fleet. Há um painel para cada Fleet, além de Amigos, Network, Compartilhamento e Atividade. Donos e admins também têm **Gerenciar**, e um Fleet de Trabalho que compartilha seu Graph mostra **O que é compartilhado**.

## Quanto custa, sair e criar um Fleet

Abaixo do nome de cada Fleet, **Quanto custa** mostra o custo da Machine de cada pessoa e o total, quem paga pela sua Machine e, para o dono, os detalhes de cobrança do Fleet. **Sair deste Fleet** permite sair. Antes, o dono precisa transferir o Fleet para outra pessoa. **Criar outro Fleet** inicia um novo. Ainda não está em um Fleet? **Criar um Fleet** fica em **Amigos**.

Em uma Machine hospedada, elas abrem direto no app, e um Fleet novo leva direto à tela de convite.

Qualquer coisa que altere o valor pago por alguém (começar a pagar, pagar pela sua Machine, trocar o cartão, acessar faturas, cancelar ou sair de um Fleet que paga pela sua Machine) abre a etapa correspondente da sua conta, onde você pode confirmar o valor antes. Em uma Machine auto-hospedada, abre sua conta em uma nova aba, onde você entra.

Quando você sai de um Fleet de Trabalho, sua Machine remove os dados de trabalho daquela empresa e o que aprendeu com eles. As contas das outras empresas continuam, assim como qualquer conta sobre a qual ela não tenha certeza. O e-mail que você receber informa quais são essas contas.

Também são removidos os dados de contas daquela empresa que você desconectou antes, mas somente quando sua Machine tem certeza de que vieram todos daquela conta. Para contas que você conectou antes do fim de dezembro de 2026, ela não pode ter certeza, então os dados que elas trouxeram continuam. O e-mail não informa quais são essas contas.

Aprendizados apenas sobre como você trabalha, sem mencionar a empresa, ficam por 7 dias em **De trabalhos que você deixou**, em Aprendizado: você pode mantê-los ou removê-los. Os que gerarem dúvida são excluídos junto com o restante.

## Pergunte ao seu Fleet

Pergunte "quem conhece alguém na Acme?" na aba Fleet ou selecione **Perguntar ao Fleet** em uma organização no [Graph](graph.md). A Machine de cada colega responde de acordo com as próprias regras de compartilhamento e pergunta primeiro quando a regra exigir.

Para qualquer outra coisa, use **Pergunte qualquer coisa** no painel do seu Fleet de Trabalho. Cada colega recebe um rascunho de resposta com base nas próprias contas de trabalho, e nada é compartilhado até que a pessoa envie. O rascunho considera apenas o que ela escreveu ou discutiu em reuniões. Mensagens que apenas chegaram, como newsletters ou e-mails em cópia, aparecem como encontradas, mas não geram rascunhos.

## Respostas automáticas em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, sua Machine responde automaticamente a três tipos de perguntas dos colegas: **quem conhece alguém**, **contexto de reunião** ("quem é essa pessoa convidada?") e **quem cuida dos e-mails compartilhados**. Ela usa somente o que o [Graph da equipe](team-graph.md) já compartilha com sua equipe, nunca conversas privadas, pessoais ou sensíveis. Cada resposta aparece na aba Fleet, em **Atividade**.

Para desativar uma delas, selecione **Nunca** em **Compartilhamento**. Uma regra definida como **Perguntar antes** funciona como **Sempre**, exceto depois de uma restauração que você escolheu executar sem um registro confiável para a Machine. Nesse caso, ela continua em **Perguntar antes** até você selecionar **Manter** ou **Restaurar** em **Backup**. Quando o compartilhamento do Graph da equipe está desativado, sua Machine pergunta primeiro sobre quem conhece alguém e o contexto de reuniões.

Fleets de Trabalho com segurança cuidadosa, Amigos e Fleets da Família ainda perguntam primeiro. Apresentações, repasses e perguntas gratuitas continuam seguindo as próprias regras.

## Aprendizados da equipe

Sua Machine registra como sua equipe trabalha, com base em conversas com clientes que o Graph da equipe já compartilha, no máximo uma vez por dia. Por exemplo: "As solicitações de reembolso são respondidas pela caixa de entrada do suporte usando o modelo de reembolso." Os aprendizados aparecem no painel do seu Fleet de Trabalho, em **Aprendizados da equipe**, visíveis para todas as pessoas no Fleet. Cada um também fica registrado em **Atividade**. Ninguém é consultado antes.

- Somente conversas em que alguém da sua equipe escreveu. Nunca conversas privadas, pessoais ou sensíveis.
- Somente o que se aplica a vários clientes: um processo, uma ferramenta, um estilo de escrita ou quem cuida de cada assunto. Nunca algo sobre um único cliente, comentários sobre seu próprio produto, nomes, endereços, números ou citações.
- Os aprendizados que gerarem dúvida são descartados.

Sua Machine usa os aprendizados relevantes ao preparar uma tarefa de trabalho para essa empresa. Seus dados, regras e habilidades têm prioridade, e as tarefas pessoais nunca usam esses aprendizados. Uma tarefa que usou um deles informa isso, por exemplo: "Usou um aprendizado da equipe: os reembolsos são enviados pela caixa de entrada do suporte." Toque em **Remover** para excluí-lo de todo o Fleet.

Qualquer pessoa no Fleet pode **Remover** um aprendizado. Ele é removido para todos e não é criado novamente. Para impedir isso, desative **Ajudar a melhorar a The Machine** em Configurações, em Segurança. Fleets de Trabalho com segurança cuidadosa não recebem aprendizados.

## Resumo da equipe

Selecione **Diário** ou **Semanal** para **Resumo da equipe** na aba Fleet, em **Compartilhamento**. Sua Machine pede então às Machines dos colegas as quantidades e as datas. O que precisa da sua atenção aparece em Tarefas, em Trabalho: um cliente aguardando resposta de um colega, uma empresa sem atividade por duas semanas ou mais, duas pessoas da equipe escrevendo para as mesmas pessoas ou uma reunião compartilhada.

- A tarefa informa quem precisa agir, desde quando, o que foi solicitado e o que está em jogo, como um projeto em andamento. Se não houver nada específico a dizer, o item continua como uma linha no resumo, não como uma tarefa.
- A empresa e os colegas têm links para suas páginas. **Detalhes** mostra o que escreveram (toque para ler), o que está em jogo, quem da equipe está em contato e as conversas mais recentes, somente o que o [Graph da equipe](team-graph.md) compartilha.
- Se o que escreveram estiver apenas no e-mail de um colega, a tarefa informa quem consultar.
- **Perguntar à equipe** envia uma pergunta pronta sobre o assunto. As respostas aparecem na tarefa.
- **Não precisa** encerra a tarefa e o resumo aprende com isso. Ela só volta a aparecer se houver algo novo.
- Quando alguém responde ou assume a tarefa, ela é encerrada automaticamente. Uma tarefa sobre uma empresa para a qual você já tem uma tarefa se junta a ela.

## Pedidos de resumo da equipe

Um colega que ativou o resumo da equipe pede à sua Machine quantidades e datas todas as manhãs. Em um Fleet de Trabalho, sua Machine responde automaticamente, usando somente o que o [Graph da equipe](team-graph.md) já compartilha, e não responde enquanto o compartilhamento do Graph da equipe estiver desativado. Cada resposta aparece na aba Fleet, em **Atividade**, nunca como tarefa ou notificação.

Para desativar esse recurso, desative **Compartilhar meus dados do resumo com a equipe** na aba Fleet, em **Compartilhamento**. O resumo do colega passa a indicar que você não respondeu.

Em um Fleet com segurança cuidadosa, os pedidos ficam na aba Fleet, em **Pedidos de resumo da equipe**: **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca**. Nada é compartilhado até você escolher, e os pedidos sem resposta expiram.

## Graph da equipe

Em um Fleet de Trabalho, o trabalho com clientes é compartilhado com sua equipe depois que você o revisa. Consulte [Graph da equipe](team-graph.md).

## Conexões compartilhadas

Proprietários e admins do Fleet configuram e gerenciam Stripe e Intercom em **Conexões compartilhadas** na aba Fleet. Os destinatários têm acesso somente para leitura e podem ver quem concedeu o acesso. Consulte [Stripe](stripe.md) e [Intercom](intercom.md) para saber como configurar e remover conexões.

Confira os e-mails das contas ao escolher os destinatários. Os selos **Admin** e **Proprietário** correspondem à lista de Pessoas.

## O que sua Machine responde

Configure isso para cada Fleet, no painel Compartilhamento. Consulte [Regras de compartilhamento](sharing-rules.md). **Configurações** tem um atalho: **Regras do Fleet**.

## Login da empresa

Permita que seus colegas entrem usando a conta da empresa. Em um Fleet de Trabalho hospedado, um proprietário ou admin conectado com Google Workspace ou Microsoft 365 pode ativar **Login da empresa** em **Gerenciar**, na aba Fleet, ou na página Conta.

Os colegas que entrarem usando o domínio da empresa verão **Pedir para entrar** no alto da aba Fleet. Um proprietário ou admin precisa **Aprovar** cada solicitação. **Agora não** oculta a opção por um tempo. Contas pessoais do Gmail e Outlook.com não são aceitas.

Remover alguém do Fleet desconecta essa pessoa de todos os lugares.

Para entrar em um Fleet, criar um ou parear uma Machine no seu próprio computador, consulte [Planos e cobrança](plans-and-billing.md) e [Amigos e a Network](friends.md).

## Para proprietários e admins

**Gerenciar**, na aba Fleet, lista cada Fleet que você administra: as pessoas, as funções delas e os convites. Em uma Machine hospedada, você pode convidar pessoas, alterar funções, removê-las e responder a solicitações para entrar, tudo ali mesmo. Uma alteração que afete o preço abre sua conta para você confirmar primeiro. Em uma Machine auto-hospedada, a tela mostra quem faz parte do Fleet e inclui um link para as configurações dele na sua conta, onde você gerencia as pessoas e os convites.

Em uma Machine hospedada, Gerenciar também mostra as configurações de cada Fleet, com um botão para cada opção:

- **Segurança: Cuidadoso**: consulte [Níveis de segurança](security-levels.md). Ao ativar, a Machine pergunta primeiro.
- **Perguntar antes de iniciar a Machine de um membro**, para o proprietário: ativada, a Machine de um novo membro aguarda sua autorização, mesmo em um Fleet gratuito. Desativada, em um Fleet gratuito, ela inicia imediatamente e você recebe um aviso. Uma Machine paga sempre aguarda sua confirmação do valor.
- **Login da empresa**: consulte acima.

Abaixo delas:

- **Removidos recentemente**: cada pessoa removida ou que saiu. "Confirmado" significa que a Machine da pessoa excluiu os dados de trabalho e que ela foi desconectada de todos os lugares. Até lá, aparece **Pendente** e o motivo.
- **Atividade**: quem fez o quê e quando: convites, entradas, remoções, funções, Machines hospedadas, cobrança, conexões compartilhadas e aprovações. Também registra sempre que nossa equipe de suporte lê o relatório da Machine de um membro ou os registros dela. Nunca inclui o conteúdo das mensagens. **Baixar CSV** exporta os dados. Eles ficam armazenados por 12 meses.

Com uma Machine hospedada e outra auto-hospedada, **Sua Machine nele**, no painel de cada Fleet, permite escolher qual delas responde por você naquele Fleet. Uma opção que adiciona o custo de Network de uma Machine auto-hospedada abre sua conta para você confirmar primeiro.

**Próximo responsável**, em Gerenciar, pergunta uma vez ao proprietário quem assumirá o Fleet caso ele exclua a conta.

**Configurações do Fleet**, abaixo do nome de cada Fleet no painel e em **Gerenciar**, abre as configurações acima para o dono ou admin em uma Machine hospedada. Para um membro e em seu próprio computador, abre as configurações desse Fleet na sua conta.

Depois de **Parar de compartilhar**, uma conexão compartilhada mostra "Removido, confirmado" quando todas as Machines perdem o acesso a ela.

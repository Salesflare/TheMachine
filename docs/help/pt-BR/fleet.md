---
title: Fleets
area: fleet
summary: Um Fleet de Trabalho para sua equipe, um Fleet da Família para sua casa. Machines que ajudam umas às outras, de acordo com suas regras de compartilhamento.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: fb342153e5bf35f5
---
Um Fleet permite que sua Machine trabalhe com as Machines da sua equipe, família ou amigos pela The Machine Network. O que elas compartilham é criptografado de ponta a ponta, e sua Machine só responde de acordo com suas regras.

Com a versão 2 do formato de mensagens da Network, as Machines usam troca híbrida de chaves pós-quântica (X25519 + ML-KEM-768) para proteger novas mensagens caso alguém as salve para descriptografá-las mais tarde. Machines mais antigas ainda podem receber mensagens com a versão 1, que usa apenas X25519.

## Tipos de Fleet

- **Fleet de Trabalho**: sua equipe. Repasse trabalho, pergunte quem conhece alguém, peça apresentações e receba um resumo da equipe.
- **Fleet da Família**: até 6 pessoas. Quando todos estiverem livres, compartilhem tarefas e planos, e façam perguntas à Machine uns dos outros. É grátis; Machines hospedadas nele têm preço de família. Veja [Família](family.md).
- **Amigos**: qualquer pessoa na The Machine, uma por vez. É grátis. Veja [Amigos](friends.md).

## A aba Fleet

Ela aparece quando você entra em um Fleet, com um painel para cada Fleet, seguido de Amigos, Network, Compartilhamento e Atividade. Proprietários e admins também têm **Gerenciar**, e um Fleet de Trabalho que compartilha seu Graph tem **O que é compartilhado**.

## Quanto custa, como sair e como criar um Fleet

Abaixo do nome de cada Fleet, **Quanto custa** mostra o custo da Machine de cada pessoa e o total, quem paga pela sua Machine e, para o proprietário, os dados de cobrança do Fleet. **Sair deste Fleet** remove você dele; antes, o proprietário precisa transferir a propriedade para outra pessoa. **Criar outro Fleet** inicia um novo Fleet.

Em uma Machine hospedada, essas opções abrem direto no app. Qualquer alteração que mude o que alguém paga, como começar a pagar, pagar pela sua própria Machine, trocar o cartão, consultar faturas, cancelar ou sair de um Fleet que paga pela sua Machine, abre essa etapa da sua conta, onde o valor é mostrado para você confirmar primeiro. Em uma Machine auto-hospedada, elas abrem sua conta em uma nova aba, onde você faz login.

Quando você sai de um Fleet de Trabalho, sua Machine remove os dados de trabalho daquela empresa e o que aprendeu com eles. Aprendizados apenas sobre como você trabalha, sem citar nada da empresa, ficam por 7 dias em **De trabalhos que você deixou**, em Aprendizado: você pode mantê-los ou removê-los. Os incertos são excluídos junto com o restante.

## Pergunte ao seu Fleet

Pergunte “quem conhece alguém na Acme?” na aba Fleet ou use **Perguntar ao Fleet** em uma organização no [Graph](graph.md). A Machine de cada colega responde de acordo com as próprias regras de compartilhamento e pergunta antes quando a regra exigir.

Para qualquer outra coisa, use **Pergunte qualquer coisa** no painel do Fleet de Trabalho. Cada colega recebe um rascunho de resposta com base nas próprias contas de trabalho, e nada é compartilhado até que a pessoa envie. O rascunho considera apenas o que ela escreveu ou sobre o que participou de reuniões. E-mails apenas recebidos, como newsletters ou mensagens em cópia, aparecem como encontrados, mas não geram rascunhos.

## Respostas automáticas em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, sua Machine responde automaticamente a três tipos de perguntas dos colegas: **quem conhece alguém**, **contexto de reunião** (“quem é essa pessoa convidada?”) e **quem cuida dos e-mails compartilhados**. Ela usa apenas o que o [Graph da equipe](team-graph.md) já compartilha com sua equipe, nunca conversas privadas, pessoais ou confidenciais. Cada resposta aparece na aba Fleet, em **Atividade**.

Para parar isso, escolha **Nunca** em **Compartilhamento**. Uma regra definida como **Perguntar antes** funciona como **Sempre**, exceto depois de restaurar um backup sem um diário em que a Machine possa confiar. Nesse caso, ela continua em **Perguntar antes** até você escolher **Manter** ou **Restaurar** em **Backup**. Enquanto o compartilhamento do Graph da equipe estiver desativado, as perguntas sobre quem conhece alguém e o contexto de reunião serão feitas a você primeiro.

Fleets com segurança cuidadosa, Amigos e Famílias sempre perguntam a você primeiro. Apresentações, repasses e perguntas gratuitas seguem suas próprias regras.

## Aprendizados da equipe

Sua Machine registra como sua equipe trabalha, com base em conversas com clientes que o Graph da equipe já compartilha, no máximo uma vez por dia. Por exemplo: “Os pedidos de reembolso são respondidos pela caixa de entrada do suporte usando o modelo de reembolso.” Eles aparecem no painel do Fleet de Trabalho, em **Aprendizados da equipe**, para todos no Fleet, e cada um é registrado em **Atividade**. Ninguém precisa aprovar antes.

- Apenas conversas em que alguém da sua equipe escreveu. Nunca conversas privadas, pessoais ou confidenciais.
- Apenas informações que se repetem com vários clientes: um processo, uma ferramenta, um estilo de escrita ou quem cuida de cada coisa. Nunca algo sobre um único cliente, comentários sobre seu próprio produto, nomes, endereços, números ou citações.
- Aprendizados incertos são descartados.

Sua Machine usa os aprendizados pertinentes ao preparar uma tarefa de trabalho para essa empresa. Seus dados, regras e habilidades vêm primeiro, e tarefas pessoais nunca usam esses aprendizados. Uma tarefa que usou um deles informa isso, por exemplo: “Usou um aprendizado da equipe: os reembolsos são enviados pela caixa de entrada do suporte.” Toque em **Remover** para excluí-lo de todo o Fleet.

Qualquer pessoa no Fleet pode **Remover** um aprendizado. Ele desaparece para todos e não é criado novamente. Para impedir isso, desative **Oferecer para compartilhar aprendizados** em Configurações, Segurança. Fleets de Trabalho com segurança cuidadosa não recebem aprendizados.

## Resumo da equipe

Escolha **Diário** ou **Semanal** para **Resumo da equipe** na aba Fleet, em **Compartilhamento**. Sua Machine pede então às Machines dos colegas totais e datas. O que precisa da sua atenção aparece em Tarefas, em Trabalho: um cliente aguardando um colega, uma empresa sem atividade há duas semanas ou mais, duas pessoas da equipe escrevendo para os mesmos contatos ou uma reunião compartilhada.

- A tarefa informa quem precisa agir, desde quando, o que foi pedido e o que está em jogo, como um projeto em andamento. Se não houver algo específico a dizer, ela fica como uma linha no resumo, sem virar uma tarefa.
- A empresa e os colegas têm links para suas páginas. **Detalhes** mostra o que escreveram (toque para ler), o que está em jogo, quem da equipe está em contato e as conversas mais recentes, apenas o que o [Graph da equipe](team-graph.md) compartilha.
- Se o que escreveram estiver apenas no e-mail de um colega, a tarefa informa quem você deve consultar.
- **Perguntar à equipe** envia uma pergunta já preenchida sobre o assunto. As respostas aparecem na tarefa.
- **Não precisa** fecha a tarefa, e o resumo aprende com isso. Ela só volta se houver algo novo.
- Quando alguém responde ou assume a tarefa, ela fecha automaticamente. Uma tarefa sobre uma empresa para a qual você já tem uma tarefa é adicionada a essa tarefa.

## Pedidos de resumo da equipe

Todas as manhãs, um colega com o resumo da equipe ativado pede à sua Machine totais e datas. Em um Fleet de Trabalho, sua Machine responde automaticamente apenas com o que o [Graph da equipe](team-graph.md) já compartilha, e não responde enquanto o compartilhamento do Graph da equipe estiver desativado. Cada resposta aparece na aba Fleet, em **Atividade**, nunca como tarefa ou notificação.

Para interromper o compartilhamento, desative **Compartilhar meus dados do resumo com a equipe** na aba Fleet, em **Compartilhamento**. No resumo, os colegas verão que você não respondeu.

Em um Fleet com segurança cuidadosa, os pedidos ficam na aba Fleet, em **Pedidos de resumo da equipe**. Você pode escolher **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca**. Nada é compartilhado até você escolher, e os pedidos sem resposta expiram.

## Graph da equipe

Em um Fleet de Trabalho, o trabalho com clientes é compartilhado com sua equipe depois que você o revisa. Veja [Graph da equipe](team-graph.md).

## Conexões compartilhadas

Os proprietários e admins do Fleet configuram e gerenciam Stripe e Intercom em **Conexões compartilhadas**, na aba Fleet. Os destinatários têm acesso somente para leitura e podem ver quem concedeu o acesso. Veja [Stripe](stripe.md) e [Intercom](intercom.md) para saber como configurar e remover conexões.

Confira os e-mails das contas ao escolher os destinatários. Os selos **Admin** e **Proprietário** correspondem à lista de Pessoas.

## O que sua Machine responde

Defina isso para cada Fleet no painel Compartilhamento. Veja [Regras de compartilhamento](sharing-rules.md). **Configurações** inclui um atalho: **Regras do Fleet**.

## Login da empresa

Permita que colegas entrem com a conta da empresa. Em um Fleet de Trabalho hospedado, um proprietário ou admin conectado ao Google Workspace ou Microsoft 365 pode ativar **Login da empresa** em **Gerenciar**, na aba Fleet, ou na página Conta.

Os colegas que entrarem com o domínio da empresa verão **Pedir para entrar** no topo da aba Fleet. Um proprietário ou admin precisa **Aprovar** cada pedido. **Agora não** oculta a opção por um tempo. Contas pessoais do Gmail e do Outlook.com nunca são aceitas.

Remover alguém do Fleet desconecta essa pessoa de todos os lugares.

Para entrar em um Fleet, criar um Fleet ou parear uma Machine no seu próprio computador, veja [Planos e cobrança](plans-and-billing.md) e [Amigos e a Network](friends.md).

## Para proprietários e admins

**Gerenciar**, na aba Fleet, mostra cada Fleet que você administra: as pessoas, suas funções e os convites. Em uma Machine hospedada, você pode convidar pessoas, alterar funções, removê-las e responder a pedidos para entrar ali mesmo. Uma alteração que afete o preço abre sua conta para você confirmar primeiro. Em uma Machine auto-hospedada, você vê quem está no Fleet e um link para as configurações dele na sua conta, onde pode gerenciar pessoas e convites.

Em uma Machine hospedada, Gerenciar também mostra as configurações de cada Fleet, com uma opção para cada item:

- **Segurança Cuidadoso**: veja [Níveis de segurança](security-levels.md). Ao ativar essa opção, será necessário aprovar antes.
- **Perguntar antes de iniciar a Machine de um membro**, para o proprietário: ativada, a Machine de um novo membro aguarda sua aprovação, mesmo em um Fleet gratuito. Desativada, ela é iniciada imediatamente em um Fleet gratuito, e você recebe um aviso. Uma Machine paga sempre aguarda você confirmar o valor.
- **Login da empresa**: veja acima.

Abaixo deles:

- **Removidos recentemente**: cada pessoa removida ou que saiu. “Confirmado” significa que a Machine da pessoa excluiu os dados de trabalho e ela foi desconectada de todos os lugares. Até isso acontecer, o status será **Pendente**, com o motivo.
- **Atividade**: quem fez o quê e quando: convites, entradas, remoções, alterações de função, Machines hospedadas, cobranças, conexões compartilhadas e aprovações. Também registra todas as vezes que nossa equipe de suporte leu o relatório ou os registros da Machine de alguém. Nunca inclui o conteúdo das mensagens. **Baixar CSV** exporta os dados. Eles são mantidos por 12 meses.

Em uma configuração com uma Machine hospedada e outra auto-hospedada, **Sua Machine nele**, no painel de cada Fleet, permite escolher qual responde por você ali. Se a opção adicionar o custo de Network de uma Machine auto-hospedada, sua conta será aberta para você confirmar primeiro.

**Configurações do Fleet**, abaixo do nome de cada Fleet no painel e em Gerenciar, abre as configurações desse Fleet na sua conta: conexões compartilhadas e, em uma Machine auto-hospedada, também as configurações acima.

Depois de **Parar de compartilhar**, uma conexão compartilhada mostra “Removida, confirmado” quando todas as Machines perderem acesso a ela.

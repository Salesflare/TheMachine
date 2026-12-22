---
title: Fleets
area: fleet
summary: Um Fleet de Trabalho para sua equipe, um Fleet da Família para sua casa. Machines que ajudam umas às outras, de acordo com suas regras de compartilhamento.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 9c916795c9e6286d
---
Um Fleet permite que sua Machine trabalhe com as Machine da sua equipe, família ou amigos pela The Machine Network. O que elas compartilham é criptografado de ponta a ponta, e sua Machine só responde de acordo com suas regras.

Com a versão 2 do formato de mensagens da Network, as Machine usam uma troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768) para proteger novas mensagens, caso alguém as salve para descriptografá-las mais tarde. Machine mais antigas ainda podem receber mensagens com a versão 1, que usa apenas X25519.

## Tipos de Fleet

- **Fleet de Trabalho**: sua equipe. Passe tarefas adiante, pergunte quem conhece alguém, consiga apresentações e receba um resumo da equipe.
- **Fleet da Família**: até 6 pessoas. Quando todos estiverem livres, compartilhem tarefas e planos e façam perguntas à Machine uns dos outros. É grátis; as Machine hospedadas nele têm preço familiar. Consulte [Família](family.md).
- **Amigos**: qualquer pessoa na The Machine, uma por vez. É grátis. Consulte [Amigos](friends.md).

## A aba Fleet

Ela aparece quando você entra em um Fleet, com um painel para cada Fleet, seguido de Amigos, Network, Compartilhamento e Atividade. Proprietários e admins também têm **Gerenciar**, e um Fleet de Trabalho que compartilha seu Graph tem **O que é compartilhado**.

## Quanto custa, como sair e como iniciar um Fleet

A opção **Quanto custa**, abaixo do nome de cada Fleet, mostra o custo da Machine de cada pessoa e o total, quem paga pela sua Machine e, para o proprietário, os detalhes de cobrança do Fleet. **Sair deste Fleet** permite sair dele. Se você for o proprietário, primeiro precisa passar o Fleet para outra pessoa. **Criar outro Fleet** inicia um novo Fleet.

Em uma Machine hospedada, as opções abrem direto no app. Qualquer ação que altere o que alguém paga, como começar a pagar, pagar pela sua Machine, alterar o cartão, ver faturas, cancelar ou sair de um Fleet que paga pela sua Machine, abre a etapa correspondente da sua conta, onde você confere o valor antes de confirmar. Em uma Machine auto-hospedada, elas abrem sua conta em uma nova aba, onde você faz login.

Quando você sai de um Fleet de Trabalho, sua Machine remove os dados de trabalho daquela empresa e o que aprendeu com eles. As contas das outras empresas continuam, assim como qualquer conta sobre a qual ela não tenha certeza. O e-mail que você receber vai indicar quais são. Aprendizados só sobre seu jeito de trabalhar, sem mencionar a empresa, ficam por 7 dias em **De trabalhos que você deixou**, em Aprendizado. Você pode mantê-los ou removê-los. Os que gerarem dúvida são excluídos junto com o restante.

## Pergunte ao seu Fleet

Pergunte “quem conhece alguém na Acme?” na aba Fleet ou use **Perguntar ao Fleet** em uma organização no [Graph](graph.md). A Machine de cada pessoa da equipe responde de acordo com as próprias regras de compartilhamento e pergunta antes quando a regra exigir.

Para qualquer outra coisa, use **Pergunte qualquer coisa** no painel do seu Fleet de Trabalho. Cada pessoa da equipe recebe um rascunho de resposta baseado nas próprias contas de trabalho, mas nada é compartilhado até que ela envie. O rascunho considera apenas o que ela escreveu ou discutiu em reuniões. E-mails que só chegaram, como newsletters ou mensagens em cópia, aparecem como encontrados, mas não geram rascunhos.

## Respostas automáticas em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, sua Machine responde automaticamente a três tipos de perguntas da equipe: **quem conhece alguém**, **contexto de reunião** (“quem é essa pessoa convidada?”) e **quem cuida dos e-mails compartilhados**. Ela usa apenas o que o [Graph da equipe](team-graph.md) já compartilha com sua equipe, nunca conversas privadas, pessoais ou confidenciais. Cada resposta aparece na aba Fleet, em **Atividade**.

Para desativar uma delas, escolha **Nunca** em **Compartilhamento**. Uma regra salva como **Perguntar antes** funciona como **Sempre**, exceto depois de uma restauração que você escolheu fazer sem um registro em que a Machine possa confiar. Nesse caso, ela continua em **Perguntar antes** até que você escolha **Manter** ou **Restaurar** em **Backup**. Enquanto o compartilhamento do Graph da equipe estiver desativado, as perguntas sobre quem conhece alguém e o contexto de reunião serão direcionadas a você primeiro.

Fleets de Trabalho com segurança Cuidadoso, Amigos e Fleets da Família continuam perguntando antes. Apresentações, repasses e perguntas gratuitas seguem suas próprias regras.

## Aprendizados da equipe

Sua Machine registra como sua equipe trabalha, com base nas conversas com clientes que o Graph da equipe já compartilha, no máximo uma vez por dia. Por exemplo: “Os pedidos de reembolso são respondidos pela caixa de entrada do suporte usando o modelo de reembolso”. Eles aparecem no painel do seu Fleet de Trabalho, em **Aprendizados da equipe**, para todas as pessoas do Fleet. Cada aprendizado também fica registrado em **Atividade**. Ninguém precisa aprovar antes.

- Apenas conversas em que alguém da sua equipe participou. Nunca conversas privadas, pessoais ou confidenciais.
- Apenas informações válidas para vários clientes: um processo, uma ferramenta, um estilo de escrita ou quem cuida de cada coisa. Nunca algo sobre um único cliente, feedback sobre seu próprio produto, nomes, endereços, números ou citações.
- Aprendizados que gerarem dúvida são descartados.

Sua Machine usa os aprendizados relevantes ao preparar uma tarefa de trabalho para esta empresa. Seus dados, regras e habilidades têm prioridade, e as tarefas pessoais nunca usam esses aprendizados. Uma tarefa que usou um aprendizado informa isso, por exemplo: “Aprendizado da equipe usado: os reembolsos são enviados pela caixa de entrada do suporte”. Toque em **Remover** para excluí-lo de todo o Fleet.

Qualquer pessoa no Fleet pode **Remover** um aprendizado. Ele desaparece para todos e não é criado novamente. Para impedir isso, desative **Oferecer para compartilhar aprendizados** em Configurações, Segurança. Fleets de Trabalho com segurança Cuidadoso não recebem aprendizados.

## Resumo da equipe

Escolha **Diário** ou **Semanal** para **Resumo da equipe** na aba Fleet, em **Compartilhamento**. Sua Machine pede às Machine das pessoas da equipe contagens e datas. O que precisa da sua atenção aparece em Tarefas, em Trabalho: um cliente esperando por alguém da equipe, uma empresa sem novidades há duas semanas ou mais, duas pessoas da equipe escrevendo para as mesmas pessoas ou uma reunião compartilhada.

- A tarefa informa quem precisa agir, desde quando, o que foi pedido e o que está em jogo, como um projeto em andamento. Se não houver algo específico a dizer, fica apenas no resumo, sem virar uma tarefa.
- A empresa e as pessoas da equipe têm links para as respectivas páginas. **Detalhes** mostra o que escreveram (toque para ler), o que está em jogo, quem da equipe está em contato e as conversas mais recentes, apenas o que o [Graph da equipe](team-graph.md) compartilha.
- Se o que escreveram estiver apenas no e-mail de alguém da equipe, a tarefa informa a quem perguntar.
- **Perguntar à equipe** envia uma pergunta sobre o assunto, já preenchida. As respostas aparecem na tarefa.
- **Não precisa** encerra a tarefa e ajuda o resumo a aprender. Ela só volta se houver algo novo.
- Quando alguém responde ou assume a tarefa, ela é encerrada automaticamente. Uma tarefa sobre uma empresa para a qual você já tem uma tarefa é adicionada àquela tarefa.

## Pedidos de resumo da equipe

Todas as manhãs, uma pessoa da equipe com o resumo ativado pede à sua Machine contagens e datas. Em um Fleet de Trabalho, sua Machine responde automaticamente usando apenas o que o [Graph da equipe](team-graph.md) já compartilha. Ela não responde enquanto o compartilhamento do Graph da equipe estiver desativado. Cada resposta aparece na aba Fleet, em **Atividade**, nunca como tarefa ou notificação.

Para desativar, escolha **Compartilhar meus dados do resumo com a equipe** na aba Fleet, em **Compartilhamento**. O resumo da outra pessoa vai mostrar que você não respondeu.

Em um Fleet com segurança Cuidadoso, os pedidos ficam na aba Fleet, em **Pedidos de resumo da equipe**. Você pode escolher **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca**. Nada é compartilhado até você escolher, e os pedidos sem resposta expiram.

## Graph da equipe

Em um Fleet de Trabalho, o trabalho com clientes é compartilhado com sua equipe depois que você confere. Consulte [Graph da equipe](team-graph.md).

## Conexões compartilhadas

Proprietários e admins do Fleet configuram e gerenciam Stripe e Intercom em **Conexões compartilhadas**, na aba Fleet. As pessoas que recebem acesso podem apenas visualizar e saber quem concedeu o acesso. Consulte [Stripe](stripe.md) e [Intercom](intercom.md) para saber como configurar e remover conexões.

Confira os e-mails das contas ao escolher quem recebe acesso. Os selos **Admin** e **Proprietário** correspondem à lista Pessoas.

## O que sua Machine responde

Configure por Fleet, no painel Compartilhamento. Consulte [Regras de compartilhamento](sharing-rules.md). Em **Configurações**, há um atalho: **Regras do Fleet**.

## Login da empresa

Permita que as pessoas da equipe entrem com a conta da empresa. Em um Fleet de Trabalho hospedado, um proprietário ou admin conectado com Google Workspace ou Microsoft 365 pode ativar **Login da empresa** em **Gerenciar**, na aba Fleet, ou na página Conta.

As pessoas da equipe que entrarem com o domínio da empresa verão **Pedir para entrar** na parte superior da aba Fleet. Um proprietário ou admin precisa **Aprovar** cada solicitação. **Agora não** oculta a opção por um tempo. Contas pessoais do Gmail e Outlook.com nunca são aceitas.

Remover alguém do Fleet encerra a sessão dessa pessoa em todos os lugares.

Para entrar em um Fleet, iniciar um ou conectar uma Machine no seu próprio computador, consulte [Planos e cobrança](plans-and-billing.md) e [Amigos e a Network](friends.md).

## Para proprietários e admins

**Gerenciar**, na aba Fleet, lista cada Fleet que você administra: as pessoas, suas funções e os convites. Em uma Machine hospedada, você pode convidar pessoas, alterar funções, removê-las e responder a pedidos para entrar, tudo ali mesmo. Se uma alteração afetar o preço, sua conta será aberta para que você confirme primeiro. Em uma Machine auto-hospedada, a lista mostra quem faz parte do Fleet e inclui um link para as configurações dele na sua conta, onde você pode gerenciar pessoas e convites.

Em uma Machine hospedada, Gerenciar também mostra as configurações de cada Fleet, com uma opção para cada item:

- **Segurança Cuidadoso**: consulte [Níveis de segurança](security-levels.md). Ao ativar, você precisa aprovar primeiro.
- **Perguntar antes de iniciar a Machine de uma pessoa**, para o proprietário: se estiver ativada, a Machine de uma nova pessoa espera sua aprovação, mesmo em um Fleet gratuito. Se estiver desativada, em um Fleet gratuito ela inicia imediatamente e você recebe um aviso. Uma Machine paga sempre espera você confirmar o valor.
- **Login da empresa**: veja acima.

Abaixo dessas opções:

- **Removidos recentemente**: cada pessoa removida ou que saiu. “Confirmado” significa que a Machine da pessoa excluiu os dados de trabalho e encerrou a sessão dela em todos os lugares. Até lá, aparece **Pendente** com o motivo.
- **Atividade**: quem fez o quê e quando: convites, entradas, remoções, funções, Machine hospedadas, cobranças, conexões compartilhadas e aprovações. Também registra cada vez que nossa equipe de suporte leu o relatório da Machine de alguém ou os registros dela. Nunca inclui o conteúdo das mensagens. **Baixar CSV** exporta o histórico. Os dados ficam armazenados por 12 meses.

Se você tiver uma Machine hospedada e uma auto-hospedada, **Sua Machine nele**, no painel de cada Fleet, permite escolher qual delas responde por você naquele Fleet. Se adicionar uma Machine auto-hospedada, o custo da Network será incluído e sua conta será aberta para você confirmar primeiro.

**Próximo responsável**, em Gerenciar, pergunta uma vez ao proprietário quem ficará responsável pelo Fleet caso ele exclua a conta.

**Configurações do Fleet**, abaixo do nome de cada Fleet no painel e em Gerenciar, abre as configurações daquele Fleet na sua conta: conexões compartilhadas e, em uma Machine auto-hospedada, também as configurações acima.

Depois de **Parar de compartilhar**, a conexão compartilhada mostra “Removido, confirmado” quando todas as Machine perderem o acesso a ela.

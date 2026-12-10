---
title: Fleets
area: fleet
summary: Um Fleet de Trabalho para sua equipe e um Fleet da Família para casa. Machines que ajudam umas às outras, de acordo com suas regras de compartilhamento.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: b61213d6b571b27d
---
Um Fleet permite que sua Machine trabalhe com as Machines da sua equipe, família ou amigos pela The Machine Network. O que elas dizem umas às outras é criptografado de ponta a ponta, e sua Machine só responde de acordo com suas regras.

Com a versão 2 do formato de mensagens da Network, as Machines usam uma troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768) para proteger novas mensagens caso alguém as salve para descriptografá-las mais tarde. Machines mais antigas ainda podem receber mensagens com a versão 1, que usa apenas X25519.

## Tipos de Fleet

- **Fleet de Trabalho**: sua equipe. Repasse trabalho, pergunte **quem conhece alguém**, peça apresentações e receba um resumo da equipe.
- **Fleet da Família**: até 6 pessoas. Quando todos estiverem livres, compartilhem tarefas e planos e façam perguntas à Machine uns dos outros. É grátis; Machines hospedadas nele têm preço familiar. Veja [Família](family.md).
- **Amigos**: qualquer pessoa no The Machine, uma de cada vez. É grátis. Veja [Amigos](friends.md).

## A aba Fleet

Ela aparece quando você entra em um Fleet, com um painel para cada Fleet, seguido de Amigos, Network, Compartilhamento e Atividade. Proprietários e admins também têm **Gerenciar**, e um Fleet de Trabalho que compartilha seu Graph tem **O que é compartilhado**.

## Custos, saída e criação de um Fleet

Abaixo do nome de cada Fleet, **Quanto custa** mostra as vagas, quem paga pela sua Machine e, para o proprietário, o cartão e as faturas do Fleet. **Sair deste Fleet** remove você dele; antes, o proprietário precisa passar a propriedade para outra pessoa. **Criar outro Fleet** inicia um novo Fleet.

Cada opção abre essa etapa da sua conta, e qualquer mudança de preço mostra o valor para você confirmar primeiro. Em uma Machine hospedada por você, elas abrem sua conta em uma nova aba, onde você faz login.

Quando você sai de um Fleet de Trabalho, sua Machine remove os dados de trabalho da empresa e o que aprendeu com ela. Aprendizados apenas sobre como você trabalha, sem mencionar a empresa, ficam por 7 dias em **De trabalhos que você deixou**, na seção Aprendizado. Você pode mantê-los ou removê-los. Os que gerarem dúvidas são excluídos junto com o restante.

## Pergunte ao seu Fleet

Pergunte “quem conhece alguém na Acme?” na aba Fleet ou selecione **Perguntar ao Fleet** em uma organização no [Graph](graph.md). A Machine de cada colega responde de acordo com as próprias regras de compartilhamento e pergunta antes quando a regra exige.

Para qualquer outra coisa, use **Pergunte qualquer coisa** no painel do seu Fleet de Trabalho. Cada colega recebe um rascunho de resposta baseado nas próprias contas de trabalho, e nada é enviado até que a pessoa envie. O rascunho considera apenas o que ela escreveu ou discutiu em reuniões. E-mails recebidos sem resposta, como newsletters ou e-mails em cópia, aparecem como encontrados, mas não geram rascunhos.

## Respostas automáticas em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, sua Machine responde automaticamente a três tipos de perguntas dos colegas: **quem conhece alguém**, **contexto de reunião** (“quem é essa pessoa convidada?”) e **quem cuida dos e-mails compartilhados**. Ela usa apenas o que o [Graph da equipe](team-graph.md) já compartilha com a equipe, nunca conversas privadas, pessoais ou confidenciais. Cada resposta aparece na aba Fleet, em **Atividade**.

Para parar uma delas, mude a opção para **Nunca** em **Compartilhamento**. Uma regra definida como **Perguntar antes** funciona como **Sempre**, exceto depois de uma restauração que você escolheu fazer sem um registro em que a Machine possa confiar. Nesse caso, ela permanece como **Perguntar antes** até você selecionar **Manter** ou **Restaurar** em **Backup**. Enquanto o compartilhamento do Graph da equipe estiver desativado, as perguntas sobre quem conhece alguém e o contexto de reunião serão feitas primeiro a você.

Fleets de Trabalho no modo cuidadoso, Amigos e Família ainda perguntam antes. Apresentações, repasses e perguntas gratuitas continuam seguindo as próprias regras.

## Aprendizados da equipe

Sua Machine registra como a equipe trabalha, com base nas conversas com clientes que o Graph da equipe já compartilha, no máximo uma vez por dia. Por exemplo: “As solicitações de reembolso são respondidas pela caixa de entrada do suporte usando o modelo de reembolso.” Eles aparecem no painel do seu Fleet de Trabalho, em **Aprendizados da equipe**, para todos no Fleet, e cada um é registrado em **Atividade**. Ninguém precisa aprovar antes.

- Apenas conversas em que alguém da equipe escreveu. Nunca conversas privadas, pessoais ou confidenciais.
- Apenas o que se repete com vários clientes: um processo, uma ferramenta, um estilo de escrita ou quem cuida de cada assunto. Nunca algo sobre um único cliente, comentários sobre seu próprio produto, nem nomes, endereços, números ou citações.
- Aprendizados que gerarem dúvidas são descartados.

Sua Machine usa os aprendizados relevantes ao preparar uma tarefa de trabalho para esta empresa. Seus dados, regras e habilidades vêm primeiro, e as tarefas pessoais nunca usam esses aprendizados. Uma tarefa que usar um deles informa isso, por exemplo: “Aprendizado da equipe usado: os reembolsos são enviados pela caixa de entrada do suporte.” Toque em **Remover** para excluí-lo de todo o Fleet.

Qualquer pessoa no Fleet pode **Remover** um aprendizado. Ele desaparece para todos e não é criado de novo. Para impedir que isso aconteça, desative **Oferecer para compartilhar aprendizados** em Configurações, Segurança. Fleets de Trabalho no modo cuidadoso não recebem aprendizados.

## Resumo da equipe

Selecione **Diário** ou **Semanal** para **Resumo da equipe** na aba Fleet, em **Compartilhamento**. Sua Machine então pede às Machines dos colegas contagens e datas. O que exigir sua atenção aparece em Tarefas, na seção Trabalho: um cliente aguardando um colega, uma empresa sem atividade há duas semanas ou mais, duas pessoas da equipe escrevendo para os mesmos contatos ou uma reunião compartilhada.

- A tarefa informa quem precisa responder, desde quando, o que a pessoa pediu e o que está em jogo, como um projeto em aberto. Se não houver nada específico a dizer, ela fica no resumo, sem virar uma tarefa.
- A empresa e os colegas têm links para as respectivas páginas. **Detalhes** mostra o que escreveram (toque para ler), o que está em jogo, quem da equipe está em contato e as conversas mais recentes, somente o que o [Graph da equipe](team-graph.md) compartilha.
- Quando o que escreveram está apenas no e-mail de um colega, a tarefa informa a quem perguntar.
- **Perguntar à equipe** envia uma pergunta preenchida sobre o assunto. As respostas aparecem na tarefa.
- **Não precisa** encerra a tarefa, e o resumo aprende com isso. Ela só volta a aparecer quando houver algo novo.
- Quando alguém responde ou assume a tarefa, ela é encerrada automaticamente. Uma tarefa sobre uma empresa para a qual você já tem outra tarefa é incorporada a essa tarefa.

## Pedidos de resumo

Um colega com o resumo da equipe ativado pede contagens e datas à sua Machine todas as manhãs. Em um Fleet de Trabalho, sua Machine responde automaticamente, usando apenas o que o [Graph da equipe](team-graph.md) já compartilha, e não responde enquanto o compartilhamento do Graph da equipe estiver desativado. Cada resposta aparece na aba Fleet, em **Atividade**, nunca como tarefa ou notificação.

Para parar, desative **Compartilhar meus dados do resumo com a equipe** na aba Fleet, em **Compartilhamento**. Seu nome aparecerá no resumo da equipe como sem resposta.

Em um Fleet no modo cuidadoso, os pedidos ficam na aba Fleet, em **Pedidos de resumo da equipe**. Você pode escolher **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca**. Nada é compartilhado até você escolher, e os pedidos sem resposta expiram.

## Graph da equipe

Em um Fleet de Trabalho, o trabalho com clientes é compartilhado com a equipe depois que você revisa tudo. Veja [Graph da equipe](team-graph.md).

## Conexões compartilhadas

Proprietários e admins do Fleet configuram e gerenciam Stripe e Intercom em **Conexões compartilhadas**, na aba Fleet. Quem recebe acesso pode apenas visualizar e sabe quem concedeu o acesso. Veja [Stripe](stripe.md) e [Intercom](intercom.md) para saber como configurar e remover o acesso.

Confira os e-mails das contas ao escolher quem recebe acesso. Os selos **Admin** e **Proprietário** correspondem à lista de Pessoas.

## O que sua Machine responde

Configure por Fleet, no painel Compartilhamento. Veja [Regras de compartilhamento](sharing-rules.md). **Configurações** tem um atalho: **Regras do Fleet**.

## Login da empresa

Permita que os colegas entrem com a conta da empresa. Em um Fleet de Trabalho hospedado, um proprietário ou admin com sessão iniciada pelo Google Workspace ou Microsoft 365 pode ativar **Login da empresa** na página da Conta.

Quem entrar com o domínio da empresa verá **Pedir para entrar**, e um proprietário ou admin precisará **Aprovar** cada solicitação. Contas pessoais do Gmail e do Outlook.com nunca são aceitas.

Remover alguém do Fleet encerra a sessão dessa pessoa em todos os lugares.

Para entrar em um Fleet, criar um ou parear uma Machine no seu computador, veja [Planos e cobrança](plans-and-billing.md) e [Amigos e a Network](friends.md).

## Para proprietários e admins

**Gerenciar**, na aba Fleet, mostra cada Fleet que você administra, com as pessoas, as funções e os convites. Em uma Machine hospedada, você pode convidar pessoas, mudar funções, removê-las e responder a pedidos para entrar ali mesmo. Uma mudança que afete o preço abre sua conta para você confirmar primeiro. Em uma Machine hospedada por você, a lista mostra quem faz parte do Fleet e traz um link para as configurações dele na sua conta, onde você gerencia as pessoas e os convites.

**Configurações do Fleet**, abaixo do nome de cada Fleet no painel e em Gerenciar, abre as configurações desse Fleet na sua conta: conexões compartilhadas, segurança, login da empresa, qual Machine responde e mais estas duas opções:

- **Removidos recentemente**: cada pessoa removida ou que saiu. “Removido, confirmado” significa que a Machine da pessoa excluiu os dados de trabalho e que a sessão dela foi encerrada em todos os lugares. Até isso acontecer, aparece **Pendente** e o motivo.
- **Atividade**: quem fez o quê e quando: convites, entradas, remoções, funções, Machines hospedadas, cobrança, conexões compartilhadas e aprovações. Também mostra cada vez que nossa equipe de suporte leu o relatório da Machine de um integrante ou os registros dela. Nunca o conteúdo das mensagens. **Baixar CSV** exporta os dados. Eles são mantidos por 12 meses.

**Perguntar antes de iniciar a Machine de um integrante**, para o proprietário: quando está ativado, a Machine de um novo integrante espera sua aprovação, mesmo em um Fleet gratuito. Quando está desativado, a Machine é iniciada imediatamente em um Fleet gratuito, e você recebe um aviso. Uma Machine com custo sempre espera você confirmar o valor.

Depois de **Parar de compartilhar**, uma conexão compartilhada mostra “Removido, confirmado” quando todas as Machines perdem o acesso a ela.

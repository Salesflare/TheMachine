---
title: Fleets
area: fleet
summary: Um Fleet de Trabalho para sua equipe, um Fleet da Família para sua casa. Machines que ajudam umas às outras, seguindo suas regras de compartilhamento.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c3cd947b14b91a65
---
Um Fleet permite que sua Machine trabalhe com as Machines da sua equipe, da sua família ou dos seus amigos pela The Machine Network. As mensagens que elas trocam são criptografadas de ponta a ponta, e sua Machine só responde de acordo com as suas regras.

Com a versão 2 do formato de mensagens da Network, as Machines usam uma troca de chaves híbrida pós-quântica (X25519 + ML-KEM-768) para proteger novas mensagens caso alguém as salve para tentar descriptografá-las no futuro. Machines mais antigas ainda podem receber mensagens na versão 1, que usa apenas X25519.

## Tipos de Fleet

- **Fleet de Trabalho**: sua equipe. Passe tarefas adiante, pergunte quem conhece alguém, consiga apresentações e receba um resumo da equipe.
- **Fleet da Família**: até 6 pessoas. Quando todos estiverem disponíveis, compartilhem tarefas e planos e façam perguntas uns às Machines dos outros. É grátis; as Machines hospedadas nele têm preço para famílias. Veja [Família](family.md).
- **Amigos**: qualquer pessoa na The Machine, uma de cada vez. É grátis. Veja [Amigos](friends.md).

## A aba Fleet

Ela aparece quando você entra em um Fleet, com um painel para cada Fleet, seguido de Amigos, Network, Compartilhamento e Atividade. Proprietários e admins também veem **Gerenciar**, e um Fleet de Trabalho que compartilha seu Graph também tem **O que é compartilhado**.

## Quanto custa, como sair e como criar um Fleet

Abaixo do nome de cada Fleet, **Quanto custa** mostra o custo da Machine de cada membro e o total, quem paga pela sua Machine e, para o proprietário, os dados de cobrança do Fleet. **Sair deste Fleet** remove você dele; antes de sair, o proprietário precisa passar o Fleet para outra pessoa. **Criar outro Fleet** inicia um novo Fleet.

Em uma Machine hospedada, essas opções abrem direto no app. Qualquer alteração que mude o valor pago por alguém, como começar a pagar, pagar pela sua própria Machine, trocar o cartão, ver faturas, cancelar ou sair de um Fleet que paga pela sua Machine, abre a etapa correspondente da sua conta e mostra o valor para você confirmar. Em uma Machine auto-hospedada, sua conta abre em uma nova aba, onde você faz login.

Quando você sai de um Fleet de Trabalho, sua Machine remove os dados de trabalho daquela empresa e o que aprendeu com eles. As contas das outras empresas continuam, assim como qualquer conta sobre a qual ela não tenha certeza. O e-mail que você recebe lista essas contas. Aprendizados que tratam apenas da sua forma de trabalhar, sem mencionar o nome da empresa, ficam em **De trabalhos que você deixou**, em Aprendizado, por 7 dias. Você pode mantê-los ou removê-los. Os casos incertos são excluídos junto com o restante.

## Pergunte ao seu Fleet

Pergunte “quem conhece alguém na Acme?” na aba Fleet ou selecione **Perguntar ao Fleet** em uma organização no [Graph](graph.md). A Machine de cada colega responde de acordo com as próprias regras de compartilhamento e pergunta antes quando a regra exigir.

Para qualquer outra coisa, use **Pergunte qualquer coisa** no painel do seu Fleet de Trabalho. Cada colega recebe um rascunho de resposta com base nas próprias contas de trabalho, e nada é enviado até a pessoa compartilhar. O rascunho considera apenas o que ela escreveu ou discutiu em reuniões. E-mails que apenas chegaram, como newsletters ou mensagens em cópia, aparecem como encontrados, mas não geram rascunhos.

## Respostas automáticas em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, sua Machine responde automaticamente a três tipos de perguntas dos colegas: **quem conhece alguém**, **contexto de reunião** (“quem é essa pessoa convidada?”) e **quem cuida dos e-mails compartilhados**. Ela usa apenas o que o [Graph da equipe](team-graph.md) já compartilha com a equipe, nunca conversas privadas, pessoais ou confidenciais. Cada resposta aparece na aba Fleet, em **Atividade**.

Para interromper uma resposta, mude a opção para **Nunca** em **Compartilhamento**. Uma regra definida como **Perguntar antes** funciona como **Sempre**, exceto depois de restaurar um backup sem um registro confiável para a Machine. Nesse caso, ela continua como **Perguntar antes** até você selecionar **Manter** ou **Restaurar** em **Backup**. Enquanto o compartilhamento do Graph da equipe estiver desativado, a Machine pergunta antes de responder quem conhece alguém e sobre contexto de reuniões.

Fleets de Trabalho com **Segurança Cuidadoso**, Amigos e Fleets da Família ainda perguntam antes. Apresentações, repasses e perguntas gratuitas continuam seguindo as próprias regras.

## Aprendizados da equipe

Sua Machine registra como a equipe trabalha, com base nas conversas com clientes que o Graph da equipe já compartilha, no máximo uma vez por dia. Por exemplo: “Os pedidos de reembolso são respondidos pela caixa de entrada do suporte usando o modelo de reembolso”. Os registros aparecem no painel do seu Fleet de Trabalho, em **Aprendizados da equipe**, para todas as pessoas do Fleet, e cada um também fica registrado em **Atividade**. A Machine não pergunta antes.

- Apenas conversas em que alguém da equipe escreveu. Nunca conversas privadas, pessoais ou confidenciais.
- Apenas informações válidas para vários clientes: um processo, uma ferramenta, um estilo de escrita ou quem cuida de cada coisa. Nunca informações sobre um cliente específico, opiniões sobre seu próprio produto, nomes, endereços, números ou citações.
- O que gerar dúvidas é descartado.

Sua Machine usa os aprendizados relevantes ao preparar uma tarefa de trabalho para essa empresa. Suas informações, regras e habilidades vêm primeiro, e as tarefas pessoais nunca usam esses aprendizados. Uma tarefa que usou um deles informa isso, por exemplo: “Aprendizado da equipe usado: os reembolsos são enviados pela caixa de entrada do suporte”. Toque em **Remover** para excluir o aprendizado de todo o Fleet.

Qualquer pessoa no Fleet pode selecionar **Remover** em um aprendizado. Ele desaparece para todos e não é criado novamente. Para impedir que isso aconteça, desative **Oferecer para compartilhar aprendizados** em Configurações, Segurança. Fleets de Trabalho com Segurança Cuidadoso não recebem aprendizados.

## Resumo da equipe

Selecione **Diário** ou **Semanal** para **Resumo da equipe** na aba Fleet, em **Compartilhamento**. Sua Machine pede às Machines dos colegas contagens e datas. O que precisa da sua atenção aparece em Tarefas, em Trabalho: um cliente esperando um colega, uma empresa sem novidades há duas semanas ou mais, duas pessoas da equipe escrevendo para os mesmos contatos ou uma reunião compartilhada.

- Uma tarefa informa quem precisa responder, desde quando, o que foi pedido e o que está em jogo, como um projeto em andamento. Se não houver nada específico a dizer, o item fica no resumo, sem virar tarefa.
- A empresa e os colegas têm links para suas páginas. **Detalhes** mostra o que escreveram (toque para ler), o que está em jogo, quem da equipe está em contato e as conversas mais recentes, apenas com o que o [Graph da equipe](team-graph.md) compartilha.
- Se o que escreveram estiver apenas no e-mail de um colega, a tarefa informa quem você deve consultar.
- **Perguntar à equipe** envia uma pergunta sobre o assunto, já preenchida. As respostas aparecem na tarefa.
- **Não precisa** encerra a tarefa, e o resumo aprende com isso. Ela só volta a aparecer se houver algo novo.
- Quando alguém responde ou assume a tarefa, ela é encerrada automaticamente. Uma tarefa sobre uma empresa para a qual você já tem uma tarefa é adicionada a ela.

## Pedidos de resumo da equipe

Um colega que ativou o resumo da equipe pede à sua Machine contagens e datas todas as manhãs. Em um Fleet de Trabalho, sua Machine responde automaticamente usando apenas o que o [Graph da equipe](team-graph.md) já compartilha. Ela não responde enquanto o compartilhamento do Graph da equipe estiver desativado. Cada resposta aparece na aba Fleet, em **Atividade**, nunca como tarefa ou notificação.

Para interromper, desative **Compartilhar meus dados do resumo com a equipe** na aba Fleet, em **Compartilhamento**. A partir daí, o resumo dos colegas indica que você não respondeu.

Em um Fleet com Segurança Cuidadoso, os pedidos ficam na aba Fleet, em **Pedidos de resumo da equipe**. Você pode selecionar **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca**. Nada é compartilhado até você escolher, e os pedidos sem resposta expiram.

## Graph da equipe

Em um Fleet de Trabalho, o trabalho com clientes é compartilhado com a equipe depois que você o revisa. Veja [Graph da equipe](team-graph.md).

## Conexões compartilhadas

Proprietários e admins do Fleet configuram e gerenciam Stripe e Intercom em **Conexões compartilhadas**, na aba Fleet. Quem recebe acesso pode apenas visualizar e sabe quem concedeu o acesso. Veja [Stripe](stripe.md) e [Intercom](intercom.md) para saber como configurar e remover conexões.

Confira os e-mails das contas ao escolher quem recebe acesso. Os selos **Admin** e **Proprietário** correspondem aos da lista Pessoas.

## O que sua Machine responde

Defina as regras para cada Fleet no painel Compartilhamento. Veja [Regras de compartilhamento](sharing-rules.md). **Configurações** tem um atalho: **Regras do Fleet**.

## Login da empresa

Permita que colegas entrem usando a conta da empresa. Em um Fleet de Trabalho hospedado, um proprietário ou admin conectado com Google Workspace ou Microsoft 365 pode ativar **Login da empresa** em **Gerenciar**, na aba Fleet, ou na página Conta.

Quem entrar com o domínio da empresa verá **Pedir para entrar** no topo da aba Fleet. Um proprietário ou admin precisa **Aprovar** cada pedido. **Agora não** oculta a opção por um tempo. Contas pessoais do Gmail e Outlook.com nunca são consideradas.

Remover alguém do Fleet encerra a sessão dessa pessoa em todos os lugares.

Para entrar em um Fleet, criar um ou parear uma Machine no seu próprio computador, veja [Planos e cobrança](plans-and-billing.md) e [Amigos e a Network](friends.md).

## Para proprietários e admins

**Gerenciar**, na aba Fleet, mostra cada Fleet que você administra, incluindo as pessoas, as funções e os convites. Em uma Machine hospedada, você pode convidar pessoas, mudar funções, remover pessoas e responder a pedidos para entrar direto ali. Uma alteração que afete o preço abre sua conta para você confirmar primeiro. Em uma Machine auto-hospedada, você vê quem está no Fleet e um link para as configurações desse Fleet na sua conta, onde pode gerenciar as pessoas e os convites.

Em uma Machine hospedada, **Gerenciar** também mostra as configurações de cada Fleet, com uma opção para cada item:

- **Segurança Cuidadoso**: veja [Níveis de segurança](security-levels.md). Ao ativar, a Machine pergunta antes.
- **Perguntar antes de iniciar a Machine de um membro**, para o proprietário: ativada, a Machine de um novo membro aguarda sua confirmação, mesmo em um Fleet gratuito. Desativada, em um Fleet gratuito, ela inicia na hora e você recebe um aviso. Uma Machine paga sempre aguarda sua confirmação do valor.
- **Login da empresa**: veja acima.

Abaixo, você encontra:

- **Removidos recentemente**: cada pessoa removida ou que saiu. “Confirmado” significa que a Machine dessa pessoa excluiu os dados de trabalho e encerrou a sessão em todos os lugares. Até lá, aparece **Pendente** e o motivo.
- **Atividade**: quem fez o quê e quando, incluindo convites, entradas, remoções, funções, Machines hospedadas, cobrança, conexões compartilhadas e aprovações. Também mostra cada vez que nossa equipe de suporte acessou o relatório da Machine de um membro ou os registros dela. Nunca mostra o conteúdo das mensagens. **Baixar CSV** exporta os dados. Eles ficam guardados por 12 meses.

Se você tiver uma Machine hospedada e uma auto-hospedada, **Sua Machine nele**, no painel de cada Fleet, permite escolher qual delas responde por você. Se a escolha adicionar o custo da Network de uma Machine auto-hospedada, sua conta abre para você confirmar primeiro.

**Configurações do Fleet**, abaixo do nome de cada Fleet no painel e em Gerenciar, abre as configurações desse Fleet na sua conta. Lá você encontra as conexões compartilhadas e, em uma Machine auto-hospedada, também as configurações acima.

Depois de selecionar **Parar de compartilhar**, uma conexão compartilhada mostra “Removida, confirmada” quando todas as Machines perderem o acesso a ela.

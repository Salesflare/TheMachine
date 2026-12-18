---
title: Fleets
area: fleet
summary: Um Fleet de Trabalho para sua equipe, um Fleet da Família para casa. Machines que ajudam umas às outras, seguindo suas regras de compartilhamento.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: dac162cfc8cbd610
---
Um Fleet permite que sua Machine trabalhe com as Machines da sua equipe, família ou amigos pela The Machine Network. O que elas compartilham é criptografado de ponta a ponta, e sua Machine só responde de acordo com suas regras.

Com a versão 2 do formato de mensagens da Network, as Machines usam troca híbrida de chaves pós-quântica (X25519 + ML-KEM-768) para proteger novas mensagens caso alguém as salve para descriptografá-las mais tarde. Machines mais antigas ainda podem receber mensagens na versão 1, que usa apenas X25519.

## Tipos de Fleet

- **Fleet de Trabalho**: sua equipe. Passe tarefas para outras pessoas, pergunte **quem conhece alguém**, peça para fazerem apresentações e receba um resumo da equipe.
- **Fleet da Família**: até 6 pessoas. Quando todo mundo estiver livre, compartilhe tarefas e planos e faça perguntas à Machine de outra pessoa. É grátis; Machines hospedadas no Fleet têm preço para famílias. Veja [Família](family.md).
- **Amigos**: qualquer pessoa na The Machine, uma de cada vez. É grátis. Veja [Amigos](friends.md).

## A aba Fleet

Ela aparece quando você entra em um Fleet, com um painel para cada Fleet, seguido de Amigos, Network, Compartilhamento e Atividade. Proprietários e admins também têm **Gerenciar**, e um Fleet de Trabalho que compartilha seu Graph tem **O que é compartilhado**.

## Quanto custa, como sair e como criar um Fleet

Abaixo do nome de cada Fleet, **Quanto custa** mostra as vagas, quem paga pela sua Machine e, para o proprietário, o cartão e as faturas do Fleet. **Sair deste Fleet** faz você sair dele; antes disso, o proprietário precisa passar o Fleet para outra pessoa. **Criar outro Fleet** inicia um novo.

Cada opção abre a etapa correspondente da sua conta, e qualquer alteração no preço mostra o valor para você confirmar antes. Em uma Machine auto-hospedada, elas abrem sua conta em uma nova aba, onde você entra.

Quando você sai de um Fleet de Trabalho, sua Machine remove os dados de trabalho daquela empresa e o que aprendeu com eles. Aprendizados só sobre como você trabalha, sem mencionar o nome da empresa, ficam por 7 dias em **De trabalhos que você deixou**, em Aprendizado: mantenha-os ou remova-os. Os que não forem claros são excluídos junto com o restante.

## Pergunte ao seu Fleet

Pergunte “quem conhece alguém na Acme?” na aba Fleet ou selecione **Perguntar ao Fleet** em uma organização no [Graph](graph.md). A Machine de cada colega responde de acordo com as próprias regras de compartilhamento e pergunta antes quando a regra exigir.

Para qualquer outra coisa, use **Pergunte qualquer coisa** no painel do seu Fleet de Trabalho. Cada colega recebe um rascunho de resposta com base nas próprias contas de trabalho, e nada é enviado até que a pessoa envie. O rascunho só considera o que ela escreveu ou discutiu em reuniões. E-mails que só chegaram, como um boletim informativo ou uma cópia, aparecem como encontrados, mas não geram rascunhos.

## Respostas automáticas em um Fleet de Trabalho

Em um Fleet de Trabalho Standard, sua Machine responde automaticamente a três tipos de perguntas dos colegas: **quem conhece alguém**, **contexto de reunião** (“quem é essa pessoa convidada?”) e **quem cuida dos e-mails compartilhados**. Ela só usa o que o [Graph da equipe](team-graph.md) já compartilha com sua equipe, nunca conversas privadas, pessoais ou confidenciais. Cada resposta aparece na aba Fleet, em **Atividade**.

Para parar esse tipo de resposta, selecione **Nunca** em **Compartilhamento**. Uma regra salva como **Perguntar antes** funciona como **Sempre**, exceto depois de você optar por fazer uma restauração sem um registro em que a Machine possa confiar: nesse caso, ela continua em **Perguntar antes** até você selecionar **Manter** ou **Restaurar** em **Backup**. Enquanto o compartilhamento do Graph da equipe estiver desativado, as perguntas sobre quem conhece alguém e o contexto de reunião são encaminhadas a você primeiro.

Fleets de Trabalho Cuidadosos, Amigos e Família sempre perguntam a você primeiro. Apresentações, repasses e perguntas gratuitas seguem suas próprias regras.

## Aprendizados da equipe

Sua Machine registra como sua equipe trabalha, com base em conversas com clientes que o Graph da equipe já compartilha, no máximo uma vez por dia. Por exemplo: “Os pedidos de reembolso são respondidos na caixa de entrada do suporte com o modelo de reembolso.” Eles aparecem no painel do seu Fleet de Trabalho, em **Aprendizados da equipe**, para todo mundo no Fleet, e cada um é registrado em **Atividade**. Ninguém precisa aprovar antes.

- Só conversas em que alguém da sua equipe escreveu. Nunca conversas privadas, pessoais ou confidenciais.
- Só informações que se aplicam a vários clientes: um processo, uma ferramenta, um estilo de escrita ou quem cuida de cada coisa. Nunca algo sobre um único cliente, uma avaliação do seu próprio produto, nem nomes, endereços, números ou citações.
- Aprendizados sobre os quais a Machine não tem certeza são descartados.

Sua Machine usa os aprendizados relevantes ao preparar uma tarefa de trabalho para essa empresa. Seus próprios dados, regras e habilidades têm prioridade, e tarefas pessoais nunca usam esses aprendizados. Uma tarefa que usou um aprendizado informa isso, por exemplo: “Usou um aprendizado da equipe: os reembolsos são enviados pela caixa de entrada do suporte.” Toque em **Remover** para excluir o aprendizado de todo o Fleet.

Qualquer pessoa no Fleet pode **Remover** um aprendizado: ele desaparece para todo mundo e não é criado novamente. Para impedir isso, desative **Oferecer para compartilhar aprendizados** em Configurações, Segurança. Fleets de Trabalho Cuidadosos não recebem aprendizados.

## Resumo da equipe

Selecione **Diário** ou **Semanal** para **Resumo da equipe** na aba Fleet, em **Compartilhamento**. Sua Machine pede às Machines dos colegas que enviem contagens e datas. O que precisa da sua atenção aparece em Tarefas, em Trabalho: um cliente aguardando um colega, uma empresa sem contato há duas semanas ou mais, duas pessoas da equipe escrevendo para as mesmas pessoas ou uma reunião compartilhada.

- Uma tarefa informa quem precisa responder, desde quando, o que a pessoa pediu e o que está em jogo, como um projeto em andamento. Se não houver nada específico a dizer, ela fica como uma linha no resumo, sem virar uma tarefa.
- A empresa e os colegas têm links para suas páginas. **Detalhes** mostra o que escreveram (toque para ler), o que está em jogo, quem da equipe está em contato e as conversas mais recentes, apenas o que o [Graph da equipe](team-graph.md) compartilha.
- Quando o que escreveram está apenas no e-mail de um colega, a tarefa informa quem você deve consultar.
- **Perguntar à equipe** envia uma pergunta sobre o assunto, já preenchida. As respostas aparecem na tarefa.
- **Não precisa** encerra a tarefa, e o resumo aprende com isso. Ela só volta a aparecer se houver algo novo.
- Quando alguém responde ou assume a tarefa, ela é encerrada automaticamente. Uma tarefa sobre uma empresa para a qual você já tem uma tarefa é adicionada a essa tarefa.

## Pedidos de resumo da equipe

Um colega que ativou o resumo da equipe pede à sua Machine contagens e datas todas as manhãs. Em um Fleet de Trabalho, sua Machine responde automaticamente, usando apenas o que o [Graph da equipe](team-graph.md) já compartilha, e não responde enquanto o compartilhamento do Graph da equipe estiver desativado. Cada resposta aparece na aba Fleet, em **Atividade**, nunca como tarefa ou notificação.

Para parar, desative **Compartilhar meus dados do resumo com a equipe** na aba Fleet, em **Compartilhamento**. No resumo, seu nome aparecerá como sem resposta.

Em um Fleet Cuidadoso, os pedidos ficam na aba Fleet, em **Pedidos de resumo da equipe**: **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca**. Nada é compartilhado até você escolher, e os pedidos sem resposta expiram.

## Graph da equipe

Em um Fleet de Trabalho, o trabalho com clientes é compartilhado com sua equipe depois que você o revisa. Veja [Graph da equipe](team-graph.md).

## Conexões compartilhadas

Proprietários e admins do Fleet configuram e gerenciam Stripe e Intercom em **Conexões compartilhadas**, na aba Fleet. Os destinatários têm acesso somente para leitura e podem ver quem concedeu o acesso. Veja [Stripe](stripe.md) e [Intercom](intercom.md) para saber como configurar e remover conexões.

Confira os e-mails das contas ao escolher os destinatários. Os selos **Admin** e **Proprietário** correspondem à lista de Pessoas.

## O que sua Machine responde

Configure essa opção para cada Fleet, no painel Compartilhamento. Veja [Regras de compartilhamento](sharing-rules.md). **Configurações** tem um atalho: **Regras do Fleet**.

## Login da empresa

Permita que os colegas entrem com a conta da empresa. Em um Fleet de Trabalho hospedado, um proprietário ou admin conectado com Google Workspace ou Microsoft 365 pode ativar **Login da empresa** em **Gerenciar**, na aba Fleet, ou na página Conta.

Os colegas que entrarem com o domínio da empresa verão **Pedir para entrar** no topo da aba Fleet. Um proprietário ou admin precisa **Aprovar** cada pedido. **Agora não** oculta essa opção por um tempo. Contas pessoais do Gmail e do Outlook.com nunca são aceitas.

Remover alguém do Fleet desconecta essa pessoa de todos os lugares.

Para entrar em um Fleet, criar um ou parear uma Machine no seu computador, veja [Planos e cobrança](plans-and-billing.md) e [Amigos e a Network](friends.md).

## Para proprietários e admins

**Gerenciar**, na aba Fleet, mostra cada Fleet que você administra: as pessoas, suas funções e os convites. Em uma Machine hospedada, você pode convidar pessoas, alterar funções, removê-las e responder a pedidos para entrar, tudo ali mesmo. Se uma alteração afetar o preço, sua conta será aberta para você confirmar antes. Em uma Machine auto-hospedada, você vê quem faz parte do Fleet e um link para as configurações desse Fleet na sua conta, onde pode gerenciar pessoas e convites.

Em uma Machine hospedada, Gerenciar também mostra as configurações de cada Fleet, com uma opção para cada item:

- **Segurança Cuidadoso**: veja [Níveis de segurança](security-levels.md). Ao ativar, você precisa confirmar primeiro.
- **Perguntar antes de iniciar a Machine de um membro**, para o proprietário: quando ativada, a Machine de um novo membro aguarda sua aprovação, mesmo em um Fleet grátis. Quando desativada, em um Fleet grátis, ela inicia imediatamente e você recebe um aviso. Uma Machine paga sempre aguarda sua confirmação do valor.
- **Login da empresa**: veja acima.

Abaixo dessas opções:

- **Removidos recentemente**: cada pessoa removida ou que saiu. “Confirmado” significa que a Machine dessa pessoa excluiu os dados de trabalho e que ela foi desconectada de todos os lugares. Até isso acontecer, aparece **Pendente** e o motivo.
- **Atividade**: quem fez o quê e quando: convites, entradas, remoções, funções, Machines hospedadas, cobrança, conexões compartilhadas e aprovações. Também registra cada vez que nossa equipe de suporte leu o relatório da Machine de um membro ou os registros dela. Nunca inclui o conteúdo das mensagens. **Baixar CSV** exporta os dados. Eles ficam guardados por 12 meses.

Se você usa uma Machine hospedada e outra auto-hospedada, **Sua Machine nele**, no painel de cada Fleet, permite escolher qual delas responde por você naquele Fleet. Se uma delas adicionar o custo de Network de uma Machine auto-hospedada, sua conta será aberta para você confirmar antes.

**Configurações do Fleet**, abaixo do nome de cada Fleet no painel e em Gerenciar, abre as configurações desse Fleet na sua conta: conexões compartilhadas e, em uma Machine auto-hospedada, também as configurações acima.

Depois de **Parar de compartilhar**, uma conexão compartilhada mostra “Removida, confirmada” assim que todas as Machines perdem o acesso a ela.

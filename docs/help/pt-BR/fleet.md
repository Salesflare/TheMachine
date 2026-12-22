---
title: Fleets
area: fleet
summary: Um Fleet de Trabalho para sua equipe, um Fleet da Família para sua casa. Machines que ajudam umas às outras, seguindo suas regras de compartilhamento.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: e602f9cacfacffbb
---
Um Fleet permite que sua Machine trabalhe com as Machines da sua equipe, família ou amigos pela The Machine Network. O que elas dizem umas às outras é criptografado de ponta a ponta, e sua Machine só responde de acordo com suas regras.

Com a versão 2 do formato de mensagens da Network, as Machines usam uma troca híbrida de chaves pós-quântica (X25519 + ML-KEM-768) para proteger novas mensagens caso alguém as salve para descriptografá-las mais tarde. Machines mais antigas ainda podem receber mensagens com a versão 1, que usa apenas X25519.

## Tipos de Fleet

- **Fleet de Trabalho**: sua equipe. Repasse tarefas, pergunte quem conhece alguém, consiga apresentações e receba um resumo da equipe.
- **Fleet da Família**: até 6 pessoas. Quando todo mundo está livre, compartilhe tarefas e planos, e faça perguntas à Machine de cada pessoa. É grátis; as Machines hospedadas nele têm preço de família. Veja [Família](family.md).
- **Amigos**: qualquer pessoa na The Machine, uma de cada vez. É grátis. Veja [Amigos](friends.md).

## A aba Fleet

Ela aparece quando você entra em um Fleet, com um painel para cada Fleet, seguido de Amigos, Network, Compartilhamento e Atividade. Proprietários e admins também têm **Gerenciar**, e um Fleet de Trabalho que compartilha seu Graph tem **O que é compartilhado**.

## Quanto custa, como sair e como criar um Fleet

Abaixo do nome de cada Fleet, **Quanto custa** mostra o custo da Machine de cada pessoa e o total, quem paga pela sua Machine e, para o proprietário, os detalhes de cobrança do Fleet. **Sair deste Fleet** faz você sair dele. O proprietário precisa primeiro passar a responsabilidade para outra pessoa. **Criar outro Fleet** inicia um novo Fleet.

Em uma Machine hospedada, essas opções abrem direto no app. Qualquer ação que altere o que alguém paga (começar a pagar, pagar pela sua Machine, trocar o cartão, ver faturas, cancelar ou sair de um Fleet que paga pela sua Machine) abre essa etapa da sua conta, que mostra o valor para você confirmar antes. Em uma Machine hospedada por você, sua conta abre em uma nova aba para você entrar.

Quando você sai de um Fleet de Trabalho, sua Machine remove os dados de trabalho daquela empresa e o que aprendeu com eles. Aprendizados apenas sobre como você trabalha, sem citar nada da empresa, ficam por 7 dias em **De trabalhos que você deixou**, em Aprendizado. Você pode mantê-los ou removê-los. Os que gerarem dúvidas são excluídos junto com o restante.

## Pergunte ao seu Fleet

Pergunte “quem conhece alguém na Acme?” na aba Fleet ou selecione **Perguntar ao Fleet** em uma organização no [Graph](graph.md). A Machine de cada colega responde de acordo com as próprias regras de compartilhamento e pergunta primeiro quando a regra exige.

Para qualquer outra coisa, use **Pergunte qualquer coisa** no painel do seu Fleet de Trabalho. Cada colega recebe um rascunho de resposta feito com base nas próprias contas de trabalho, e nada é enviado até que a pessoa envie. O rascunho considera apenas o que ela escreveu ou discutiu em reuniões. E-mails recebidos sem resposta, como newsletters ou mensagens em cópia, aparecem como encontrados, mas não geram rascunhos.

## Respostas automáticas em um Fleet de Trabalho

Em um Fleet de Trabalho padrão, sua Machine responde automaticamente a três tipos de perguntas dos colegas: **quem conhece alguém**, **contexto de reunião** (“quem é essa pessoa convidada?”) e **quem cuida dos e-mails compartilhados**. Ela usa apenas o que o [Graph da equipe](team-graph.md) já compartilha com sua equipe, nunca conversas privadas, pessoais ou confidenciais. Cada resposta aparece na aba Fleet, em **Atividade**.

Para parar esse recurso, selecione **Nunca** em **Compartilhamento**. Uma regra definida como **Perguntar antes** funciona como **Sempre**, exceto depois de uma restauração que você decidiu fazer sem um registro confiável para a Machine. Nesse caso, ela continua em **Perguntar antes** até você selecionar **Manter** ou **Restaurar** em **Backup**. Enquanto o compartilhamento do Graph da equipe estiver desativado, as perguntas sobre quem conhece alguém e contexto de reunião serão encaminhadas a você primeiro.

Fleets de Trabalho com segurança cuidadosa, Amigos e Fleets da Família sempre perguntam a você primeiro. Apresentações, repasses e perguntas gratuitas seguem as próprias regras.

## Aprendizados da equipe

Sua Machine registra como sua equipe trabalha, com base nas conversas com clientes que o Graph da equipe já compartilha, no máximo uma vez por dia. Por exemplo: “Os pedidos de reembolso são respondidos pela caixa de entrada do suporte usando o modelo de reembolso.” Os aprendizados aparecem no painel do seu Fleet de Trabalho, em **Aprendizados da equipe**, para todas as pessoas do Fleet, e cada um é registrado em **Atividade**. Ninguém é consultado antes.

- Apenas conversas em que alguém da sua equipe escreveu. Nunca conversas privadas, pessoais ou confidenciais.
- Apenas informações que se aplicam a vários clientes: um processo, uma ferramenta, um estilo de escrita ou quem cuida de cada assunto. Nunca algo sobre um único cliente, feedback sobre seu próprio produto, nem nomes, endereços, números ou citações.
- Aprendizados incertos são descartados.

Sua Machine usa os aprendizados relevantes ao preparar uma tarefa de trabalho para essa empresa. Seus próprios dados, regras e habilidades têm prioridade, e as tarefas pessoais nunca usam esses aprendizados. Uma tarefa que usou um aprendizado informa isso, por exemplo: “Usou um aprendizado da equipe: os reembolsos são enviados pela caixa de entrada do suporte.” Toque em **Remover** para excluí-lo de todo o Fleet.

Qualquer pessoa do Fleet pode **Remover** um aprendizado. Ele desaparece para todos e não é criado novamente. Para impedir isso, desative **Oferecer para compartilhar aprendizados** em Configurações, Segurança. Fleets de Trabalho com segurança cuidadosa não recebem aprendizados.

## Resumo da equipe

Selecione **Diário** ou **Semanal** para **Resumo da equipe** na aba Fleet, em **Compartilhamento**. Sua Machine pede então às Machines dos colegas contagens e datas. O que precisa da sua atenção aparece em Tarefas, em Trabalho: um cliente aguardando um colega, uma empresa sem novidades há duas semanas ou mais, duas pessoas da equipe escrevendo para os mesmos contatos ou uma reunião compartilhada.

- A tarefa informa quem precisa responder, desde quando, o que essa pessoa pediu e o que está em jogo, como um projeto em andamento. Se não houver algo específico para dizer, o assunto fica como uma linha no resumo, não como uma tarefa.
- A empresa e os colegas têm links para suas páginas. **Detalhes** mostra o que escreveram (toque para ler), o que está em jogo, quem da equipe está em contato e as conversas mais recentes, apenas o que o [Graph da equipe](team-graph.md) compartilha.
- Quando o que escreveram aparece apenas no e-mail de um colega, a tarefa informa a quem perguntar.
- **Perguntar à equipe** envia uma pergunta pré-preenchida sobre o assunto. As respostas aparecem na tarefa.
- **Não precisa** encerra a tarefa, e o resumo aprende com isso. Ela só volta a aparecer se houver novidades.
- Quando alguém responde ou assume a tarefa, ela é encerrada automaticamente. Uma tarefa sobre uma empresa para a qual você já tem uma tarefa é adicionada a ela.

## Pedidos de resumo da equipe

Um colega que ativou o resumo da equipe pede à sua Machine contagens e datas todas as manhãs. Em um Fleet de Trabalho, sua Machine responde automaticamente apenas com o que o [Graph da equipe](team-graph.md) já compartilha, e não envia nada enquanto o compartilhamento do Graph da equipe estiver desativado. Cada resposta aparece na aba Fleet, em **Atividade**, nunca como tarefa ou notificação.

Para parar, desative **Compartilhar meus dados do resumo com a equipe** na aba Fleet, em **Compartilhamento**. A partir daí, o resumo dos colegas mostrará que você não respondeu.

Em um Fleet com segurança cuidadosa, os pedidos ficam na aba Fleet, em **Pedidos de resumo da equipe**. Escolha **Compartilhar uma vez**, **Sempre compartilhar**, **Recusar** ou **Nunca**. Nada é compartilhado até você escolher, e os pedidos sem resposta expiram.

## Graph da equipe

Em um Fleet de Trabalho, o trabalho com clientes é compartilhado com sua equipe depois que você o revisa. Veja [Graph da equipe](team-graph.md).

## Conexões compartilhadas

Os proprietários e admins do Fleet configuram e gerenciam Stripe e Intercom em **Conexões compartilhadas** na aba Fleet. As pessoas que recebem acesso podem apenas visualizar e sabem quem concedeu o acesso. Veja [Stripe](stripe.md) e [Intercom](intercom.md) para saber como configurar e remover o acesso.

Confira os e-mails das contas ao escolher quem terá acesso. Os selos **Admin** e **Proprietário** correspondem à lista de Pessoas.

## O que sua Machine responde

Configure isso para cada Fleet, no painel Compartilhamento. Veja [Regras de compartilhamento](sharing-rules.md). **Configurações** tem um atalho: **Regras do Fleet**.

## Login da empresa

Permita que colegas entrem com a conta da empresa. Em um Fleet de Trabalho hospedado, um proprietário ou admin conectado com Google Workspace ou Microsoft 365 pode ativar **Login da empresa** em **Gerenciar**, na aba Fleet, ou na página Conta.

Os colegas que entrarem com o domínio da empresa verão **Pedir para entrar** no topo da aba Fleet. Um proprietário ou admin precisa **Aprovar** cada pedido. **Agora não** oculta a opção por um tempo. Contas pessoais do Gmail e Outlook.com nunca são aceitas.

Remover alguém do Fleet desconecta essa pessoa de todos os lugares.

Para entrar em um Fleet, criar um ou emparelhar uma Machine no seu próprio computador, veja [Planos e cobrança](plans-and-billing.md) e [Amigos e a Network](friends.md).

## Para proprietários e admins

**Gerenciar**, na aba Fleet, lista cada Fleet que você administra, com as pessoas, suas funções e os convites. Em uma Machine hospedada, você pode convidar pessoas, alterar funções, removê-las e responder a pedidos para entrar ali mesmo. Uma alteração que afete o preço abre sua conta para você confirmar primeiro. Em uma Machine hospedada por você, a lista mostra quem faz parte do Fleet e inclui um link para as configurações dele na sua conta, onde você gerencia as pessoas e os convites.

Em uma Machine hospedada, Gerenciar também mostra as configurações de cada Fleet, com uma opção para cada item:

- **Segurança Cuidadoso**: veja [Níveis de segurança](security-levels.md). Ao ativar, ela pergunta antes.
- **Perguntar antes de iniciar a Machine de um membro**, para o proprietário: quando ativada, a Machine de um novo membro aguarda sua aprovação, mesmo em um Fleet gratuito. Quando desativada, em um Fleet gratuito, ela inicia imediatamente e você recebe um aviso. Uma Machine paga sempre aguarda sua confirmação do valor.
- **Login da empresa**: veja acima.

Abaixo dessas opções:

- **Removidos recentemente**: cada pessoa removida ou que saiu. “Confirmado” significa que a Machine da pessoa excluiu os dados de trabalho e ela foi desconectada de todos os lugares. Até lá, aparece **Pendente** e o motivo.
- **Atividade**: quem fez o quê e quando: convites, entradas, remoções, funções, Machines hospedadas, cobrança, conexões compartilhadas e aprovações. Também registra cada vez que nossa equipe de suporte leu o relatório ou os registros da Machine de um membro. Nunca o conteúdo das mensagens. **Baixar CSV** exporta as informações. Elas são mantidas por 12 meses.

Se você tiver uma Machine hospedada e outra hospedada por você, **Sua Machine nele**, no painel de cada Fleet, permite escolher qual delas responde por você. Se a escolha adicionar o custo da Network de uma Machine hospedada por você, sua conta abre para você confirmar primeiro.

**Configurações do Fleet**, abaixo do nome de cada Fleet no painel e em Gerenciar, abre as configurações dele na sua conta: conexões compartilhadas e, em uma Machine hospedada por você, também as configurações acima.

Depois de **Parar de compartilhar**, uma conexão compartilhada mostra “Removida, confirmada” quando todas as Machines perderam acesso a ela.

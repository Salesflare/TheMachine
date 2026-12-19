---
title: Repasses
area: fleet
summary: Compartilhe uma tarefa com um colega ou passe para a Machine dele usando **Passar…** na tarefa. Faça follow-up depois ou retome a tarefa.
covers: handoffs
code: fleet_requests.py, dashboard.html
order: 3
translated: 39a578de6d90a75f
---
## Passar uma tarefa

1. Na tarefa, abra **…**, depois **Passar…** e escolha **Um colega**.
2. Escolha a pessoa, confira o que será enviado (× deixa uma parte de fora) e adicione uma observação. Nada de uma conta Pessoal ou de outra empresa é enviado junto.
3. Envie. A Machine da pessoa mostra a tarefa para ela.

A Machine da pessoa envia uma notificação para o celular ou pelo Telegram. Se ela não tiver nenhum dos dois configurado, a Machine envia um e-mail uma vez, com o nome de quem passou a tarefa, o título e um link. Veja [Notificações](notifications.md).

Uma conversa do Intercom também é enviada. Se a Machine da pessoa acessar o mesmo espaço de trabalho do Intercom, **Ler mensagem** abre a conversa e a resposta dela volta para o Intercom. Caso contrário, a tarefa inclui um link para ela.

Enquanto você espera, a tarefa mostra o que você pediu e quando («Pedido a Pat na ter., 3 de nov.: …»), mas só quando isso acrescenta algo ao título. Ela fica em **Volta mais tarde**, «Com Pat · aguardando», com uma data para fazer follow-up. **Fazer follow-up agora** prepara uma mensagem curta para você enviar a Pat; **Mudar horário** altera a data do follow-up.

Se a Machine de Pat não puder enviar notificações, a tarefa mostra «Pat não vai receber uma notificação. Avise a pessoa». Avise Pat você mesmo. Essa mensagem desaparece quando Pat ativa as notificações.

A tarefa volta para o topo somente quando há algo para decidir: Pat respondeu, recusou ou concluiu a tarefa, o repasse falhou ou chegou um prazo. A data do follow-up depende do prazo: algumas horas para hoje, no dia útil anterior para algo próximo, na manhã seguinte para algo urgente e, nos outros casos, em 3 dias úteis.

Quando voltar para o follow-up, a tarefa mostra «Ainda com Pat». **Fazer follow-up agora** prepara uma mensagem curta para Pat no lugar em que você fez o pedido (Slack, WhatsApp, Telegram ou e-mail), na tarefa. Nada é enviado até você escolher **Enviar**; depois, a tarefa fica aguardando Pat novamente. Se nenhum serviço conectado puder enviar uma mensagem a Pat, o chat será aberto com essa informação. **Retomar** e **Passar para outra pessoa** ficam em **…**, depois de **Passar…**.

O chat da tarefa mostra quando ela foi enviada («Passada para a Machine de Pat · 14:02») e o que aconteceu: foi aceita, recusada (com a observação da pessoa) ou concluída. Se ainda não houver resposta, aparecem **Marcar como feito**, **Adiar** e **Não precisa**. Para lembrar a pessoa ou retomar a tarefa, diga isso no chat.

Se o repasse não for enviado, a tarefa e o chat informam isso e mostram **Tentar de novo**.

## O que a outra pessoa vê

Somente essa tarefa: o que você pediu, sua observação, o prazo e o contato, além de cópias das mensagens enviadas (até três, sem anexos). Ela não vê sua caixa de entrada nem suas outras tarefas. A pessoa escolhe **Aceitar** ou **Recusar**.

Quando ela aceita, a tarefa passa a ser dela. A sua é concluída ou fica aguardando o resultado, se tiver **Concluído quando**. Vocês não trabalham na mesma tarefa ao mesmo tempo. Para pedir que alguém dê uma olhada enquanto a tarefa continua sendo sua, use [Pedir revisão](ask-to-review.md).

## Passar para outra pessoa

Enquanto um colega estiver com a tarefa, uma linha informa isso («Com Pat · aguardando»). **Retomar** e **Passar para outra pessoa** ficam em **…**, depois de **Passar…**. **Retomar** faz a tarefa voltar para você: a Machine de Pat recebe uma notificação, e a resposta de Pat deixa de alterar a tarefa.

**Passar para outra pessoa** abre o formulário de repasse. Você também pode dizer isso no chat da tarefa («esta tarefa deve ir para Kim»). A tarefa então mostra «Ainda com Pat até você enviar para Kim», com **Revisar repasse para** Kim.

Cada tarefa só é enviada uma vez para cada colega. Enquanto Pat estiver com ela, escolher Pat de novo no formulário de repasse serve para fazer follow-up. **Fazer follow-up** prepara a mesma mensagem, com uma frase sua se você adicionar uma.

**Retomar** de Pat fica ativado por padrão. Desative essa opção para deixar a tarefa com as duas pessoas. Nada é enviado até você escolher **Passar**. A Machine de Pat recebe uma notificação, e a cópia da tarefa de Pat desaparece.

## Quando a pessoa recusa

A pessoa pode explicar o motivo: a tarefa não é dela, já foi concluída ou não tem tempo nesta semana. Depois, escolha **Eu faço**, **Adiar** ou **Marcar como feito**, ou escolha **Passar para outra pessoa** em **…**. O mesmo acontece se ela não responder a tempo. **Eu faço** devolve a tarefa para você, em Para você.

## Alguém fora da Network

Escolha **Por e-mail**: sua Machine prepara um e-mail para você enviar. Enquanto você digita, ela sugere primeiro pessoas do seu Fleet e, depois, pessoas da sua empresa. Adicione uma página de tarefa para que elas possam responder com um toque. Veja [Páginas de tarefa](task-pages.md).

Disponível somente para tarefas de Trabalho. Marque o que incluir: algumas linhas sobre a tarefa, o rascunho dela, links e arquivos. O conteúdo Pessoal e Só você fica de fora. **Preparar e-mail** adiciona o e-mail à tarefa. Leia e envie pela sua própria caixa de entrada. Não há rastreamento.

Uma tarefa do Intercom ou do Slack não tem uma caixa de entrada própria, então o e-mail é enviado pela sua caixa de entrada de Trabalho.

A tarefa acompanha a promessa até a pessoa responder que concluiu, ou até você marcá-la como feita. O e-mail termina com «Assuma isto na sua própria Machine»: se a pessoa se cadastrar por esse link, ela poderá entrar no seu Fleet e a tarefa passará para a Machine dela. Desative essa frase em **Configurações**, na seção Fleet.

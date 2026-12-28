---
title: Repasses
area: fleet
summary: Compartilhe uma tarefa com um colega ou passe para a Machine dele usando **Passar…** na tarefa. Faça follow-up depois ou retome a tarefa.
covers: handoffs
code: machine/fleet/requests.py, dashboard.html
order: 3
translated: efc4d69a7602820e
---
## Passar uma tarefa

1. Na tarefa, abra **…**, depois **Passar…** e escolha **Um colega**.
2. Escolha a pessoa, confira o que vai junto (× deixa uma parte de fora) e adicione uma nota. Nada de uma conta pessoal ou de outra empresa vai junto.
3. Envie. A Machine da pessoa mostra a tarefa para ela.

A Machine da pessoa envia uma notificação para o celular ou pelo Telegram. Se nenhum dos dois estiver configurado, ela envia um único e-mail com quem passou a tarefa, o título e um link. Consulte [Notificações](notifications.md).

Uma conversa do Intercom também vai junto. Se a Machine da pessoa tiver acesso ao mesmo espaço de trabalho do Intercom, **Ler mensagem** abre a conversa e a resposta dela volta para o Intercom. Caso contrário, a tarefa tem um link para a conversa.

Enquanto você espera, a tarefa mostra o que você pediu e quando ("Pedido enviado para Pat na ter. 3 de nov.: …"), só quando isso acrescenta algo ao título. Ela fica em **Volta mais tarde**, com o status "Com Pat · aguardando" e uma data para fazer follow-up. **Fazer follow-up agora** prepara um lembrete curto para Pat, que você pode enviar. **Mudar horário** altera a data do follow-up.

Se a Machine de Pat não puder enviar notificações, a tarefa mostra "Pat não vai receber uma notificação. Avise Pat." Avise Pat você mesmo. Essa mensagem desaparece quando Pat ativa as notificações.

A tarefa só volta para o topo quando há algo para decidir: Pat respondeu, recusou ou concluiu a tarefa, o repasse falhou ou chegou um prazo. O follow-up acompanha a data de vencimento: algumas horas depois, se vence hoje; no dia útil anterior, se vence em breve; na manhã seguinte, se for urgente; nos outros casos, depois de 3 dias úteis.

Quando voltar para fazer follow-up, a tarefa mostra "Ainda com Pat". **Fazer follow-up agora** prepara um lembrete curto para Pat no canal em que você pediu (Slack, WhatsApp, Telegram ou e-mail), na tarefa. Nada é enviado até você escolher **Enviar**. Depois, a tarefa fica aguardando Pat novamente. Se nenhum dos serviços conectados puder enviar uma mensagem para Pat, o chat abre e informa isso. **Retomar** e **Passar para outra pessoa** ficam em **…**, depois em **Passar…**.

O chat da tarefa mostra quando ela foi enviada ("Passada para a Machine da Pat · 14:02") e o que voltou: aceita, recusada (com a nota da pessoa) ou concluída. Se ainda não houver resposta, aparecem as opções **Marcar como feita**, **Adiar** e **Não precisa**. Para lembrar a pessoa ou retomar a tarefa, diga isso no chat.

Se o repasse não for enviado, a tarefa e o chat informam isso, com a opção **Tentar de novo**.

## O que a pessoa vê

Só aquela tarefa: o que você pediu, sua nota, a data de vencimento e o contato, além de cópias das mensagens que vão junto (até três, sem anexos). A pessoa não vê sua caixa de e-mail nem suas outras tarefas. Ela escolhe **Aceitar** ou **Recusar**.

Quando a pessoa aceita, a tarefa passa a ser dela. A sua é concluída ou fica aguardando o resultado, se tiver uma opção **Concluído quando**. Vocês não trabalham na mesma tarefa ao mesmo tempo. Para pedir que alguém dê uma olhada sem deixar de ser responsável pela tarefa, use [Pedir revisão](ask-to-review.md).

## Passar para outra pessoa

Enquanto a tarefa estiver com um colega, ela mostra isso em uma linha ("Com Pat · aguardando"), com as opções **Retomar** e **Passar para outra pessoa** em **…**, depois em **Passar…**. **Retomar** faz a tarefa voltar para você. A Machine de Pat recebe uma notificação, e a resposta dela deixa de atualizar a tarefa.

**Passar para outra pessoa** abre o formulário de repasse. Você também pode dizer isso no chat da tarefa ("esta tarefa deve ir para Kim"). A tarefa então mostra "Ainda com Pat até você enviar para Kim", com a opção **Revisar repasse para** Kim.

Uma tarefa só é enviada uma vez para cada colega. Enquanto Pat estiver com ela, escolher Pat de novo no formulário de repasse serve para fazer follow-up. **Fazer follow-up** prepara o mesmo lembrete, com uma linha sua se você adicionar uma.

A opção **Retomar de** Pat fica ativada por padrão. Desative-a para deixar a tarefa com as duas pessoas. Nada é enviado até você escolher **Passar**. A Machine de Pat recebe uma notificação, e a cópia da tarefa dela desaparece.

## Quando a pessoa recusa

Ela pode explicar o motivo: a tarefa não é dela, já foi concluída ou não tem tempo nesta semana. Depois, escolha **Eu faço**, **Adiar** ou **Marcar como feita**, ou selecione **Passar para outra pessoa** em **…**. O mesmo vale se a pessoa não responder a tempo. **Eu faço** transforma a tarefa em uma tarefa sua novamente, em Para você.

A tarefa também volta para você se a pessoa aceitar e depois escolher **Não precisa**. As novidades que chegam durante a noite são mostradas quando seu dia começa.

## Alguém fora da Network

Escolha **Por e-mail**. Sua Machine prepara um e-mail para você enviar. Enquanto você digita, ela sugere primeiro pessoas do seu Fleet e, depois, pessoas da sua empresa. Adicione uma página de tarefa para que elas possam responder com um toque. Consulte [Páginas de tarefa](task-pages.md).

Disponível apenas para tarefas de Trabalho. Marque o que vai no e-mail: algumas linhas sobre a tarefa, o rascunho, links e arquivos. Conteúdo Pessoal e Só você fica de fora. **Preparar e-mail** adiciona o e-mail à tarefa. Leia e envie pela sua própria caixa de e-mail. Não há rastreamento.

Uma tarefa do Intercom ou do Slack não tem uma caixa de e-mail própria, então o e-mail é enviado pela sua caixa de e-mail de Trabalho.

A tarefa acompanha o pedido como uma promessa até a pessoa responder que concluiu ou você marcar a tarefa como concluída. O e-mail termina com "Assuma esta tarefa na sua própria Machine". Se a pessoa se cadastrar por esse link, ela poderá entrar no seu Fleet, e a tarefa passará para a Machine dela. Desative essa frase em **Configurações**, na seção Fleet.

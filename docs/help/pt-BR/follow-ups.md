---
title: Follow-ups
area: graph
summary: Faça follow-up automaticamente quando alguém não responder, em um quadro inteiro ou em um projeto. A assistente pergunta antes, a menos que você diga o contrário.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: e4be28a7bb2239eb
---
Quando alguém em um quadro para de responder, sua Machine prepara o follow-up para você, com a sua voz e na mesma conversa. O recurso fica desativado até você ativá-lo. Se uma das suas habilidades for adequada ao quadro, os rascunhos seguem essa habilidade, inclusive na ordem das informações no e-mail.

## Ativar

No quadro, toque em **⋯** e depois em **Follow-ups…**. Em seguida, marque **Fazer follow-up quando não houver resposta**. A configuração vale para todos os projetos do quadro. Você também pode tocar em **Follow-ups desativados** abaixo do nome do quadro ou em **Fazer follow-up** em uma etapa com projetos sem resposta há mais de 10 dias.

Para um projeto, toque em **Follow-ups…** no menu **⋯** do quadro ou na página do projeto. Em **Para este projeto**, escolha **Ativado**, **Desativado** ou a configuração do quadro. A configuração do projeto prevalece sobre a do quadro.

## Configurações

- Por padrão, aguarde de 3 a 7 dias sem resposta. O follow-up é preparado depois do menor prazo e enviado até o maior, mesmo quando o uso está no limite.
- **Só em dias de trabalho**: nada é preparado nem enviado nos seus dias de folga (em **Configurações** > **Notificações** > **Horário de trabalho**). O que vencer nesse período fica para a manhã do próximo dia de trabalho. Ativado para Trabalho e desativado para Pessoal.
- Faça de 1 a 3 follow-ups, por padrão. O mínimo sempre é enviado, e os demais ficam como rascunho. Quando a assistente achar melhor parar, o rascunho explica o motivo ("A The Machine pararia por aqui: 9 e-mails sem resposta desde agosto") e fica desmarcado. Você pode enviá-lo, pulá-lo ou escolher **Parar os follow-ups aqui**. Nunca são enviados mais do que o máximo.
- **Etapas**: **Todas as etapas abertas**, ou seja, não inclui a última etapa do quadro nem Parado ou recusado. Em **Personalizar**, você pode ativar ou desativar etapas e definir um prazo próprio para cada uma.
- **Canais**: os canais conectados que podem enviar mensagens. O follow-up é enviado pelo mesmo canal da última mensagem. **Trocar de canal se não houver resposta** tenta o próximo canal permitido.
- **Mover para Parado ou recusado depois do último**: ativado quando o quadro tem essa linha.

## Perguntar antes ou enviar automaticamente

**Perguntar antes de enviar** é a opção padrão: os rascunhos ficam nas suas tarefas. **Enviar sem perguntar** permite o envio automático para aquele quadro ou projeto, em e-mails para pessoas que já participam da conversa. Qualquer situação fora do comum ou que dê errado, ou uma mensagem para alguém novo, ainda fica aguardando você. No nível Cuidadoso, a assistente sempre pergunta. Um follow-up nunca é enviado duas vezes.

Você nunca recebe notificações de follow-ups, por push ou e-mail. Os rascunhos ficam na sua lista e no resumo da manhã.

Se já houver uma tarefa aguardando a resposta de alguém naquela conversa, em **Aguardando outras pessoas**, o follow-up fica vinculado a essa tarefa. Ela volta como voltaria na hora do follow-up, com **Escreva um lembrete curto**, em vez de criar uma segunda tarefa.

Antes do envio, a conversa é verificada novamente. Se alguém tiver escrito desde que o rascunho foi preparado, ele não será enviado: "Não enviado: nova mensagem na conversa". A tarefa mostra a mensagem, quem escreveu e quando, com as opções **Ler** e **Refazer para esta mensagem**. Esta última pede um novo rascunho que leve a mensagem em conta.

## Revisar os follow-ups

Os follow-ups de um quadro aparecem em uma só tarefa, nunca em uma tarefa por e-mail. Enquanto são preparados, aparece "Escrevendo 3 follow-ups…" e, depois, "8 follow-ups prontos para Alpha testers".

Em **Revisar**, os follow-ups aparecem um abaixo do outro, na íntegra, para que você possa ler todos de uma vez. **Enviar**, **Editar** e **Pular** aparecem no follow-up selecionado. No teclado, use j e k (ou as setas) para navegar, Enter para enviar, e para editar, s para pular (pressione de novo para desfazer), x para marcar ou desmarcar e c para pedir mudanças. **Enviar todos os marcados** envia os que ainda estão marcados.

Todo follow-up vem com o rascunho. Se não for possível escrever um, a assistente informa o que precisa primeiro ("Sem rascunho. Falta: para quem vai.") e ele fica desmarcado. **Escrever** pede o rascunho mesmo assim. Se houver mais de um destinatário possível, aparece "Quem recebe: escolha ao enviar", e **Enviar** pede que você escolha.

**Pular** desmarca um rascunho e o move para o fim da lista, marcado como Ignorado, com a opção **Desfazer**. Ele só é ignorado de vez quando você fecha a revisão. Um follow-up ignorado pode voltar com **Trazer de volta**, nos follow-ups do projeto ou na tarefa em Feito, desde que nenhum follow-up mais recente tenha chegado. O follow-up de um único projeto é uma tarefa normal.

**Pedir mudanças…** reescreve todos os rascunhos marcados ou só o atual, do jeito que você pedir. Nada é enviado, e **Desfazer alteração** restaura o texto anterior. Enquanto a caixa estiver aberta ou a reescrita estiver em andamento, nada poderá ser enviado. Um rascunho alterado será mostrado novamente antes de poder ser enviado.

Quando vários follow-ups são enviados em sequência, inclusive com **Enviar sem perguntar**, cada caixa de entrada envia um a cada 30 a 45 segundos. A tarefa mostra o progresso: "Enviando 3 de 8…". **Parar o envio** interrompe os demais. O que já estiver a caminho ainda será enviado, e os outros voltam à revisão como rascunhos, para serem enviados mais tarde ("Envio interrompido. 1 enviado, 11 mantidos como rascunhos.").

## E-mails enviados antes da sua Machine

E-mails que você enviou em outro aplicativo antes de sua Machine ler aquela caixa de entrada também contam. Ela lê a própria conversa (ou, quando não consegue, os e-mails anteriores citados na sua última mensagem). Assim, três e-mails sem resposta contam como três, e o período de "Sem resposta há" começa no primeiro. Se você já atingiu o máximo, nenhum outro follow-up será preparado.

## Quando os follow-ups param

Os follow-ups param quando alguém responde, quando o projeto é ganho, perdido, arquivado ou movido para uma etapa fechada, e quando você adia ou pula um deles. Antes de preparar um follow-up, sua Machine verifica se há algo mais recente na conversa, para não insistir com alguém que já respondeu em outro lugar.

Um follow-up também é encerrado quando alguém volta a escrever naquela mesma conversa. O follow-up de outro projeto nunca conta. Se sua Machine achar que não é necessário por outro motivo, a tarefa continua aberta e explica por quê. Você decide.

**Pausar**, em **Follow-ups…**, pausa um quadro ou projeto sem desativar os follow-ups: nada é preparado nem enviado, nenhuma rodada termina e as tarefas de follow-up abertas continuam abertas. Escolha um dia para retomar ou toque em **Retomar** quando quiser. O prazo continua de onde parou, e o que já venceu é processado um de cada vez. Enquanto isso, aparece **Pausado**.

Depois do último follow-up sem resposta, o projeto mostra "Sem resposta após 3 follow-ups" e vai para Parado ou recusado, se essa opção estiver ativada. Se os follow-ups forem interrompidos antes de qualquer envio, aparece "Follow-ups interrompidos", e o projeto permanece na etapa atual.

Se o e-mail da pessoa retornar como não entregue e ela tiver outro endereço, o follow-up será enviado para esse endereço ("E-mail não entregue, agora para <address>"). Se o endereço de um rascunho retornar como não entregue antes do envio, o rascunho fica retido: "Não enviado: <address> não recebeu o e-mail". Ele é movido para o outro endereço da pessoa e fica aguardando você tocar em Enviar.

Um reenvio também pode indicar qual endereço usar. Se, nos últimos sete dias, você enviou o mesmo assunto e o mesmo texto para apenas outro endereço, da mesma caixa de entrada, e os dois e-mails estão incluídos no follow-up, ele usa a conversa do reenvio. Se um follow-up estava aguardando você escolher um endereço, o rascunho é preparado novamente assim que o endereço for definido.

Se não houver outro endereço, os follow-ups passam para o LinkedIn ou o WhatsApp, quando permitido e se vocês conversarem por lá. Caso contrário, param com "E-mail não entregue". Quando o projeto for importante, você recebe uma tarefa para encontrar um novo endereço.

## Onde você vê os follow-ups

O cabeçalho do quadro mostra "Follow-ups ativados, próximo: qui.". Um projeto no quadro mostra o próximo follow-up ou informa que um está pronto. A página do projeto lista o que foi enviado, inclusive as mensagens enviadas automaticamente.

Os follow-ups aguardam enquanto sua Machine está ocupada ou perto do limite de uso e são processados depois. No plano Included AI, eles dividem o limite mensal de rascunhos com as tarefas preparadas com antecedência, para que nunca o esgotem. Em um quadro compartilhado, só a Machine de quem é dono do projeto faz follow-up.

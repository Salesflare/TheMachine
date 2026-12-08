---
title: Follow-ups
area: graph
summary: Faça follow-up automaticamente quando alguém não responder, em todo um quadro ou em um projeto. A confirmação é solicitada antes do envio, a menos que você escolha outra opção.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 54474860b53a97dc
---
Quando alguém em um quadro para de responder, sua Machine prepara um rascunho de follow-up no seu tom e na mesma conversa. O recurso fica desativado até você ativá-lo. Se uma das suas habilidades se encaixar no quadro, os rascunhos seguem essa habilidade, inclusive na ordem das informações no e-mail.

## Ativar

No quadro, toque em **⋯** e depois em **Follow-ups…**. Marque **Fazer follow-up quando não houver resposta**. A configuração vale para todos os projetos do quadro. Você também pode tocar em **Follow-ups desativados** abaixo do nome do quadro ou em **Fazer follow-up** em uma etapa com projetos sem resposta há mais de 10 dias.

Para um projeto, toque em **Follow-ups…** no menu **⋯** do quadro ou na página do projeto. Em **Para este projeto**, escolha **Ativado**, **Desativado** ou a configuração do quadro. A configuração do projeto prevalece sobre a do quadro.

## Configurações

- Por padrão, aguarda de 3 a 7 dias sem resposta. O rascunho do follow-up é preparado depois do menor prazo e enviado até o maior, mesmo quando o uso está perto do limite.
- **Só em dias de trabalho**: nada é preparado nem enviado nos seus dias de folga, conforme **Configurações** > **Notificações** > **Horário de trabalho**. O que vencer nesse período fica para a manhã do próximo dia de trabalho. A opção fica ativada para Trabalho e desativada para Pessoal.
- Por padrão, faz de 1 a 3 follow-ups. Sempre envia o mínimo e prepara rascunhos para os demais. Quando entende que é melhor parar, o rascunho explica o motivo ("A The Machine pararia por aqui: 9 e-mails sem resposta desde agosto") e não vem marcado. Você pode enviar, pular ou escolher **Parar os follow-ups aqui**. O limite máximo nunca é ultrapassado.
- **Etapas**: por padrão, **Todas as etapas abertas**, exceto a última etapa do quadro e Parado ou recusado. Em **Personalizar**, você pode ativar ou desativar etapas e definir um prazo próprio para cada uma.
- **Canais**: os canais conectados que podem enviar mensagens. O follow-up é enviado pelo mesmo canal da última mensagem. **Trocar de canal se não houver resposta** tenta o próximo canal permitido.
- **Mover para Parado ou recusado depois do último**: ativado quando o quadro tem essa etapa.

## Confirmar ou enviar automaticamente

**Perguntar antes de enviar** é a opção padrão: os rascunhos ficam nas suas tarefas. **Enviar sem perguntar** é uma autorização permanente para aquele quadro ou projeto enviar e-mails a pessoas que já fazem parte da conversa. Qualquer situação incomum ou falha, ou uma mensagem para alguém novo, ainda espera sua confirmação. No nível de cautela, sempre é necessário confirmar. O mesmo follow-up nunca é enviado duas vezes.

Os follow-ups nunca enviam notificações por push ou e-mail. Os rascunhos ficam na sua lista e no resumo da manhã.

Quando já há uma tarefa aguardando a resposta da pessoa naquela conversa, em **Aguardando outras pessoas**, o follow-up passa a fazer parte dessa tarefa. Ela volta no momento previsto para o follow-up, com **Escreva um lembrete curto**, em vez de criar uma segunda tarefa.

Logo antes do envio, a conversa é verificada novamente. Se alguém tiver escrito desde que o rascunho foi criado, ele não será enviado: "Não enviado: há uma nova mensagem na conversa". A tarefa mostra a mensagem, quem a enviou e quando, além de **Ler** e **Refazer para esta mensagem**. Essa opção cria um novo rascunho que leva a mensagem em conta.

## Revisar follow-ups

Os follow-ups de um quadro aparecem em uma única tarefa, nunca em uma tarefa por e-mail. Enquanto os rascunhos estão sendo preparados, aparece "Escrevendo 3 follow-ups…". Depois, aparece "8 follow-ups prontos para os testadores Alpha".

**Revisar** mostra os follow-ups um abaixo do outro, na íntegra, para que você possa ler todos rolando a tela. **Enviar**, **Editar** e **Pular** aparecem no follow-up atual. No teclado, j e k (ou as setas) navegam entre eles; Enter envia, e edita, s pula (e, se pressionado novamente, desfaz), x marca ou desmarca e c pede mudanças. **Enviar todos os marcados** envia os que ainda estiverem marcados.

Cada follow-up vem com um rascunho. Quando não é possível escrevê-lo, aparece o que falta primeiro ("Sem rascunho. Falta informar: para quem vai.") e ele não vem marcado. **Escrever** solicita o rascunho mesmo assim. Se houver mais de um possível destinatário, aparece "Destinatário: escolha ao enviar", e **Enviar** pede que você escolha um.

**Pular** desmarca o rascunho e o move para o fim da lista, com a indicação "Ignorado" e a opção **Desfazer**. Ele só é ignorado de vez quando você fecha a revisão. Um follow-up ignorado pode voltar com **Trazer de volta**, nos follow-ups do projeto ou na tarefa em Concluídas, desde que nenhum follow-up mais recente tenha sido enviado. O follow-up de um único projeto é uma tarefa normal.

**Pedir mudanças…** reescreve todos os rascunhos marcados ou apenas o atual, conforme suas instruções. Nada é enviado, e **Desfazer alteração** recupera o texto anterior. Enquanto a caixa de texto estiver aberta ou a reescrita estiver em andamento, nada pode ser enviado. Um rascunho alterado é exibido novamente antes do envio.

Quando vários follow-ups são enviados em sequência, inclusive com a opção Enviar sem perguntar, cada caixa de e-mail envia um a cada 30 a 45 segundos. A tarefa mostra o andamento: "Enviando 3 de 8…". **Parar o envio** interrompe os demais. O que já estiver a caminho ainda será enviado, e os outros voltam à revisão como rascunhos, para serem enviados mais tarde ("Envio interrompido. 1 enviado, 11 mantidos como rascunhos.").

## E-mails enviados antes da sua Machine

E-mails enviados por você em outro app, antes de sua Machine ler essa caixa de e-mail, também são contabilizados. Ela lê a conversa (ou, quando não consegue, os e-mails anteriores citados na sua última mensagem). Assim, três e-mails sem resposta contam como três, e o prazo de "Sem resposta há" começa a partir do primeiro. Se você já tiver atingido o limite máximo, ela não prepara outro rascunho.

## Quando os follow-ups param

Os follow-ups param quando a pessoa responde, quando o projeto é ganho, perdido, arquivado ou movido para uma etapa fechada, e quando você adia ou pula um deles. Antes de preparar um rascunho, sua Machine verifica se há algo mais recente na conversa, para não insistir com alguém que já respondeu em outro lugar.

Um follow-up também é encerrado quando alguém já respondeu naquela mesma conversa. O follow-up de outro projeto nunca conta. Quando sua Machine entende que não é necessário fazer um follow-up por outro motivo, a tarefa continua aberta e explica o motivo. Você decide o que fazer.

**Pausar**, em **Follow-ups…**, pausa um quadro ou projeto sem desativar os follow-ups: nada é preparado ou enviado, nenhuma rodada é encerrada e as tarefas de follow-up abertas continuam abertas. Escolha o dia para retomar ou toque em **Retomar** quando quiser. A contagem do prazo continua de onde parou, e o que estiver vencido volta a ser enviado um de cada vez. Enquanto isso, aparece **Pausado**.

Depois do último follow-up sem resposta, aparece "Sem resposta após 3 follow-ups" no projeto, que é movido para Parado ou recusado se essa opção estiver ativada. Se os follow-ups forem interrompidos antes de qualquer envio, aparece "Follow-ups interrompidos" e o projeto permanece na mesma etapa.

Se o e-mail da pessoa não for entregue e ela tiver outro endereço, o follow-up será enviado para esse endereço ("Não entregue, agora para <address>"). Se o endereço de um rascunho não aceitar a mensagem antes do envio, o rascunho fica retido: "Não enviado: <address> não aceitou a mensagem". Ele é movido para o outro endereço da pessoa e fica aguardando o envio.

Se não houver outro endereço, os follow-ups passam para LinkedIn ou WhatsApp quando esses canais forem permitidos e você conversar com a pessoa por lá. Caso contrário, param com a indicação "E-mail não entregue". Se o projeto for importante, você recebe uma tarefa para encontrar outro endereço.

## Onde encontrar

O cabeçalho do quadro mostra "Follow-ups ativados, próximo na qui." No quadro, cada projeto mostra o próximo follow-up ou indica que há um pronto. A página do projeto lista os follow-ups enviados, inclusive os que foram enviados automaticamente.

Os follow-ups ficam aguardando enquanto sua Machine está ocupada ou perto do limite de uso e são retomados depois. No plano Included AI, eles compartilham o espaço mensal para rascunhos com as tarefas preparadas com antecedência, então nunca o esgotam. Em um quadro compartilhado, somente a Machine da pessoa dona do projeto faz follow-up.

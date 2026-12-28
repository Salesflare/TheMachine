---
title: Follow-ups
area: graph
summary: Sua Machine faz follow-up automaticamente quando alguém não responde, para um quadro inteiro ou um projeto. Ela pergunta antes, a menos que você diga o contrário.
covers: follow-ups
code: machine/people/follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 2f0fc5eea5c48263
---
Quando alguém em um quadro para de responder, sua Machine prepara o rascunho do follow-up para você, com a sua voz e na mesma conversa. O recurso fica desativado até você ativá-lo. Quando uma das suas habilidades combina com o quadro, os rascunhos seguem essa habilidade, inclusive na ordem do conteúdo do e-mail.

## Ativar

No quadro, toque em **⋯** e depois em **Follow-ups…**, e marque **Fazer follow-up quando não houver resposta**. Isso vale para todos os projetos do quadro. Você também pode tocar em **Follow-ups desativados** abaixo do nome do quadro ou em **Fazer follow-up** em uma etapa com projetos sem resposta há 10 dias ou mais.

Para um único projeto, toque em **Follow-ups…** no menu **⋯** do projeto no quadro ou na página dele. **Para este projeto** permite escolher **Ativado**, **Desativado** ou a configuração do quadro. A configuração do projeto prevalece sobre a do quadro.

## Configurações

- Por padrão, aguarde de 3 a 7 dias sem resposta. O rascunho do follow-up é preparado depois do menor prazo e enviado até o maior, mesmo quando o uso está no limite.
- **Só em dias de trabalho**: nada é preparado nem enviado nos seus dias de folga (em **Configurações** > **Notificações** > **Horário de trabalho**), em 1 de janeiro ou em um feriado do calendário de feriados que você segue no Google Calendar. O que vencer nesses dias fica para a próxima manhã de trabalho. A opção fica ativada para Trabalho e desativada para Pessoal.
- Faça de 1 a 3 follow-ups, por padrão. O mínimo é sempre enviado e os demais ficam como rascunhos. Quando a sua Machine achar melhor parar, o rascunho explica o motivo ("A The Machine pararia aqui: 9 e-mails sem resposta desde agosto") e não vem marcado: você pode enviá-lo, pular ou escolher **Parar os follow-ups aqui**. Nunca são enviados mais do que o máximo.
- **Etapas**: **Todas as etapas abertas**, ou seja, não inclui a última etapa do quadro nem Parado ou recusado. **Personalizar** permite ativar ou desativar etapas e definir um prazo próprio para cada uma.
- **Canais**: os canais conectados que podem enviar mensagens. O follow-up é enviado pelo mesmo canal da última mensagem. **Trocar de canal se não houver resposta** tenta o próximo canal permitido.
- **Mover para Parado ou recusado depois do último**: ativado quando o quadro tem essa linha.

## Pedir confirmação ou enviar automaticamente

**Perguntar antes de enviar** é a opção padrão: os rascunhos ficam nas suas tarefas. **Enviar sem perguntar** é uma autorização permanente para aquele quadro ou projeto, válida para e-mails enviados a pessoas que já estão na conversa. Mensagens fora do comum, com falha ou endereçadas a alguém novo ainda aguardam sua aprovação. No nível Cuidadoso, a confirmação é sempre solicitada. Um follow-up nunca é enviado duas vezes.

Os follow-ups nunca enviam notificações por push nem por e-mail. Os rascunhos ficam na sua lista e no resumo da manhã.

Quando já existe uma tarefa aguardando uma resposta naquela conversa, em **Aguardando outras pessoas**, o follow-up passa a fazer parte dessa tarefa. Ela volta no horário previsto para o follow-up, com **Escreva um lembrete curto**, em vez de criar uma segunda tarefa.

Logo antes de enviar, a conversa é verificada novamente. Se alguém tiver escrito desde que o rascunho foi preparado, ele não será enviado: "Não enviado: nova mensagem na conversa". A tarefa mostra a mensagem, quem escreveu e quando, com as opções **Ler** e **Refazer para esta mensagem**. Esta última prepara um novo rascunho que leva a mensagem em conta.

## Revisar os follow-ups

Os follow-ups de um quadro aparecem em uma única tarefa, nunca em uma por e-mail. Enquanto os rascunhos estão sendo preparados, aparece "Escrevendo 3 follow-ups…" e, depois, "8 follow-ups prontos para Alpha testers".

**Revisar** mostra os rascunhos um abaixo do outro, cada um completo, para você ler todos rolando a tela. **Enviar**, **Editar** e **Pular** aparecem no rascunho atual. No teclado, j e k (ou as setas) mudam de rascunho; Enter envia; e edita; s pula (e desfaz a ação se pressionado de novo); x marca ou desmarca; e c pede mudanças. **Enviar todos os marcados** envia os que ainda estiverem marcados.

Enquanto um follow-up é enviado, o botão mostra "Enviando…". Fechar a revisão não interrompe o envio: você ainda verá "1 follow-up a caminho" ou o motivo pelo qual ele não foi enviado.

Todo follow-up vem com um rascunho. Quando não for possível preparar um, aparece o que falta ("Nenhum rascunho. Primeiro, falta: para quem enviar.") e ele não vem marcado. **Escrever** pede o rascunho mesmo assim. Quando há mais de um possível destinatário, aparece "Quem vai receber: selecione ao enviar", e **Enviar** pede que você escolha.

**Pular** desmarca o rascunho e o move para o fim da lista, com a indicação Pulada e a opção **Desfazer**. Ele só é ignorado definitivamente quando você fecha a revisão. Um follow-up ignorado pode voltar com **Trazer de volta** nos follow-ups do projeto ou na tarefa em Feito, desde que nenhum follow-up mais recente tenha sido enviado. O follow-up de um único projeto é uma tarefa normal.

**Pedir mudanças…** reescreve todos os rascunhos marcados ou apenas o atual, conforme as suas instruções. Nada é enviado, e **Desfazer alteração** restaura o texto anterior. Enquanto a caixa de texto estiver aberta ou a reescrita estiver em andamento, nada pode ser enviado. Um rascunho que mudou é mostrado novamente antes de poder ser enviado.

Quando vários follow-ups são enviados em sequência, inclusive com a opção Enviar sem perguntar, cada caixa de e-mail envia um a cada 30 a 45 segundos. A tarefa mostra o andamento: "Enviando 3 de 8…". **Parar o envio** interrompe os próximos: o que já estiver a caminho ainda será enviado, e os demais voltam para a revisão como rascunhos, para enviar mais tarde ("Envio interrompido. 1 enviado, 11 mantidos como rascunhos.").

## E-mails enviados antes de você ter sua Machine

E-mails enviados por você em outro app, antes de sua Machine ler essa caixa de e-mail, também contam. Ela lê a própria conversa ou, quando não consegue, os e-mails anteriores citados na sua última mensagem. Assim, três e-mails sem resposta contam como três, e "Sem resposta há" começa a contar desde o primeiro. Se você já chegou ao máximo, ela não prepara outro rascunho.

## Quando os follow-ups param

Os follow-ups param quando a pessoa responde, quando o projeto é ganho, perdido, arquivado ou movido para uma etapa fechada, e quando você adia ou ignora um follow-up. Antes de preparar um rascunho, sua Machine verifica a conversa em busca de mensagens mais recentes, para não insistir com alguém que já respondeu em outro lugar.

Um follow-up também é encerrado quando alguém já escreveu de novo naquela mesma conversa. O follow-up de outro projeto nunca conta. Quando sua Machine acha que não é necessário fazer um follow-up por outro motivo, a tarefa continua aberta e explica o motivo. Você decide o que fazer.

**Pausar**, em **Follow-ups…**, pausa um quadro ou projeto sem desativar os follow-ups: nenhum rascunho é preparado ou enviado, nenhuma rodada termina e as tarefas de follow-up abertas continuam abertas. Escolha um dia para retomar ou toque em **Retomar** quando quiser. O prazo continua de onde parou, e o que venceu volta aos poucos, um item por vez. Enquanto isso, aparece **Pausado**. Suas outras mensagens continuam sendo enviadas.

Depois do último follow-up sem resposta, o projeto mostra "Sem resposta após 3 follow-ups" e é movido para Parado ou recusado, se essa opção estiver ativada. Se o processo for interrompido antes de qualquer envio, aparece "Follow-ups parados" e o projeto permanece na etapa atual.

Se o e-mail da pessoa voltar com erro e ela tiver outro endereço, o follow-up será enviado para esse endereço ("Voltou, agora para <address>"). Se o endereço de um rascunho retornar com erro antes do envio, o envio fica suspenso: "Não enviado: <address> retornou com erro". O rascunho é movido para o outro endereço e aguarda você tocar em Enviar.

Um reenvio também pode indicar qual endereço usar. Se, nos últimos sete dias, você enviou o mesmo assunto e texto para apenas outro endereço, pela mesma caixa de e-mail, e os dois e-mails estão no follow-up, ele usa a conversa do reenvio. Se um follow-up estiver aguardando você escolher um endereço, o rascunho será preparado novamente assim que o endereço estiver definido.

Se não houver outro endereço, os follow-ups passam para LinkedIn ou WhatsApp quando isso for permitido e vocês conversarem por lá. Caso contrário, param com a mensagem "O e-mail voltou". Se o projeto for importante, você recebe uma tarefa para encontrar um novo endereço.

## Onde encontrar os follow-ups

O cabeçalho do quadro mostra "Follow-ups ativados, próximo: qui.". Um projeto no quadro mostra o próximo follow-up ou indica que um está pronto. A página do projeto lista o que foi enviado, inclusive as mensagens enviadas automaticamente.

Os follow-ups ficam aguardando enquanto sua Machine está ocupada ou perto do limite de uso e são retomados depois. Com a IA incluída, eles compartilham o espaço mensal para rascunhos com as tarefas preparadas com antecedência, então nunca esgotam esse espaço. Em um quadro compartilhado, só a Machine de quem é dono do projeto faz follow-up.

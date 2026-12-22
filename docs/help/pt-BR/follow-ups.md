---
title: Follow-ups
area: graph
summary: Faça follow-up automaticamente quando alguém não responder, em um quadro inteiro ou em um projeto. A assistente pergunta antes, a menos que você diga o contrário.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 8c911ae1bf6e18d6
---
Quando alguém em um quadro para de responder, sua Machine prepara um rascunho de follow-up para você, com a sua voz e na mesma conversa. O recurso fica desativado até você ativá-lo. Quando uma das suas habilidades combina com o quadro, os rascunhos seguem essa habilidade, inclusive na ordem do conteúdo do e-mail.

## Ativar

No quadro, toque em **⋯** e depois em **Follow-ups…**, e marque **Fazer follow-up quando não houver resposta**. Isso vale para todos os projetos do quadro. Ou toque em **Follow-ups desativados** abaixo do nome do quadro, ou em **Fazer follow-up** em uma etapa com projetos sem resposta há 10 dias ou mais.

Para um projeto, toque em **Follow-ups…** no menu **⋯** do quadro ou na página do projeto. **Para este projeto** permite escolher **Ativado**, **Desativado** ou usar a configuração do quadro. A configuração do projeto prevalece sobre a do quadro.

## Configurações

- Por padrão, aguarda de 3 a 7 dias sem resposta. Um follow-up é preparado como rascunho depois do menor prazo e enviado até o maior, mesmo quando seu limite de uso está perto.
- **Só em dias de trabalho**: nada é preparado ou enviado nos seus dias de folga (conforme **Configurações** > **Notificações** > **Horário de trabalho**). O que vencer nesse período fica para a manhã do próximo dia de trabalho. Ativado para Trabalho e desativado para Pessoal.
- Por padrão, faz de 1 a 3 follow-ups. Sempre envia o mínimo e prepara os demais como rascunho. Quando acha melhor parar, o rascunho explica o motivo ("A The Machine pararia por aqui: 9 e-mails sem resposta desde agosto") e não vem marcado. Você pode enviar, pular ou escolher **Parar os follow-ups aqui**. Nunca faz mais do que o máximo.
- **Etapas**: por padrão, **Todas as etapas abertas**, ou seja, não inclui a última etapa do quadro nem Parado ou recusado. **Personalizar** permite ativar ou desativar etapas e definir um prazo próprio para cada uma.
- **Canais**: os canais conectados que podem enviar mensagens. O follow-up é enviado pelo mesmo canal da última mensagem. **Trocar de canal se não houver resposta** tenta o próximo canal permitido.
- **Mover para Parado ou recusado depois do último**: ativado quando o quadro tem essa opção.

## Perguntar antes ou enviar automaticamente

**Perguntar antes de enviar** é a opção padrão: os rascunhos ficam nas suas tarefas. **Enviar sem perguntar** é uma autorização permanente para aquele quadro ou projeto enviar e-mails a pessoas que já participam da conversa. Qualquer situação fora do comum ou falha, ou uma mensagem para alguém novo, ainda precisa da sua aprovação. No nível Cuidadoso, a assistente sempre pergunta. Um follow-up nunca é enviado duas vezes.

Follow-ups nunca enviam notificações por push ou e-mail. Os rascunhos ficam na sua lista e no resumo da manhã.

Quando já há uma tarefa aguardando resposta nessa conversa, em **Aguardando outras pessoas**, o follow-up passa a fazer parte dessa tarefa. Ela volta no momento previsto para o follow-up, com **Escreva um lembrete curto**, em vez de criar uma segunda tarefa.

Pouco antes do envio, a conversa é verificada novamente. Se alguém tiver escrito desde que o rascunho foi preparado, ele não será enviado: "Não enviado: há uma nova mensagem na conversa". A tarefa mostra a mensagem, quem escreveu e quando, com as opções **Ler** e **Refazer para esta mensagem**. Esta última pede um novo rascunho que leve a mensagem em conta.

## Revisar os follow-ups

Os follow-ups de um quadro aparecem em uma única tarefa, nunca em uma tarefa por e-mail. Enquanto os rascunhos estão sendo preparados, aparece "Preparando 3 follow-ups…". Depois, aparece "8 follow-ups prontos para Alpha testers".

**Revisar** mostra os follow-ups um abaixo do outro, cada um por inteiro, para você ler todos em uma única rolagem. **Enviar**, **Editar** e **Pular** aparecem no item atual. No teclado, j e k (ou as setas) mudam de item; Enter envia; e edita; s pula (e desfaz); x marca ou desmarca; e c altera. **Enviar todos os marcados** envia os que ainda estão marcados.

Enquanto um follow-up está sendo enviado, o botão mostra "Enviando…". Fechar a revisão não interrompe o envio: você ainda vê "1 follow-up a caminho" ou o motivo pelo qual ele não foi enviado.

Cada follow-up vem com seu rascunho. Quando não é possível preparar um, aparece o que falta ("Sem rascunho. Falta informar primeiro: para quem vai.") e ele não vem marcado. **Escrever** pede que a assistente prepare o rascunho mesmo assim. Quando há mais de um possível destinatário, aparece "Quem recebe: escolha ao enviar", e **Enviar** pede que você escolha.

**Pular** desmarca o rascunho e o move para o fim da lista, marcado como Ignorado, com a opção **Desfazer**. Ele só é ignorado definitivamente quando você fecha a revisão. Um item ignorado pode voltar com **Trazer de volta** nos follow-ups do projeto ou na tarefa em Feito, desde que nenhum follow-up mais recente tenha sido enviado. O follow-up de um único projeto é uma tarefa normal.

**Pedir mudanças…** reescreve todos os rascunhos marcados ou só o atual, conforme suas instruções. Nada é enviado, e **Desfazer alteração** restaura o texto anterior. Enquanto a caixa estiver aberta ou a reescrita estiver em andamento, nada poderá ser enviado. Um rascunho alterado será mostrado novamente antes do envio.

Quando vários follow-ups são enviados em sequência, inclusive com a opção Enviar sem perguntar, cada caixa de e-mail envia um a cada 30 a 45 segundos. A tarefa mostra o andamento: "Enviando 3 de 8…". **Parar o envio** interrompe os demais. Um que já estiver a caminho ainda será enviado, e os outros voltarão para a revisão como rascunhos, para serem enviados mais tarde ("Interrompido. 1 enviado, 11 mantidos como rascunhos.").

## E-mails enviados antes da sua Machine

E-mails enviados por você em outro aplicativo, antes de sua Machine ler essa caixa de e-mail, também são contabilizados. Ela lê a própria conversa ou, quando isso não é possível, os e-mails anteriores citados na sua última mensagem. Assim, três e-mails sem resposta contam como três, e o período de "Sem resposta há" começa na primeira mensagem. Se você já tiver atingido o máximo, ela não prepara outro rascunho.

## Quando os follow-ups param

Os follow-ups param quando a pessoa responde, quando o projeto é ganho, perdido, arquivado ou movido para uma etapa fechada, e quando você adia ou pula um item. Antes de preparar um rascunho, sua Machine verifica se há algo mais recente na conversa, para não insistir com alguém que já respondeu em outro lugar.

Um follow-up também é encerrado quando alguém já escreveu de novo na mesma conversa. O follow-up de outro projeto nunca conta. Quando sua Machine acha que não é necessário fazer um follow-up por outro motivo, a tarefa continua aberta e explica o motivo. Você decide o que fazer.

**Pausar**, em **Follow-ups…**, suspende um quadro ou projeto sem desativar os follow-ups: nada é preparado ou enviado, nenhuma rodada termina e as tarefas de follow-up abertas continuam abertas. Escolha um dia para retomar ou toque em **Retomar** quando quiser. A espera continua de onde parou, e o que estiver vencido volta aos poucos. Enquanto isso, aparece **Pausado**. Suas outras mensagens continuam sendo enviadas.

Depois do último follow-up sem resposta, o projeto mostra "Sem resposta depois de 3 follow-ups" e passa para Parado ou recusado, se essa opção estiver ativada. Se os follow-ups forem interrompidos antes de qualquer envio, aparece "Follow-ups interrompidos" e o projeto continua na mesma etapa.

Se o e-mail da pessoa voltar e ela tiver outro endereço, o follow-up será enviado para esse endereço ("E-mail devolvido. Agora para <address>"). Se o endereço de um rascunho retornar antes do envio, ele fica retido: "Não enviado: <address> devolvido". Em seguida, passa para o outro endereço da pessoa e fica aguardando você tocar em Enviar.

Um reenvio também pode indicar qual endereço usar. Se, nos últimos sete dias, você tiver enviado o mesmo assunto e texto para apenas outro endereço, pela mesma caixa de e-mail, e os dois e-mails estiverem no follow-up, será usada a conversa do reenvio. Se um follow-up estava aguardando você escolher um endereço, o rascunho é preparado novamente assim que o endereço for definido.

Se não houver outro endereço, os follow-ups passam para LinkedIn ou WhatsApp, quando permitido e se você conversar por lá. Caso contrário, param com a mensagem "E-mail devolvido". Se o projeto for importante, você recebe uma tarefa para encontrar outro endereço.

## Onde você encontra os follow-ups

O cabeçalho do quadro mostra "Follow-ups ativados, próximo: qui.". Um projeto no quadro mostra a data do próximo follow-up ou se ele já está pronto. A página do projeto lista o que foi enviado, inclusive as mensagens enviadas automaticamente.

Os follow-ups aguardam enquanto sua Machine está ocupada ou perto do limite de uso e são retomados depois. No plano Included AI, eles dividem o espaço mensal para rascunhos com as tarefas preparadas com antecedência, então nunca esgotam esse limite. Em um quadro compartilhado, só a Machine da pessoa dona do projeto faz follow-up.

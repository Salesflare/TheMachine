---
title: Follow-ups
area: graph
summary: Faça follow-up automaticamente quando alguém não responder, em um quadro inteiro ou em um projeto. A assistente pergunta antes, a menos que você diga o contrário.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 588cb29f51047e73
---
Quando alguém em um quadro para de responder, sua Machine prepara um follow-up para você, com a sua voz e na mesma conversa. O recurso fica desativado até você ativá-lo. Quando uma das suas habilidades se aplica ao quadro, os rascunhos seguem essa habilidade, inclusive na ordem das informações no e-mail.

## Ativar

Toque em **⋯** em um quadro, depois em **Follow-ups…** e marque **Fazer follow-up quando não houver resposta**. Isso vale para todos os projetos do quadro. Você também pode tocar em **Follow-ups desativados** abaixo do nome do quadro ou em **Fazer follow-up** em uma etapa com projetos sem resposta há mais de 10 dias.

Para um único projeto, toque em **Follow-ups…** no menu **⋯** do projeto, no quadro ou na página dele. Em **Para este projeto**, escolha **Ativado**, **Desativado** ou usar a configuração do quadro. A configuração do projeto prevalece sobre a do quadro.

## Configurações

- Por padrão, a assistente espera de 3 a 7 dias sem resposta. O follow-up é preparado após o menor intervalo e enviado até o maior, mesmo quando seu limite de uso está apertado.
- **Só em dias de trabalho**: nenhum follow-up é preparado ou enviado nos seus dias de folga (definidos em **Configurações** > **Notificações** > **Horário de trabalho**). O que vencer nesse período fica para a manhã do próximo dia de trabalho. Ativado para Trabalho e desativado para Pessoal.
- Por padrão, a assistente faz de 1 a 3 follow-ups. Ela sempre envia o mínimo e prepara rascunhos para os demais. Quando acha melhor parar, o rascunho explica o motivo ("A Machine pararia por aqui: 9 e-mails sem resposta desde agosto") e não vem marcado. Você pode enviá-lo, ignorá-lo ou escolher **Parar os follow-ups aqui**. Nunca são enviados mais do que o máximo.
- **Etapas**: por padrão, **Todas as etapas abertas**, ou seja, todas, menos a última etapa do quadro e Parado ou recusado. Com **Personalizar**, você pode ativar ou desativar etapas e definir um intervalo de espera para cada uma.
- **Canais**: os canais conectados que podem enviar mensagens. O follow-up é enviado pelo mesmo canal da última mensagem. **Trocar de canal se não houver resposta** tenta o próximo canal permitido.
- **Mover para Parado ou recusado depois do último**: ativado quando o quadro tem essa etapa.

## Perguntar antes ou enviar automaticamente

**Perguntar antes de enviar** é a opção padrão: os rascunhos ficam nas suas tarefas. **Enviar sem perguntar** autoriza permanentemente o envio naquele quadro ou projeto, para e-mails a pessoas que já participam da conversa. Qualquer situação fora do comum ou falha, assim como mensagens para alguém novo, ainda fica aguardando sua aprovação. No nível Cuidadoso, a assistente sempre pergunta. Um follow-up nunca é enviado duas vezes.

Os follow-ups nunca enviam notificações push ou por e-mail. Os rascunhos ficam na sua lista e no resumo da manhã.

Antes de enviar, a conversa é verificada novamente. Se alguém tiver escrito desde que o rascunho foi criado, ele não será enviado: "Não enviado: há uma nova mensagem na conversa". A tarefa mostra a mensagem, quem escreveu e quando, além das opções **Ler** e **Refazer para esta mensagem**. Essa última pede um novo rascunho que leva a mensagem em conta.

## Revisar follow-ups

Os follow-ups de um quadro aparecem em uma única tarefa, nunca em uma tarefa por e-mail. Enquanto os rascunhos estão sendo preparados, aparece "Escrevendo 3 follow-ups…". Depois, aparece "8 follow-ups prontos para Alpha testers".

**Revisar** mostra os follow-ups um abaixo do outro, cada um por inteiro, para que você possa ler todos rolando a tela. **Enviar**, **Editar** e **Pular** aparecem no follow-up atual. Com o teclado, j e k (ou as setas) navegam entre eles, Enter envia, e edita, s pula (e desfaz a ação se pressionado de novo), x marca ou desmarca, e c faz alterações. **Enviar todos os selecionados** envia os que ainda estão marcados.

Cada follow-up vem com seu rascunho. Quando não é possível preparar um, a assistente informa o que falta primeiro ("Sem rascunho. Precisa primeiro de: destinatário.") e ele não vem marcado. **Escrever** pede que a assistente prepare o rascunho mesmo assim. Quando há mais de um possível destinatário, aparece "Quem recebe: escolha ao enviar". Ao tocar em **Enviar**, você escolhe o destinatário.

**Pular** desmarca o rascunho e o move para o fim da lista, onde aparece como Ignorado, com a opção **Desfazer**. Ele só é ignorado definitivamente quando você fecha a revisão. Você pode recuperar um rascunho ignorado com **Trazer de volta**, nos follow-ups do projeto ou na tarefa em Feito, desde que nenhum follow-up mais recente tenha sido enviado. O follow-up de um único projeto é uma tarefa normal.

**Pedir mudanças…** reescreve todos os rascunhos marcados ou apenas o atual, de acordo com o que você pedir. Nada é enviado, e **Desfazer alteração** restaura o texto anterior. Enquanto a caixa de texto estiver aberta ou a reescrita estiver em andamento, nada pode ser enviado. Um rascunho que mudou é mostrado novamente antes de poder ser enviado.

Quando vários follow-ups são enviados em sequência, inclusive com a opção Enviar sem perguntar, cada caixa de e-mail envia uma mensagem a cada 30 a 45 segundos. A tarefa mostra o andamento: "Enviando 3 de 8…". **Parar o envio** interrompe o restante. Uma mensagem que já estiver a caminho ainda será enviada, e as outras voltam para a revisão como rascunhos, para serem enviadas mais tarde ("Envio interrompido. 1 enviado, 11 mantidos como rascunhos.").

## E-mails enviados antes de sua Machine

E-mails enviados por você em outro app, antes de sua Machine ler aquela caixa de e-mail, também contam. A assistente lê a própria conversa ou, quando isso não é possível, os e-mails anteriores citados na sua última mensagem. Assim, três e-mails sem resposta contam como três, e o período de "Sem resposta há" começa no primeiro. Se você já chegou ao máximo, a assistente não prepara outro follow-up.

## Quando os follow-ups param

Os follow-ups param quando alguém responde, quando o projeto é ganho, perdido, arquivado ou movido para uma etapa fechada, e quando você adia ou pula um follow-up. Antes de preparar um rascunho, sua Machine verifica se há algo mais recente na conversa, para não insistir com alguém que já respondeu em outro lugar.

Um follow-up também é encerrado quando alguém já escreveu novamente naquela mesma conversa. Um follow-up de outro projeto não conta. Quando sua Machine acha que não é necessário fazer um follow-up por outro motivo, a tarefa continua aberta e informa o motivo. Você decide o que fazer.

**Pausar**, em **Follow-ups…**, pausa um quadro ou projeto sem desativar os follow-ups. Nenhum follow-up é preparado ou enviado, nenhuma rodada termina e as tarefas de follow-up abertas continuam abertas. Escolha um dia para retomar ou toque em **Retomar** quando quiser. O tempo de espera continua de onde parou, e os follow-ups vencidos são enviados um de cada vez. Enquanto isso, aparece **Pausado**.

Depois do último follow-up sem resposta, o projeto mostra "Sem resposta após 3 follow-ups" e é movido para Parado ou recusado, se essa opção estiver ativada. Se os follow-ups forem interrompidos antes de qualquer envio, aparece "Follow-ups interrompidos" e o projeto continua na mesma etapa.

Se o e-mail de alguém for devolvido e essa pessoa tiver outro endereço, o follow-up será enviado para lá ("E-mail devolvido, agora para <address>"). Se o endereço de um rascunho deixar de funcionar antes do envio, o envio fica suspenso: "Não enviado: <address> devolveu a mensagem". O follow-up é direcionado para o outro endereço e fica aguardando que você toque em Enviar.

Se não houver outro endereço, os follow-ups passam para o LinkedIn ou WhatsApp, quando permitido e se você conversar com a pessoa por lá. Caso contrário, param com a mensagem "E-mail devolvido". Se o projeto for importante, você recebe uma tarefa para encontrar um novo endereço.

## Onde encontrar

O cabeçalho do quadro mostra "Follow-ups ativados, próximo: qui.". No quadro, o projeto mostra o próximo follow-up ou informa que há um pronto. A página do projeto lista os follow-ups enviados, inclusive os enviados automaticamente.

Os follow-ups ficam aguardando enquanto sua Machine está ocupada ou perto do limite de uso e são retomados mais tarde. Na IA incluída, eles dividem o limite mensal de rascunhos com as tarefas preparadas com antecedência, então nunca o esgotam. Em um quadro compartilhado, só a Machine de quem é dono do projeto faz follow-up.

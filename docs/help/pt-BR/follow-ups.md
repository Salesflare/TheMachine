---
title: Follow-ups
area: graph
summary: Faça follow-up automaticamente quando alguém não responder, em um quadro inteiro ou em um projeto. A The Machine pede sua confirmação antes, a menos que você escolha outra opção.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: ee1c80915ae371ac
---
Quando alguém em um quadro para de responder, sua Machine prepara o rascunho do follow-up para você, no seu tom e na mesma conversa. O recurso fica desativado até você ativá-lo. Se uma das suas habilidades se aplicar ao quadro, os rascunhos seguem essa habilidade, inclusive na ordem das informações no e-mail.

## Ativar

No quadro, toque em **⋯** e depois em **Follow-ups…**. Marque **Fazer follow-up quando não houver resposta**. Isso vale para todos os projetos do quadro. Você também pode tocar em **Follow-ups desativados** abaixo do nome do quadro ou em **Fazer follow-up** em uma etapa com projetos sem resposta há 10 dias ou mais.

Para um único projeto, toque em **Follow-ups…** no menu **⋯** do quadro ou na página do projeto. Em **Para este projeto**, escolha **Ativado**, **Desativado** ou a configuração do quadro. A configuração do projeto tem prioridade sobre a do quadro.

## Configurações

- Por padrão, aguarde de 3 a 7 dias sem resposta. O follow-up é preparado como rascunho depois do menor prazo e enviado até o maior prazo, mesmo quando seu uso está perto do limite.
- **Só em dias de trabalho**: nenhum rascunho é preparado nem enviado nos seus dias de folga, conforme **Configurações** > **Notificações** > **Horário de trabalho**. O que vencer nesse período fica para a próxima manhã de trabalho. Ativado para Trabalho e desativado para Pessoal.
- Por padrão, faça de 1 a 3 follow-ups. A The Machine sempre envia o mínimo e prepara o restante como rascunho. Se achar melhor parar, o rascunho explica o motivo ("A The Machine pararia por aqui: 9 e-mails sem resposta desde agosto") e não vem marcado. Você pode enviá-lo, pular ou escolher **Parar os follow-ups aqui**. Nunca são enviados mais que o máximo.
- **Etapas**: por padrão, **Todas as etapas abertas**, exceto a última etapa do quadro e Parado ou recusado. Em **Personalizar**, você pode ativar ou desativar etapas e definir um prazo próprio para cada uma.
- **Canais**: os canais conectados que permitem enviar mensagens. O follow-up é enviado pelo mesmo canal da última mensagem. **Trocar de canal se não houver resposta** tenta o próximo canal permitido.
- **Mover para Parado ou recusado depois do último**: ativado quando o quadro tem essa linha.

## Pedir confirmação ou enviar automaticamente

**Perguntar antes de enviar** é a opção padrão: os rascunhos ficam nas suas tarefas. **Enviar sem perguntar** autoriza o envio contínuo para aquele quadro ou projeto, por e-mail, a pessoas que já participam da conversa. Qualquer situação fora do comum ou envio com falha, assim como mensagens para alguém novo, ainda espera sua aprovação. O nível Cuidadoso sempre pede sua confirmação. Um follow-up nunca é enviado duas vezes.

Os follow-ups nunca enviam notificações por push ou e-mail. Os rascunhos ficam na sua lista e no resumo da manhã.

Quando uma tarefa da conversa já estiver aguardando a outra pessoa, em **Aguardando outras pessoas**, o follow-up passa a fazer parte dessa tarefa. Ela volta no horário previsto para o follow-up, com **Escreva um lembrete curto**, em vez de criar uma segunda tarefa.

Logo antes do envio, a conversa é verificada novamente. Se alguém tiver escrito desde que o rascunho foi preparado, ele não será enviado: "Não enviado: nova mensagem na conversa". A tarefa mostra a mensagem, quem escreveu e quando, com as opções **Ler** e **Refazer para esta mensagem**. Esta última prepara um novo rascunho levando a mensagem em conta.

## Revisar follow-ups

Os follow-ups de um quadro aparecem em uma só tarefa, nunca em uma tarefa por e-mail. Enquanto os rascunhos estão sendo preparados, aparece "Escrevendo 3 follow-ups…" e, depois, "8 follow-ups prontos para Alpha testers".

Em **Revisar**, os follow-ups aparecem um abaixo do outro, na íntegra, para você ler todos em sequência. **Enviar**, **Editar** e **Pular** aparecem no item atual. No teclado, j e k (ou as setas) avançam e voltam, Enter envia, e edita, s pula (e desfaz a ação se pressionada de novo), x marca ou desmarca e c permite fazer alterações. **Enviar todos os marcados** envia os itens que continuarem marcados.

Durante o envio, o botão mostra "Enviando…". Fechar a revisão não interrompe o processo. Você ainda verá "1 follow-up a caminho" ou o motivo pelo qual ele não foi enviado.

Todo follow-up vem com um rascunho. Quando não for possível preparar um, aparece o que falta ("Sem rascunho. Falta informar quem vai receber.") e o item não vem marcado. **Escrever** tenta preparar o rascunho mesmo assim. Se houver mais de um possível destinatário, aparece "Quem recebe: escolha ao enviar" e, ao tocar em **Enviar**, você poderá escolher.

**Pular** desmarca o rascunho e o move para o fim da lista, com a indicação "Ignorado" e a opção **Desfazer**. Ele só é ignorado definitivamente quando você fecha a revisão. Para recuperar um item ignorado, toque em **Trazer de volta** nos follow-ups do projeto ou na tarefa em Feito, desde que não tenha chegado um follow-up mais recente. O follow-up de um único projeto é uma tarefa normal.

**Pedir mudanças…** reescreve todos os rascunhos marcados ou apenas o atual, conforme suas instruções. Nada é enviado, e **Desfazer alteração** recupera o texto anterior. Enquanto a caixa estiver aberta ou a reescrita estiver em andamento, nada poderá ser enviado. Um rascunho que mudar será exibido novamente antes do envio.

Quando vários follow-ups são enviados em sequência, inclusive com a opção Enviar sem perguntar, cada caixa de e-mail envia um a cada 30 a 45 segundos. A tarefa mostra o andamento: "Enviando 3 de 8…". **Parar o envio** interrompe os demais. Um follow-up que já estiver a caminho ainda será enviado; os outros voltam para a revisão como rascunhos, para envio posterior ("Envio interrompido. 1 enviado, 11 mantidos como rascunhos.").

## E-mails enviados antes de a sua Machine ler a caixa de entrada

E-mails enviados por você em outro app também contam, mesmo que sua Machine ainda não tivesse lido aquela caixa de entrada. Ela verifica a própria conversa ou, quando não consegue, os e-mails anteriores citados na sua última mensagem. Por isso, três e-mails sem resposta contam como três, e "Sem resposta há" conta o tempo desde o primeiro. Se você já tiver atingido o máximo, nenhum outro follow-up será preparado.

## Quando os follow-ups param

Os follow-ups param quando alguém responde, quando o projeto é ganho, perdido, arquivado ou movido para uma etapa fechada, e quando você adia ou pula um. Antes de preparar um rascunho, sua Machine verifica se há algo mais recente na conversa, para não insistir com alguém que já respondeu em outro lugar.

Um follow-up também é encerrado quando alguém escreve novamente na mesma conversa. Um follow-up de outro projeto não conta. Se sua Machine achar que não é necessário fazer um follow-up por outro motivo, a tarefa continua aberta e explica o motivo. Você decide o que fazer.

**Pausar** em **Follow-ups…** suspende os follow-ups de um quadro ou projeto sem desativá-los. Nenhum rascunho é preparado ou enviado, nenhuma rodada é encerrada e as tarefas de follow-up abertas continuam abertas. Escolha um dia para retomar ou toque em **Retomar** quando quiser. O prazo continua de onde parou, e os itens vencidos voltam um por um. Enquanto isso, aparece **Pausado**.

Depois do último follow-up sem resposta, o projeto mostra "Sem resposta após 3 follow-ups" e passa para Parado ou recusado, se essa opção estiver ativada. Se os follow-ups forem interrompidos antes de qualquer envio, aparece "Follow-ups interrompidos" e o projeto continua na mesma etapa.

Se o e-mail de alguém voltar e essa pessoa tiver outro endereço, o follow-up será enviado para lá ("E-mail devolvido, agora para <address>"). Se o endereço de um rascunho retornar uma mensagem de erro antes do envio, o rascunho fica retido: "Não enviado: <address> devolveu a mensagem". Ele passa a aguardar seu envio para o outro endereço da pessoa.

Uma mensagem reenviada também pode indicar qual endereço usar. Se você enviou o mesmo assunto e texto para apenas um outro endereço pela mesma caixa de entrada nos últimos sete dias, e os dois e-mails estão no follow-up, o reenvio usa a conversa correspondente. Se um follow-up estiver aguardando você escolher um endereço, o rascunho será preparado novamente assim que o endereço for definido.

Se não houver outro endereço, os follow-ups passam para o LinkedIn ou o WhatsApp quando essa opção estiver disponível e você conversar por lá. Caso contrário, param com a mensagem "E-mail devolvido". Se o projeto for importante, você receberá uma tarefa para encontrar um novo endereço.

## Onde encontrar

O cabeçalho do quadro mostra "Follow-ups ativados, próximo: qui.". Um projeto no quadro mostra o próximo follow-up ou informa que ele está pronto. A página do projeto lista o que foi enviado, inclusive as mensagens enviadas automaticamente.

Os follow-ups ficam aguardando enquanto sua Machine está ocupada ou perto do limite de uso e são retomados depois. Com a IA incluída, eles dividem o limite mensal de rascunhos com as tarefas preparadas com antecedência, sem nunca esgotá-lo. Em um quadro compartilhado, só a Machine da pessoa responsável pelo projeto faz follow-up.

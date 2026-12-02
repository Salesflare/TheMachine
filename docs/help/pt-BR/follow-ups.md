---
title: Follow-ups
area: graph
summary: Sua Machine faz follow-up automaticamente quando alguém não responde, em todo um quadro ou em um projeto. Ela pergunta antes, a menos que você diga o contrário.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 301c311d3f9dd558
---
Quando alguém em um quadro para de responder, sua Machine prepara um rascunho de follow-up para você, com a sua voz e na mesma conversa. O recurso fica desativado até você ativá-lo. Quando uma das suas habilidades se aplica ao quadro, os rascunhos seguem essa habilidade, inclusive a ordem dos itens no e-mail.

## Ativar

Toque em **⋯** no quadro, depois em **Follow-ups…** e marque **Fazer follow-up quando não houver resposta**. Isso vale para todos os projetos do quadro. Você também pode tocar em **Follow-ups desativados** abaixo do nome do quadro ou em **Fazer follow-up** em uma etapa com projetos sem resposta há mais de 10 dias.

Para um projeto, toque em **Follow-ups…** no menu **⋯** do projeto no quadro ou na página dele. **Para este projeto** permite escolher **Ativado**, **Desativado** ou a configuração do quadro. A configuração do projeto tem prioridade sobre a do quadro.

## Configurações

- Por padrão, aguarda de 3 a 7 dias sem resposta. O follow-up é preparado depois do menor prazo e enviado até o maior, mesmo quando seu limite de uso está quase no fim.
- **Só em dias de trabalho**: nada é preparado nem enviado nos seus dias de folga (em **Configurações** > **Notificações** > **Horário de trabalho**). O que vencer nesse período fica para a manhã do próximo dia de trabalho. Ativado para Trabalho e desativado para Pessoal.
- Por padrão, faz de 1 a 3 follow-ups. Sempre envia o mínimo e prepara rascunhos para os demais. Quando sua Machine acha melhor parar, o rascunho explica o motivo ("A Machine pararia por aqui: 9 e-mails sem resposta desde agosto") e não fica marcado. Você pode enviar, pular ou escolher **Parar os follow-ups aqui**. O número nunca passa do máximo.
- **Etapas**: **Todas as etapas abertas**, ou seja, não inclui a última etapa do quadro nem Parado ou recusado. **Personalizar** permite ativar ou desativar etapas e definir um prazo próprio para cada uma.
- **Canais**: os canais conectados que permitem enviar mensagens. O follow-up é enviado pelo mesmo canal da última mensagem. **Trocar de canal se não houver resposta** tenta o próximo canal permitido.
- **Mover para Parado ou recusado depois do último**: ativado quando o quadro tem essa etapa.

## Perguntar antes de enviar ou enviar automaticamente

**Perguntar antes de enviar** é a opção padrão: os rascunhos ficam nas suas tarefas. **Enviar sem perguntar** dá permissão permanente para esse quadro ou projeto, para e-mails enviados a pessoas que já participam da conversa. Qualquer situação incomum ou erro, ou uma mensagem para alguém novo, ainda aguarda sua aprovação. No nível de cautela Cuidadoso, sempre é preciso perguntar. Um follow-up nunca é enviado duas vezes.

Os follow-ups nunca enviam notificações, por push nem por e-mail: os rascunhos ficam na sua lista e no resumo da manhã.

Antes de enviar, a conversa é verificada novamente. Se alguém tiver escrito desde que o rascunho foi criado, ele não será enviado: "Não enviado: há uma nova mensagem na conversa". A tarefa mostra essa mensagem, quem escreveu e quando, com as opções **Ler** e **Refazer para esta mensagem**. Esta última pede um novo rascunho que leve a mensagem em conta.

## Revisar follow-ups

Os follow-ups de um quadro aparecem em uma única tarefa, nunca em uma tarefa por e-mail. Enquanto os rascunhos estão sendo preparados, aparece "Escrevendo 3 follow-ups…". Depois, aparece "8 follow-ups prontos para Alpha testers".

**Revisar** mostra os follow-ups um abaixo do outro, cada um na íntegra, para você ler todos de uma vez. **Enviar**, **Editar** e **Pular** aparecem no follow-up atual. No teclado, j e k (ou as setas) avançam e voltam, Enter envia, e edita, s pula (e desfaz a ação se pressionado novamente), x marca ou desmarca, e c pede mudanças. **Enviar todos os marcados** envia os que continuarem marcados.

Todo follow-up vem com um rascunho. Quando não é possível escrever um, a tarefa informa o que falta primeiro ("Sem rascunho. Falta primeiro: para quem enviar.") e não fica marcada. **Escrever** pede o rascunho mesmo assim. Quando há mais de um possível destinatário, aparece "Quem recebe: escolha ao enviar", e **Enviar** pede que você escolha.

**Pular** desmarca um rascunho e o move para o fim da lista, com o status Ignorado e a opção **Desfazer**. Ele será ignorado definitivamente quando você fechar a revisão. Um item ignorado pode voltar com **Trazer de volta** nos follow-ups do projeto ou na tarefa em Feito, desde que não tenha chegado um follow-up mais recente. O follow-up de um único projeto é uma tarefa normal.

**Pedir mudanças…** reescreve todos os rascunhos marcados ou apenas o atual, conforme as suas instruções. Nada é enviado, e **Desfazer alteração** restaura o texto anterior. Enquanto a caixa de instruções estiver aberta ou a reescrita estiver em andamento, nada pode ser enviado. Um rascunho que mudou é mostrado novamente antes de poder ser enviado.

Quando vários follow-ups são enviados em sequência, inclusive com a opção Enviar sem perguntar, cada conta de e-mail envia um a cada 30 a 45 segundos. A tarefa mostra o progresso: "Enviando 3 de 8…". **Parar o envio** interrompe os demais. Um que já esteja a caminho ainda será enviado, e os outros voltam para a revisão como rascunhos, para enviar mais tarde ("Envio interrompido. 1 enviado, 11 mantidos como rascunhos.").

## E-mails enviados antes de sua Machine

E-mails enviados por você em outro app, antes de sua Machine ler essa caixa de entrada, também são contabilizados. Ela lê a própria conversa ou, quando não consegue, os e-mails anteriores citados na sua última mensagem. Assim, três e-mails sem resposta contam como três, e o período de "Sem resposta há" começa no primeiro. Se você já tiver atingido o máximo, ela não prepara outro rascunho.

## Quando os follow-ups param

Os follow-ups param quando a pessoa responde, quando o projeto é ganho, perdido, arquivado ou movido para uma etapa fechada, e quando você adia ou pula um. Antes de preparar um rascunho, sua Machine verifica se há algo mais recente na conversa, para não incomodar alguém que já respondeu em outro lugar.

Um follow-up também é encerrado quando alguém já escreveu novamente na mesma conversa. O follow-up de outro projeto não conta. Quando sua Machine acha que não é necessário por outro motivo, a tarefa continua aberta e explica por quê. Você decide o que fazer.

**Pausar** em **Follow-ups…** suspende um quadro ou projeto sem desativar os follow-ups: nada é preparado nem enviado, nenhuma rodada termina e as tarefas de follow-up abertas continuam abertas. Escolha um dia para retomar ou toque em **Retomar** quando quiser. O prazo continua de onde parou, e os itens vencidos chegam um de cada vez. Enquanto isso, aparece o status **Pausado**.

Depois do último follow-up sem resposta, o projeto mostra "Sem resposta após 3 follow-ups" e vai para Parado ou recusado, se essa opção estiver ativada. Se os follow-ups forem interrompidos antes de qualquer envio, aparece "Follow-ups interrompidos" e o projeto permanece na etapa atual.

Se o e-mail da pessoa não for entregue e ela tiver outro endereço, o follow-up será enviado para esse endereço ("Não entregue, agora para <address>"). Se um endereço de e-mail de um rascunho não funcionar antes do envio, o envio fica suspenso: "Não enviado: <address> não recebeu a mensagem". O follow-up passa para o outro endereço e aguarda você tocar em Enviar.

Se não houver outro endereço, os follow-ups passam para o LinkedIn ou WhatsApp quando esses canais forem permitidos e vocês conversarem por lá. Caso contrário, param com a mensagem "E-mail não entregue". Se o projeto for importante, você recebe uma tarefa para encontrar um novo endereço.

## Onde encontrar

O cabeçalho do quadro mostra "Follow-ups ativados, próximo: qui.". Um projeto no quadro mostra o próximo follow-up ou informa que já está pronto. A página do projeto lista o que foi enviado, inclusive o que foi enviado automaticamente.

Os follow-ups aguardam enquanto sua Machine está ocupada ou perto do limite de uso e são retomados depois. Em um quadro compartilhado, somente a Machine de quem é dono do projeto faz follow-up.

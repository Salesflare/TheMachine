---
title: Notificações
area: settings
summary: O que chega até você, por onde e quando: só o que não pode esperar faz barulho. O resto fica em um resumo da manhã.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: f07255d7a30493de
---
Quer receber menos notificações ou de outro jeito? Em **Configurações**, **Notificações**, escolha por onde cada tipo chega até você:

- **Novas tarefas**: só o que não pode esperar, como algo que vence hoje ou é urgente.
- **Resultados e perguntas**: uma resposta pronta para enviar, um login necessário para uma tarefa ou uma pergunta do Fleet.
- **Lembretes**: tarefas adiadas e respostas que você está esperando, quando voltarem.
- **Resumo da manhã**: um resumo breve do seu dia. Veja abaixo.
- **Resumo do fim do dia**: o que foi feito hoje e o que ficou em aberto para amanhã. Veja abaixo.

Cada tipo tem uma opção para **Telefone** (o app para celular ou as notificações no navegador do celular), **Computador** (o app para computador ou as notificações no navegador do computador), **Telegram**, depois de configurado, e **E-mail**, em uma Machine hospedada ou em uma na The Machine Network. Todas vêm ativadas, exceto os resumos no Telegram. As opções de Celular e Computador começam com a mesma configuração da antiga opção **Push**.

Uma coluna sem dispositivos mostra **Nenhum ainda**. As opções dela ficam desativadas até que um dispositivo esteja com as notificações ativadas. Abaixo da tabela, cada dispositivo é identificado como celular ou computador.

Seu **Horário de trabalho** fica na mesma aba: dias de trabalho, quando as notificações podem ser enviadas, quando os itens adiados voltam, os horários dos resumos e seu fuso horário. Veja [Horário de trabalho](work-hours.md).

## Só o que não pode esperar

Uma notificação push, um alerta do Telegram ou um e-mail só é enviado para:

- uma tarefa que vence hoje ou foi marcada como urgente;
- uma resposta que alguém está esperando, já escrita e pronta para enviar;
- uma tarefa que precisa que você faça login;
- um item adiado que voltou no horário escolhido.

A primeira tarefa também gera uma notificação, uma única vez e sem som, quando a primeira verificação da sua Machine não encontra nada para você.

Todo o resto aparece sem alarde no painel e, silenciosamente, no Telegram, aguardando o resumo da manhã. Em um dia de folga, só o que é urgente ou vence hoje faz barulho. Você recebe no máximo 8 notificações push por dia. Depois de 3 dias sem abrir o painel, só chega o resumo da manhã, até você voltar.

## Quando chegam as notificações

O sistema verifica se você está usando o painel de verdade, não apenas se ele está aberto:

- Em uso (na tela, e você clicou, digitou ou rolou nos últimos 10 minutos): nada faz barulho. As mensagens do Telegram chegam em silêncio. Só abrir ou recarregar o painel não conta.
- Ausente (em segundo plano, fechado ou sem atividade há 10 minutos): uma notificação push chega um minuto depois que você sai, a menos que você volte e a veja. Ela chega ao celular, ao computador ou a ambos, conforme a linha daquele tipo de notificação.
- Se nada chegar até você nos 15 minutos seguintes e não puder esperar: um e-mail sobre isso, no máximo um por hora. O que você já viu ou resolveu fica de fora, e cada tarefa aparece uma vez, com o status atual. Na maioria dos dias, o resumo da manhã é o único e-mail.
- Considera-se que uma notificação chegou quando aparece no celular ou no navegador, ou quando o Telegram recebe a mensagem. Um celular desligado, sem conexão ou com as notificações desativadas não conta. O mesmo vale para o Telegram enquanto o painel está em uso. Se a notificação apareceu apenas no computador, o que for urgente ou vencer hoje ainda será enviado por e-mail: talvez você não esteja por perto.
- Sem app para celular, notificações do navegador ou Telegram? O e-mail será enviado para tudo o que está listado acima.
- Se não for possível enviar pelo Telegram: a notificação push será enviada mesmo assim, uma vez, e o Telegram tentará enviar de novo automaticamente.
- Se alguém da equipe atribuir uma tarefa a você e sua Machine não tiver um celular nem Telegram para avisar você: um e-mail com o título e um link será enviado 15 minutos depois, se você ainda não tiver visto a tarefa. Desative **E-mail** em **Resultados e perguntas** para não receber esse aviso.
- Quando o login da sua IA expirar: um aviso será enviado durante o horário de trabalho, pelos canais escolhidos em **Resultados e perguntas**. A notificação push informa o que será pausado. Quando sua Machine tiver uma página de configuração ou um link para o painel, o e-mail incluirá o botão **Entrar de novo**. Se a data de expiração do seu login no Claude for conhecida, o e-mail pode chegar até 3 dias antes.
- Se uma fonte parar até você fazer login de novo ou perder o acesso: um aviso será enviado uma hora depois, pelos mesmos canais, informando desde quando não chegam novidades. Três dias depois, chega um lembrete. Veja [Conexões](connections.md).
- Uma sequência do LinkedIn é encerrada automaticamente: um aviso que abre a tarefa correspondente e um lembrete três dias úteis depois. Veja [LinkedIn](linkedin.md).
- Outra coisa parou de funcionar sozinha: conexões do LinkedIn ou mensagens antigas que não foram lidas por mais de dois dias, uma habilidade aprendida que se desativou sozinha ou um celular ou Mac que recebeu mensagens e ficou em silêncio por três dias. Um aviso em um dia útil e um lembrete três dias úteis depois.
- Uma rotina cujo último dia já passou aparece em uma linha no resumo da manhã seguinte.

Se as notificações de um celular pararem sozinhas, **Configurações**, **Notificações** mantém o aparelho na lista e mostra desde quando isso aconteceu e como reativá-las.
- Fora do seu horário de trabalho: nada. O resumo da manhã inclui essas informações.
- Uma nova tarefa de trabalho em um dia de folga espera até o horário do resumo no próximo dia útil. A tarefa mostra quando você vai recebê-la, como em Notificação seg., 2 nov. · 08:30.

Atualizações de progresso e edições nunca geram notificações. Se aparecer um resultado mais recente em uma tarefa que você ainda não viu, ele será atualizado sem uma nova notificação. Vários avisos de uma vez geram uma única notificação. O ícone do app mostra quantas tarefas precisam da sua atenção.

## A assistente levanta a mão

Estamos testando esse recurso, que ainda não está disponível para todo mundo. Quando um trabalho que você pediu fica pronto ou depende de uma resposta sua, a assistente no computador levanta a mão em vez de enviar uma notificação, sem fazer barulho. Ao lado, aparece o que ela encontrou ou a pergunta. Ela faz o mesmo com algo que você não pediu quando não pode esperar.

Um trabalho que você pediu e que pode esperar também pode fazer a assistente levantar a mão, mas só durante seu horário de trabalho. O trabalho que não deu em nada fica como uma linha discreta na sua lista. O que você abriu desse jeito não aparece de novo no próximo resumo da manhã, a menos que vença naquele dia.

**Ver** abre o [Chat](main-chat.md) com a resposta e a próxima etapa. **Depois** adia por duas horas. Se você não fizer nada, a mão abaixa e a tarefa continua na sua lista.

Isso só acontece no computador que você está usando, durante seu horário de trabalho, e nunca enquanto você está em uma conversa por voz ou usando o painel. Com a tela bloqueada ou em tela cheia, durante uma apresentação ou com o app fechado, vale o comportamento normal. O mesmo acontece com uma tarefa cujo texto não pode aparecer nas notificações.

No máximo três por dia. Depois disso, as notificações são enviadas normalmente. Se você ignorar três seguidas, a assistente para de levantar a mão por uma semana.

## Botões nas notificações

Cada notificação tem botões para a próxima etapa. No app para celular:

- Nova tarefa: **Fazer**, **Adiar**, **Marcar como feito**.
- Rascunho pronto: **Abrir rascunho**, **Adiar**, **Marcar como feito**.
- Resultado pronto: **Abrir**, **Marcar como feito**, **Adiar**.
- Precisa da sua resposta, está com problema ou exige login: **Responder**, **Abrir** ou **Entrar**, depois **Adiar** e **Marcar como feito**.
- Lembrete: **Marcar como feito**, **Adiar**, **Abrir**.
- Alguém ainda não respondeu: **Escrever lembrete**, **Adiar**, **Marcar como feito**. No iPhone, o primeiro botão diz **Fazer**.
- Resumo da manhã: toque para abrir.

O navegador e o Telegram mostram dois botões. Para perguntas do Fleet, os botões continuam sendo **Responder** e **Recusar**.

Nada é enviado, pago ou enviado para processamento por uma notificação. Um rascunho sempre abre primeiro para você conferir antes do envio. **Abrir rascunho** mostra a tarefa na sua lista, com o rascunho completo. **Fazer** só inicia o trabalho em uma nova tarefa, e **Escrever lembrete** só cria um rascunho.

No app para celular, **Adiar** e **Marcar como feito** pedem que você desbloqueie o aparelho primeiro. No navegador, os botões abrem o painel, onde a ação é realizada. Ao adiar uma tarefa, ela volta em duas horas. No caso de um lembrete, ela volta na manhã seguinte.

Os e-mails têm links para abrir e, no caso do que está aguardando, para adiar. Eles só abrem o painel.

Ao tocar em uma notificação, ou em Abrir no e-mail ou no Telegram, a tarefa aparece destacada na sua lista, onde quer que esteja: **Feito agora**, **Feito**, **Volta mais tarde** ou outra visualização. A notificação nunca abre o chat. Se a página ainda não tiver sido atualizada, ela acompanha a tarefa assim que for atualizada. Uma notificação sobre outra coisa abre o item correspondente: uma página pronta, uma rotina ou uma conexão na qual você precisa entrar de novo.

## O resumo da manhã

Ele chega nos dias úteis, no horário de **Resumo da manhã**, a menos que não haja nada para informar. Se esse horário for anterior a **Itens adiados voltam às**, o resumo espera até 5 minutos depois desse horário para incluir as tarefas que voltam naquela manhã. **Prévia** mostra o resumo sem enviá-lo.

Se não for possível enviar o resumo, por exemplo, porque o computador ainda não voltou a ficar on-line, o sistema tenta de novo a cada 5 minutos, por até 3 horas e dentro do seu horário de trabalho. O resumo do fim do dia funciona da mesma forma.

Por padrão, ele é enviado por notificação push e e-mail, em um formato breve para bater o olho:

- uma saudação com o que importa naquele dia, como “Bom dia, Sam. 2 respostas estão prontas para enviar” ou, para uma tarefa, “Bom dia, Sam. Pronto para sua aprovação: Enviar o formulário do pedido”. Só contam como prontas as tarefas com um rascunho ou resultado para aprovar. Uma tarefa que precisa da sua resposta primeiro não conta;
- as tarefas incluídas na saudação, cada uma com um link para abrir, e o que vence hoje. Caso contrário, aparecem no máximo três coisas para fazer;
- até cinco tarefas que você mesmo adicionou e que estão aguardando você, independentemente do que a saudação contabiliza;
- quantas outras tarefas podem esperar e quanto tempo você leva para resolvê-las, no seu ritmo. Por exemplo: “Mais 12 podem esperar, cerca de 5 min para resolver.” Tarefas que aguardam sua resposta não entram nesse tempo. Uma tarefa que vence hoje, mas foi adiada para mais tarde, ou na qual The Machine ainda está trabalhando, só é contabilizada quando estiver aguardando você. A contagem corresponde às tarefas que estão aguardando na sua lista.
- seus compromissos em uma linha.

**Abrir** mostra a tarefa destacada na sua lista, mesmo que ela esteja concluída ou adiada. Uma promessa abre a tarefa correspondente ou, se ainda não houver uma, a página da promessa.

A notificação push traz o mesmo conteúdo, sem links. Toque nela ou no link no fim do e-mail para ler esse resumo novamente em **Tarefas**. No Telegram, ele vem com uma saudação e uma despedida, e **Abrir**, logo abaixo, faz o mesmo.

### Em formato de história

Estamos testando esse recurso, que ainda não está disponível para todo mundo. Com **Escrever como uma história** ativado em **Configurações**, **Notificações**, **Resumo da manhã**, o resumo que você abre em **Tarefas** começa com uma história breve sobre o seu dia: uma ou duas coisas mais importantes e por quê, o que mudou desde seu último dia de trabalho e o que vem pela frente. Cada item mencionado é um link.

A história não menciona tudo. A lista de sempre aparece logo abaixo, e a notificação e o e-mail continuam iguais.

**Trabalho** e **Pessoal** têm suas próprias seções, cada uma feita apenas com os itens daquela área. Assim, **Copiar Trabalho** nunca inclui nada de Pessoal. Com o filtro **Trabalho** ou **Pessoal** ativado, você vê e copia apenas os itens daquela área.

**Ouvir** lê o resumo em voz alta com a voz do próprio dispositivo, sem enviar nada para nenhum lugar. **Parar** interrompe a leitura. Se o dispositivo não tiver uma voz no seu idioma, o botão não aparece.

Sua Machine confere cada frase com as tarefas e reuniões a que ela se refere e remove o que não for confirmado. Se sobrar pouco conteúdo ou a história não ficar pronta a tempo, você recebe o resumo sem ela. O mesmo acontece em um dia com apenas uma coisa para contar e quando [Cuidadoso](security-levels.md) ou **Texto nas notificações** oculta o texto das tarefas.

## O resumo do fim do dia

Ele chega uma vez nos dias úteis, no horário definido em **Horário de trabalho**, por padrão 15 minutos antes de **Até**, pelos canais escolhidos na linha correspondente acima. Só chega nos dias em que você esteve por lá: usou o painel ou fez uma escolha em uma tarefa, no Telegram, no chat ou por voz. Se você não concluiu nenhuma tarefa nem participou de uma reunião naquele dia, não recebe o resumo.

Ele começa com um total do dia, como “Boa noite, Sam. 4 tarefas concluídas hoje”, seguido de uma seção de **Trabalho** e outra de **Pessoal**. Se uma seção não tiver nada, ela não aparece. Um alerta sobre sua Machine não aparece em nenhuma das duas. Cada seção inclui:

- **Feito hoje**: até três tarefas concluídas por você ou pela sua Machine, depois “+12 mais” e as reuniões do dia, como “+3 reuniões: conversa sobre preços e mais 2”;
- **Em aberto para amanhã** (ou para o próximo dia útil, se for sexta-feira): as primeiras reuniões e o que vence.

O resumo termina com o número de tarefas que ainda precisam de você. Toque na notificação push ou no link no fim do e-mail para ler de novo, com **Copiar Trabalho** e **Copiar Pessoal**. Para parar de receber o resumo, desative a linha correspondente.

## Privacidade

A notificação push vai diretamente da sua Machine para o dispositivo, criptografada para ele. O e-mail passa pelo servidor de e-mail da The Machine e pelo seu provedor de e-mail. Quando [Cuidadosa](security-levels.md) oculta o texto das tarefas nas notificações, os e-mails mostram apenas as contagens. Desative **E-mail** para um tipo de notificação para não recebê-lo por e-mail.

Ative as notificações push de um dispositivo em **Este dispositivo** ou veja [Instalar o app](phone-app.md). O [app para celular](mobile-app.md) envia uma linha simples pela Apple ou pelo Google e, em seguida, pede o título e a próxima etapa à sua Machine.

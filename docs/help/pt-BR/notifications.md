---
title: Notificações
area: settings
summary: O que chega até você, onde e quando: só o que não pode esperar toca. O resto fica em um resumo da manhã.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: dd1a06fd9ac02a0a
---
Quer receber menos notificações ou de outro tipo? Em **Configurações**, **Notificações**, escolha onde cada tipo chega:

- **Novas tarefas**: só o que não pode esperar, como algo que vence hoje ou é urgente.
- **Resultados e perguntas**: uma resposta pronta para enviar, um login necessário para uma tarefa ou uma pergunta do Fleet.
- **Lembretes**: tarefas adiadas e respostas que você está esperando, quando voltarem.
- **Resumo da manhã**: um resumo breve do seu dia. Veja abaixo.
- **Resumo do fim do dia**: o que foi feito hoje e o que ficou em aberto para amanhã. Veja abaixo.

Cada tipo tem uma opção para **Celular** (o app para celular ou as notificações no navegador do celular), **Computador** (o app para computador ou as notificações no navegador do computador), **Telegram**, depois de configurado, e **E-mail** em uma Machine hospedada ou em uma na The Machine Network. Todas ficam ativadas, exceto os resumos no Telegram. As opções de Celular e Computador começam com a mesma configuração da antiga opção **Push**.

Uma coluna sem dispositivos mostra **Nenhum ainda**. As opções ficam indisponíveis até que um dispositivo esteja com as notificações ativadas. Abaixo da tabela, cada dispositivo indica se é um celular ou um computador.

Seu **Horário de trabalho** fica na mesma aba: dias de trabalho, quando as notificações podem chegar, quando os itens adiados voltam, os horários dos resumos e seu fuso horário. Veja [Horário de trabalho](work-hours.md).

## Só o que não pode esperar

Uma notificação push, um alerta no Telegram ou um e-mail só é enviado para:

- uma tarefa que vence hoje ou está marcada como urgente;
- uma resposta que alguém está esperando, já escrita e pronta para enviar;
- uma tarefa que precisa que você faça login;
- um item adiado que voltou no horário escolhido.

Todo o resto aparece discretamente no painel (e sem alerta no Telegram) e espera pelo resumo da manhã. Em um dia de folga, só o que é urgente ou vence hoje toca. Você recebe no máximo 8 notificações push por dia. Depois de 3 dias sem abrir o painel, chega apenas o resumo da manhã, até você voltar.

## Quando as notificações chegam

A The Machine verifica se você está usando o painel, não apenas se ele está aberto:

- Em uso (em primeiro plano, e você clicou, digitou ou rolou a página nos últimos 10 minutos): nada toca. O Telegram chega sem alerta. Só abrir ou atualizar o painel não conta.
- Ausente (em segundo plano, fechado ou sem atividade por 10 minutos): uma notificação push chega um minuto depois que você sai, a menos que volte e veja antes. Ela chega ao celular, ao computador ou a ambos, conforme a linha daquele tipo.
- Se nada chegar até você nos 15 minutos seguintes e não puder esperar: um e-mail sobre isso, no máximo um por hora. O que você já viu ou resolveu fica de fora, e cada tarefa aparece uma vez, com as informações mais recentes. Na maioria dos dias, o resumo da manhã é o único e-mail.
- Considera-se que algo chegou quando uma notificação aparece no celular ou no navegador, ou quando o Telegram recebe a mensagem. Um celular desligado, sem conexão ou com as notificações desativadas não conta. O Telegram também não conta enquanto o painel está em uso. Se a notificação aparecer apenas no computador, o que for urgente ou vencer hoje ainda será enviado por e-mail, porque você pode estar longe.
- Sem app para celular, notificações no navegador ou Telegram? O e-mail chega para tudo o que foi listado acima.
- Se o Telegram não estiver disponível, a notificação push é enviada mesmo assim, uma vez, e a mensagem é enviada pelo Telegram novamente de forma automática.
- Se alguém da equipe atribuir uma tarefa a você e sua Machine não tiver um celular nem Telegram para avisar, chega um e-mail com o título e um link, 15 minutos depois, se você ainda não tiver visto. Desative **E-mail** em **Resultados e perguntas** para não receber esse aviso.
- Se sua sessão de IA terminar: chega um aviso durante o horário de trabalho pelos canais escolhidos em **Resultados e perguntas**. A notificação push informa o que será pausado. Se sua Machine tiver uma página de configuração ou um link para o painel, o e-mail inclui o botão **Entrar de novo**. Se houver uma data conhecida para o fim da sua sessão do Claude, o único e-mail sobre isso pode chegar até 3 dias antes.
- Fora do seu horário de trabalho: nada chega. O resumo da manhã inclui essas informações.
- Uma nova tarefa de trabalho em um dia de folga espera até o horário do resumo do próximo dia de trabalho. A tarefa mostra quando será enviada, por exemplo, Notificação seg. 2 nov. · 08:30.

Atualizações de progresso e edições nunca geram notificações. Se uma tarefa que você ainda não viu tiver um resultado mais recente, ela é atualizada sem gerar outra notificação. Uma sequência de notificações gera apenas um alerta. O ícone do app mostra quantas tarefas precisam da sua atenção.

## Botões das notificações

Cada notificação tem botões para a próxima etapa. No app para celular:

- Nova tarefa: **Fazer**, **Adiar**, **Marcar como feito**.
- Rascunho pronto: **Abrir rascunho**, **Adiar**, **Marcar como feito**.
- Resultado pronto: **Abrir**, **Marcar como feito**, **Adiar**.
- Precisa da sua resposta, está bloqueada ou exige login: **Responder**, **Abrir** ou **Entrar**, depois **Adiar** e **Marcar como feito**.
- Lembrete: **Marcar como feito**, **Adiar**, **Abrir**.
- Alguém ainda não respondeu: **Escrever um lembrete**, **Adiar**, **Marcar como feito**. No iPhone, o primeiro botão diz **Fazer**.
- Resumo da manhã: toque para abrir.

No navegador e no Telegram, aparecem dois desses botões. As perguntas do Fleet sempre têm as opções **Responder** e **Recusar**.

Nada é enviado, pago ou submetido por uma notificação. Um rascunho sempre abre primeiro para você conferir antes de enviar. **Abrir rascunho** mostra a tarefa na sua lista com o rascunho completo. **Fazer** só inicia o trabalho em uma tarefa nova, e **Escrever um lembrete** apenas cria um rascunho.

No app para celular, **Adiar** e **Marcar como feito** pedem que você desbloqueie o celular primeiro. No navegador, os botões abrem o painel, que faz isso. **Adiar** faz a tarefa voltar em duas horas ou, no caso de um lembrete, na manhã seguinte.

Os e-mails têm links para **Abrir** (e para **Adiar** no caso do que está esperando). Eles só abrem o painel.

Ao tocar em uma notificação, ou em **Abrir** em um e-mail ou no Telegram, a tarefa aparece destacada na sua lista, onde quer que esteja agora: **Feito agora**, **Feito**, **Volta mais tarde** ou outra visualização. O chat nunca é aberto. Se a página ainda não tiver atualizado, ela acompanha a tarefa assim que isso acontecer.

## O resumo da manhã

Ele chega nos dias de trabalho, no horário definido em **Resumo da manhã**, a menos que não haja nada a informar. Se esse horário for anterior a **Itens adiados voltam às**, o resumo espera até 5 minutos depois, para incluir as tarefas que voltam naquela manhã. **Prévia** mostra o resumo sem enviá-lo. Por padrão, ele chega por notificação push e e-mail, e é curto o bastante para ler rapidamente:

- uma saudação com o que importa hoje, como "Bom dia, Sam, há 2 respostas prontas para enviar" ou, se houver uma tarefa, "Bom dia, Sam, pronto para sua aprovação: envie o formulário do pedido". Só contam como prontas as tarefas com um rascunho ou resultado para aprovar. Uma tarefa que ainda precisa da sua resposta não conta;
- as tarefas incluídas na saudação, cada uma com um link para **Abrir**, e o que vence hoje. Caso contrário, no máximo três coisas para fazer;
- até cinco tarefas que você mesmo adicionou e que dependem de você, independentemente do que a saudação conta;
- quantas outras tarefas podem esperar e quanto tempo você leva para resolvê-las no seu ritmo, por exemplo: "Mais 12 podem esperar, cerca de 5 min para resolver". As tarefas que esperam sua resposta não entram nesse tempo. Uma tarefa que vence hoje, mas foi adiada para mais tarde, ou em que a The Machine ainda está trabalhando, só é contabilizada quando depender de você. A quantidade corresponde às tarefas que estão esperando na sua lista;
- suas reuniões em uma linha.

**Abrir** mostra a tarefa destacada na sua lista, mesmo se estiver concluída ou adiada. Uma promessa abre a tarefa correspondente ou, se ela ainda não tiver uma, a página da própria promessa.

A notificação push mostra as mesmas informações, sem links. Toque nela ou no link no fim do e-mail para ler o resumo novamente em **Tarefas**.

## O resumo do fim do dia

Ele chega uma vez nos dias de trabalho, no horário definido em **Horário de trabalho**, por padrão 15 minutos antes de **Até**, pelos canais escolhidos na linha acima. Só chega em um dia em que você esteve por aqui: usou o painel ou tomou alguma decisão sobre uma tarefa nele, no Telegram, no chat ou por voz. Se não houver nenhuma tarefa concluída nem reunião realizada, o resumo não chega.

Ele começa com um resumo do dia, como "Boa noite, Sam, 4 tarefas feitas hoje", e depois traz as seções **Trabalho** e **Pessoal**. Uma seção sem conteúdo não aparece. Um alerta sobre sua Machine não entra em nenhuma delas. Cada seção inclui:

- **Feito hoje**: até três tarefas concluídas por você ou pela sua Machine, depois "+12 mais" e as reuniões do dia, como "+3 reuniões: conversa sobre preços e mais 2";
- **Em aberto para amanhã** (ou para o próximo dia de trabalho, se for sexta-feira): as primeiras reuniões e o que vence.

No fim, aparece o número de tarefas que ainda precisam de você. Toque na notificação push ou no link no fim do e-mail para ler o resumo novamente, com as opções **Copiar Trabalho** e **Copiar Pessoal**. Para parar de receber o resumo, desative a opção correspondente.

## Privacidade

A notificação push vai da sua Machine direto para o seu dispositivo, criptografada para ele. O e-mail passa pelo servidor de e-mail da The Machine e pelo seu provedor de e-mail. Quando [Cuidadoso](security-levels.md) oculta o texto das tarefas nas notificações, os e-mails mostram apenas quantidades. Desative **E-mail** para um tipo de notificação para que ele não apareça nos e-mails.

Ative as notificações push para um dispositivo em **Este dispositivo** ou veja [Instalar o app](phone-app.md). O [app para celular](mobile-app.md) envia uma linha simples pela Apple ou pelo Google e, em seguida, pede à sua Machine o título e a próxima etapa.

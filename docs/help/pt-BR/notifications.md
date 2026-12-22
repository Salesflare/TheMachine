---
title: Notificações
area: settings
summary: O que chega até você, onde e quando: só o que não pode esperar gera um alerta. O resto fica em um único resumo pela manhã.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 74dfa8bfec3d411e
---
Quer receber menos notificações ou de outro tipo? Em **Configurações**, **Notificações**, escolha onde cada tipo chega até você:

- **Novas tarefas**: só o que não pode esperar, como algo que vence hoje ou é urgente.
- **Resultados e perguntas**: uma resposta pronta para enviar, um login necessário para uma tarefa ou uma pergunta do Fleet.
- **Lembretes**: tarefas adiadas e respostas que você está esperando.
- **Resumo da manhã**: um resumo breve do seu dia. Veja abaixo.
- **Resumo do fim do dia**: o que foi feito hoje e o que ficou em aberto para amanhã. Veja abaixo.

Cada tipo tem uma opção para **Celular** (o app para celular ou as notificações no navegador do celular), **Computador** (o app para computador ou as notificações no navegador do computador), **Telegram**, depois que ele estiver configurado, e **E-mail** em uma Machine hospedada ou em uma na The Machine Network. Todas ficam ativadas, exceto os resumos no Telegram. As opções Celular e Computador começam com o mesmo estado da antiga opção **Push**.

Uma coluna sem nenhum dispositivo mostra **Nenhum ainda**. As opções ficam indisponíveis até que um dispositivo tenha as notificações ativadas. Abaixo da tabela, cada dispositivo indica se é um celular ou computador.

Seu **Horário de trabalho** também fica na mesma aba: dias de trabalho, quando as notificações podem ser enviadas, quando as tarefas adiadas voltam, os horários dos resumos e seu fuso horário. Veja [Horário de trabalho](work-hours.md).

## Só o que não pode esperar

Você só recebe uma notificação push, um alerta no Telegram ou um e-mail para:

- uma tarefa que vence hoje ou foi marcada como urgente;
- uma resposta que alguém está esperando, preparada e pronta para enviar;
- uma tarefa que precisa que você faça login;
- uma tarefa adiada que voltou no horário escolhido.

Todo o resto aparece discretamente no painel (e sem alerta no Telegram) e fica lá até o resumo da manhã. Em um dia de folga, só o que é urgente ou vence hoje gera um alerta. Você recebe no máximo 8 notificações push por dia. Se passar 3 dias sem abrir o painel, só chega o resumo da manhã até você voltar.

## Quando as notificações chegam

A Machine verifica se você está usando o painel, não apenas se ele está aberto:

- Se você estiver usando o painel (na frente e tiver clicado, digitado ou rolado a página nos últimos 10 minutos), nada gera um alerta. As mensagens no Telegram chegam sem alerta. Só abrir ou recarregar o painel não conta.
- Se você estiver ausente (com o painel em segundo plano, fechado ou sem atividade há 10 minutos), uma notificação push chega um minuto depois que você sair, a menos que volte e a veja. Ela chega ao celular, ao computador ou a ambos, conforme a linha desse tipo indicar.
- Se nada tiver chegado até você após 15 minutos e não puder esperar, você recebe um e-mail sobre isso, no máximo um por hora. O que você já viu ou resolveu fica de fora, e cada tarefa aparece uma vez, no estado atual. Na maioria dos dias, o resumo da manhã é o único e-mail.
- Consideramos que algo chegou até você quando a notificação aparece no celular ou no navegador, ou quando o Telegram recebe a mensagem. Um celular desligado, sem conexão ou com as notificações desativadas não conta. O mesmo vale para o Telegram enquanto o painel está em uso. Se a notificação aparecer apenas no computador, o que for urgente ou vencer hoje ainda será enviado por e-mail, pois talvez você não esteja por perto.
- Se você não tiver o app para celular, notificações do navegador ou Telegram, o e-mail será enviado para tudo o que está listado acima.
- Se não for possível acessar o Telegram, a notificação push é enviada mesmo assim, uma vez, e a The Machine tenta enviar pelo Telegram de novo automaticamente.
- Se alguém da equipe atribuir uma tarefa a você e sua Machine não tiver um celular ou Telegram para avisar você, um e-mail com o título e um link será enviado 15 minutos depois, se você ainda não tiver visto. Desative **E-mail** em **Resultados e perguntas** para não receber esse aviso.
- Quando seu login de IA expirar, você recebe um aviso durante o horário de trabalho, pelos canais escolhidos em **Resultados e perguntas**. A notificação push informa o que será pausado. Se sua Machine tiver uma página de configuração ou um link para o painel, o e-mail inclui o botão **Entrar de novo**. Se houver uma data de expiração conhecida para seu login no Claude, o e-mail pode chegar até 3 dias antes.
- Fora do seu horário de trabalho, nada chega. O resumo da manhã inclui essas informações.
- Uma nova tarefa de trabalho em um dia de folga fica para o horário do resumo no próximo dia de trabalho. A tarefa mostra quando você vai receber a notificação, por exemplo: Notificação seg. 2 nov. · 08:30.

Atualizações de progresso e edições nunca geram notificações. Se surgir um novo resultado em uma tarefa que você ainda não viu, ele atualiza a tarefa sem gerar uma nova notificação. Uma sequência de alertas gera apenas uma notificação. O ícone do app mostra quantas tarefas precisam da sua atenção.

## Botões nas notificações

Cada notificação tem botões para a próxima etapa. No app para celular:

- Nova tarefa: **Fazer**, **Adiar**, **Marcar como feito**.
- Rascunho pronto: **Abrir rascunho**, **Adiar**, **Marcar como feito**.
- Resultado pronto: **Abrir**, **Marcar como feito**, **Adiar**.
- Precisa de resposta, está bloqueada ou pede login: **Responder**, **Abrir** ou **Entrar**, depois **Adiar** e **Marcar como feito**.
- Lembrete: **Marcar como feito**, **Adiar**, **Abrir**.
- Alguém ainda não respondeu: **Lembrar**, **Adiar**, **Marcar como feito**. No iPhone, o primeiro botão diz **Fazer**.
- Resumo da manhã: toque para abrir.

No navegador e no Telegram, aparecem dois desses botões. Nas perguntas do Fleet, **Responder** e **Recusar** continuam disponíveis uma vez.

Nada é enviado, pago ou enviado para análise por uma notificação. Um rascunho sempre abre primeiro para você conferir antes do envio. **Abrir rascunho** mostra a tarefa na sua lista, com o rascunho completo. **Fazer** só inicia o trabalho em uma tarefa nova, e **Lembrar** só prepara um rascunho.

No app para celular, **Adiar** e **Marcar como feito** pedem que você desbloqueie o dispositivo primeiro. No navegador, os botões abrem o painel, onde a ação é realizada. Ao adiar, a tarefa volta em duas horas ou, no caso de um lembrete, na manhã seguinte.

Os e-mails têm links **Abrir** (e **Adiar** para o que estiver aguardando). Eles apenas abrem o painel.

Ao tocar em uma notificação ou em **Abrir** no e-mail ou no Telegram, a tarefa aparece destacada na sua lista, onde quer que esteja agora: **Feito agora**, **Feito**, **Volta mais tarde** ou outra visualização. O chat nunca é aberto. Se a página ainda não estiver atualizada, ela acompanha a tarefa assim que isso acontecer.

## O resumo da manhã

Ele chega nos dias de trabalho, no horário definido em **Resumo da manhã**, a menos que não haja nada para informar. Se esse horário for antes de **Itens adiados voltam às**, o resumo espera até 5 minutos depois para incluir as tarefas que voltam naquela manhã. **Prévia** mostra o resumo sem enviá-lo.

Se não for possível entrar em contato com você, por exemplo, antes de seu computador voltar a ficar on-line, o resumo é enviado novamente a cada 5 minutos, por até 3 horas e dentro do seu horário de trabalho. O resumo do fim do dia funciona da mesma forma.

Por padrão, ele chega por notificação push e e-mail, com texto breve para ler rapidamente:

- uma saudação com o que importa hoje, como "Bom dia, Sam. Há 2 respostas prontas para enviar" ou, se houver uma tarefa, "Bom dia, Sam. Pronto para sua aprovação: enviar o formulário do pedido". Só contam como prontas as tarefas com um rascunho ou resultado para aprovar. Uma tarefa que primeiro precisa de uma resposta sua não conta;
- as tarefas mencionadas na saudação, cada uma com um link **Abrir**, e o que vence hoje; se não houver nada disso, até três coisas para fazer;
- até cinco tarefas que você mesmo adicionou e que dependem de você, independentemente do que a saudação mencionar;
- quantas outras tarefas podem esperar e quanto tempo você leva para resolvê-las no seu ritmo, como "Mais 12 podem esperar. Você leva cerca de 5 min para resolver." As tarefas que aguardam sua resposta não entram nesse tempo. Uma tarefa que vence hoje, mas foi adiada para mais tarde, ou em que a The Machine ainda está trabalhando, só entra na conta quando estiver esperando por você. A quantidade corresponde às tarefas que estão aguardando na sua lista.
- suas reuniões, em uma linha.

**Abrir** mostra a tarefa destacada na sua lista, mesmo que já esteja concluída ou adiada. Uma promessa abre a tarefa correspondente ou, se ainda não houver uma, a página da própria promessa.

A notificação push mostra o mesmo texto, sem links. Toque nela ou no link no fim do e-mail para ler o resumo novamente em **Tarefas**.

## O resumo do fim do dia

Ele chega uma vez nos dias de trabalho, no horário definido em **Horário de trabalho**, por padrão 15 minutos antes de **Até**, pelos canais escolhidos na linha acima. Só chega em um dia em que você esteve presente: usou o painel ou tomou uma decisão sobre uma tarefa no painel, no Telegram, no chat ou por voz. Se você não concluiu nenhuma tarefa nem participou de nenhuma reunião naquele dia, não recebe o resumo.

Ele começa com um resumo do dia em números, como "Boa noite, Sam. 4 tarefas concluídas hoje", e depois mostra uma seção de **Trabalho** e outra de **Pessoal**. Se uma seção não tiver nada, ela não aparece. Um alerta sobre a sua Machine não aparece em nenhuma delas. Cada seção inclui:

- **Feito hoje**: até três tarefas concluídas por você ou pela sua Machine, depois "+12 mais" e as reuniões do dia, como "+3 reuniões: conversa sobre preços e mais 2";
- **Em aberto para amanhã** (ou para o próximo dia de trabalho, se for sexta-feira): as primeiras reuniões e o que vence.

No fim, ele mostra quantas tarefas ainda precisam da sua atenção. Toque na notificação push ou no link no fim do e-mail para ler o resumo novamente, com **Copiar Trabalho** e **Copiar Pessoal**. Para parar de receber, desative a linha correspondente.

## Privacidade

As notificações push vão diretamente da sua Machine para o seu dispositivo, criptografadas para ele. O e-mail passa pelo servidor de e-mail da The Machine e pelo seu provedor de e-mail. Quando [Cuidadoso](security-levels.md) oculta o texto das tarefas nas notificações, os e-mails mostram apenas as quantidades. Desative **E-mail** para um tipo de notificação para que ele não chegue por e-mail.

Ative as notificações push de um dispositivo em **Este dispositivo** ou veja [Instalar o app](phone-app.md). O [app para celular](mobile-app.md) envia uma linha simples pela Apple ou pelo Google e, em seguida, pede à sua Machine o título e a próxima etapa.

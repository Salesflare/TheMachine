---
title: Notificações
area: settings
summary: O que chega até você, onde e quando: só o que não pode esperar faz barulho. O resto vem em um único resumo pela manhã.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 981a8611f5e02b17
---
Quer receber menos notificações ou de outro tipo? Em **Configurações**, **Notificações**, escolha onde cada tipo deve chegar:

- **Novas tarefas**: só o que não pode esperar, como algo que vence hoje ou é urgente.
- **Resultados e perguntas**: uma resposta pronta para enviar, um login necessário para uma tarefa ou uma pergunta do Fleet.
- **Lembretes**: tarefas adiadas e respostas que você está esperando que voltam.
- **Resumo da manhã**: um resumo curto do seu dia. Veja abaixo.
- **Resumo do fim do dia**: o que foi feito hoje e o que ficou em aberto para amanhã. Veja abaixo.

Cada tipo tem uma opção para **Celular** (o app para celular ou as notificações no navegador do celular), **Computador** (o app para computador ou as notificações no navegador do computador), **Telegram**, quando estiver configurado, e **E-mail**, em uma Machine hospedada ou em uma na The Machine Network. Todas ficam ativadas, exceto os resumos no Telegram. **Celular** e **Computador** começam com as mesmas opções da antiga configuração **Push**.

Uma coluna sem dispositivo mostra **Nenhum ainda**, e as opções ficam aguardando até que um dispositivo tenha as notificações ativadas. Abaixo da tabela, cada dispositivo indica se é um celular ou um computador.

Seu **Horário de trabalho** fica na mesma aba: dias de trabalho, quando as notificações podem chegar, quando os itens adiados voltam, os horários dos resumos e seu fuso horário. Veja [Horário de trabalho](work-hours.md).

## Só o que não pode esperar

Uma notificação push, um alerta do Telegram ou um e-mail só chega para:

- uma tarefa que vence hoje ou está marcada como urgente;
- uma resposta que alguém está esperando, preparada e pronta para enviar;
- uma tarefa que exige que você faça login;
- um item adiado que volta no horário escolhido.

Todo o resto aparece sem alarde no painel (e sem som no Telegram) e espera pelo resumo da manhã. Em um dia de folga, só o que é urgente ou vence hoje faz barulho. Você recebe no máximo 8 notificações push por dia. Depois de 3 dias sem abrir o painel, só chega o resumo da manhã, até você voltar.

## Quando as notificações chegam

A The Machine verifica se você está usando o painel de verdade, não apenas se ele está aberto:

- Usando o painel (em primeiro plano, e você clicou, digitou ou rolou a página nos últimos 10 minutos): nada faz barulho. As mensagens do Telegram chegam sem som. Só abrir ou recarregar o painel não conta.
- Ausente (em segundo plano, fechado ou sem atividade há 10 minutos): uma notificação push chega um minuto depois que você sai, a menos que você volte e veja o aviso. Ela chega aos seus celulares, computadores ou ambos, conforme indicado na linha daquele tipo.
- Se nada chegar até você nos 15 minutos seguintes e não puder esperar, você recebe um e-mail sobre isso, no máximo um por hora. O que você já viu ou resolveu fica de fora, e cada tarefa aparece uma vez, com as informações atuais. Na maioria dos dias, o resumo da manhã é o único e-mail.
- Considera-se que algo chegou quando uma notificação aparece no celular ou no navegador, ou quando o Telegram recebe a mensagem. Um celular desligado, sem conexão ou com as notificações desativadas não conta. O mesmo vale para o Telegram enquanto o painel está em uso. Se a notificação aparecer só no computador, o que for urgente ou vencer hoje ainda será enviado por e-mail, porque você pode estar longe.
- Sem o app para celular, notificações do navegador ou Telegram? Você recebe um e-mail sobre tudo o que foi listado acima.
- Se não for possível acessar o Telegram, a notificação push ainda será enviada, uma vez, e o Telegram será tentado novamente automaticamente.
- Se alguém da equipe atribuir uma tarefa a você e sua Machine não tiver como entrar em contato pelo celular ou pelo Telegram, você recebe um e-mail com o título e um link, 15 minutos depois, se ainda não tiver visto a tarefa. Desative **E-mail** em **Resultados e perguntas** para não receber esse aviso.
- Quando o login da sua IA expirar, você recebe um aviso durante o horário de trabalho pelos canais escolhidos em **Resultados e perguntas**. A notificação push informa o que vai parar. Se sua Machine tiver uma página de configuração ou um link para o painel, o e-mail inclui o botão **Entrar de novo**. Se houver uma data de expiração conhecida para seu login do Claude, o e-mail pode chegar até 3 dias antes.
- Fora do seu horário de trabalho, nada chega. O resumo da manhã inclui essas informações.
- Uma nova tarefa de trabalho em um dia de folga espera até o horário do resumo do próximo dia de trabalho. A tarefa mostra quando você vai receber a notificação, como: Notificação seg. 2 nov. · 08:30.

O progresso e as edições nunca geram notificações. Um novo resultado em uma tarefa que você ainda não viu atualiza a tarefa sem enviar outra notificação. Várias notificações seguidas geram um único aviso. O ícone do app mostra quantas tarefas precisam de você.

## Botões das notificações

Cada notificação tem botões para a próxima etapa. No app para celular:

- Nova tarefa: **Fazer**, **Adiar**, **Marcar como feito**.
- Rascunho pronto: **Abrir rascunho**, **Adiar**, **Marcar como feito**.
- Resultado pronto: **Abrir**, **Marcar como feito**, **Adiar**.
- Precisa da sua resposta, está bloqueado ou exige login: **Responder**, **Abrir** ou **Fazer login**, depois **Adiar** e **Marcar como feito**.
- Lembrete: **Marcar como feito**, **Adiar**, **Abrir**.
- Alguém ainda não respondeu: **Escrever um lembrete**, **Adiar**, **Marcar como feito**. No iPhone, o primeiro botão diz **Fazer**.
- Resumo da manhã: toque para abrir.

O navegador e o Telegram mostram dois botões. Nas perguntas do Fleet, **Responder** continua disponível junto com **Recusar**.

Nenhuma notificação envia, paga ou envia algo para análise. Um rascunho sempre abre primeiro, para você conferir antes de enviar. **Abrir rascunho** mostra a tarefa na sua lista com o rascunho completo. **Fazer** só inicia o trabalho em uma nova tarefa, e **Escrever um lembrete** só cria o rascunho.

No app para celular, **Adiar** e **Marcar como feito** pedem que você desbloqueie o celular primeiro. No navegador, os botões abrem o painel, que realiza a ação. Ao adiar, a tarefa volta em duas horas ou, no caso de um lembrete, na manhã seguinte.

Os e-mails têm links para abrir (e para adiar o que estiver aguardando). Eles só abrem o painel.

Ao tocar em uma notificação, ou em **Abrir** no e-mail ou no Telegram, a tarefa aparece destacada na sua lista, onde estiver naquele momento: **Feito agora**, **Feito**, **Volta mais tarde** ou outra visualização. O chat nunca abre. Se a página ainda não tiver atualizado, ela acompanha a tarefa assim que estiver atualizada.

## O resumo da manhã

Ele chega nos dias de trabalho no horário definido em **Resumo da manhã**, a menos que não haja nada para informar. Se esse horário for antes de **Itens adiados voltam às**, o resumo espera até 5 minutos depois desse horário, para incluir as tarefas que voltam naquela manhã. **Prévia** mostra o resumo sem enviá-lo.

Se não for possível entrar em contato com você por nenhum canal, por exemplo, se seu computador ainda não estiver conectado, o envio será tentado novamente a cada 5 minutos, por até 3 horas e dentro do seu horário de trabalho. O resumo do fim do dia funciona da mesma forma.

Por padrão, ele chega como notificação push e e-mail, em um formato curto para você ler rapidamente:

- uma saudação com o que importa hoje, como “Bom dia, Sam. Há 2 respostas prontas para enviar” ou, quando houver uma tarefa, “Bom dia, Sam. Pronta para sua aprovação: Enviar o formulário do pedido”. Só contam como prontas as tarefas com um rascunho ou resultado para aprovar. Uma tarefa que ainda precisa da sua resposta não conta;
- as tarefas mencionadas na saudação, cada uma com um link para abrir, e o que vence hoje. Caso contrário, aparecem no máximo três tarefas;
- até cinco tarefas que você mesmo adicionou e que estão aguardando você, independentemente do que a saudação menciona;
- quantas outras tarefas podem esperar e quanto tempo você levaria para resolvê-las no seu ritmo, como “Mais 12 podem esperar, cerca de 5 min para resolver”. As tarefas que aguardam sua resposta não entram nesse tempo. Uma tarefa que vence hoje, mas foi adiada para mais tarde, ou em que a The Machine ainda está trabalhando, só entra na conta quando estiver aguardando você. A contagem corresponde às tarefas que estão aguardando na sua lista;
- seus compromissos em uma linha.

**Abrir** mostra a tarefa destacada na sua lista, mesmo que esteja concluída ou adiada. Uma promessa abre a tarefa correspondente ou, se ainda não houver uma, a página da própria promessa.

A notificação push mostra as mesmas informações, sem links. Toque nela ou no link no fim do e-mail para ler o resumo novamente em **Tarefas**.

## O resumo do fim do dia

Ele chega uma vez nos dias de trabalho, no horário definido em **Horário de trabalho**, por padrão, 15 minutos antes de **Até**, pelos canais escolhidos na linha acima. Só chega em um dia em que você esteve por aqui: usou o painel ou escolheu algo em uma tarefa, no Telegram, no chat ou por voz. Se você não concluiu nenhuma tarefa nem participou de nenhuma reunião naquele dia, não recebe o resumo.

Ele começa com um resumo do dia em números, como “Boa noite, Sam. 4 tarefas feitas hoje”, seguido das seções **Trabalho** e **Pessoal**. Se uma seção estiver vazia, ela não aparece. Um alerta sobre sua Machine não aparece em nenhuma das duas. Cada seção inclui:

- **Feito hoje**: até três tarefas concluídas por você ou pela sua Machine, depois “+12 outras” e as reuniões do dia, como “+3 reuniões: chamada sobre preços e mais 2”;
- **Em aberto para amanhã** (ou para o próximo dia de trabalho, se for sexta-feira): os primeiros compromissos e o que vence.

No fim, ele mostra quantas tarefas ainda precisam de você. Toque na notificação push ou no link no fim do e-mail para ler de novo, com as opções **Copiar Trabalho** e **Copiar Pessoal**. Para parar de receber o resumo, desative a opção correspondente.

## Privacidade

A notificação push vai direto da sua Machine para o dispositivo, criptografada para ele. O e-mail passa pelo servidor de e-mail da The Machine e pelo seu provedor de e-mail. Quando [Cuidadosa](security-levels.md) oculta o texto das tarefas nas notificações, os e-mails mostram apenas as contagens. Desative **E-mail** para um tipo de notificação para que ele não seja enviado por e-mail.

Ative as notificações push para um dispositivo em **Este dispositivo** ou veja [Instalar o app](phone-app.md). O [app para celular](mobile-app.md) envia uma linha simples pela Apple ou pelo Google e, depois, pede à sua Machine o título e a próxima etapa.

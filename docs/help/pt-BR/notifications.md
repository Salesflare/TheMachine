---
title: Notificações
area: settings
summary: O que chega até você, onde e quando: só o que não pode esperar faz barulho. O resto fica em um resumo pela manhã.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: fd48d09a53f28be6
---
Menos notificações ou notificações diferentes? Em **Configurações**, **Notificações**, escolha onde cada tipo chega até você:

- **Novas tarefas**: só o que não pode esperar, como algo que vence hoje ou é urgente.
- **Resultados e perguntas**: uma resposta pronta para enviar, um login necessário para uma tarefa ou uma pergunta do Fleet.
- **Lembretes**: tarefas adiadas e respostas que você está esperando, quando voltarem.
- **Resumo da manhã**: um resumo curto do seu dia. Veja abaixo.
- **Resumo do fim do dia**: o que foi feito hoje e o que ficou em aberto para amanhã. Veja abaixo.

Cada tipo tem uma opção para **Celular** (o app para celular ou as notificações no navegador do celular), **Computador** (o app para computador ou as notificações no navegador do computador), **Telegram**, depois que estiver configurado, e **E-mail** em uma Machine hospedada ou em uma na The Machine Network. Todas ficam ativadas, exceto os resumos no Telegram. As opções de Celular e Computador começam como estava a antiga opção **Push**.

Uma coluna sem dispositivo ainda mostra **Nenhum ainda**, e as opções ficam desativadas até que um dispositivo tenha as notificações ativadas. Abaixo da tabela, cada dispositivo informa se é um celular ou computador.

Seu **Horário de trabalho** fica na mesma aba: dias de trabalho, quando as notificações podem chegar, quando os itens adiados voltam, os horários dos resumos e seu fuso horário. Veja [Horário de trabalho](work-hours.md).

## Só o que não pode esperar

Uma notificação push, um aviso no Telegram ou um e-mail só chega quando há:

- uma tarefa que vence hoje ou está marcada como urgente;
- uma resposta que alguém está esperando, em rascunho e pronta para enviar;
- uma tarefa que precisa que você faça login;
- um item adiado que volta no horário escolhido.

Todo o resto aparece discretamente no painel (e sem som no Telegram) e espera pelo resumo da manhã. Em um dia de folga, só o que é urgente ou vence hoje faz barulho. São no máximo 8 notificações push por dia. Depois de 3 dias sem abrir o painel, você recebe apenas o resumo da manhã até voltar.

## Quando as notificações chegam

O sistema verifica se você está usando o painel, não apenas se ele está aberto:

- Usando o painel (ele está em primeiro plano, e você clicou, digitou ou rolou a página nos últimos 10 minutos): nada faz barulho. As mensagens do Telegram chegam sem som. Só abrir ou atualizar o painel não conta.
- Ausente (o painel está em segundo plano, fechado ou inativo há 10 minutos): uma notificação push chega um minuto depois que você sai, a menos que você volte e a veja. Ela chega aos seus celulares, computadores ou a ambos, conforme a linha daquele tipo indicar.
- Se nada chegar até você nos 15 minutos seguintes e não puder esperar: você recebe um e-mail sobre isso, no máximo um por hora. O que você já viu ou resolveu fica de fora, e cada tarefa aparece uma vez, com o estado atual. Na maioria dos dias, o resumo da manhã é o único e-mail.
- Consideramos que algo chegou até você quando uma notificação aparece no celular ou navegador, ou quando o Telegram recebe a mensagem. Um celular desligado, sem conexão ou com as notificações desativadas não conta. O mesmo vale para o Telegram enquanto o painel está em uso. Se a notificação apareceu apenas no computador, o que for urgente ou vencer hoje ainda será enviado por e-mail: talvez você não esteja por perto.
- Sem o app para celular, notificações do navegador ou Telegram? Você recebe um e-mail sobre tudo o que está listado acima.
- Se não for possível acessar o Telegram: a notificação push será enviada mesmo assim, uma vez, e o sistema tentará enviar a mensagem pelo Telegram novamente por conta própria.
- Se uma pessoa da equipe atribuir uma tarefa a você e sua Machine não tiver um celular ou Telegram para avisar você: depois de 15 minutos, se você ainda não tiver visto, chega um e-mail com o título e um link. Desative **E-mail** em **Resultados e perguntas** para parar de receber esses e-mails.
- Se o login do Claude expirar nos próximos 3 dias ou já tiver expirado: você recebe um e-mail com **Entrar de novo**, uma vez por login. Desative **E-mail** em **Resultados e perguntas** para parar de receber esses e-mails.
- Fora do seu horário de trabalho: nada chega. O resumo da manhã inclui tudo.
- Uma nova tarefa de trabalho em um dia de folga espera até o horário do resumo no seu próximo dia de trabalho. A tarefa informa quando chegará, por exemplo: Notificação seg., 2 nov. · 08:30.

O progresso e as edições nunca geram notificações. Um novo resultado em uma tarefa que você ainda não viu atualiza a tarefa sem gerar outra notificação. Várias notificações de uma só vez geram um único aviso. O ícone do app mostra quantas tarefas precisam de você.

## Botões nas notificações

Cada notificação tem botões para a próxima etapa. No app para celular:

- Nova tarefa: **Fazer**, **Adiar**, **Marcar como feito**.
- Rascunho pronto: **Abrir rascunho**, **Adiar**, **Marcar como feito**.
- Resultado pronto: **Abrir**, **Marcar como feito**, **Adiar**.
- Precisa da sua resposta, está bloqueada ou exige login: **Responder**, **Abrir** ou **Entrar**, depois **Adiar** e **Marcar como feito**.
- Lembrete: **Marcar como feito**, **Adiar**, **Abrir**.
- Resumo da manhã: toque para abrir.

No navegador e no Telegram, aparecem dois desses botões. Nas perguntas do Fleet, os botões **Responder** e **Recusar** continuam disponíveis.

Nada é enviado, pago ou confirmado por uma notificação. Um rascunho sempre abre primeiro para você conferir antes de ser enviado. **Abrir rascunho** mostra a tarefa na sua lista, com o rascunho completo. **Fazer** apenas começa a trabalhar em uma nova tarefa.

No app para celular, é preciso desbloquear o aparelho antes de tocar em **Adiar** ou **Marcar como feito**. No navegador, esses botões abrem o painel, onde a ação é realizada e a opção **Desfazer** aparece. **Adiar** faz a tarefa voltar em duas horas ou, no caso de um lembrete, na manhã seguinte.

Os e-mails têm links para **Abrir** (e para **Adiar** quando algo está pendente). Eles apenas abrem o painel.

Ao tocar em uma notificação ou em **Abrir** em um e-mail ou no Telegram, a tarefa aparece destacada na sua lista, onde quer que esteja naquele momento: **Feito agora**, **Feito**, **Volta mais tarde** ou em outra visualização. O chat nunca é aberto. Se a página ainda não tiver sido atualizada, ela acompanhará a tarefa assim que isso acontecer.

## O resumo da manhã

Ele chega nos dias de trabalho, no horário de **Resumo da manhã**, a menos que não haja nada para informar. Se esse horário for antes de **Itens adiados voltam às**, o resumo espera até 5 minutos depois desse horário, para incluir as tarefas que voltam naquela manhã. **Prévia** mostra o resumo sem enviá-lo. Por padrão, ele chega como notificação push e por e-mail, em um formato curto para bater o olho:

- uma saudação com o que importa hoje, como "Bom dia, Sam. Há 2 respostas prontas para enviar" ou, para uma tarefa, "Bom dia, Sam. Precisa da sua aprovação: enviar o formulário do pedido". Só contam como prontas as tarefas com um rascunho ou resultado para aprovar. Uma tarefa que precisa primeiro da sua resposta não conta;
- as tarefas contadas na saudação, cada uma com um link para **Abrir**, e o que vence hoje. Caso contrário, aparecem no máximo três coisas para fazer;
- até cinco tarefas que você mesmo adicionou e que estão esperando por você, independentemente do que a saudação conta;
- quantas outras tarefas podem esperar e quanto tempo você leva para resolvê-las, no seu ritmo. Por exemplo: "Mais 12 podem esperar, cerca de 5 min para resolver." As tarefas que esperam sua resposta não entram nesse tempo. Uma tarefa que vence hoje, mas foi adiada para mais tarde, ou em que a The Machine ainda está trabalhando, só entra na contagem quando estiver esperando por você. A contagem corresponde às tarefas que estão esperando na sua lista;
- seus compromissos, em uma linha.

**Abrir** mostra a tarefa destacada na sua lista, mesmo que esteja concluída ou adiada. Uma promessa abre a tarefa correspondente ou, se ainda não houver uma, a página da própria promessa.

A notificação push mostra as mesmas informações, sem links. Toque nela ou no link no fim do e-mail para ler o resumo novamente em **Tarefas**.

## O resumo do fim do dia

Ele chega uma vez por dia de trabalho, no horário definido em **Horário de trabalho**, por padrão 15 minutos antes de **Até**, pelos meios escolhidos na linha acima. Ele só chega em um dia em que você esteve presente: você usou o painel ou tomou uma decisão sobre uma tarefa no painel, no Telegram, no chat ou por voz. Se não concluiu nenhuma tarefa nem participou de uma reunião, não recebe o resumo.

O resumo começa com uma contagem do dia, como "Boa noite, Sam. 4 tarefas feitas hoje", seguida das seções **Trabalho** e **Pessoal**. Uma seção sem conteúdo não aparece. Um alerta sobre sua Machine não aparece em nenhuma delas. Cada seção tem:

- **Feito hoje**: até três tarefas concluídas por você ou pela sua Machine, depois "+12 mais" e as reuniões do dia, como "+3 reuniões: ligação sobre preços e mais 2";
- **Em aberto para amanhã** (ou para o próximo dia de trabalho, se for sexta-feira): os primeiros compromissos e o que vence.

No fim, aparece quantas tarefas ainda precisam de você. Toque na notificação push ou no link no fim do e-mail para ler o resumo novamente, com as opções **Copiar Trabalho** e **Copiar Pessoal**. Para parar de receber o resumo, desative a opção correspondente.

## Privacidade

A notificação push vai diretamente da sua Machine para o dispositivo, criptografada para ele. O e-mail passa pelo servidor de e-mail da The Machine e pelo seu provedor de e-mail. Quando [Modo cuidadoso](security-levels.md) oculta o texto das tarefas nas notificações, os e-mails mostram apenas as contagens. Desative **E-mail** para um tipo de notificação para não receber e-mails sobre ele.

Ative as notificações push de um dispositivo em **Este dispositivo** ou veja [Instalar o app](phone-app.md). O [app para celular](mobile-app.md) envia uma linha simples pela Apple ou pelo Google e, em seguida, pede à sua Machine o título e a próxima etapa.

---
title: Notificações
area: settings
summary: O que chega até você, onde e quando: só o que não pode esperar gera um alerta. O resto fica em um único resumo pela manhã.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 265fe75dbec57f0d
---
Quer receber menos notificações ou outras notificações? Em **Configurações**, **Notificações**, escolha onde cada tipo chega até você:

- **Novas tarefas**: só o que não pode esperar, como algo que vence hoje ou é urgente.
- **Resultados e perguntas**: uma resposta pronta para enviar, um pedido de login necessário para uma tarefa ou uma pergunta do Fleet.
- **Lembretes**: tarefas adiadas e respostas que você está esperando, quando voltarem.
- **Resumo da manhã**: um resumo curto do seu dia. Veja abaixo.
- **Resumo do fim do dia**: o que foi feito hoje e o que ficou em aberto para amanhã. Veja abaixo.

Cada tipo tem uma opção para **Celular** (o app para celular ou as notificações no navegador do celular), **Computador** (o app para computador ou as notificações no navegador do computador), **Telegram**, depois de configurado, e **E-mail**, em uma Machine hospedada ou em uma Machine na The Machine Network. Tudo fica ativado, exceto os resumos no Telegram. As opções de Celular e Computador começam com a mesma configuração da antiga opção **Push**.

Uma coluna sem dispositivo mostra **Nenhum ainda**. As opções ficam indisponíveis até que um dispositivo receba notificações. Abaixo da tabela, cada dispositivo indica se é um celular ou computador.

Seu **Horário de trabalho** fica na mesma aba: dias de trabalho, quando as notificações podem ser enviadas, quando os itens adiados voltam, os horários dos resumos e seu fuso horário. Veja [Horário de trabalho](work-hours.md).

## Só o que não pode esperar

Uma notificação push, um alerta do Telegram ou um e-mail só é enviado para:

- uma tarefa que vence hoje ou foi marcada como urgente;
- uma resposta que alguém está esperando, preparada e pronta para enviar;
- uma tarefa que precisa que você faça login;
- um item adiado que voltou no horário escolhido.

Todo o resto aparece discretamente no painel (e sem som no Telegram) e espera pelo resumo da manhã. Em um dia de folga, só o que é urgente ou vence hoje gera um alerta. Você recebe no máximo 8 notificações push por dia. Se passar 3 dias sem abrir o painel, só chega o resumo da manhã até você voltar.

## Quando as notificações são enviadas

A The Machine verifica se você está usando o painel de verdade, não apenas se ele está aberto:

- Em uso (em primeiro plano e com um clique, uma tecla ou uma rolagem nos últimos 10 minutos): nada gera um alerta. As mensagens do Telegram chegam sem som. Apenas abrir ou recarregar o painel não conta.
- Ausente (em segundo plano, fechado ou sem atividade há 10 minutos): uma notificação push é enviada um minuto depois que você sai, a menos que você volte e a veja. Ela chega ao celular, ao computador ou a ambos, conforme a linha daquele tipo de notificação.
- Se você não receber nada 15 minutos depois e não puder esperar, chega um e-mail sobre o assunto, no máximo um por hora. O que você já viu ou resolveu fica de fora, e cada tarefa aparece uma vez, com o estado atual. Na maioria dos dias, o resumo da manhã é o único e-mail.
- Consideramos que você recebeu uma notificação quando ela aparece no celular ou no navegador, ou quando o Telegram recebe a mensagem. Um celular desligado, sem conexão ou com as notificações desativadas não conta. O mesmo vale para o Telegram enquanto o painel está em uso. Se a notificação aparecer apenas no computador, o que for urgente ou vencer hoje ainda será enviado por e-mail: você pode estar longe dele.
- Sem o app para celular, notificações do navegador ou Telegram? O e-mail chega para tudo o que está acima.
- Se não for possível acessar o Telegram, a notificação push é enviada mesmo assim, uma vez, e a tentativa pelo Telegram é feita de novo automaticamente.
- Se uma pessoa da equipe atribuir uma tarefa a você e sua Machine não tiver um celular ou Telegram para avisar você, chega um e-mail com o título e um link, 15 minutos depois, se você ainda não tiver visto. Desative **E-mail** em **Resultados e perguntas** para não receber esse e-mail.
- Se sua sessão de IA terminar, você recebe um aviso durante o horário de trabalho, nos canais escolhidos para **Resultados e perguntas**. A notificação push informa o que será pausado. Se sua Machine tiver uma página de configuração ou um link para o painel, o e-mail terá o botão **Entrar de novo**. Se houver uma data conhecida para o fim da sua sessão do Claude, o único e-mail pode chegar até 3 dias antes.
- Fora do seu horário de trabalho, nada é enviado. O resumo da manhã inclui essas informações.
- Uma nova tarefa de trabalho em um dia de folga espera até o horário do resumo do próximo dia de trabalho. A tarefa mostra quando você receberá a notificação, por exemplo: Notificação seg. 2 nov. · 08:30.

O progresso e as edições nunca geram notificações. Um novo resultado em uma tarefa que você ainda não viu atualiza a tarefa sem enviar outra notificação. Vários alertas seguidos geram apenas uma notificação. O ícone do app mostra quantas tarefas precisam da sua atenção.

## Botões nas notificações

Cada notificação tem botões para a próxima etapa. No app para celular:

- Nova tarefa: **Fazer**, **Adiar**, **Marcar como feito**.
- Rascunho pronto: **Abrir rascunho**, **Adiar**, **Marcar como feito**.
- Resultado pronto: **Abrir**, **Marcar como feito**, **Adiar**.
- Precisa da sua resposta, está bloqueada ou exige login: **Responder**, **Abrir** ou **Entrar**, depois **Adiar** e **Marcar como feito**.
- Lembrete: **Marcar como feito**, **Adiar**, **Abrir**.
- Resumo da manhã: toque para abrir.

O navegador e o Telegram mostram dois desses botões. Nas perguntas do Fleet, aparecem **Responder** e **Recusar**.

Nenhuma notificação envia, paga ou envia algo para análise. Um rascunho sempre é aberto primeiro para você conferir antes do envio. **Abrir rascunho** mostra a tarefa na sua lista, com o rascunho completo. **Fazer** apenas inicia o trabalho em uma nova tarefa.

No app para celular, **Adiar** e **Marcar como feito** pedem que você desbloqueie o celular primeiro. No navegador, eles abrem o painel, onde a ação é realizada e a opção Desfazer é exibida. **Adiar** faz a tarefa voltar em duas horas ou, no caso de um lembrete, na manhã seguinte.

Os e-mails têm links para abrir (e para adiar o que está pendente). Eles apenas abrem o painel.

Ao tocar em uma notificação ou em **Abrir** no e-mail ou no Telegram, a tarefa aparece destacada na sua lista, onde quer que esteja naquele momento: **Feito agora**, **Feito**, **Volta mais tarde** ou outra visualização. O chat nunca é aberto. Se a página ainda não estiver atualizada, ela acompanha a tarefa assim que isso acontecer.

## O resumo da manhã

Ele chega nos dias de trabalho, no horário de **Resumo da manhã**, a menos que não haja nada para informar. Se esse horário for antes de **Itens adiados voltam às**, o resumo espera até 5 minutos depois desse horário para incluir as tarefas que voltarem naquela manhã. **Prévia** mostra o resumo sem enviá-lo. Por padrão, ele chega como notificação push e e-mail, em um formato curto para ler rapidamente:

- uma saudação com o que importa hoje, como “Bom dia, Sam. 2 respostas estão prontas para enviar” ou, se houver uma tarefa, “Bom dia, Sam. Pronta para sua aprovação: enviar o formulário do pedido”. Só contam como prontas as tarefas com um rascunho ou resultado para aprovar. Uma tarefa que ainda precisa da sua resposta não conta;
- as tarefas mencionadas na saudação, cada uma com um link para abrir, e o que vence hoje. Se não houver nada disso, no máximo três tarefas;
- até cinco tarefas que você adicionou e que estão esperando por você, independentemente do que a saudação menciona;
- quantas outras tarefas podem esperar e quanto tempo você levaria para resolvê-las no seu ritmo, como “Mais 12 podem esperar. Cerca de 5 min para resolver.” O tempo não inclui tarefas que esperam uma resposta sua. Uma tarefa que vence hoje, mas foi adiada para mais tarde, ou que a The Machine ainda está realizando, só entra na contagem quando estiver esperando por você. O total corresponde às tarefas que estão esperando na sua lista;
- suas reuniões em uma linha.

**Abrir** mostra a tarefa destacada na sua lista, mesmo que esteja concluída ou adiada. Uma promessa abre a tarefa correspondente ou, se ela ainda não tiver uma, a página da própria promessa.

A notificação push mostra a mesma informação, sem links. Toque nela ou no link no final do e-mail para ver o resumo novamente em **Tarefas**.

## O resumo do fim do dia

Ele chega uma vez nos dias de trabalho, no horário definido em **Horário de trabalho**. Por padrão, chega 15 minutos antes de **Até**, pelos canais escolhidos na linha acima. Só chega em um dia em que você esteve presente: usou o painel ou tomou uma decisão sobre uma tarefa no painel, no Telegram, no chat ou por voz. Se você não concluir nenhuma tarefa nem participar de uma reunião, não recebe o resumo.

Ele começa com um total do dia, como “Boa noite, Sam. 4 tarefas feitas hoje”, seguido de uma seção de **Trabalho** e outra de **Pessoal**. Uma seção sem conteúdo não aparece. Um alerta sobre a própria Machine não aparece em nenhuma das duas. Cada seção tem:

- **Feito hoje**: até três tarefas concluídas por você ou pela sua Machine, seguidas de “+12 mais” e das reuniões do dia, como “+3 reuniões: ligação sobre preços e mais 2”;
- **Em aberto para amanhã** (na sexta-feira, para o próximo dia de trabalho): as próximas reuniões e o que vence.

No fim, o resumo informa quantas tarefas ainda precisam da sua atenção. Toque na notificação push ou no link no final do e-mail para ler o resumo novamente, com **Copiar Trabalho** e **Copiar Pessoal**. Para parar de recebê-lo, desative a opção correspondente.

## Privacidade

As notificações push são enviadas diretamente da sua Machine para o dispositivo, criptografadas para ele. O e-mail passa pelo servidor de e-mail da The Machine e pelo seu provedor de e-mail. Quando o modo [Cuidadoso](security-levels.md) oculta o texto das tarefas nas notificações, os e-mails mostram apenas as quantidades. Desative **E-mail** para um tipo de notificação para não recebê-lo por e-mail.

Ative as notificações push para um dispositivo em **Este dispositivo** ou veja [Instalar o app](phone-app.md). O [app para celular](mobile-app.md) envia uma linha simples pela Apple ou pelo Google e, em seguida, pede à sua Machine o título e a próxima etapa.

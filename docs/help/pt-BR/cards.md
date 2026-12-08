---
title: Tarefas
area: cards
summary: Uma tarefa para cada coisa que precisa de você, pronta para receber seu ok. Veja o que cada parte de uma tarefa significa.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6f74043e9d608e5b
---
Sua Machine lê tudo que chega e cria uma tarefa só quando algo precisa de você. Uma tarefa por assunto, mesmo que envolva várias mensagens.

## Onde ficam as tarefas

A página **Tarefas** agrupa tudo:

- **Feito agora**: no topo, mostra uma última etapa que você confirmou, como um formulário ou uma solicitação, concluída enquanto você estava fora. Ela fica ali até você tocar em **Entendi**, por no máximo um dia, e também aparece no seu celular.
- **Para você**: tudo que está esperando por você, começando pelo que vence até amanhã. Cada tarefa indica **Preparada** (um rascunho ou resultado está pronto, e **Fazer** ou **Enviar** conclui a tarefa), **Precisa de você** (primeiro, ela precisa da sua decisão ou resposta; quando o trabalho não pode continuar ou ser usado sem algo que só você tem, como um preço, uma informação ou uma escolha, uma linha abaixo do título explica o que falta), **Preparando…** (sua Machine está trabalhando nela) ou, no caso de uma reunião ou do resumo diário, uma linha informa que é só para ler, sem nenhuma ação (**Feito** tira da lista).
- **Mais antigos**: tarefas recolhidas que não tiveram novidades por uma semana (veja abaixo).
- **Aguardando outras pessoas**: tarefas recolhidas em que a próxima etapa depende de outra pessoa (veja abaixo).
- **Volta mais tarde**: tarefas adiadas, mensagens que [são enviadas mais tarde](send-later.md) e tarefas sem resposta para **Ainda precisa?** (veja abaixo).
- **Promessas**: o que você prometeu e o que prometeram a você. Veja [Promessas](promises.md).
- **Feito / descartado**: todas as tarefas concluídas, começando pelas mais recentes, com o horário em que foram concluídas, como “Feito há 5 minutos”. As tarefas que parecem já estar concluídas aparecem como **Parece feito**.

Depois que você envia algo, uma nota curta informa para onde a tarefa foi, como “Enviado. Movido para Feito.” ou “Enviado. Movido para Mais tarde até seg.”. Uma resposta que apenas promete fazer o trabalho, como “Vou enviar até terça-feira”, mantém a tarefa aberta: “Enviado. Mantido em aberto.” **Abrir** leva você até ela. A pesquisa encontra tarefas pelo título ou pela pessoa para quem foram enviadas, inclusive em Mais tarde e Feito.

**Para você** mostra primeiro o que está atrasado ou vence até amanhã, depois as perguntas do seu Fleet, os follow-ups de um quadro e, por fim, o restante. Dentro de cada grupo, as mais recentes vêm primeiro. A tarefa mantém o lugar enquanto sua Machine a prepara e quando é concluída. Só o status muda. Nos outros grupos abertos, o que está atrasado ou vence até amanhã vem primeiro, e o restante aparece das tarefas mais recentes para as mais antigas. A barra lateral mantém a mesma ordem.

**Parece feito** significa que sua Machine percebeu que a tarefa foi concluída, como “PR #3451 mesclado”, mas ela ainda não foi encerrada. **Reabrir** coloca a tarefa de volta na sua lista, e sua Machine aprende com isso. Essas tarefas nunca aparecem como atrasadas. Quando uma mensagem mostra que a tarefa foi concluída, ela é encerrada automaticamente depois de um dia, com a opção **Desfazer**. Caso contrário, ela espera você tocar em **Marcar como feito**.

Uma tarefa que você já resolveu por conta própria, por exemplo, respondendo no Gmail ou no Slack, também é encerrada automaticamente. Uma resposta que diz que um arquivo está anexado, quando não está, não encerra a tarefa.

Quando uma mensagem vem de um endereço que só parece ser de alguém que você conhece, como sam@acme-corp.example para sam@acmecorp.example, a tarefa informa isso claramente: “Esta pessoa não é Sam Lee.” Ela mostra a pessoa pelo endereço verdadeiro, nunca pelo nome que usou. Sua Machine verifica esse tipo de mensagem com a pessoa do endereço que você já tem, nunca com quem escreveu a mensagem.

Uma tarefa que ainda depende de outra pessoa, como uma revisão ou resposta, mostra **Aguardando:** e a etapa pendente. Ela fica recolhida em **Aguardando outras pessoas**, acima de Volta mais tarde, até uma nova mensagem fazê-la voltar. O mesmo acontece depois que você faz uma pergunta: a tarefa volta na manhã anterior ao prazo, no próprio dia do prazo se ele for mais tarde, ou na manhã seguinte se o prazo já passou. Ela informa quem ainda está sendo aguardado.

Quando a tarefa depende de um resultado que outra pessoa vai entregar, como um contrato assinado, **Detalhes** mostra isso em **Concluído quando**. Enviar a sua parte não encerra a tarefa. Ela fica em **Aguardando outras pessoas** até uma mensagem mostrar o resultado, e então é encerrada automaticamente, com o resultado e a opção **Desfazer**. Se nada chegar até a hora de cobrar a pessoa, a tarefa volta com a opção **Escreva um lembrete curto** no chat. Para mudar o que conta como concluído, diga isso no chat.

Antes de encerrar a tarefa, sua Machine confere o resultado com o que foi combinado na conversa, como o preço, o texto ou o link que você enviou. Ela só encerra quando os dados correspondem e informa o que conferiu. Se algo estiver diferente, se a pessoa não tiver esperado seu ok ou se a sua parte de uma troca ainda estiver pendente, a tarefa volta e explica o motivo.

Quando a resposta da outra pessoa já está em outra tarefa, como uma resposta a ela, a tarefa que estava aguardando é encerrada e aponta para a outra, com a opção **Desfazer**, para que uma resposta gere apenas uma tarefa.

Quando o resultado aparecer em uma página pública da web mencionada nas mensagens, como um artigo que vai listar você, sua Machine acessa a página na hora de cobrar a pessoa. Se o resultado estiver lá e não estivesse quando a tarefa começou a aguardar, ela também confere a página antes de encerrar a tarefa. Sua Machine só lê a página, como qualquer visitante, e não envia nada.

Se o resultado não estiver na página e o prazo ainda não tiver chegado, sua Machine acessa a página mais uma vez na manhã seguinte ao prazo. Caso contrário, a tarefa volta como antes, com “Verificado” ou “Não foi possível abrir” e a página no chat.

Uma tarefa sem novidades por uma semana sai de Para você e vai para **Mais antigos**, para que as tarefas novas apareçam primeiro depois de alguns dias fora. Não há novidades quando não chega nenhuma mensagem nova nem você faz nada na tarefa, como enviar uma mensagem no chat, editar ou adiar. Apenas abrir a tarefa não conta.

Tarefas urgentes, que vencem em breve ou têm um envio em andamento continuam em Para você. **Descartar tudo** marca todas as tarefas em Mais antigos como desnecessárias depois de uma confirmação, assim como **Não precisa** faz com uma tarefa de cada vez, com a opção **Desfazer**. Se algo novo acontecer em uma delas, ela volta para Para você.

Uma tarefa que ninguém tocou por uma semana pergunta uma vez: **Ainda precisa?** **Não precisa** encerra a tarefa, com a opção **Desfazer**. **Manter** mantém a tarefa, e ela não pergunta de novo. Se não houver resposta por mais uma semana, ela fica recolhida em Volta mais tarde, e deixa de ser contada no número do ícone do app e no resumo da manhã. Abrir a tarefa, enviar uma mensagem no chat, editar, adiar ou receber uma mensagem nova faz com que ela volte.

Uma vez por semana, um projeto que ficou parado e não tem nenhuma tarefa em aberto pode receber uma tarefa com uma próxima etapa específica, até três por semana. Veja [Projetos](projects.md).

Quando nada precisa de você, sua Machine descansa e deixa a lista vazia. Enquanto verifica as fontes, ela aparece e avisa. Se uma verificação falhar ou estiver atrasada, a linha informa isso, com a opção **Verificar agora** abaixo.

As opções **Todos**, **Trabalho** e **Pessoal** no topo da barra lateral mostram todas as tarefas ou apenas as de uma categoria. Seu celular e computador mostram a mesma opção selecionada. Quando Trabalho ou Pessoal está selecionado, **Mostrar todas** volta à lista completa. Um alerta sobre a sua Machine, como uma parte que fica reiniciando, não é de Trabalho nem Pessoal, então aparece apenas em Todos.

A linha no topo da lista também permite mudar direto para a outra categoria: em **Só pessoal**, toque em **Trabalho** ou **Mostrar todas**.

A linha no topo da lista mostra o resumo mais recente da manhã ou da noite e o que ele contabilizou, como **Resumo do fim do dia de ontem** · 12 concluídas, 3 em aberto. Toque nela para ler o resumo de novo e use **Copiar** para colá-lo onde quiser. Depois que você abrir o resumo ou tocar no **×**, ele fica nos seus dispositivos até o próximo resumo.

Se não houver um resumo recente, aparece **Hoje até agora**: o que foi concluído hoje e o que ainda está em aberto, em Trabalho e Pessoal, ou apenas na categoria selecionada.

Uma tarefa de um projeto mostra o nome do projeto abaixo do título. Toque nele para abrir o projeto. **Projeto** em **Detalhes** permite mudar o projeto ou removê-lo da tarefa. Veja [Tarefas de um projeto](projects.md#a-project-s-to-dos).

**Área** em **Detalhes** move uma tarefa para a outra área. O que ela pode ler e de onde pode enviar mensagens também muda. **Desfazer** na mensagem move a tarefa de volta.

Quando uma tarefa precisa da sua outra área para continuar e todas as mensagens relacionadas vieram dessa área, ela é movida para lá automaticamente e prossegue. Caso contrário, aparece **Mover para Trabalho**, e nada é movido até você tocar nessa opção. Uma tarefa criada por você sem selecionar Trabalho ou Pessoal é movida automaticamente quando sua Machine descobre a categoria certa. Até lá, ela não aparece como Trabalho nem Pessoal e continua privada.

Uma tarefa sempre pode ler as mensagens que a originaram. Quando precisa de outras mensagens da sua outra área, ela pergunta com **Usar este e-mail para esta tarefa**. Uma caixa de e-mail de trabalho que você identificou como Pessoal conta como Pessoal. E-mails de outra empresa sua vão para as tarefas daquela empresa, e uma tarefa sobre a sua vida pessoal, como uma mensagem da família enviada para seu endereço de trabalho, é Pessoal desde o início.

Um assunto de trabalho que chega a uma conta pessoal, como uma mensagem de cliente no WhatsApp, um pedido na sua caixa de e-mail pessoal ou uma [promessa](promises.md) relacionada ao trabalho, é Trabalho desde o início.

Uma tarefa que você moveu ou categorizou por conta própria sempre fica onde você a colocou. Trabalho ou Pessoal define onde a tarefa aparece e com quem é compartilhada, nunca de onde ela responde. A resposta sempre vai para onde está a conversa, mesmo depois de uma mudança, a menos que você escolha outra opção.

Mesmo assim, uma tarefa Pessoal responde pelo endereço de trabalho que recebeu o e-mail e nunca aparece em um Fleet de Trabalho ou no Graph da equipe.

Quando há duas ou mais tarefas aguardando, **Percorrer** no cabeçalho de Para você passa por elas uma de cada vez, na ordem da lista, mostrando cada rascunho completo com as opções **Enviar** ou **Fazer**, **Pedir mudanças**, **Adiar** e **Pular**. No computador, Enter envia o que está na tela, `S` adia, `→` pula e Esc interrompe. O cabeçalho informa quanto tempo isso leva no seu ritmo, como “cerca de 2 min”.

No fim, ela contabiliza o que foi enviado ou encerrado e o que ainda está sendo preparado.

Uma tarefa que faz uma pergunta para você fica de fora das duas opções. Ela precisa da sua resposta, não de um toque.

## Verificar agora

Sua Machine lê cada fonte a cada poucos minutos, de dia e de noite. Ela verifica o que chegou quando há 40 mensagens aguardando ou quando a mensagem mais antiga de alguém está esperando há 15 minutos. Newsletters, notificações e recibos entram na próxima verificação, dentro de uma hora.

À noite, entre 00:00 e 06:30, as verificações pausam. As mensagens novas continuam sendo lidas e guardadas, e são verificadas juntas às 06:30, para que suas tarefas estejam prontas antes do resumo da manhã. Em Conexões, a opção Verificações informa: “Pausadas durante a noite. As mensagens serão verificadas às 06:30.” Se você clicar, digitar ou rolar a tela no app, escrever no chat ou tocar em uma tarefa durante a noite, as verificações voltam a funcionar normalmente até você ficar uma hora sem usar o app. **Verificar agora** sempre inicia uma verificação na hora.

**Verificar agora** lê todas as fontes na hora. Se não houver tarefas em aberto, toque na linha da sua Machine para ver o status, com **Detalhes**, que abre Verificações em Conexões. Se houver tarefas em aberto, a opção aparece no topo da lista no computador. Uma linha curta aparece ali apenas enquanto uma verificação está em andamento ou quando falhou ou está atrasada. Você também pode pedir isso no chat.

LinkedIn, X e Salesflare seguem o próprio ritmo.

## Última verificação

Depois de uma verificação que leu mensagens novas, uma linha acima das tarefas informa o que foi encontrado em cada fonte lida, como “13 mensagens verificadas às 16:11 · nenhuma tarefa nova” ou “· 2 tarefas novas”. Ela mostra apenas o resultado dessa verificação. As tarefas que já estavam na sua lista continuam como estavam. Quando uma tarefa nova aguarda um momento melhor, como o resumo da manhã, a linha informa até quando: “1 tarefa aguardando até amanhã, às 08:30”.

Toque na linha para ver cada conversa de e-mail, chat e notificação, com o ícone da fonte: quem escreveu, o assunto ou as primeiras palavras, e a tarefa nova ou o motivo para não criar uma, como “Você estava só em cópia, alguém da equipe está respondendo” ou “Reunião já marcada para quinta-feira”. Uma conversa não mostra o motivo quando a verificação só encontrou um motivo vago. Toque em uma mensagem para ler o conteúdo e o contexto.

As 10 primeiras aparecem de imediato. Toque abaixo delas para ver o restante. Um número depois de um nome, como (3), indica quantas mensagens novas há naquele chat. Uma notificação do Android sobre uma mensagem que já está na lista aparece apenas uma vez. A linha fica visível por 12 horas depois da verificação.

A contagem inclui apenas e-mails enviados para você. Suas respostas são lidas para dar contexto e identificar promessas, mas não contam como novos e-mails. Os e-mails da The Machine para você, como o resumo da manhã ou um aviso de correção, nunca são lidos nem aparecem na lista. E-mails sobre cobrança, período de teste ou convite são lidos normalmente.

## Os botões

Uma tarefa mostra a próxima etapa, como **Fazer**, **Escrever resposta** ou **Revisar e enviar**, com **Adiar** ao lado. Veja [Fazer](do-it.md) e [Adiar](snooze.md).

**Pedir mudanças** permite dizer o que deve mudar: como fazer a tarefa ou, quando um rascunho estiver pronto, o que mudar nele. Se você começar a digitar e sair antes de terminar, o texto fica lá para quando voltar. **Cancelar** apaga o texto.

**Marcar como feito** indica que a tarefa foi resolvida. No computador, aparece junto dos outros botões quando eles cabem em uma linha. No celular, fica visível em uma tarefa pronta sem rascunho ou que faz uma pergunta. Nos outros casos, fica no topo de **…**. A tarefa sai da lista na hora, e a mensagem mostra a opção **Desfazer**. Deslize a mensagem para o lado ou arraste-a para fora com o mouse para encerrá-la antes. A alteração é mantida.

Você resolveu a tarefa em outro lugar, como respondendo no Gmail ou no Slack ou participando de uma reunião? Por um dia depois de **Marcar como feito**, sua Machine relaciona o que você fez em outro lugar com a tarefa: seu próprio e-mail ou mensagem de chat para as pessoas envolvidas, ou uma reunião com elas da qual você participou, nas contas da área de Trabalho ou Pessoal da tarefa. Isso não aparece na tarefa. Faz parte da sua [exportação de conhecimento](knowledge-export.md). **Desfazer** ou **Reabrir** remove essa informação.

Para concluir a tarefa de outra forma, diga isso no **Chat**. A resposta informa apenas o que mudou, como o adiamento e até quando. Se não for possível mudar algo, como o prazo, ela avisa.

Em **…**:

- **Passar…**: encaminhe a tarefa para alguém da equipe, para o [Claude Code ou Codex](hand-to-agent.md), ou [peça uma revisão](ask-to-review.md).
- **Repetir…**: a tarefa [volta com certa frequência](recurring.md).
- **Não precisa**: a tarefa some. Se quiser, escolha um motivo: **Não é relevante**, **Informações erradas** ou **Já resolvido**. Sua Machine aprende com isso.

Toque no título ou em **Nome** em **Detalhes** para renomear a tarefa. Você também pode pedir isso no chat, por exemplo: “Renomeie para…”. O título escolhido fica salvo.

**Reabrir** traz de volta uma tarefa encerrada. Ela também volta automaticamente quando acontece algo novo, como uma nova mensagem da outra pessoa, mas não quando você responde. A tarefa informa quando voltou e aparece como nova na lista. O chat continua de onde parou, mesmo depois de semanas.

Uma conta que você ainda precisa pagar por conta própria, de qualquer país, vira uma tarefa com o valor, o vencimento e os dados de pagamento informados na conta. Contas pagas automaticamente, como por débito automático ou cartão cadastrado, não viram tarefas. Quando um e-mail posterior informa que o pagamento foi feito, por exemplo, quando o remetente confirma que recebeu, a tarefa é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Uma tarefa que só era relevante até um horário específico, como uma confirmação antes de uma reunião, é encerrada automaticamente depois desse horário. Ela vai para **Feito / descartado** com o status “Não precisa mais”. **Desfazer** traz a tarefa de volta por um dia.

Antes de uma mensagem ou repasse para alguém aparecer como pronto, sua Machine verifica as conversas recentes que você teve com as pessoas envolvidas, incluindo conversas em grupo, e espera o Slack ler as mensagens. Se uma mensagem posterior mostrar que a tarefa já foi resolvida, por exemplo, se alguém foi perguntado e respondeu que sim, ela é encerrada automaticamente. **Desfazer** traz a tarefa de volta por um dia.

Se alguém escrever na mesma conversa depois que o rascunho estiver pronto, **Enviar** fica bloqueado: “Não enviado: chegou uma mensagem nova na conversa”. A tarefa mostra a mensagem com as opções **Ler** e **Refazer para esta mensagem**. Pressione **Enviar** de novo para enviar o rascunho como está.

Quando uma mensagem nova muda os planos, como uma festa que mudou de local ou uma reserva que foi cancelada, The Machine atualiza as tarefas automaticamente. Uma tarefa que ainda importa acompanha os novos planos. Se não houver mais nada a fazer, ela vai para **Feito / descartado** com o status “Não precisa”, o chat informa “Atualizado:” e o motivo, e **Desfazer** traz a tarefa de volta por um dia.

Nas primeiras tarefas, uma dica mostra as ações principais: **Pedir mudanças** e **Não precisa**, e explica que nada é enviado até você pressionar **Enviar**. A dica desaparece de vez quando você usa o botão correspondente ou pressiona ×.

No seu primeiro dia, uma mensagem no topo de Tarefas dá as boas-vindas e informa quem está esperando há mais tempo pela sua resposta. Essa resposta é preparada primeiro, para estar pronta quando você chegar.

Cada tarefa começa com o título. A linha abaixo informa de quem se trata, a organização quando ela for relevante, o projeto, Trabalho ou Pessoal e quando a tarefa chegou. Toque em um nome para abrir a página da pessoa no Graph.

Os nomes e as organizações mostram uma foto ou um logotipo, quando disponíveis no Graph, e as iniciais nos outros casos. Se um logotipo não ficar legível em tamanho pequeno, como texto branco em fundo transparente ou uma marca com letras muito largas, as iniciais também aparecem.

Às vezes, uma linha discreta informa o que não se sabe, como “Último contato há 12 dias por e-mail. Nada desde então.” Ela aparece quando a última conversa com a pessoa já faz tempo ou ainda não teve resposta, e menciona canais que não estão conectados, como o WhatsApp. Sua Machine informa o que não sabe em vez de adivinhar.

Quando a linha menciona um canal que não está conectado, toque em Conectar ao lado dele para abrir a conexão.

O título informa o que precisa ser feito e só muda quando isso muda. Uma tarefa concluída mantém o título, com a forma como foi encerrada abaixo, como “Feito: Sam assinou na terça-feira”.

Uma linha discreta acima do rascunho informa de qual mensagem ele veio, com o logotipo do serviço. Toque nela para ler a conversa. O rascunho mostra o logotipo do destino, para que você veja de imediato se é uma resposta no Slack ou um e-mail.

Quando o rascunho leva em conta uma contribuição de outra pessoa, como uma sugestão de alguém da equipe no Slack, uma linha informa isso, por exemplo: “Com base na mensagem de Sam em #ops”. Toque nela para ler a mensagem. Quando outra atualização substitui o rascunho, a linha correspondente também muda.

Uma conversa (Slack, WhatsApp, Telegram, Intercom…) aparece como um único histórico, da mensagem mais antiga para a mais recente: as mensagens anteriores àquela relacionada à tarefa e as respostas posteriores. No WhatsApp, Telegram ou Signal, suas mensagens aparecem à direita, como no app. A mensagem relacionada à tarefa aparece marcada como “Esta tarefa” e já fica aberta. **Mostrar mensagens anteriores** exibe as mensagens mais antigas. Em um e-mail, o restante da conversa aparece recolhido acima e abaixo da mensagem.

Uma mensagem também abre desse jeito na pesquisa, no Graph, nas respostas do Ask ou na última verificação, marcada como “Esta mensagem” ou “Mensagens novas”.

**Abrir no Gmail** abre o e-mail na conta do Gmail que o recebeu. No Android, ele abre no app Gmail, se estiver instalado.

**Detalhes** de um e-mail mostram apenas o que não aparece no cabeçalho, como os endereços completos em Cc, Bcc ou um endereço de resposta diferente. Se não houver mais nada para mostrar, essa opção não aparece.

Uma resposta em uma conversa do Slack também mostra o que foi dito antes de a conversa começar. O link da tarefa para a mensagem original também abre essa visualização, com **Abrir no Slack** no fim.

**Detalhes** mostram o nome, o projeto e a área da tarefa. Toque em um deles para mudar. Também mostram sua última observação e o resultado de um agente de programação. O título da tarefa abre o chat. Uma tarefa concluída fica resumida. A mensagem que a originou aparece em **Detalhes**.

Uma tarefa com status “Aguardando” tem um link para sua última mensagem enviada à pessoa, aquela cuja resposta você está esperando: “E-mail para Pat · ter”.

## Crie uma tarefa

**Nova tarefa** (em **Pesquisar** no computador, em **+** no celular ou com `N`) cria uma tarefa para qualquer assunto. Criar uma tarefa não envia nada. Se você não selecionar **Trabalho** ou **Pessoal**, ela vai para a categoria certa, conforme as pessoas e o assunto envolvidos. Ela também encontra o e-mail relacionado ao follow-up, mesmo que seja antigo.

Se fechar a tarefa antes de adicioná-la, o texto e as escolhas ficam salvos para a próxima vez. Os arquivos não ficam. **Descartar** na mensagem apaga o conteúdo.

- **Vence**: digite um dia ou horário, como “amanhã”, “sex. que vem”, “3 nov.”, “14h” ou “daqui a 2 horas”, também no seu idioma. O ícone do calendário mostra opções rápidas e **Escolher data**.
- **Repete**: a tarefa volta com certa frequência. Veja [Tarefas recorrentes](recurring.md).
- **Pessoa**: vincule as pessoas ou empresas relacionadas à tarefa, até 5.
- Ícone de mensagem: anexe a mensagem relacionada à tarefa, seja um e-mail, uma mensagem no Slack, Teams, WhatsApp, Telegram ou qualquer outra mensagem que The Machine tenha. Pesquise por texto ou remetente. Cada resultado mostra a origem, quem enviou e quando.
- **Arquivos**: toque no clipe, cole uma captura de tela ou arraste arquivos para o formulário. No celular, a câmera ao lado tira uma foto. Você pode adicionar até 5 arquivos, como no chat (veja [Adicionar arquivos](card-chat.md#add-files)). Toque em × para remover um arquivo.

Os arquivos ficam na tarefa, e The Machine os lê enquanto trabalha nela. Só os arquivos já bastam: sua Machine preenche a tarefa com base em um PDF ou arquivo de texto. Uma foto aparece como uma imagem pequena. Toque nela para ver em tamanho real.

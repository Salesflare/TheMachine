---
title: Graph da equipe
area: fleet
summary: Experimental. Compartilhe o trabalho com clientes com seu Fleet de Trabalho, como em um CRM. Saiba o que é compartilhado, o que fica de fora e como manter algo privado.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: c7a14ee99dea7de4
---
Em um Fleet de Trabalho, sua Machine pode compartilhar o trabalho com clientes com as Machines dos seus colegas, como em um CRM compartilhado. Esse recurso é **Experimental** e começa desativado.

## Ativar

Uma pessoa administradora ativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado** e confirma que a empresa pode compartilhar esse e-mail e já avisou as pessoas. Todo mundo vê se o recurso está ativado.

Exigir o e-mail de trabalho ou o calendário de trabalho de todo mundo também ativa o recurso. Depois, cada pessoa escolhe o que mais compartilhar em **Suas conexões**. O primeiro compartilhamento de uma nova pessoa da equipe espera uma hora, para que ela possa manter algo privado antes.

## Suas conexões

**Suas conexões** em **O que é compartilhado** mostra cada conexão com uma chave. As conexões de trabalho no domínio do seu Fleet começam ativadas. As de outros domínios de empresas começam desativadas e mostram “Outra empresa, não compartilhada”. Isso também vale para as conexões da sua própria empresa quando o Fleet é de um cliente. Conexões pessoais nunca são compartilhadas. Ao desativar uma conexão, o que ela compartilhou é retirado.

O calendário de outra pessoa que você acessa com seu próprio login aparece com o nome dele, como pessoal.

Mesmo quando uma conexão está ativada, cada conversa é classificada separadamente. O Slack da sua empresa conta apenas como conversa com colegas. Só uma conversa do Slack Connect com outra empresa pode ser trabalho com clientes. Conversas pessoais, apenas com colegas, sensíveis e automatizadas ficam de fora, a menos que você compartilhe uma delas por conta própria.

## Exigido pelo Fleet

Uma pessoa administradora pode exigir o **E-mail de trabalho** e o **Calendário de trabalho** de todo mundo no domínio do Fleet, em **Exigido pelo Fleet**, depois de confirmar que a empresa avisou as pessoas. O e-mail de trabalho pertence à empresa, como em qualquer CRM. As conexões exigidas mostram “Exigido pelo” seu Fleet e não podem ser desativadas. As conversas que você mantém privadas continuam privadas.

## O que é compartilhado com a equipe

- Conversas com clientes: e-mails de trabalho com pessoas de fora da sua empresa, incluindo anexos.
- Reuniões com clientes: uma linha curta na Linha do tempo, não a reunião em si.
- Pessoas, organizações e projetos de trabalho, com uma linha do tempo resumida. Em **Linha do tempo**, **Meus** mostra suas cópias. **Equipe** inclui o que seus colegas compartilharam com você. Cópias da mesma mensagem contam uma vez, e sua cópia mantém as ações dela. Passe o cursor ou toque em **via … +3** para ver todos os colegas que compartilharam a mensagem.
- Uma cópia pequena do logo de uma organização e da foto de trabalho de uma pessoa: obtida por uma busca, no Slack, LinkedIn, X, Salesflare ou Microsoft. Nunca uma imagem dos contatos do Google, WhatsApp, Telegram ou Facebook, nem uma imagem que você alterou ou removeu.
- Em um quadro da equipe, reuniões de projetos, notas do Zoom, conversas do Intercom e chats. Conversas sensíveis, como negociações, e chats apenas com colegas ficam de fora.
- Quantidades e datas do [resumo da equipe](fleet.md#brief-requests) de um colega.
- Respostas quando um colega pergunta quem conhece alguém ou quer saber o contexto de uma reunião. Consulte [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizados da equipe](fleet.md#team-learnings): como a equipe trabalha, sem nomes nem detalhes de clientes.

## O que fica de fora do compartilhamento automático

- Conversas sensíveis: compra ou venda de uma empresa, investimentos, negociações, RH e contratação, questões jurídicas, saúde, dinheiro e segurança. Nem mesmo o fato de existirem é compartilhado.
- E-mails automatizados: recibos, faturas, alertas, newsletters e cobranças de fornecedores.
- Conversas apenas com colegas, e-mails pessoais e qualquer coisa de uma conta pessoal. Conteúdo pessoal nunca é compartilhado, nem quando você toca em Equipe.
- Tudo o que você marcou como **Manter privado**, além de quadros e projetos definidos como “Só você”.
- Alguém que é pessoal para você, como sua família ou seus amigos, e os e-mails dessa pessoa. Um projeto em que ela participa ainda é compartilhado com o quadro, mas sem ela.

Cada conversa é avaliada pelo assunto, e essa avaliação pode estar errada. Confira o que seria compartilhado e use “Manter privado” para corrigir. Se você compartilhar uma conversa com a equipe ou com pessoas específicas, isso substitui uma classificação como sensível. Confira quem terá acesso.

## Compartilhar um quadro com pessoas específicas

No menu **⋯** de um quadro, toque em **Compartilhar quadro…** e escolha colegas. Só essas pessoas recebem os projetos do quadro com as linhas do tempo completas: e-mails, reuniões e notas do Zoom, conversas do Intercom, chats, tarefas e atualizações. As conversas sensíveis, como negociações, também são compartilhadas.

Conversas pessoais e apenas com colegas ficam de fora, assim como sua família e seus amigos, e-mails automatizados e conexões que você não selecionou.

- Um projeto adicionado ao quadro mais tarde também será compartilhado. Se ele for removido do quadro, o acesso será retirado.
- Se você remover alguém ou não escolher ninguém, o conteúdo será retirado da Machine dessa pessoa.
- Para compartilhar uma conversa com pessoas específicas, toque no marcador dela e depois em **Compartilhar com…**. Isso pode incluir e-mails de trabalho sensíveis ou automatizados, mas nunca conversas pessoais ou apenas com colegas.

## Em caso de dúvida, aguarda

Quando sua Machine não tem certeza, ela não compartilha. Essas conversas ficam em **Compartilhar estes?**, agrupadas por tipo, como “Trocas com parceiros e anúncios”, cada uma com uma sugestão:

- **Compartilhar com a equipe**: todo mundo no Fleet.
- **Compartilhar com…**: somente os colegas que você escolher, como alguém do quadro para conversas com investidores.
- **Manter privado**: o conteúdo fica só com você.

Um toque decide um grupo inteiro. Abra um grupo para desmarcar conversas que você quer decidir uma por uma.

Conversas sobre compra, venda ou investimento em uma empresa, e assuntos do conselho, são sensíveis e não ficam nesta lista. O trabalho do dia a dia com uma empresa parceira conta como trabalho com clientes.

## Antes do primeiro compartilhamento

Sua Machine faz o primeiro compartilhamento automaticamente uma hora depois de avisar você. Nesse intervalo, abra **Fleet** e depois **O que é compartilhado** para ver, por organização, as conversas com clientes que seriam compartilhadas. Toque em **Manter privado** nas que quiser ou em **Compartilhar agora** para compartilhar na hora. Pessoas administradoras veem quem ainda não compartilhou.

## O que é compartilhado

**Fleet** › **O que é compartilhado** mostra tudo: quantidades por tipo, cada conversa compartilhada e o motivo, as que estão em **Compartilhar estes?** e o que você mantém privado. Toque em um assunto para ler. **Configurações** e o marcador de cada conversa também levam a esta página.

Uma nova conversa com um cliente espera uma hora antes de ser compartilhada, para que você tenha tempo de mudar de ideia. Depois, ela é compartilhada em até meia hora. O cancelamento do compartilhamento e a opção **Manter privado** chegam à equipe em até 5 minutos.

## Parar de compartilhar

Toque no marcador **Equipe** de uma conversa e depois em **Parar de compartilhar**. A Machine de cada colega apaga a conversa, os anexos e as linhas correspondentes na linha do tempo. Se estiver offline, faz isso quando voltar a ficar online. Alguém pode já ter lido o conteúdo.

A opção **Manter privado** em uma pessoa, organização ou projeto cancela o compartilhamento de tudo relacionado.

Se você mantiver privadas duas conversas com a mesma empresa, sua Machine perguntará uma vez se você quer sempre manter essa empresa privada.

## Quem pode ver

Só as Machines dos seus colegas. O conteúdo é criptografado de ponta a ponta. A The Machine Network encaminha o conteúdo, mas não consegue lê-lo.

## Entrar e adicionar dispositivos

Uma pessoa administradora aprova cada pessoa uma vez. O pedido aparece em **Tarefas** para todas as pessoas administradoras, e a primeira resposta vale. Depois disso, o compartilhamento não precisa de novas aprovações.

Até lá, o Graph e o Fleet da nova pessoa mostram quais pessoas administradoras precisam aprovar o pedido. **Meus** e **Equipe** aparecem alguns segundos depois da aprovação, sem precisar atualizar a página.

Uma nova Machine de alguém que já faz parte da equipe recebe o Graph da equipe depois de 24 horas. Enquanto isso, pessoas administradoras podem tocar em **Não é dessa pessoa** para impedir que o conteúdo seja incluído.

## Quando alguém sai

A partir daí, essa pessoa não recebe mais nada. O que ela compartilhou continua com a equipe. Uma pessoa administradora também pode **Retirar** alguém e **Compartilhar de novo** mais tarde.

## Desativar para todo mundo

Uma pessoa administradora desativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado**. Nada mais será compartilhado.

**Desativar** mantém o que os colegas já receberam. **Desativar e remover os dados compartilhados** faz cada Machine apagar esse conteúdo. Quando o compartilhamento for reativado, cada pessoa poderá revisar tudo antes.

## Parar de compartilhar seu próprio trabalho

Desative suas conexões em **Suas conexões**, a menos que o Fleet exija que elas fiquem ativadas. O que elas compartilharam será retirado.

Consulte também [Fleets](fleet.md) e [Segurança e privacidade](security-and-privacy.md).

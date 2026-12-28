---
title: Graph da equipe
area: fleet
summary: Experimental. Compartilhe o trabalho com clientes com seu Fleet de Trabalho, como em um CRM. Veja o que é compartilhado, o que nunca é e como manter algo privado.
covers: team-graph
code: machine/shared_graph/core.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: 578b076d925bf7b5
---
Em um Fleet de Trabalho, sua Machine pode compartilhar o trabalho com clientes com as Machines das pessoas da sua equipe, como em um CRM compartilhado. Esse recurso é **Experimental** e vem desativado.

## Ativar o compartilhamento

Uma pessoa administradora ativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado** e confirma que a empresa pode compartilhar esses e-mails e já avisou as pessoas. Todo mundo vê se o compartilhamento está ativado.

Exigir o e-mail de trabalho ou o calendário de trabalho de todo mundo também ativa o compartilhamento. Depois, cada pessoa escolhe o que mais compartilhar em **Suas conexões**. O primeiro compartilhamento de uma nova pessoa da equipe fica aguardando por uma hora, para que ela possa manter algo privado antes.

## Suas conexões

**Suas conexões**, em **O que é compartilhado**, lista cada conexão com um botão. As conexões de trabalho no domínio do Fleet começam ativadas. As de outro domínio de empresa começam desativadas e mostram “Outra empresa, não compartilhada”. Isso também vale para conexões do domínio da sua própria empresa quando o Fleet é de um cliente. Conexões pessoais nunca são compartilhadas. Ao desativar uma conexão, o conteúdo compartilhado por ela é retirado.

O calendário de outra pessoa que você acessa com seu próprio login aparece com o nome dele, como pessoal.

Mesmo quando uma conexão está ativada, cada conversa é classificada separadamente. O Slack da sua empresa conta apenas como conversa com colegas. Só um chat do Slack Connect com outra empresa pode ser trabalho com clientes. Conversas pessoais, apenas com colegas, confidenciais e automatizadas ficam de fora, a menos que você compartilhe uma delas.

## Exigido pelo Fleet

Uma pessoa administradora pode exigir o **E-mail de trabalho** e o **Calendário de trabalho** de todo mundo no domínio do Fleet, em **Exigido pelo Fleet**, depois de confirmar que a empresa avisou as pessoas. Assim como em qualquer CRM, os e-mails de trabalho pertencem à empresa. As conexões obrigatórias mostram “Exigido pelo” seu Fleet e não podem ser desativadas. As conversas que você mantiver privadas continuam privadas.

## O que é compartilhado com a equipe

- Conversas com clientes: e-mails de trabalho com pessoas de fora da sua empresa, incluindo anexos. Se sua caixa de e-mail não fornecer um anexo, a conversa será compartilhada sem ele e mostrará “indisponível”.
- Reuniões com clientes: uma breve descrição na Linha do tempo, não a reunião em si.
- Pessoas, organizações e projetos de trabalho, com uma linha do tempo resumida. Em **Linha do tempo**, **Meus** mostra suas cópias. **Equipe** inclui o que as pessoas da equipe compartilharam com você. Cópias da mesma mensagem contam uma vez, e sua cópia mantém as ações dela. Passe o cursor ou toque em **por … +3** para ver todas as pessoas da equipe que compartilharam a mensagem.
- Uma pequena cópia do logotipo de uma organização e da foto de trabalho de uma pessoa: imagens encontradas em uma busca, no Slack, LinkedIn, X, Salesflare ou Microsoft. Nunca imagens dos Contatos do Google, WhatsApp, Telegram ou Facebook, nem imagens que você alterou ou removeu.
- Em um quadro da equipe, reuniões de projetos, notas do Zoom, conversas do Intercom e chats. Conversas confidenciais, como negociações, e chats apenas com colegas ficam de fora.
- Contagens e datas do [resumo da equipe](fleet.md#brief-requests) de outra pessoa da equipe.
- Respostas quando alguém da equipe pergunta quem conhece uma pessoa ou quer contexto sobre uma reunião. Consulte [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizados da equipe](fleet.md#team-learnings): como a equipe trabalha, sem nomes nem detalhes de clientes.

## Antes de escrever para alguém

Quando você escreve para um cliente com quem alguém da equipe acabou de falar, uma linha discreta aparece acima da caixa de mensagem, por exemplo: “Ada enviou um e-mail ontem”. Ela aparece ao responder na sua [Caixa de entrada](inbox.md), no rascunho de uma tarefa e em um [novo e-mail](email-composer.md). Toque nela para ler o que foi compartilhado. Ela nunca impede o envio da mensagem.

A linha aparece quando alguém da equipe foi a última pessoa da sua equipe a enviar um e-mail ou se reunir com esse cliente nos últimos 7 dias, em uma conversa da qual você não participa. Depois que você enviar um e-mail ou se reunir com essa pessoa, a linha desaparece.

Uma reunião só conta quando toda a equipe pode ler a própria reunião, como uma reunião em um quadro compartilhado, e quando a pessoa da equipe foi convidada.

Esse recurso usa apenas o que toda a equipe já recebe, nas contas de trabalho da empresa do Fleet. Uma conversa que você moveu para Pessoal não gera uma linha. Se dois Fleets usam o mesmo domínio de e-mail, a linha aparece apenas nas contas que você colocou na empresa daquele Fleet. Uma conversa privada, pessoal, confidencial ou compartilhada com pessoas específicas não gera uma linha. O mesmo vale para alguém da equipe que saiu ou parou de compartilhar, ou para um Fleet com o compartilhamento desativado.

## O que não é compartilhado automaticamente

- Conversas confidenciais: compra ou venda de empresas, investimentos, negociações, RH e contratação, questões jurídicas, saúde, dinheiro e segurança. Nem mesmo o fato de existirem é compartilhado.
- E-mails automatizados: recibos, faturas, alertas, newsletters e cobranças de fornecedores.
- Conversas apenas com colegas, e-mails pessoais e qualquer conteúdo de uma conta pessoal. Conteúdo pessoal nunca é compartilhado, nem mesmo quando você toca em Equipe.
- Qualquer conteúdo que você marcou como **Manter privado**, além de quadros e projetos definidos como “Só você”.
- Alguém que seja uma pessoa pessoal para você, como alguém da sua Família ou do grupo de Amigos, e os e-mails dessa pessoa. Um projeto em que ela participa ainda é compartilhado com o quadro, mas sem incluir essa pessoa.

Cada conversa é avaliada pelo assunto, e essa avaliação pode estar errada. Confira o que será compartilhado e use **Manter privado** para corrigir. Se você compartilhar uma conversa com a equipe ou com pessoas específicas, isso substitui a classificação de confidencial. Confira quem terá acesso.

## Compartilhar um quadro com pessoas específicas

No menu **⋯** de um quadro, toque em **Compartilhar quadro…** e escolha as pessoas da equipe. Só elas recebem os projetos do quadro com a linha do tempo completa: e-mails, reuniões e notas do Zoom, conversas do Intercom, chats, tarefas e mudanças. Projetos confidenciais, como negociações, também são compartilhados.

Conversas pessoais e apenas com colegas ficam de fora, assim como sua Família e seus Amigos, e-mails automatizados e conexões que você não selecionou.

- Um projeto adicionado ao quadro depois também é compartilhado. Se for removido do quadro, deixa de ser compartilhado.
- Se você remover alguém ou não escolher ninguém, o conteúdo será retirado da Machine dessa pessoa.
- Para compartilhar uma conversa com pessoas específicas, toque no marcador dela e depois em **Compartilhar com…**. Isso pode incluir e-mails de trabalho confidenciais ou automatizados, mas nunca conversas pessoais ou apenas com colegas.

## Em caso de dúvida, aguarda

Quando sua Machine não tem certeza, ela não compartilha. Essas conversas ficam em **Compartilhar estes?**, agrupadas por tipo, como “Trocas com parceiros e anúncios”, cada uma com uma sugestão:

- **Compartilhar com a equipe**: todo mundo no Fleet.
- **Compartilhar com…**: somente as pessoas da equipe que você escolher, como alguém do quadro para conversas com investidores.
- **Manter privado**: o conteúdo fica só com você.

Com um toque, você decide sobre um grupo inteiro. Abra o grupo para desmarcar conversas que queira decidir uma por uma.

Conversas sobre compra, venda ou investimento em uma empresa, além de assuntos do conselho, são confidenciais e não ficam aguardando aqui. O trabalho cotidiano com uma empresa parceira é trabalho com clientes.

## Antes do primeiro compartilhamento

Seu primeiro compartilhamento acontece automaticamente uma hora depois que sua Machine avisa você. Nesse período, abra **Fleet** e depois **O que é compartilhado** para ver, por organização, as conversas com clientes que seriam compartilhadas. Toque em **Manter privado** nas conversas que quiser manter privadas ou em **Compartilhar agora** para compartilhar imediatamente. As pessoas administradoras veem quem ainda não compartilhou.

## O que é compartilhado

Enquanto o compartilhamento está ativado, **Fleet** › **O que é compartilhado** mostra tudo: a quantidade de cada tipo de conteúdo, cada conversa compartilhada e o motivo do compartilhamento, as conversas em **Compartilhar estes?** e o que você mantém privado. Toque em um assunto para ler a conversa. **Configurações** e o marcador de cada conversa também levam a esta página.

Uma nova conversa com um cliente aguarda uma hora antes de ser compartilhada, para que você tenha tempo de mudar de ideia. Depois disso, ela é compartilhada em até meia hora. A interrupção do compartilhamento e a opção **Manter privado** chegam à equipe em até 5 minutos.

## Parar de compartilhar

Toque no marcador **Equipe** de uma conversa e depois em **Parar de compartilhar**. A Machine de cada pessoa da equipe exclui a conversa, os anexos e as linhas correspondentes na linha do tempo. Se a Machine estiver offline, isso acontece quando ela voltar a ficar online. Alguém pode já ter lido o conteúdo.

Usar **Manter privado** em uma pessoa, organização ou projeto interrompe o compartilhamento de todo esse conteúdo.

Se você mantiver privadas duas conversas com a mesma empresa, sua Machine perguntará uma vez se você quer sempre manter essa empresa privada.

## Quem pode ver

Somente as Machines das pessoas da sua equipe. O conteúdo é criptografado de ponta a ponta. A Network da Machine transmite o conteúdo, mas não pode lê-lo.

## Entrada na equipe e novos dispositivos

Uma pessoa administradora autoriza cada pessoa uma vez. O pedido aparece em **Tarefas** para todas as pessoas administradoras, e vale a primeira resposta. Depois disso, não são necessárias outras aprovações para compartilhar.

Enquanto isso, o Graph e o Fleet da nova pessoa mostram quais pessoas administradoras ainda precisam aprová-la. **Meus** e **Equipe** aparecem alguns segundos depois da aprovação, sem precisar atualizar a página.

Uma nova Machine de alguém que já está na equipe recebe o Graph da equipe depois de 24 horas. Enquanto isso, as pessoas administradoras podem tocar em **Não é dessa pessoa** para impedir que isso aconteça.

## Quando alguém sai

A partir desse momento, a pessoa não recebe mais nada. O que ela compartilhou continua com a equipe. Uma pessoa administradora também pode **Retirar** alguém e **Compartilhar de novo** mais tarde.

## Desativar para todo mundo

Uma pessoa administradora desativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado**. Nada novo é compartilhado, e a página informa isso.

**Desativar** mantém o que as pessoas da equipe já receberam. **Desativar e remover os dados compartilhados** faz com que todas as Machines os excluam. Quando o compartilhamento é reativado, cada pessoa precisa conferir o conteúdo novamente antes.

## Parar de compartilhar seu próprio trabalho

Desative suas conexões em **Suas conexões**, a menos que o Fleet as exija. O conteúdo compartilhado por elas é retirado.

Consulte também [Fleets](fleet.md) e [Segurança e privacidade](security-and-privacy.md).

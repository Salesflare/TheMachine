---
title: Graph da equipe
area: fleet
summary: Experimental. Compartilhe trabalhos com clientes com seu Fleet de Trabalho, como em um CRM. Saiba o que é compartilhado, o que nunca é e como manter algo privado.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: ace098b382312a56
---
Em um Fleet de Trabalho, sua Machine pode compartilhar trabalhos com clientes com as Machines dos seus colegas, como em um CRM compartilhado. Esse recurso é **Experimental** e começa desativado.

## Ativar

Um administrador ativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado** e confirma que a empresa pode compartilhar esses e-mails e já avisou as pessoas. Todos podem ver se o recurso está ativado.

Exigir o e-mail de trabalho ou o calendário de todas as pessoas também ativa o compartilhamento. Depois, cada pessoa escolhe o que mais compartilhar em **Suas conexões**. O primeiro compartilhamento de uma nova pessoa da equipe fica pendente por uma hora, para que ela possa manter algo privado antes.

## Suas conexões

**Suas conexões** em **O que é compartilhado** lista cada conexão com uma opção para ativar ou desativar. As conexões de trabalho com o domínio do Fleet começam ativadas. As de outros domínios de empresa começam desativadas e exibem “Outra empresa, não compartilhada”. Isso também vale para as conexões da sua empresa quando o Fleet é de um cliente. Conexões pessoais nunca são compartilhadas. Ao desativar uma conexão, o que ela compartilhou é removido.

O calendário de outra pessoa que você acessa com seu próprio login aparece com o nome dele, como pessoal.

Mesmo quando uma conexão está ativada, cada conversa continua sendo classificada. O Slack da sua empresa conta apenas como conversa com colegas. Só um chat do Slack Connect com outra empresa pode ser trabalho com clientes. Conversas pessoais, apenas com colegas, confidenciais e automatizadas ficam de fora, a menos que você compartilhe alguma delas.

## Exigido pelo Fleet

Em **Exigido pelo Fleet**, um administrador pode exigir o **E-mail de trabalho** e o **Calendário de trabalho** de todas as pessoas no domínio do Fleet, depois de confirmar que a empresa já avisou as pessoas. Como em qualquer CRM, os e-mails de trabalho pertencem à empresa. As conexões exigidas mostram “Exigido pelo” Fleet e não podem ser desativadas. As conversas que você mantém privadas continuam privadas.

## O que é compartilhado com a equipe

- Conversas com clientes: e-mails de trabalho com pessoas de fora da sua empresa, incluindo anexos. Se sua caixa de e-mail não disponibilizar um anexo, a conversa será compartilhada sem ele e mostrará “indisponível”.
- Reuniões com clientes: uma breve linha na Linha do tempo, não a reunião em si.
- Pessoas, organizações e projetos de trabalho, com uma breve linha do tempo. Em **Linha do tempo**, **Meus** mostra suas cópias. **Equipe** também mostra o que seus colegas compartilharam com você. Cópias da mesma mensagem contam uma vez, e sua cópia mantém as ações. Passe o cursor ou toque em **por … +3** para ver todos os colegas que compartilharam a mensagem.
- Uma pequena cópia do logotipo de uma organização e da foto de trabalho de uma pessoa, obtidas por uma busca, pelo Slack, LinkedIn, X, Salesflare ou Microsoft. Nunca são compartilhadas imagens dos contatos do Google, WhatsApp, Telegram ou Facebook, nem imagens que você alterou ou removeu.
- Em um quadro da equipe, as reuniões, notas do Zoom, conversas do Intercom e chats de um projeto. Conversas confidenciais, como negociações, e chats apenas com colegas ficam de fora.
- Contagens e datas do [resumo da equipe](fleet.md#brief-requests) de um colega.
- Respostas quando um colega pergunta quem conhece alguém ou quer saber o contexto de uma reunião. Consulte [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizados da equipe](fleet.md#team-learnings): como a equipe trabalha, sem nomes nem detalhes de clientes.

## Antes de escrever para alguém

Quando você escreve para um cliente com quem um colega acabou de falar, uma linha discreta aparece acima da caixa de mensagem, por exemplo: “Ada enviou um e-mail para essa pessoa ontem”. Ela aparece ao responder na sua [Caixa de entrada](inbox.md), no rascunho de uma tarefa e em um [novo e-mail](email-composer.md). Toque na linha para ler o que o colega compartilhou. Ela nunca atrasa sua mensagem.

A linha aparece quando um colega foi a última pessoa da equipe a enviar um e-mail ou se reunir com esse cliente nos últimos 7 dias, em uma conversa da qual você não participa. Depois que você escrever para essa pessoa ou se reunir com ela, a linha desaparece.

Uma reunião só conta quando toda a equipe pode ler a própria reunião, como uma reunião em um quadro compartilhado, e seu colega foi convidado.

A linha usa apenas informações que toda a equipe já pode acessar nas contas de trabalho da empresa do Fleet. Uma conversa que você moveu para Pessoal não gera uma linha. Se dois Fleets usam o mesmo domínio de e-mail, a linha só aparece nas contas que você colocou na empresa daquele Fleet. Conversas privadas, pessoais, confidenciais ou compartilhadas com pessoas específicas não geram uma linha. O mesmo vale para colegas que saíram da equipe ou pararam de compartilhar, e para Fleets com o compartilhamento desativado.

## O que não é compartilhado automaticamente

- Conversas confidenciais: compra ou venda de uma empresa, investimentos, negociações, RH e contratação, assuntos jurídicos, saúde, dinheiro e segurança. Nem mesmo o fato de existirem é compartilhado.
- E-mails automatizados: recibos, faturas, alertas, newsletters e cobranças de fornecedores.
- Conversas apenas com colegas, e-mails pessoais e qualquer conteúdo de uma conta pessoal. Conteúdo pessoal nunca é compartilhado, nem mesmo quando você toca em **Equipe**.
- Tudo o que você marcou como **Manter privado**, além de quadros e projetos definidos como “Só você”.
- Pessoas marcadas como Pessoais para você, como familiares ou amigos, e os e-mails delas. Um projeto em que participam ainda é compartilhado com o quadro, mas sem essas pessoas.

Cada conversa é avaliada pelo assunto, e essa avaliação pode estar errada. Confira o que será compartilhado e use **Manter privado** para corrigir. Se você compartilhar uma conversa com a equipe ou com pessoas específicas, isso substitui a classificação de confidencial. Por isso, confira quem terá acesso.

## Compartilhar um quadro com pessoas específicas

No menu **⋯** de um quadro, toque em **Compartilhar quadro…** e escolha colegas. Só essas pessoas recebem os projetos do quadro com as linhas do tempo completas: e-mails, reuniões e notas do Zoom, conversas do Intercom, chats, tarefas e movimentações. Conversas confidenciais, como negociações, também são compartilhadas.

Conversas pessoais e apenas com colegas ficam de fora, assim como familiares e amigos, e-mails automatizados e conexões que você não selecionou.

- Um projeto adicionado ao quadro depois também será compartilhado. Se for removido, o compartilhamento será desfeito.
- Se você remover alguém ou não escolher ninguém, o conteúdo será removido da Machine dessa pessoa.
- Para compartilhar uma conversa com pessoas específicas, toque no marcador dela e depois em **Compartilhar com…**. Isso pode incluir e-mails de trabalho confidenciais ou automatizados, mas nunca conversas pessoais ou apenas com colegas.

## Em dúvida? Aguarde

Quando sua Machine não tem certeza, ela não compartilha. Essas conversas ficam em **Compartilhar estes?**, agrupadas por tipo, como “Conversas com parceiros e anúncios”, e cada grupo tem uma sugestão:

- **Compartilhar com a equipe**: todas as pessoas do Fleet.
- **Compartilhar com…**: somente os colegas que você escolher, como alguém do quadro para conversas sobre investidores.
- **Manter privado**: o conteúdo fica só com você.

Toque uma vez para decidir sobre o grupo todo. Abra um grupo para desmarcar conversas que você quer decidir individualmente.

Conversas sobre compra, venda ou investimento em uma empresa, e assuntos do conselho, são confidenciais e não ficam pendentes aqui. O trabalho do dia a dia com uma empresa parceira conta como trabalho com clientes.

## Antes do primeiro compartilhamento

Sua Machine faz o primeiro compartilhamento automaticamente uma hora depois de avisar você. Durante esse período, abra **Fleet** e depois **O que é compartilhado** para ver, por organização, as conversas com clientes que seriam compartilhadas. Toque em **Manter privado** em qualquer uma delas ou em **Compartilhar agora** para compartilhar na hora. Os administradores podem ver quem ainda não compartilhou.

## O que é compartilhado

Enquanto o compartilhamento estiver ativado, **Fleet** › **O que é compartilhado** mostra tudo: as contagens por tipo, cada conversa compartilhada e o motivo, as conversas em **Compartilhar estes?** e o que você mantém privado. Toque em um assunto para ler a conversa. **Configurações** e o marcador de cada conversa também levam a essa página.

Uma nova conversa com um cliente aguarda uma hora antes de ser compartilhada, para que você tenha tempo de mudar de ideia. Depois, ela é compartilhada em até meia hora. O compartilhamento desfeito e a opção **Manter privado** chegam à sua equipe em até 5 minutos.

## Desfazer o compartilhamento

Toque no marcador **Equipe** de uma conversa e depois em **Parar de compartilhar**. A Machine de cada colega apaga a conversa, os anexos e as linhas correspondentes na linha do tempo. Se estiver offline, fará isso assim que voltar a ficar online. Alguém pode já ter lido o conteúdo.

Ao marcar uma pessoa, organização ou projeto como **Manter privado**, todo o conteúdo correspondente deixa de ser compartilhado.

Se você mantiver privadas duas conversas com a mesma empresa, sua Machine perguntará uma vez se você quer sempre manter essa empresa privada.

## Quem pode ver

Somente as Machines dos seus colegas. Os dados são criptografados de ponta a ponta. Os dados passam pela The Machine Network, mas ela não consegue lê-los.

## Entrar e adicionar novos dispositivos

Um administrador permite que cada pessoa entre uma vez. A solicitação aparece em **Tarefas** para todos os administradores, e a primeira resposta vale. Depois disso, não é preciso pedir mais aprovações para compartilhar.

Até lá, o Graph e o Fleet da nova pessoa mostram quais administradores ainda precisam aprovar a solicitação. **Meus** e **Equipe** aparecem alguns segundos depois da aprovação, sem precisar recarregar a página.

Uma nova Machine de alguém que já entrou recebe o Graph da equipe após 24 horas. Enquanto isso, os administradores podem tocar em **Não é dessa pessoa** para impedir o compartilhamento.

## Quando alguém sai

A partir daí, essa pessoa não recebe mais nada. O que ela compartilhou continua com a equipe. Um administrador também pode **Retirar** alguém e, depois, **Compartilhar de novo**.

## Desativar para todos

Um administrador desativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado**. Nada mais será compartilhado, e a página informa isso.

**Desativar** mantém o que os colegas já receberam. **Desativar e remover os dados compartilhados** faz com que cada Machine apague esses dados. Quando o compartilhamento for ativado novamente, cada pessoa precisa revisar tudo antes.

## Parar de compartilhar seu próprio trabalho

Desative suas conexões em **Suas conexões**, a menos que o Fleet as exija. O que elas compartilharam será removido.

Consulte também [Fleets](fleet.md) e [Segurança e privacidade](security-and-privacy.md).

---
title: Graph da equipe
area: fleet
summary: Experimental. Compartilhe o trabalho com clientes com seu Fleet de Trabalho, como em um CRM. Veja o que é compartilhado, o que fica de fora e como manter algo privado.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 09ca7d67ba09ed54
---
Em um Fleet de Trabalho, sua Machine pode compartilhar o trabalho com clientes com as Machines das pessoas da sua equipe, como em um CRM compartilhado. Esse recurso é **Experimental** e começa desativado.

## Ativar

Uma pessoa administradora ativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado** e confirma que a empresa pode compartilhar esse e-mail e já avisou as pessoas. Todo mundo vê se o recurso está ativado.

Exigir o e-mail de trabalho ou o calendário de trabalho de todas as pessoas também ativa o recurso. Depois, cada pessoa escolhe o que mais compartilhar em **Suas conexões**. O primeiro compartilhamento de uma nova pessoa da equipe espera uma hora para que ela possa manter algo privado antes.

## Suas conexões

**Suas conexões** em **O que é compartilhado** lista cada conexão com um botão para ativar ou desativar. As conexões de trabalho no domínio do seu Fleet começam ativadas. As que estão no domínio de outra empresa começam desativadas e mostram “Outra empresa, não compartilhada”. Isso também vale para as conexões da sua própria empresa quando o Fleet é de um cliente. As conexões pessoais nunca são compartilhadas. Ao desativar uma conexão, o que ela compartilhou é retirado.

O calendário de outra pessoa que você acessa com seu próprio login aparece com o próprio nome, como pessoal.

Mesmo quando uma conexão está ativada, cada conversa é classificada separadamente. O Slack da sua empresa conta apenas como conversa com colegas. Só um chat do Slack Connect com outra empresa pode ser trabalho com clientes. Conversas pessoais, só com colegas, sensíveis e automatizadas ficam de fora, a menos que você compartilhe uma delas.

## Exigido pelo Fleet

Uma pessoa administradora pode exigir o **E-mail de trabalho** e o **Calendário de trabalho** de todas as pessoas no domínio do Fleet, em **Exigido pelo Fleet**, depois de confirmar que a empresa já avisou as pessoas. O e-mail de trabalho pertence à empresa, como em qualquer CRM. As conexões exigidas mostram “Exigido pelo Fleet” e não podem ser desativadas. As conversas que você mantiver privadas continuam privadas.

## O que é compartilhado com a equipe

- Conversas com clientes: e-mails de trabalho com pessoas de fora da sua empresa, incluindo anexos. Se sua caixa de e-mail não fornecer um anexo, a conversa será compartilhada sem ele e mostrará “indisponível”.
- Reuniões com clientes: uma linha curta na Linha do tempo, não a reunião em si.
- Pessoas, organizações e projetos de trabalho, com uma linha do tempo resumida. Em **Linha do tempo**, **Meus** mostra suas cópias. **Equipe** inclui o que as pessoas da equipe compartilharam com você. Cópias da mesma mensagem contam uma vez, e sua cópia mantém as ações. Passe o cursor ou toque em **via … +3** para ver todas as pessoas da equipe que compartilharam a mensagem.
- Uma cópia pequena do logotipo de uma organização e da foto de trabalho de uma pessoa, obtida por uma busca, pelo Slack, LinkedIn, X, Salesflare ou Microsoft. Nunca uma foto dos contatos do Google, WhatsApp, Telegram ou Facebook, nem uma foto que você alterou ou removeu.
- Em um quadro da equipe, as reuniões, notas do Zoom, conversas do Intercom e chats de um projeto. Conversas sensíveis, como negociações, e chats só com colegas ficam de fora.
- Contagens e datas do [resumo da equipe](fleet.md#brief-requests) de uma pessoa da equipe.
- Respostas quando alguém da equipe pergunta quem conhece uma pessoa ou quer informações sobre uma reunião. Veja [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizados da equipe](fleet.md#team-learnings): como a equipe trabalha, sem nomes nem detalhes de clientes.

## O que não é compartilhado automaticamente

- Conversas sensíveis: sobre comprar ou vender uma empresa, investimentos, negociações, RH e contratação, assuntos jurídicos, saúde, dinheiro e segurança. Nem mesmo o fato de elas existirem.
- E-mails automatizados: recibos, faturas, alertas, newsletters e cobranças de fornecedores.
- Conversas só com colegas, e-mails pessoais e qualquer coisa de uma conta pessoal. Nada pessoal é compartilhado, nem mesmo quando você toca em Equipe.
- Tudo o que você marcou como **Manter privado**, além de quadros e projetos definidos como “Só você”.
- Alguém que seja uma pessoa pessoal para você, como sua família ou seus amigos, e os e-mails dessa pessoa. Um projeto em que ela esteja ainda é compartilhado com o quadro, mas sem ela.

Cada conversa é classificada pelo assunto, e essa classificação pode estar errada. Confira o que seria compartilhado e use **Manter privado** para corrigir. Se você compartilhar uma conversa com a equipe ou com pessoas específicas, isso substitui a classificação de sensível. Confira quem terá acesso.

## Compartilhar um quadro com pessoas específicas

No menu **⋯** de um quadro, toque em **Compartilhar quadro…** e escolha as pessoas da equipe. Só elas terão acesso aos projetos do quadro e às linhas do tempo completas: e-mails, reuniões e notas do Zoom, conversas do Intercom, chats, tarefas e movimentações. Projetos sensíveis, como negociações, também serão compartilhados.

Conversas pessoais e só com colegas ficam de fora, assim como as conversas com sua família e seus amigos, os e-mails automatizados e as conexões que você não selecionou.

- Um projeto adicionado ao quadro depois também será compartilhado. Se um projeto for retirado do quadro, o acesso a ele será removido.
- Remova alguém ou não escolha ninguém para retirar o acesso à Machine dessa pessoa.
- Para compartilhar uma conversa com pessoas específicas, toque no rótulo dela e depois em **Compartilhar com…**. Isso pode incluir e-mails de trabalho sensíveis ou automatizados, mas nunca conversas pessoais ou só com colegas.

## Na dúvida, fica aguardando

Quando sua Machine não tem certeza, ela não compartilha. Essas conversas ficam aguardando em **Compartilhar estes?**, agrupadas por tipo, como “Trocas com parceiros e anúncios”, e cada grupo tem uma sugestão:

- **Compartilhar com a equipe**: todas as pessoas do Fleet.
- **Compartilhar com…**: somente as pessoas da equipe que você escolher, como alguém do quadro para conversas com investidores.
- **Manter privado**: só você terá acesso.

Um toque decide o grupo inteiro. Abra um grupo para desmarcar as conversas que você quer decidir uma por uma.

Conversas sobre comprar, vender ou investir em uma empresa, além de assuntos do conselho, são sensíveis e não ficam aguardando aqui. O trabalho do dia a dia com uma empresa parceira é trabalho com clientes.

## Antes do primeiro compartilhamento

Sua primeira conversa é compartilhada automaticamente uma hora depois que sua Machine avisa você. Durante esse período, abra **Fleet** e depois **O que é compartilhado** para ver, por organização, as conversas com clientes que seriam compartilhadas. Toque em **Manter privado** nas que não quiser compartilhar ou em **Compartilhar agora** para compartilhar na hora. Pessoas administradoras veem quem ainda não compartilhou.

## O que é compartilhado

Enquanto o compartilhamento estiver ativado, **Fleet** › **O que é compartilhado** mostra tudo: contagens por tipo, cada conversa compartilhada e o motivo, as conversas em **Compartilhar estes?** e o que você mantém privado. Toque em um assunto para ler a conversa. **Configurações** e o rótulo de cada conversa também levam a esta página.

Uma nova conversa com um cliente aguarda uma hora antes de ser compartilhada, para que você tenha tempo de mudar de ideia. Depois disso, ela será compartilhada em até meia hora. As alterações feitas ao retirar uma conversa ou marcar **Manter privado** chegam à equipe em até 5 minutos.

## Parar de compartilhar

Toque no rótulo **Equipe** de uma conversa e depois em **Parar de compartilhar**. A Machine de cada pessoa da equipe apaga a conversa, os anexos e as linhas do tempo correspondentes, ou faz isso quando volta a ficar on-line. Alguém pode já ter lido o conteúdo.

Marque uma pessoa, organização ou projeto como **Manter privado** para retirar tudo o que foi compartilhado sobre ela.

Se você mantiver privadas duas conversas com a mesma empresa, sua Machine perguntará uma vez se deve manter sempre essa empresa privada.

## Quem pode ver

Somente as Machines das pessoas da sua equipe. O conteúdo é criptografado de ponta a ponta. A The Machine Network o transmite, mas não consegue lê-lo.

## Participação e novos dispositivos

Uma pessoa administradora autoriza cada pessoa uma vez. O pedido aparece em **Tarefas** para todas as pessoas administradoras, e a primeira resposta vale. Depois disso, o compartilhamento não precisa de novas autorizações.

Até lá, o Graph e o Fleet da nova pessoa mostram quais pessoas administradoras ainda precisam autorizar. **Meus** e **Equipe** aparecem alguns segundos depois da autorização, sem precisar recarregar a página.

Uma nova Machine de alguém que já participa recebe o Graph da equipe depois de 24 horas. Enquanto isso, pessoas administradoras podem tocar em **Não é dessa pessoa** para impedir que ele seja compartilhado.

## Quando alguém sai

A partir desse momento, essa pessoa não recebe nada novo. O que ela compartilhou continua com a equipe. Uma pessoa administradora também pode **Retirar** alguém e **Compartilhar de novo** mais tarde.

## Desativar para todo mundo

Uma pessoa administradora desativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado**. Nada novo é compartilhado, e a página informa isso.

**Desativar** mantém o que as pessoas da equipe já receberam. **Desativar e remover os dados compartilhados** faz com que cada Machine apague esses dados. Quando o compartilhamento for ativado novamente, cada pessoa revisa tudo antes.

## Parar de compartilhar seu próprio trabalho

Desative suas conexões em **Suas conexões**, a menos que o Fleet as exija. O que elas compartilharam será retirado.

Veja também [Fleets](fleet.md) e [Segurança e privacidade](security-and-privacy.md).

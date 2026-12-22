---
title: Graph da equipe
area: fleet
summary: Experimental. Compartilhe o trabalho com clientes com o Fleet de Trabalho, como em um CRM. Saiba o que é compartilhado, o que nunca é e como manter algo privado.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 3820d1429a4f9fa0
---
Em um Fleet de Trabalho, sua Machine pode compartilhar o trabalho com clientes com as Machines das pessoas da sua equipe, como em um CRM compartilhado. Esse recurso é **Experimental** e vem desativado.

## Ativar

Uma pessoa administradora ativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado** e confirma que a empresa pode compartilhar esses e-mails e avisou as pessoas. Todo mundo vê se o recurso está ativado.

Exigir o e-mail de trabalho ou o calendário de trabalho de todo mundo também ativa o recurso. Depois, cada pessoa escolhe o que mais compartilhar em **Suas conexões**. O primeiro compartilhamento de uma nova pessoa da equipe espera uma hora, para que ela possa manter algo privado antes.

## Suas conexões

**Suas conexões** em **O que é compartilhado** lista cada conexão com uma opção para ativar ou desativar. As conexões de trabalho no domínio do seu Fleet começam ativadas. As de outro domínio de empresa começam desativadas e mostram “Outra empresa, não compartilhada”. As conexões pessoais nunca são compartilhadas. Ao desativar uma conexão, o que ela compartilhou é removido.

O calendário de outra pessoa que você acessa com seu próprio login aparece com o nome dela, como pessoal.

Mesmo quando uma conexão está ativada, cada conversa é classificada separadamente. O Slack da sua empresa conta apenas como conversa com colegas. Só uma conversa do Slack Connect com outra empresa pode ser trabalho com clientes. Conversas pessoais, apenas com colegas, confidenciais e automatizadas ficam de fora, a menos que você compartilhe uma delas.

## Exigido pelo Fleet

Uma pessoa administradora pode exigir o **E-mail de trabalho** e o **Calendário de trabalho** de todo mundo no domínio do Fleet, em **Exigido pelo Fleet**, depois de confirmar que a empresa avisou as pessoas. Como em qualquer CRM, os e-mails de trabalho pertencem à empresa. As conexões exigidas mostram “Exigido pelo” seu Fleet e não podem ser desativadas. As conversas que você mantém privadas continuam privadas.

## O que é compartilhado com a equipe

- Conversas com clientes: e-mails de trabalho com pessoas de fora da sua empresa, incluindo anexos.
- Reuniões com clientes: uma linha curta na Linha do tempo, não a reunião em si.
- Pessoas, organizações e projetos de trabalho, com uma linha do tempo resumida. Em **Linha do tempo**, **Meus** mostra suas cópias. **Equipe** inclui o que as pessoas da sua equipe compartilharam com você. Cópias da mesma mensagem contam uma vez, e sua cópia mantém as ações. Passe o cursor ou toque em **via … +3** para ver todas as pessoas da equipe que compartilharam a mensagem.
- Uma cópia pequena do logotipo de uma organização e da foto de trabalho de uma pessoa: obtida em uma pesquisa, no Slack, LinkedIn, X, Salesflare ou Microsoft. Nunca uma foto dos contatos do Google, WhatsApp, Telegram ou Facebook, nem uma foto que você alterou ou removeu.
- Em um quadro da equipe, as reuniões, notas do Zoom, conversas do Intercom e chats de um projeto. Conversas confidenciais, como negociações, e chats apenas com colegas ficam de fora.
- Contagens e datas do [resumo da equipe](fleet.md#brief-requests) de uma pessoa da equipe.
- Respostas quando alguém da equipe pergunta quem conhece uma pessoa ou quer contexto sobre uma reunião. Veja [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizados da equipe](fleet.md#team-learnings): como a equipe trabalha, sem nomes nem detalhes de clientes.

## O que não é compartilhado automaticamente

- Conversas confidenciais: compra ou venda de uma empresa, investimentos, negociações, RH e contratações, assuntos jurídicos, saúde, dinheiro e segurança. Nem mesmo o fato de existirem.
- E-mails automatizados: recibos, faturas, alertas, newsletters e cobranças de fornecedores.
- Conversas apenas com colegas, e-mails pessoais e qualquer coisa de uma conta pessoal. Conteúdo pessoal nunca é compartilhado, nem quando você toca em Equipe.
- Qualquer coisa que você marcou como **Manter privado**, além de quadros e projetos definidos como “Só você”.
- Uma pessoa que é pessoal para você, como alguém da sua Família ou dos seus Amigos, e os e-mails dela. Um projeto em que essa pessoa participa ainda é compartilhado com o quadro, mas sem incluir a pessoa.

Cada conversa é avaliada pelo assunto, e essa avaliação pode estar errada. Confira o que seria compartilhado e use Manter privado para corrigir. Se você compartilhar uma conversa com a equipe ou com pessoas específicas, isso prevalece sobre uma classificação de confidencial. Confira quem terá acesso.

## Compartilhar um quadro com pessoas específicas

No menu **⋯** de um quadro, toque em **Compartilhar quadro…** e escolha pessoas da equipe. Só elas recebem os projetos do quadro com as linhas do tempo completas: e-mails, reuniões e notas do Zoom, conversas do Intercom, chats, tarefas e movimentações. Conversas confidenciais, como negociações, também são compartilhadas.

Conversas pessoais e apenas com colegas continuam de fora, assim como sua Família e seus Amigos, e-mails automatizados e conexões que você não selecionou.

- Um projeto adicionado ao quadro depois também é compartilhado. Se for retirado do quadro, o compartilhamento é desfeito.
- Se você remover uma pessoa ou não escolher ninguém, o conteúdo é removido da Machine dela.
- Para compartilhar uma conversa com pessoas específicas, toque no marcador dela e depois em **Compartilhar com…**. Isso pode incluir e-mails de trabalho confidenciais ou automatizados, mas nunca conversas pessoais ou apenas com colegas.

## Na dúvida, fica aguardando

Quando sua Machine não tem certeza, ela não compartilha. Essas conversas ficam aguardando em **Compartilhar estes?**, agrupadas por tipo, como “Trocas com parceiros e sobre anúncios”, cada uma com uma sugestão:

- **Compartilhar com a equipe**: todo mundo no Fleet.
- **Compartilhar com…**: apenas as pessoas da equipe que você escolher, como alguém do quadro para conversas com investidores.
- **Manter privado**: o conteúdo fica só com você.

Com um toque, você decide sobre um grupo inteiro. Abra o grupo para desmarcar conversas que quer decidir uma por uma.

Conversas sobre compra, venda ou investimento em uma empresa, além de assuntos do conselho, são confidenciais e não ficam aguardando aqui. O trabalho cotidiano com uma empresa parceira conta como trabalho com clientes.

## Antes do primeiro compartilhamento

Seu primeiro compartilhamento acontece automaticamente uma hora depois que sua Machine avisa você. Durante essa hora, abra **Fleet** e depois **O que é compartilhado** para ver as conversas com clientes que seriam compartilhadas, organizadas por empresa. Toque em **Manter privado** nas conversas que quiser ou em **Compartilhar agora** para compartilhar imediatamente. Pessoas administradoras veem quem ainda não compartilhou.

## O que é compartilhado

**Fleet** › **O que é compartilhado** mostra tudo: contagens por tipo, cada conversa compartilhada e o motivo, as conversas em **Compartilhar estes?** e o que você mantém privado. Toque em um assunto para ler. **Configurações** e o marcador de cada conversa também levam a esta página.

Uma nova conversa com um cliente espera uma hora antes de ser compartilhada, para que você tenha tempo de mudar de ideia. Depois disso, ela é compartilhada em até meia hora. O cancelamento do compartilhamento e a opção **Manter privado** chegam à equipe em até 5 minutos.

## Parar de compartilhar

Toque no marcador **Equipe** de uma conversa e depois em **Parar de compartilhar**. A Machine de cada pessoa da equipe exclui a conversa, os anexos e os itens correspondentes na linha do tempo, ou faz isso quando voltar a ficar online. Alguém pode já ter lido o conteúdo.

Ao marcar uma pessoa, organização ou projeto como **Manter privado**, todo o conteúdo relacionado deixa de ser compartilhado.

Se você mantiver privadas duas conversas com a mesma empresa, sua Machine perguntará uma vez se você quer manter sempre essa empresa em privado.

## Quem pode ver

Somente as Machines das pessoas da sua equipe. O conteúdo é criptografado de ponta a ponta. The Machine Network o encaminha, mas não consegue lê-lo.

## Participação e novos dispositivos

Uma pessoa administradora autoriza a entrada de cada pessoa uma vez. O pedido aparece em **Tarefas** para todas as pessoas administradoras, e vale a primeira resposta. Depois disso, o compartilhamento não precisa de novas aprovações.

Até lá, o Graph e o Fleet da nova pessoa mostram quais pessoas administradoras precisam aprovar. **Meus** e **Equipe** aparecem alguns segundos depois da aprovação, sem precisar recarregar.

Uma nova Machine de alguém que já participa recebe o Graph da equipe depois de 24 horas. Enquanto isso, pessoas administradoras podem tocar em **Não é dessa pessoa** para impedir que ela seja incluída.

## Quando alguém sai

A partir daí, essa pessoa não recebe nada novo. O que ela compartilhou continua com a equipe. Uma pessoa administradora também pode **Retirar** alguém e, mais tarde, **Compartilhar de novo**.

## Desativar para todo mundo

Uma pessoa administradora desativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado**. Nada mais será compartilhado.

**Desativar** mantém o que as pessoas da equipe já receberam. **Desativar e remover os dados compartilhados** faz cada Machine excluir esse conteúdo. Quando o compartilhamento for reativado, cada pessoa revisa o conteúdo antes de compartilhá-lo novamente.

## Parar de compartilhar seu próprio trabalho

Desative suas conexões em **Suas conexões**, a menos que o Fleet as exija. O que elas compartilharam será removido.

Veja também [Fleets](fleet.md) e [Segurança e privacidade](security-and-privacy.md).

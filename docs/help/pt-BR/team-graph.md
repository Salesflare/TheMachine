---
title: Graph da equipe
area: fleet
summary: Experimental. Compartilhe o trabalho com clientes com seu Fleet de Trabalho, como em um CRM. Saiba o que é compartilhado, o que fica de fora e como manter algo privado.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: e2d66f14a5d59c2c
---
Em um Fleet de Trabalho, sua Machine pode compartilhar o trabalho com clientes com as Machines dos seus colegas, como em um CRM compartilhado. Esse recurso é **Experimental** e vem desativado.

## Ativar o compartilhamento

Um administrador ativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado** e confirma que a empresa pode compartilhar esse e-mail e já avisou seus funcionários. Todos podem ver se o compartilhamento está ativado.

Exigir o e-mail de trabalho ou o calendário de trabalho de todos também ativa o compartilhamento. Depois, cada pessoa escolhe o que mais compartilhar em **Suas conexões**. O primeiro compartilhamento de um novo colega só acontece depois de uma hora, para que ele possa manter algo privado antes.

## Suas conexões

**Suas conexões** em **O que é compartilhado** mostra cada conexão com uma opção para ativar ou desativar. As conexões de trabalho no domínio do Fleet começam ativadas. As que usam o domínio de outra empresa começam desativadas e mostram “Outra empresa, não compartilhada”. Conexões pessoais nunca são compartilhadas. Ao desativar uma conexão, o que ela compartilhou é removido.

O calendário de outra pessoa que você acessa com seu próprio login aparece com o nome dela, como pessoal.

Mesmo quando uma conexão está ativada, cada conversa é classificada separadamente. O Slack da sua empresa inclui apenas conversas com colegas. Só uma conversa no Slack Connect com outra empresa pode ser considerada trabalho com clientes. Conversas pessoais, só com colegas, confidenciais e automatizadas ficam de fora, a menos que você compartilhe alguma delas.

## Exigido pelo Fleet

Um administrador pode exigir que todos usem o **E-mail de trabalho** e o **Calendário de trabalho** no domínio do Fleet, em **Exigido pelo Fleet**, depois de confirmar que a empresa já avisou seus funcionários. Assim como em qualquer CRM, os e-mails de trabalho pertencem à empresa. As conexões exigidas mostram “Exigido pelo Fleet” e não podem ser desativadas. As conversas que você mantém privadas continuam privadas.

## O que é compartilhado com a equipe

- Conversas com clientes: e-mails de trabalho com pessoas de fora da empresa, incluindo anexos.
- Reuniões com clientes: um resumo curto na Linha do tempo, não a reunião em si.
- Pessoas, organizações e projetos de trabalho, com uma linha do tempo resumida. Em **Linha do tempo**, **Meus** mostra suas cópias. **Equipe** inclui o que seus colegas compartilharam com você. Cópias da mesma mensagem contam uma vez, e sua cópia mantém as ações. Passe o cursor ou toque em **via … +3** para ver todos os colegas que compartilharam a mensagem.
- Uma cópia pequena do logotipo de uma organização e da foto de trabalho de uma pessoa, obtidas por uma busca, pelo Slack, LinkedIn, X, Salesflare ou Microsoft. Nunca são compartilhadas imagens dos contatos do Google, WhatsApp, Telegram ou Facebook, nem imagens que você alterou ou removeu.
- Em um quadro da equipe, reuniões de projetos, notas do Zoom, conversas do Intercom e chats. Conversas confidenciais, como negociações, e chats só com colegas ficam de fora.
- Contagens e datas do [briefing da equipe](fleet.md#brief-requests) de um colega.
- Respostas quando um colega pergunta quem conhece alguém ou quer saber o contexto de uma reunião. Consulte [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizados da equipe](fleet.md#team-learnings): como a equipe trabalha, sem nomes nem detalhes de clientes.

## O que não é compartilhado automaticamente

- Conversas confidenciais sobre compra ou venda de uma empresa, investimentos, negociações, RH e contratação, questões jurídicas, saúde, dinheiro e segurança. Nem mesmo a informação de que elas existem.
- E-mails automatizados: recibos, faturas, alertas, newsletters e cobranças de fornecedores.
- Conversas só com colegas, e-mails pessoais e qualquer coisa de uma conta pessoal. Conteúdo pessoal nunca é compartilhado, nem mesmo quando você toca em Equipe.
- Qualquer conteúdo que você marcou como **Manter privado**, além de quadros e projetos definidos como **Só você**.
- Pessoas marcadas como pessoais para você, como seus familiares ou amigos, e os e-mails delas. Um projeto em que elas participam ainda é compartilhado junto com o quadro, mas sem elas.

Cada conversa é avaliada pelo assunto, e essa avaliação pode estar errada. Confira o que seria compartilhado e use Manter privado para corrigir. Se você compartilhar uma conversa com a equipe ou com pessoas específicas, isso substitui a classificação de confidencial. Confira quem terá acesso.

## Compartilhar um quadro com pessoas específicas

No menu **⋯** de um quadro, toque em **Compartilhar quadro…** e escolha os colegas. Só eles recebem os projetos do quadro com linhas do tempo completas: e-mails, reuniões e notas do Zoom, conversas do Intercom, chats, tarefas e atualizações. Conteúdos confidenciais, como negociações, também são compartilhados.

Conversas pessoais e só com colegas ficam de fora, assim como seus familiares e amigos, e-mails automatizados e conexões que você não selecionou.

- Projetos adicionados ao quadro depois também são compartilhados. Se um projeto for removido do quadro, o compartilhamento é desfeito.
- Se você remover alguém ou não escolher ninguém, o conteúdo é removido da Machine dessa pessoa.
- Para compartilhar uma conversa com pessoas específicas, toque no marcador dela e depois em **Compartilhar com…**. Isso pode incluir e-mails de trabalho confidenciais ou automatizados, mas nunca conversas pessoais ou só com colegas.

## Em caso de dúvida, aguarde

Quando sua Machine não tem certeza, ela não compartilha. Essas conversas ficam em **Compartilhar estes?**, agrupadas por tipo, como “Trocas com parceiros e anúncios”, cada uma com uma sugestão:

- **Compartilhar com a equipe**: todas as pessoas do Fleet.
- **Compartilhar com…**: só os colegas que você escolher, como alguém do quadro que participa de conversas com investidores.
- **Manter privado**: o conteúdo fica só com você.

Com um toque, você decide o que fazer com um grupo inteiro. Abra um grupo para desmarcar as conversas que quer decidir individualmente.

Conversas sobre compra, venda ou investimento em uma empresa, além de assuntos do conselho, são confidenciais e não aparecem aqui. O trabalho do dia a dia com uma empresa parceira é considerado trabalho com clientes.

## Antes do primeiro compartilhamento

O primeiro compartilhamento acontece automaticamente uma hora depois que sua Machine avisa você. Durante esse período, abra **Fleet** e depois **O que é compartilhado** para ver, por organização, as conversas com clientes que seriam compartilhadas. Toque em **Manter privado** nas conversas que quiser manter privadas ou em **Compartilhar agora** para compartilhá-las imediatamente. Os administradores podem ver quem ainda não compartilhou.

## O que é compartilhado

**Fleet** › **O que é compartilhado** mostra tudo: contagens por tipo, cada conversa compartilhada e o motivo, as conversas em **Compartilhar estes?** e o que você mantém privado. Toque em um assunto para ler a conversa. **Configurações** e o marcador de cada conversa também levam até aqui.

Uma nova conversa com cliente espera uma hora antes de ser compartilhada, para que você tenha tempo de mudar de ideia. Depois disso, ela é compartilhada em até meia hora. O cancelamento do compartilhamento e a opção **Manter privado** chegam à equipe em até 5 minutos.

## Cancelar o compartilhamento

Toque no marcador **Equipe** de uma conversa e depois em **Parar de compartilhar**. A Machine de cada colega exclui a conversa, os anexos e as linhas da linha do tempo, ou faz isso quando voltar a ficar on-line. Alguém pode já ter lido o conteúdo.

Ao marcar uma pessoa, organização ou projeto como **Manter privado**, você cancela o compartilhamento de todo o conteúdo relacionado.

Se você mantiver privadas duas conversas com a mesma empresa, sua Machine perguntará uma vez se você quer sempre manter essa empresa privada.

## Quem pode ver

Só as Machines dos seus colegas. O conteúdo tem criptografia de ponta a ponta. The Machine Network o encaminha, mas não consegue lê-lo.

## Entrada de pessoas e novos dispositivos

Um administrador autoriza cada pessoa uma única vez. O pedido aparece em **Tarefas** para todos os administradores, e vale a primeira resposta. Depois disso, não é preciso aprovar novos compartilhamentos.

Até lá, o Graph e o Fleet da nova pessoa mostram quais administradores precisam responder. **Meus** e **Equipe** aparecem alguns segundos depois da aprovação, sem precisar atualizar a página.

Uma nova Machine de alguém que já faz parte do Fleet recebe o Graph da equipe depois de 24 horas. Enquanto isso, os administradores podem tocar em **Não é dessa pessoa** para impedir o compartilhamento.

## Quando alguém sai

A partir desse momento, a pessoa não recebe mais nada. O que ela compartilhou continua com a equipe. Um administrador também pode **Retirar** alguém e **Compartilhar de novo** mais tarde.

## Desativar para todos

Um administrador desativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado**. Nada mais será compartilhado.

**Desativar** mantém o conteúdo que os colegas já receberam. **Desativar e remover os dados compartilhados** faz com que todas as Machines excluam esse conteúdo. Quando o compartilhamento for ativado novamente, cada pessoa revisará o conteúdo antes.

## Parar de compartilhar seu próprio trabalho

Desative suas conexões em **Suas conexões**, a menos que o Fleet as exija. O conteúdo compartilhado por elas será removido.

Consulte também [Fleets](fleet.md) e [Segurança e privacidade](security-and-privacy.md).

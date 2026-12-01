---
title: Graph da equipe
area: fleet
summary: Experimental. Compartilhe o trabalho com clientes com seu Fleet de Trabalho, como em um CRM. Saiba o que é compartilhado, o que nunca é e como manter algo privado.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: d47f3e35290a3617
---
Em um Fleet de Trabalho, sua Machine pode compartilhar o trabalho com clientes com as Machine dos seus colegas, como em um CRM compartilhado. Esse recurso é **Experimental** e vem desativado.

## Ativar

Um admin ativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado** e confirma que a empresa pode compartilhar esse e-mail e já avisou as pessoas. Todo mundo vê se o recurso está ativado.

Exigir o e-mail de trabalho ou o calendário de trabalho de todo mundo também ativa o recurso. Depois, cada pessoa escolhe o que mais quer compartilhar em **Suas conexões**. O primeiro compartilhamento de uma nova pessoa da equipe espera uma hora, para que ela possa manter algo privado antes.

## Suas conexões

**Suas conexões** em **O que é compartilhado** lista cada conexão com um controle para ativar ou desativar. As conexões de trabalho com o domínio do seu Fleet vêm ativadas. As de outros domínios de empresas vêm desativadas e mostram “Outra empresa, não compartilhada”. Conexões pessoais nunca são compartilhadas. Ao desativar uma conexão, o que ela compartilhou é retirado.

O calendário de outra pessoa que você acessa com seu próprio login aparece com o nome dela, como pessoal.

Mesmo quando uma conexão está ativada, cada conversa é classificada individualmente. O Slack da sua empresa conta apenas como comunicação com colegas. Só uma conversa do Slack Connect com outra empresa pode ser trabalho com clientes. Conversas pessoais, apenas com colegas, confidenciais e automatizadas ficam de fora, a menos que você compartilhe uma delas.

## Exigido pelo Fleet

Um admin pode exigir o **E-mail de trabalho** e o **Calendário de trabalho** de todo mundo no domínio do Fleet, em **Exigido pelo Fleet**, depois de confirmar que a empresa avisou as pessoas. Como em qualquer CRM, os e-mails de trabalho pertencem à empresa. As conexões obrigatórias mostram “Exigido pelo” seu Fleet e não podem ser desativadas. As conversas que você mantiver privadas continuarão privadas.

## O que é compartilhado com a equipe

- Conversas com clientes: e-mails de trabalho com pessoas de fora da empresa, incluindo anexos.
- Reuniões com clientes: uma descrição breve na Linha do tempo, não a reunião em si.
- Pessoas, organizações e projetos de trabalho, com uma linha do tempo resumida. Na **Linha do tempo** de uma página, **Equipe** mostra cada evento uma vez, no idioma em que a Machine de um colega o registrou, junto com todas as pessoas de quem veio: “via Sam, Kim e Lee”.
- Uma cópia pequena do logotipo de uma organização e da foto profissional de uma pessoa: obtida por uma busca, pelo Slack, LinkedIn, X, Salesflare ou Microsoft. Nunca uma imagem dos Contatos do Google, WhatsApp, Telegram ou Facebook, nem uma imagem que você alterou ou removeu.
- Em um quadro da equipe, as reuniões de um projeto, as notas do Zoom, as conversas do Intercom e os chats. Conversas confidenciais, como negociações, e chats apenas com colegas ficam de fora.
- Quantidades e datas do [resumo da equipe](fleet.md#brief-requests) de um colega.
- Respostas quando um colega pergunta quem conhece alguém ou quer contexto sobre uma reunião. Consulte [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Aprendizados da equipe](fleet.md#team-learnings): como a equipe trabalha, sem nomes nem detalhes de clientes.

## O que fica de fora do compartilhamento automático

- Conversas confidenciais: compra ou venda de uma empresa, investimentos, negociações, RH e contratação, questões jurídicas, saúde, dinheiro e segurança. Nem mesmo o fato de que existem é compartilhado.
- E-mails automáticos: recibos, faturas, alertas, newsletters e cobranças de fornecedores.
- Conversas apenas com colegas, e-mails pessoais e tudo que vem de uma conta pessoal. Conteúdo pessoal nunca é compartilhado, nem quando você toca em Equipe.
- Tudo que você marcou como **Manter privado**, além de quadros e projetos definidos como Somente você.
- Pessoas que são pessoais para você, como sua família ou seus amigos, e os e-mails delas. Um projeto em que participam ainda é compartilhado com o quadro, mas sem elas.

Cada conversa é classificada de acordo com o assunto, mas a classificação pode estar errada. Confira o que seria compartilhado e use “Manter privado” para corrigir. Se você compartilhar uma conversa com a equipe ou com pessoas específicas, isso substitui o rótulo de confidencial. Confira quem terá acesso.

## Compartilhar um quadro com pessoas específicas

No menu **⋯** de um quadro, toque em **Compartilhar quadro…** e escolha colegas. Só essas pessoas recebem os projetos do quadro com a linha do tempo completa: e-mails, reuniões e notas do Zoom, conversas do Intercom, chats, tarefas e movimentações. Conversas confidenciais, como negociações, também são compartilhadas.

Conversas pessoais e apenas com colegas continuam de fora. O mesmo vale para sua família e seus amigos, e-mails automáticos e conexões que você não selecionou.

- Projetos adicionados ao quadro depois também são compartilhados. Um projeto removido do quadro deixa de ser compartilhado.
- Se você remover alguém ou não escolher ninguém, o conteúdo é retirado da Machine dessa pessoa.
- Para compartilhar uma conversa com pessoas específicas, toque no rótulo dela e depois em **Compartilhar com…**. Isso pode incluir e-mails de trabalho confidenciais ou automatizados, mas nunca conversas pessoais ou apenas com colegas.

## Em dúvida? Aguarde

Quando sua Machine não tem certeza, ela não compartilha. Essas conversas ficam em **Compartilhar estes?**, agrupadas por tipo, como “Trocas com parceiros e anúncios”, cada uma com uma sugestão:

- **Compartilhar com a equipe**: todo mundo no Fleet.
- **Compartilhar com…**: só os colegas que você escolher, como alguém do quadro para conversas sobre investidores.
- **Manter privado**: o conteúdo fica só com você.

Uma só decisão vale para o grupo inteiro. Abra um grupo para desmarcar conversas que você quer decidir uma por uma.

Conversas sobre comprar, vender ou investir em uma empresa, e assuntos do conselho, são confidenciais. Por isso, não ficam nesta lista. O trabalho cotidiano com uma empresa parceira conta como trabalho com clientes.

## Antes do primeiro compartilhamento

Seu primeiro compartilhamento é feito automaticamente uma hora depois que sua Machine avisa você. Durante esse período, abra **Fleet** e depois **O que é compartilhado** para ver, por organização, as conversas com clientes que seriam compartilhadas. Toque em **Manter privado** em qualquer uma delas ou em **Compartilhar agora** para compartilhar na hora. Os admins veem quem ainda não compartilhou.

## O que é compartilhado

**Fleet** › **O que é compartilhado** mostra tudo: quantidades por tipo, cada conversa compartilhada e o motivo, as conversas em **Compartilhar estes?** e o que você mantém privado. Toque em um assunto para ler a conversa. **Configurações** e o rótulo de cada conversa também levam a essa página.

Uma nova conversa com cliente espera uma hora antes de ser compartilhada, para você ter tempo de mudar de ideia. Depois disso, ela é compartilhada em até meia hora. A remoção do compartilhamento e a opção **Manter privado** chegam à equipe em até 5 minutos.

## Parar de compartilhar

Toque no rótulo **Equipe** de uma conversa e depois em **Parar de compartilhar**. A Machine de cada colega apaga a conversa, os anexos e as linhas da linha do tempo, ou faz isso quando voltar a ficar online. Alguém pode já ter lido o conteúdo.

Ao marcar uma pessoa, organização ou projeto como **Manter privado**, todo o conteúdo relacionado deixa de ser compartilhado.

Se você mantiver privadas duas conversas com a mesma empresa, sua Machine vai perguntar uma vez se você quer sempre manter essa empresa privada.

## Quem pode ver

Só as Machine dos seus colegas. O conteúdo é criptografado de ponta a ponta. A The Machine Network encaminha os dados, mas não consegue lê-los.

## Participação e novos dispositivos

Um admin autoriza cada pessoa uma única vez. O pedido aparece em **Tarefas** para todos os admins, e a primeira resposta é considerada. Depois disso, novos compartilhamentos não precisam de outras aprovações.

Até lá, o Graph e o Fleet da pessoa nova mostram quais admins ainda precisam aprovar o pedido. **Meus** e **Equipe** aparecem alguns segundos depois da aprovação, sem precisar atualizar a página.

A nova Machine de alguém que já participa recebe o Graph da equipe após 24 horas. Enquanto isso, os admins podem tocar em **Não é dessa pessoa** para impedir o compartilhamento.

## Quando alguém sai

Essa pessoa deixa de receber novos conteúdos a partir desse momento. O que ela compartilhou continua com a equipe. Um admin também pode **Retirar** alguém e **Compartilhar de novo** mais tarde.

## Desativar para todo mundo

Um admin desativa **Compartilhar o Graph neste Fleet** em **O que é compartilhado**. Nada mais será compartilhado.

**Desativar** mantém o que os colegas já receberam. **Desativar e remover os dados compartilhados** faz com que todas as Machine apaguem o conteúdo. Quando o compartilhamento for ativado novamente, cada pessoa poderá revisar tudo antes.

## Parar de compartilhar seu próprio trabalho

Desative suas conexões em **Suas conexões**, a menos que o Fleet as exija. O conteúdo que elas compartilharam será retirado.

Consulte também [Fleets](fleet.md) e [Segurança e privacidade](security-and-privacy.md).

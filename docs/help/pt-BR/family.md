---
title: Família
area: fleet
summary: Um Fleet da Família gratuito para até 6 pessoas: veja quando todos estão livres e compartilhe tarefas, planos e perguntas.
covers: family
code: machine/fleet/family.py, machine/fleet/family_questions.py, dashboard.html
order: 6
keywords: family, household, shared to-dos, shopping list
translated: fbabecedae23e1a7
---
## O que faz

- Encontre um horário: "Quando todos estamos livres no sábado?" Só os horários ocupados são compartilhados. Se o calendário de alguém não for conhecido ou estiver incompleto, essa pessoa é identificada; esses horários nunca são considerados livres.
- Tarefas: peça a alguém da sua família para fazer algo. A pessoa aceita ou recusa.
- Planos: proponha um. Todos respondem "Vou" ou "Não posso". Ao responder "Vou", o plano é adicionado ao seu Google Agenda, sem convidar ninguém; desfaça para removê-lo. Se a The Machine não puder alterar seu calendário, você recebe um link para adicionar o plano por conta própria.

Nenhuma pergunta de trabalho passa por um Fleet da Família.

## Pergunte à Machine de alguém

No painel da sua família na aba Fleet, escolha uma pessoa e pergunte: "Alguma novidade sobre o carpete?"

- A Machine dessa pessoa prepara uma resposta com base nas mensagens pessoais dela. A pessoa vê o rascunho e as mensagens usadas, pode alterá-lo e enviá-lo. Você não recebe nada antes disso, a menos que ela defina [Sempre](family.md#always-for-one-person) para você.
- A resposta aparece no painel da sua família e como uma notificação. Se ninguém responder em três dias, aparece **Sem resposta**.
- O rascunho não inclui assuntos de trabalho, o que estiver marcado como sensível ou mantido privado, nem códigos, links e números de conta. Sua Machine também toma cuidado com presentes e surpresas, mas pode deixar algum passar. Quando não tem certeza, ela não prepara um rascunho, e você responde com suas próprias palavras.
- Perguntas que não sejam sobre assuntos domésticos comuns não geram rascunho, e nada é pesquisado. Você só vê a pergunta.
- Todas as perguntas feitas a você e exatamente o que foi enviado aparecem em [Atividade](activity.md).
- Não quer receber perguntas de alguém? Defina **Nunca** para essa pessoa no painel Compartilhamento. Ela não será avisada.
- Uma Machine desatualizada ainda não pode responder. Você verá um aviso.

## Sempre para uma pessoa

No painel Compartilhamento, **Adicionar uma exceção** define **Sempre** para as perguntas de uma pessoa. A partir daí, respostas simples sobre assuntos domésticos são enviadas automaticamente para ela, inclusive sobre algo que ela ainda não sabia.

- A The Machine pergunta antes sobre saúde, dinheiro, trabalho, problemas legais, presentes e surpresas, relacionamentos, senhas e códigos, qualquer assunto privado ou confidencial, assuntos de outras pessoas ou onde você está. Também pergunta se tiver alguma dúvida. Ela pode deixar algo passar, então use essa opção para alguém a quem você responderia na maioria das vezes mesmo assim.
- Primeiro, você recebe uma notificação com **Parar**. A tarefa mostra a resposta e as mensagens usadas: você pode alterá-la, **Enviar agora**, **Parar** ou **Recusar**. Caso contrário, ela é enviada de 10 a 18 minutos depois. À noite, fica para a manhã.
- Perto de feriados com presentes e do aniversário da pessoa, qualquer coisa comprada ou reservada exige sua confirmação.
- As respostas vêm apenas de e-mails de remetentes verificados pelo seu serviço de e-mail ou de uma conversa em que você escreveu. Se uma mensagem posterior mudar alguma coisa ou for sobre outra casa, outro carro ou outra pessoa, a The Machine pergunta antes.
- No máximo 3 por dia. A pessoa verá que a resposta foi enviada automaticamente. **Atividade** também mostra cada resposta, com a opção **Perguntar antes** para desativar Sempre.

## Sugestões de convite

Quando uma tarefa sobre planos da família envolver alguém que ainda não faz parte da sua família, como "Quem busca as crianças na quarta-feira?", a The Machine pode sugerir um convite.

- **Convidar** mostra o endereço da pessoa e o e-mail que ela receberia. Nada é enviado até você tocar em **Enviar convite**. Ainda não tem um Fleet da Família? Primeiro, dê um nome para ele.
- Em uma Machine hospedada, tudo isso acontece no app. No seu próprio computador, sua conta é aberta em uma nova aba.
- O mesmo convite também aparece na página da pessoa no [Graph](graph.md): **Convidar para sua Família**.
- **Agora não** oculta a sugestão por 90 dias.
- Só aparece para pessoas identificadas como parte da família pelo seu Graph ou pelas suas próprias palavras. Nunca aparece para contatos de trabalho, pessoas que já fazem parte da sua família ou alguém com um convite pendente. No máximo uma vez por pessoa.
- Desative em Configurações, Geral, na seção Fleet: **Sugerir convidar a família**.

## Já fez isso

Quando você e outra pessoa recebem o mesmo e-mail, conta ou formulário, e uma delas marca a tarefa como concluída, a tarefa da outra pessoa mostra "Robin fez isso · sáb., 7 de nov.".

- **Feito** encerra a sua tarefa. **Ainda precisa** mantém a tarefa aberta e oculta a mensagem.
- Nada é encerrado automaticamente.
- Um lembrete com o mesmo link de formulário conta como a mesma tarefa.
- Só um código é compartilhado, nunca a tarefa. Desative no painel Compartilhamento, em Tarefas que você já fez.

## Regras

Por padrão, os horários livres e ocupados são compartilhados, e tarefas, planos e perguntas pedem sua confirmação. Altere essa opção no painel Compartilhamento: consulte [Regras de compartilhamento](sharing-rules.md).

O Fleet da Família é gratuito. O custo das Machines hospedadas nele é de {price.family_pair} por mês pelas duas primeiras em conjunto e, depois, {price.family_seat} por cada uma, sem impostos. Consulte [Planos e cobrança](plans-and-billing.md).

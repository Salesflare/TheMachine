---
title: Amigos e a Network
area: fleet
summary: Adicione amigos pelo nome de usuário, encontre pessoas que você conhece e que têm uma Machine e pareie uma Machine no seu próprio computador.
covers: friends
code: friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 4f82081fc7f80489
---
## Amigos

Adicione alguém usando o nome de usuário exato, na aba **Fleet**, em Amigos. Seus amigos podem perguntar quem conhece alguém, receber contexto sobre reuniões e apresentações, e ver quando você está ocupado (apenas os horários, nunca o que você está fazendo). Os dias que não aparecem no calendário são considerados desconhecidos, nunca livres. Remova ou bloqueie um amigo quando quiser.

## Encontre pessoas que você conhece

Em **Fleet**, na **Network**:

- “Verificar quais dos meus contatos têm uma Machine” sugere pessoas que você conhece.
- “Permitir que pessoas com meu e-mail me encontrem” permite que elas encontrem você.

As duas opções ficam ativadas por padrão e desativadas no nível de segurança Cuidadoso. Você pode desativar qualquer uma quando quiser. Sua escolha é mantida. As pessoas podem encontrar você pelo e-mail usado para entrar (sempre ativado) e pelos endereços conectados, cada um com seu próprio botão em **Pode ser encontrado por**, exceto endereços compartilhados, como info@, que ficam desativados até você ativá-los.

As pessoas que você conhece aparecem como tarefas assim que você ativa a opção e também quando entram mais tarde. Para cada pessoa, você pode escolher **Amigo** e **Família** (**Conectar** para um colega), **Agora não** ou **Nunca sugerir** no menu ⋯. Depois que vocês se tornam amigos, essa pessoa deixa de aparecer nas sugestões. **Sair da Network** remove você dela.

As pessoas encontradas aparecem como **Tem uma Machine** na sua lista de Pessoas. A verificação usa os endereços nas suas mensagens e os que você adicionou ao perfil de alguém com **Editar**. Se alguém se cadastrou com outro endereço, adicione-o ao perfil dessa pessoa. Na página de alguém que foi encontrado, **Adicionar como amigo** envia o mesmo pedido que Conectar (**Adicionar como família** fica no menu ⋯).

Para quem não tem uma Machine, aparece **Convidar para a The Machine**. Essa opção abre o e-mail que a pessoa vai receber em **Enviar este e-mail?**, igual ao de qualquer tarefa, para você editar se quiser. Nada é enviado antes de você tocar em **Enviar agora**. Se fechar a janela, o convite fica como tarefa. Se não houver uma caixa de e-mail que possa enviar mensagens, use **Copiar** ou **Abrir no seu e-mail**.

Os números de telefone também contam: os números dos seus chats no WhatsApp com pessoas para quem você escreveu ou que conheceu, e os que você adicionou com **Editar**. Seu número do WhatsApp vinculado e os números em Sobre você podem ser encontrados, cada um com seu próprio botão em **Pode ser encontrado por**. Um número só encontra alguém se essa pessoa também tiver procurado você ou se vocês forem amigos. Assim, ninguém pode testar números para descobrir quem tem uma Machine.

## Agendamento com outras Machines

Quando alguém com uma Machine escreve “vamos nos encontrar na próxima semana”, sua Machine consulta os horários livres da Machine dessa pessoa e encontra um que funcione para vocês dois, dentro do seu horário de trabalho. Cada um recebe uma tarefa, como “Encontrar Alex Example”, com o horário abaixo. Toque em **Marcar**, **Outro horário** ou **Não precisa**. O convite só é enviado depois que vocês dois tocam em Marcar.

Somente a disponibilidade, livre ou ocupado, é compartilhada, protegida de ponta a ponta, por no máximo 14 dias e arredondada para intervalos de 15 minutos. Eventos privados contam como ocupados. Uma Machine só pode fazer essa consulta quando vocês já trocaram e-mails nos dois sentidos. Configure em **O que outras Machines podem perguntar à minha**: **Livre/ocupado para agendar** ou **Desativado**, além da duração da reunião, do intervalo e dos horários preferidos. Cada consulta aparece em Atividade, em Calendário.

Um horário só é considerado livre quando o calendário indica isso. Sua Machine não sugere horários se nenhum calendário estiver conectado, se não for possível ler o calendário por um dia ou se a data estiver a mais de 30 dias. Eventos de dia inteiro contam como ocupados quando estão marcados como Ocupado. Eventos marcados como Livre nunca contam como ocupados. Um evento de dia inteiro criado por uma tarefa fica como Livre, a menos que você esteja de folga ou tenha reservado esses dias. Nesse caso, ele aparece como “ocupado” antes de você adicionar o evento.

Se a outra pessoa não tiver uma Machine ou não responder, o rascunho do e-mail inclui um link para ela escolher um dos seus horários livres. A escolha dela vira uma tarefa com **Marcar**. Nada é agendado antes de você tocar nessa opção.

O link mostra apenas os horários livres, seguindo as mesmas regras, e não revela mais nada sobre você. Ele deixa de funcionar quando a reunião é agendada ou depois de 14 dias. No e-mail, ele aparece como “Escolher um horário”. No fim da página aparece “A Machine de Alex encontrou estes horários. Tenha a sua.”, com seu primeiro nome. Desative essa opção em **Rodapé nos links de agendamento**. Cada link e escolha aparece em Atividade.

## Uma Machine no seu próprio computador

Para entrar na Network usando uma Machine que você mesmo executa:

1. No painel da sua Machine, abra **Configurações** e toque em **Entrar na Network**.
2. Na página que abrir, entre na sua conta (ou crie uma) e confirme. Sua Machine reconhece a conexão automaticamente, sem precisar reiniciar.

Se a Network deixar de reconhecer uma Machine que você já pareou, abra **Fleet** e toque em **Parear novamente**. Entre na sua conta e confirme na página que abrir.

O método com código continua funcionando: toque em **Parear uma Machine auto-hospedada** na página da sua conta em app.themachine.computer. Depois, execute `assistant fleet-pair` com o código no seu computador e reinicie. O código só pode ser usado uma vez e expira em 15 minutos.

Você pode ter até 5 Machines por conta. Cada uma pode ser desconectada nessa página.

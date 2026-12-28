---
title: Amigos e a Network
area: fleet
summary: Adicione amigos pelo nome de usuário, encontre pessoas que você conhece e que têm uma Machine e pareie uma Machine no seu próprio computador.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, machine/fleet/meet.py, machine/app/meet.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 91652e76e1d13cf1
---
## Amigos

Adicione alguém usando o nome de usuário exato, na aba **Fleet**, em Amigos. Seus amigos podem perguntar quem conhece alguém, receber contexto sobre reuniões e apresentações por indicação, além de ver quando você está ocupado (só os horários, nunca o motivo). Os dias que não aparecem no calendário são mostrados como desconhecidos, nunca como livres. Remova ou bloqueie um amigo quando quiser.

## Encontre pessoas que você conhece

Em **Fleet**, na seção **Network**:

- “Verificar quais dos meus contatos têm uma Machine” sugere pessoas que você conhece.
- “Permitir que pessoas com meu e-mail me encontrem” permite que elas encontrem você.

As duas opções vêm ativadas por padrão e ficam desativadas no nível de segurança Cuidadoso. Você pode desativar qualquer uma quando quiser, e sua escolha será mantida. As pessoas podem encontrar você pelo e-mail usado para entrar (sempre ativado) e pelos endereços conectados, cada um com sua própria opção em **Pode ser encontrado por**, exceto endereços compartilhados, como info@, que ficam desativados até você ativá-los.

As pessoas que você conhece aparecem como uma tarefa assim que você ativa essa opção e também quando entram depois. Cada pessoa vem com **Amigo** e **Família** (**Conectar** para um colega), **Agora não** e **Nunca sugerir** no menu ⋯. Quando vocês se tornam amigos, a pessoa deixa de ser sugerida. **Sair da Network** remove você dela.

As pessoas encontradas aparecem com o status **Tem uma Machine** na sua lista de Pessoas. A busca verifica os endereços das suas mensagens e os que você adicionou ao perfil de alguém com **Editar**. Se alguém se cadastrou com outro endereço, adicione-o ao perfil dessa pessoa. Na página de alguém encontrado, **Adicionar como amigo** envia o mesmo pedido que Conectar (**Adicionar como família** fica no menu ⋯).

Para alguém sem uma Machine, aparece **Convidar para a The Machine**. Essa opção abre o e-mail que a pessoa vai receber em **Enviar este e-mail?**, igual ao de qualquer tarefa, para você editar se quiser. Nada é enviado antes de **Enviar agora**. Se fechar, o convite fica aguardando como uma tarefa. Se você não tiver uma caixa de e-mail que possa enviar mensagens, use **Copiar** ou **Abrir no seu e-mail**.

Os números de telefone também contam: os números dos seus chats do WhatsApp com pessoas para quem você escreveu ou com quem se reuniu, e os que você adicionou com **Editar**. Seu número conectado do WhatsApp e os números em Sobre você tornam você encontrável, cada um com sua própria opção em **Pode ser encontrado por**. Um número só encontra alguém se essa pessoa também tiver procurado você ou se vocês forem amigos. Assim, ninguém pode testar números para descobrir quem tem uma Machine.

## Agendamento com outras Machines

Quando alguém com uma Machine escreve “vamos nos encontrar na semana que vem”, sua Machine pede à Machine dessa pessoa os horários livres e encontra um que funcione para vocês dois, dentro do seu horário de trabalho. Cada um recebe uma tarefa, como “Encontrar Alex Example”, com o horário logo abaixo. Toque em **Marcar**, **Outro horário** ou **Não precisa**. O convite só é enviado quando vocês dois tocam em Marcar.

Só o status livre ou ocupado é compartilhado, com criptografia de ponta a ponta, por no máximo 14 dias e em intervalos de 15 minutos. Eventos privados contam como ocupados. Uma Machine só pode fazer a consulta quando vocês já trocaram e-mails. Configure em **O que outras Machines podem perguntar à minha**: **Livre/ocupado para agendar** ou **Desativado**, além da duração da reunião, do intervalo entre reuniões e dos horários de preferência. Cada consulta aparece em Atividade, em Calendário.

Um horário só conta como livre quando o calendário indica que está livre. Sua Machine não sugere horários se nenhum calendário estiver conectado, se não tiver sido possível ler o calendário durante um dia ou para mais de 30 dias no futuro. Eventos de dia inteiro contam como ocupados quando estão marcados como Ocupado, e eventos marcados como Livre nunca contam. Um evento de dia inteiro criado por uma tarefa fica como Livre, a menos que você esteja fora ou já tenha reservado esses dias. Nesse caso, aparece como “ocupado” antes de você adicionar o evento.

Se a outra pessoa não tiver uma Machine ou não responder, o rascunho do e-mail inclui um link para ela escolher um dos seus horários livres. A escolha dela vira uma tarefa com **Marcar**. Nada fica agendado antes de você tocar nessa opção.

Uma conexão com o Google que [só lê seu calendário](google-calendar.md#what-it-can-do) não permite agendar. Nesse caso, sua Machine não consulta a da outra pessoa: o rascunho do seu e-mail inclui esse link. Ao tocar em **Marcar** no horário escolhido pela pessoa, você recebe um e-mail com o horário para conferir e enviar.

O link mostra apenas os horários livres, seguindo as mesmas regras, e nenhuma outra informação sobre você. Ele deixa de funcionar quando a reunião é agendada ou depois de 14 dias. No e-mail, o link aparece como “Escolher um horário”. No fim da página, aparece “A Machine de Alex encontrou estes horários. Tenha a sua.”, com seu primeiro nome. Desative essa opção com **Rodapé nos links de agendamento**. Cada link e escolha aparece em Atividade.

## Uma Machine no seu próprio computador

Para entrar na Network usando uma Machine que você mesmo executa:

1. No painel da sua Machine, abra **Configurações** e toque em **Entrar na Network**.
2. Na página que abrir, entre na sua conta (ou crie uma) e confirme. Sua Machine reconhece a mudança automaticamente, sem precisar reiniciar.

Se a Network deixar de reconhecer uma Machine que você já pareou, abra **Fleet** e toque em **Parear novamente**. Entre na sua conta e confirme na página que abrir.

O método com código continua funcionando: toque em **Parear uma Machine hospedada por você** na página da sua conta em app.themachine.computer. Depois, execute `assistant fleet-pair` com o código no seu computador e reinicie. O código só pode ser usado uma vez e expira em 15 minutos.

Você pode ter até 5 Machines por conta. Cada uma pode ser desconectada nessa página.

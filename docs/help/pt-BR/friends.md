---
title: Amigos e a Network
area: fleet
summary: Adicione amigos pelo nome de usuário, encontre pessoas conhecidas que têm uma Machine e pareie uma Machine no seu próprio computador.
covers: friends
code: machine/fleet/friends.py, machine/fleet/network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: d4161294fb86b9e7
---
## Amigos

Adicione alguém pelo nome de usuário exato na aba **Fleet**, em Amigos. Amigos podem perguntar quem conhece alguém, receber contexto sobre reuniões e apresentações, e ver quando você está ocupado (só os horários, nunca o que está na agenda). Os dias que não aparecem no calendário são mostrados como desconhecidos, nunca como livres. Remova ou bloqueie um amigo quando quiser.

## Encontre pessoas que você conhece

Em **Fleet**, na **Network**:

- “Verificar quais dos meus contatos têm uma Machine” sugere pessoas que você conhece.
- “Permitir que pessoas com meu e-mail me encontrem” permite que elas encontrem você.

As duas opções vêm ativadas por padrão e ficam desativadas no nível de segurança Cuidadoso. Desative qualquer uma quando quiser. Sua escolha será mantida. As pessoas podem encontrar você pelo e-mail de login (sempre ativado) e pelos endereços conectados, cada um com seu próprio controle em **Pode ser encontrado por**, exceto endereços compartilhados, como info@, que ficam desativados até você ativá-los.

As pessoas que você conhece aparecem como uma tarefa assim que você ativa a opção e também quando elas entram na Network depois. Para cada pessoa, aparecem as opções **Amigo** e **Família** (**Conectar** para um colega), **Agora não** e **Nunca sugerir** no menu ⋯. Quando vocês se tornam amigos, a pessoa deixa de ser sugerida. **Sair da Network** remove você dela.

As pessoas encontradas aparecem como **Tem uma Machine** na sua lista de Pessoas. A busca verifica os endereços nas suas mensagens e os que você adicionou ao perfil de alguém com **Editar**. Se alguém se cadastrou com outro endereço, adicione-o ao perfil dessa pessoa. Na página de alguém encontrado, **Adicionar como amigo** envia a mesma solicitação que Conectar (**Adicionar como família** fica no menu ⋯).

Para alguém sem uma Machine, aparece **Convidar para a The Machine**. Essa opção abre o e-mail que a pessoa receberá em **Enviar este e-mail?**, igual ao de qualquer tarefa, e você pode editá-lo se quiser. Nada é enviado antes de você tocar em **Enviar agora**. Feche a janela e o convite ficará como uma tarefa. Se não houver uma caixa de e-mail que possa enviar mensagens, use **Copiar** ou **Abrir no seu e-mail**.

Os números de telefone também contam: os números dos seus chats no WhatsApp com pessoas para quem você escreveu ou que conheceu, e os que você adicionou com **Editar**. Seu número do WhatsApp conectado e os números em Sobre você permitem que as pessoas encontrem você. Cada um tem seu próprio controle em **Pode ser encontrado por**. Um número só encontra alguém se essa pessoa também tiver procurado você ou se vocês forem amigos. Assim, ninguém pode testar números para descobrir quem tem uma Machine.

## Agendamento com outras Machines

Quando alguém com uma Machine escreve “vamos nos encontrar na semana que vem”, sua Machine pergunta à Machine da outra pessoa quais horários estão livres e encontra um que funcione para vocês dois, dentro do seu horário de trabalho. Cada um recebe uma tarefa, como “Encontrar Alex Example”, com o horário logo abaixo. Toque em **Marcar**, **Outro horário** ou **Não precisa**. O convite só é enviado depois que vocês dois tocarem em Marcar.

Só os horários livres ou ocupados são compartilhados, com criptografia de ponta a ponta, por no máximo 14 dias e arredondados para intervalos de 15 minutos. Eventos privados contam como ocupados. Uma Machine só pode perguntar quando vocês já trocaram e-mails nos dois sentidos. Configure em **O que outras Machines podem perguntar à minha**: **Livre/ocupado para agendar** ou **Desativado**, além da duração da reunião, do intervalo entre reuniões e dos horários preferidos. Cada solicitação aparece em Atividade, em Calendário.

Um horário só conta como livre quando o calendário indica isso. Sua Machine não sugere horários se nenhum calendário estiver conectado, se não conseguir ler o calendário por um dia ou se a data for daqui a mais de 30 dias. Eventos de dia inteiro contam como ocupados quando estão marcados como Ocupado, e eventos marcados como Livre nunca contam como ocupados. Um evento de dia inteiro criado por uma tarefa fica como Livre, a menos que você esteja ausente ou tenha bloqueado esses dias. Nesse caso, ele aparece como “ocupado” antes de você adicioná-lo.

Se a outra pessoa não tiver uma Machine ou não responder, o rascunho do e-mail incluirá um link para ela escolher um dos seus horários livres. A escolha vira uma tarefa com **Marcar**. Nada fica agendado antes de você tocar nessa opção.

O link mostra apenas os horários livres, seguindo as mesmas regras, e nenhuma outra informação sobre você. Ele deixa de funcionar assim que a reunião é agendada ou após 14 dias. No e-mail, ele aparece como “Escolher um horário”. No final da página, aparece “A Machine de Alex encontrou estes horários. Tenha a sua.”, com seu primeiro nome. Desative essa opção em **Rodapé nos links de agendamento**. Cada link e escolha aparece em Atividade.

## Uma Machine no seu próprio computador

Para entrar na Network usando uma Machine que você mesmo executa:

1. No painel da sua Machine, abra **Configurações** e pressione **Entrar na Network**.
2. Na página que abrir, entre na sua conta (ou crie uma) e confirme. Sua Machine detecta a conexão automaticamente, sem precisar reiniciar.

Se a Network deixar de reconhecer uma Machine que você já pareou, abra **Fleet** e pressione **Parear novamente**. Entre na sua conta e confirme na página que abrir.

O método com código continua funcionando: pressione **Parear uma Machine hospedada por você** na página da sua conta em app.themachine.computer, depois execute `assistant fleet-pair` com o código no seu computador e reinicie. O código só pode ser usado uma vez e expira em 15 minutos.

Você pode ter até 5 Machines por conta. Cada uma pode ser desconectada nessa página.

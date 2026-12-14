---
title: Amigos e a Network
area: fleet
summary: Adicione amigos pelo nome de usuário, encontre pessoas que você conhece e que têm uma Machine e pareie uma Machine no seu próprio computador.
covers: friends
code: friends.py, network.py, meet.py, meet_app.py, dashboard.html
site: Pair a self-hosted Machine
order: 5
translated: 3bc4e8662c75de25
---
## Amigos

Adicione alguém pelo nome de usuário exato, na aba **Fleet**, em Amigos. Seus amigos podem perguntar quem conhece alguém, receber contexto sobre reuniões e apresentações feitas por pessoas conhecidas e ver quando você está ocupado (apenas os horários, nunca o que você está fazendo). Os dias que não aparecem no calendário são considerados desconhecidos, nunca livres. Remova ou bloqueie um amigo quando quiser.

## Encontre pessoas que você conhece

Em **Fleet**, na seção **Network**:

- "Ver quais dos meus contatos têm uma Machine" sugere pessoas que você conhece.
- "Permitir que pessoas com meu e-mail me encontrem" permite que elas encontrem você.

As duas opções vêm ativadas por padrão e desativadas no nível de segurança Cauteloso. Desative qualquer uma quando quiser. Sua escolha fica salva. As pessoas podem encontrar você pelo e-mail usado para entrar (sempre ativado) e pelos endereços conectados, cada um com sua própria opção em **Pode ser encontrado por**, exceto endereços compartilhados, como info@, que ficam desativados até você ativá-los.

As pessoas que você conhece aparecem como uma tarefa assim que você ativa essa opção e também quando entram na Network depois. Para cada pessoa, você pode escolher **Amigo** ou **Família** (**Conectar** para um colega), **Agora não** ou **Nunca sugerir** no menu ⋯. Depois que vocês se tornam amigos, essa pessoa deixa de ser sugerida. **Sair da Network** remove você da Network.

As pessoas encontradas aparecem com o status **Tem uma Machine** na sua lista de Pessoas. A busca verifica os endereços nas suas mensagens e os que você adicionou a uma pessoa com **Editar**. Se alguém se cadastrou com outro endereço, adicione-o à pessoa. Na página de alguém encontrado, **Adicionar como amigo** envia o mesmo pedido que **Conectar** (**Adicionar como família** fica no menu ⋯).

Para alguém que não tem uma Machine, aparece a opção **Convidar para a The Machine**. Ela abre o e-mail que a pessoa vai receber em **Enviar este e-mail?**, igual ao de qualquer tarefa, para você editar se quiser. Nada é enviado antes de você selecionar **Enviar agora**. Se fechar, o convite fica aguardando como tarefa. Se não houver uma caixa de e-mail de onde enviar, use **Copiar** ou **Abrir no seu e-mail**.

Os números de telefone também contam: os números dos seus chats do WhatsApp com pessoas para quem você escreveu ou que conheceu, além dos que você adicionou com **Editar**. Seu número do WhatsApp conectado e os números em Sobre você permitem que as pessoas encontrem você, cada um com sua própria opção em **Pode ser encontrado por**. Um número só encontra alguém quando essa pessoa também procurou você ou quando vocês são amigos. Assim, ninguém pode testar números para descobrir quem tem uma Machine.

## Agendamento com outras Machines

Quando alguém com uma Machine escreve "vamos nos encontrar na semana que vem", sua Machine pergunta à Machine da outra pessoa quais horários estão livres e encontra um que funcione para vocês duas, dentro do seu horário de trabalho. Cada uma recebe uma tarefa, como "Encontrar Alex Example", com o horário logo abaixo. Toque em **Marcar**, **Outro horário** ou **Não precisa**. O convite só é enviado depois que vocês duas tocarem em Marcar.

Só o status livre ou ocupado é compartilhado, com criptografia de ponta a ponta, por no máximo 14 dias e em intervalos de 15 minutos. Eventos privados contam como ocupados. Uma Machine só pode perguntar quando vocês já trocaram e-mails. Defina essa opção em **O que outras Machines podem perguntar à minha**: **Livre/ocupado para agendar** ou **Desativado**, junto com a duração da reunião, o intervalo entre reuniões e seus horários preferidos. Cada pedido aparece em Atividade, na seção Calendário.

Um horário só é considerado livre quando o calendário indica isso. Sua Machine não sugere horários se nenhum calendário estiver conectado, se não tiver sido possível ler o calendário por um dia ou se o horário for daqui a mais de 30 dias. Eventos de dia inteiro contam como ocupados quando estão marcados como Ocupado. Eventos marcados como Livre nunca contam como ocupados. Um evento de dia inteiro criado por uma tarefa fica como Livre, a menos que você esteja fora ou tenha reservado esses dias. Nesse caso, ele aparece como "ocupado" antes de você adicionar o evento.

Se a outra pessoa não tiver uma Machine ou não responder, o rascunho do e-mail inclui um link para ela escolher um dos seus horários livres. A escolha vira uma tarefa com **Marcar**. Nada é agendado antes de você tocar nessa opção.

O link mostra apenas os horários livres, seguindo as mesmas regras, e nenhuma outra informação sobre você. Ele deixa de funcionar depois que a reunião é marcada ou após 14 dias. No e-mail, aparece como "Escolha um horário". No rodapé da página, aparece "A Machine de Alex encontrou estes horários. Conheça a sua.", com seu primeiro nome. Desative essa opção em **Rodapé nos links de agendamento**. Cada link e escolha aparece em Atividade.

## Uma Machine no seu próprio computador

Para entrar na Network usando uma Machine que você mesmo executa:

1. No painel da sua Machine, abra **Configurações** e selecione **Entrar na Network**.
2. Na página que abrir, entre na sua conta (ou crie uma) e confirme. Sua Machine se conecta automaticamente, sem precisar reiniciar.

Se a Network deixar de reconhecer uma Machine que você já pareou, abra **Fleet** e selecione **Parear novamente**. Entre na sua conta e confirme na página que abrir.

O método com código continua funcionando: selecione **Parear uma Machine auto-hospedada** na página da sua conta em app.themachine.computer, execute `assistant fleet-pair` com o código no seu computador e reinicie. O código pode ser usado uma vez e expira em 15 minutos.

Você pode ter até 5 Machines por conta. É possível desconectar cada uma nessa página.

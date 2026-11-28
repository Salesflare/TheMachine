---
title: Níveis de segurança
area: security
summary: Um único controle, Padrão ou Cuidadoso, define suas configurações de segurança e privacidade. O admin de um Fleet de Trabalho escolhe uma opção para o Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: 9e607c8503623763
---
## Dois níveis

Acesse **Configurações** e depois **Segurança**.

- **Padrão**: as configurações padrão de hoje. Nada muda.
- **Cuidadoso**: mais restrito, para quando você quer menos coisas no celular e menos dados armazenados.

Um nível é só um ponto de partida. Depois, mude qualquer configuração e o nível passará a ser **Personalizada**. Escolha um nível novamente para redefinir as configurações.

## O que Cuidadoso muda para você

- **Texto nas notificações** desativado: a notificação diz "Nova tarefa" ou "Pronto", não mostra o conteúdo da tarefa.
- **Oferecer para salvar logins** desativado. Os logins salvos dos sites em que você entrou continuam salvos até você tocar em **Esquecer todos os logins salvos**.
- **Buscar contatos de trabalho**, **Oferecer para compartilhar aprendizados** e **Compartilhar o que se pergunta à ajuda** desativados.
- **Verificar quais dos meus contatos têm uma Machine** e **Deixar quem tem meu e-mail me encontrar** desativados.
- **Mantenha os detalhes de Fazer** desativado: eles ficam salvos por 30 dias, em vez de até você excluir.
- **O que outras Machines podem perguntar à minha** definido como **Desativado**: sem agendamentos com outras Machines. Veja [Amigos e a Network](friends.md#scheduling-with-other-machines).
- Na Família, a sua Machine pergunta antes de compartilhar seus horários livres e ocupados. Com Amigos, o contexto da reunião não é compartilhado.

## Nível de um Fleet de Trabalho

O proprietário ou um admin do Fleet escolhe o nível nas configurações do Fleet: em **Configurações** › **Conta**, toque em **Fleet**. Todas as pessoas do Fleet veem essa opção. Quando o nível é Cuidadoso:

- As respostas aos colegas de equipe aguardam sua aprovação, não incluem nomes e são só sobre pessoas das suas contas de trabalho.
- As apresentações e os repasses também aguardam sua aprovação.
- O Graph da equipe compartilha e-mails de clientes sem os anexos.
- As notificações de tarefas de trabalho não mostram o texto.
- Os contatos de trabalho não são pesquisados.
- Sua Machine não verifica seus contatos na Network nem deixa que encontrem você pelo e-mail, a menos que você tenha ativado essa opção.
- Todas as pessoas precisam entrar novamente a cada 7 dias.
- Um link de convite só funciona para o e-mail ao qual foi enviado.

As pessoas podem escolher configurações mais restritas que as do Fleet, mas não menos restritas. As escolhas individuais são mantidas e voltam a valer se o Fleet retornar a Padrão.

## Igual nos dois níveis

Nada é enviado sem sua aprovação: você vê cada rascunho e toca em Enviar. **Fazer** e os agentes de programação funcionam da mesma forma. Para entrar, sempre é necessário um código de autenticador ou uma chave de acesso.

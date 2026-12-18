---
title: Níveis de segurança
area: security
summary: Uma opção, Padrão ou Cuidadoso, define suas configurações de segurança e privacidade. O admin de um Fleet de Trabalho escolhe uma opção para o Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: df722642c7fc2ef1
---
## Dois níveis

Acesse **Configurações** e depois **Segurança**.

- **Padrão**: as configurações padrão de hoje. Nada muda.
- **Cuidadoso**: mais restrito, para quando você quer menos informações no celular e menos compartilhamento.

Um nível é um ponto de partida. Depois, você pode mudar qualquer configuração, e o nível passa a ser **Personalizada**. Escolha um nível novamente para redefinir as configurações.

## O que o modo Cuidadoso muda para você

- **Texto nas notificações** desativado: a notificação diz “Nova tarefa” ou “Pronto”, sem mostrar o conteúdo da tarefa.
- **Oferecer para salvar logins** desativado. Os sites em que você entrou e salvou o login continuam salvos até você tocar em **Esquecer todos os logins salvos**.
- **Buscar contatos de trabalho**, **Oferecer para compartilhar aprendizados** e **Compartilhar o que se pergunta à ajuda** desativados.
- **Verificar quais dos meus contatos têm uma Machine** e **Deixar quem tem meu e-mail me encontrar** desativados.
- **O que outras Machines podem perguntar à minha** definido como **Desativado**: não há agendamento com outras Machines. Veja [Amigos e a Network](friends.md#scheduling-with-other-machines).
- Em uma Família, a consulta de horários livres e ocupados pede sua autorização primeiro. Com Amigos, o contexto da reunião é recusado.

O modo Cuidadoso mantém seu histórico como o Padrão: o registro do trabalho feito pela sua Machine fica salvo até você excluir o que está relacionado a ele, protegido no disco da mesma forma.

## Nível de um Fleet de Trabalho

O proprietário do Fleet ou um admin escolhe o nível nas configurações do Fleet: acesse **Configurações** › **Conta** e toque em **Fleet**. Todos no Fleet veem essa configuração. Quando o nível é Cuidadoso:

- As respostas aos colegas de equipe aguardam sua autorização, sem nomes, e só sobre pessoas das suas contas de trabalho.
- Apresentações e repasses também aguardam sua autorização.
- O Graph da equipe compartilha e-mails de clientes sem os anexos.
- As notificações de tarefas de trabalho não mostram o texto.
- Os contatos de trabalho não são consultados.
- Sua Machine não verifica seus contatos na Network nem permite que outras pessoas encontrem você pelo e-mail, a menos que você tenha ativado essa opção.
- Todos precisam entrar novamente a cada 7 dias.
- Um link de convite só funciona para o e-mail ao qual foi enviado.

Os membros podem escolher configurações mais restritas que as do Fleet, mas não menos restritas. As escolhas pessoais são mantidas e voltam a valer se o Fleet retornar ao Padrão.

## Igual nos dois níveis

Nada é enviado sem sua aprovação. Fazer e os agentes de programação funcionam da mesma forma. Para entrar, sempre é necessário um código do autenticador ou uma chave de acesso.

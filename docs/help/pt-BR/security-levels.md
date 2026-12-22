---
title: Níveis de segurança
area: security
summary: Uma opção, Padrão ou Cuidadoso, define suas configurações de segurança e privacidade. O admin de um Fleet de Trabalho escolhe uma para o Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: 6010c104c76304f6
---
## Dois níveis

Abra **Configurações** e toque em **Segurança**.

- **Padrão**: as configurações padrão de hoje. Nada muda.
- **Cuidadoso**: mais restrito, para quando você quer menos informações no celular e menos compartilhamento.

Um nível é só um ponto de partida. Se você mudar alguma configuração depois, o nível passa a ser **Personalizada**. Escolha um nível novamente para redefinir as configurações.

## O que Cuidadoso muda para você

- **Texto nas notificações** desativado: a notificação diz “Nova tarefa” ou “Para revisar”, sem mostrar o conteúdo da tarefa.
- **Oferecer para salvar logins** desativado. Os sites em que você entrou e salvou o login continuam salvos até você tocar em **Esquecer todos os logins salvos**.
- **Buscar contatos de trabalho**, **Oferecer para compartilhar aprendizados** e **Compartilhar o que se pergunta à ajuda** desativados.
- **Verificar quais dos meus contatos têm uma Machine** e **Deixar quem tem meu e-mail me encontrar** desativados.
- **O que outras Machines podem perguntar à minha** definido como **Desativado**: não há agendamento com outras Machines. Veja [Amigos e a Network](friends.md#scheduling-with-other-machines).
- Em uma Família, os horários em que você está livre ou ocupado só são compartilhados depois que você autoriza. Com amigos, o contexto da reunião é recusado.

Cuidadoso mantém seu histórico da mesma forma que Padrão: o registro de como sua Machine realizou o trabalho fica salvo até você excluir o item relacionado, protegido no disco da mesma forma.

## Nível de um Fleet de Trabalho

O dono do Fleet ou um admin escolhe essa opção nas configurações do Fleet: em **Configurações** › **Conta**, toque em **Fleet**. Todo mundo no Fleet vê essa opção. Quando ela está em Cuidadoso:

- As respostas aos colegas aguardam sua aprovação, sem nomes, e são **Só sobre** pessoas das suas contas de trabalho.
- Apresentações e repasses também aguardam sua aprovação.
- O Graph da equipe compartilha os e-mails dos clientes sem os anexos.
- As notificações de tarefas de trabalho não mostram o texto.
- Os contatos de trabalho não são buscados.
- Sua Machine não verifica seus contatos na Network nem permite que encontrem você pelo e-mail, a menos que você tenha ativado isso por conta própria.
- Todo mundo precisa fazer login novamente a cada 7 dias.
- Um link de convite só funciona para o e-mail para o qual foi enviado.

Os membros podem escolher configurações mais restritas que as do Fleet, mas não menos restritas. As escolhas de cada um são mantidas e voltam a valer se o Fleet voltar para Padrão.

## Igual nos dois níveis

Nada é enviado sem sua aprovação. Fazer e os agentes de programação funcionam da mesma forma. Para fazer login, sempre é necessário usar um código de autenticação ou uma chave de acesso.

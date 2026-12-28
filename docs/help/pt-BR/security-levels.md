---
title: Níveis de segurança
area: security
summary: Um único seletor, Padrão ou Cuidadoso, define suas configurações de segurança e privacidade. O administrador de um Fleet de Trabalho escolhe uma opção para o Fleet.
covers: settings:security
code: machine/security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: a5ed90dccee60108
---
## Dois níveis

Abra **Configurações** e toque em **Segurança**.

- **Padrão**: as configurações padrão de hoje. Nada muda.
- **Cuidadoso**: mais restrito, para quando você quer menos informações no celular e menos compartilhamento.

Um nível é um ponto de partida. Se você alterar alguma configuração depois, o nível passa a mostrar **Personalizada**. Escolha um nível novamente para redefinir as configurações. O nível Padrão nunca volta a ativar o compartilhamento de aprendizados ou assuntos da ajuda com a equipe da The Machine. Só você pode fazer isso, em **Ajudar a melhorar a The Machine**.

## O que o modo Cuidadoso muda para você

- **Texto nas notificações** desativado: a notificação diz “Nova tarefa” ou “Pronta”, sem mostrar o conteúdo da tarefa.
- **Oferecer para salvar logins** desativado. Os logins de sites que você salvou continuam salvos até você tocar em **Esquecer todos os logins salvos**.
- **Buscar contatos de trabalho** desativado, e nenhum aprendizado ou assunto da ajuda é compartilhado com a equipe da The Machine.
- **Verificar quais dos meus contatos têm uma Machine** e **Deixar quem tem meu e-mail me encontrar** desativados.
- **O que outras Machines podem perguntar à minha** definido como **Desativado**: não há agendamentos com outras Machines. Veja [Amigos e a Network](friends.md#scheduling-with-other-machines).
- Em uma Família, os horários livres e ocupados só são compartilhados depois que você autoriza. Com Amigos, o contexto da reunião é recusado.

O modo Cuidadoso mantém seu histórico da mesma forma que o Padrão: o registro de como sua Machine fez o trabalho fica salvo até você excluir o que ele se refere, com a mesma proteção no disco.

## Nível de um Fleet de Trabalho

O proprietário ou um administrador do Fleet escolhe o nível nas configurações do Fleet: em **Configurações** › **Conta**, toque em **Fleet**. Todas as pessoas no Fleet podem ver o nível. Quando está no modo Cuidadoso:

- As respostas para colegas de equipe aguardam sua aprovação, não incluem nomes e se limitam a pessoas das suas contas de trabalho.
- As apresentações e os repasses também aguardam sua aprovação.
- O Graph da equipe compartilha e-mails de clientes sem os anexos.
- As notificações de tarefas de trabalho não mostram o texto.
- Os contatos de trabalho não são pesquisados.
- Sua Machine não verifica seus contatos na Network nem permite que encontrem você pelo e-mail, a menos que você tenha ativado essa opção.
- Todas as pessoas precisam fazer login novamente a cada 7 dias.
- Um link de convite só funciona com o e-mail para o qual foi enviado.

As pessoas podem escolher configurações mais restritas que as do Fleet, mas não menos restritas. As escolhas individuais são mantidas e voltam a valer se o Fleet retornar ao modo Padrão.

## Igual nos dois níveis

Nada é enviado sem sua aprovação. **Fazer** e os agentes de programação funcionam da mesma forma. O login sempre exige um código do autenticador ou uma chave de acesso.

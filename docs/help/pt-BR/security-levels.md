---
title: Níveis de segurança
area: security
summary: Uma opção, Padrão ou Cuidadoso, define suas configurações de segurança e privacidade. O admin de um Fleet de Trabalho escolhe uma opção para o Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: 6b5ff7d5803b6c7b
---
## Dois níveis

Acesse **Configurações** e toque em **Segurança**.

- **Padrão**: as configurações padrão de hoje. Nada muda.
- **Cuidadoso**: mais restritivo, para quando você quer menos informações no celular e menos compartilhamento.

Um nível é um ponto de partida. Se você mudar qualquer configuração depois, o nível será **Personalizada**. Escolha um nível novamente para redefinir as configurações.

## O que o modo Cuidadoso muda para você

- **Texto nas notificações** desativado: uma notificação diz "Nova tarefa" ou "Pronto", sem mostrar o conteúdo da tarefa.
- **Oferecer para salvar logins** desativado. Os sites em que você iniciou sessão e salvou o login continuam salvos até você tocar em **Esquecer todos os logins salvos**.
- **Buscar contatos de trabalho**, **Oferecer para compartilhar aprendizados** e **Compartilhar o que se pergunta à ajuda** desativados.
- **Verificar quais dos meus contatos têm uma Machine** e **Deixar quem tem meu e-mail me encontrar** desativados.
- **O que outras Machines podem perguntar à minha** definido como **Desativado**: não há agendamentos com outras Machines. Veja [Amigos e a Network](friends.md#scheduling-with-other-machines).
- Em uma Família, você precisa aprovar os horários disponíveis e ocupados. Com Amigos, o contexto da reunião é recusado.

No modo Cuidadoso, seu histórico é mantido como no modo Padrão: o registro do trabalho feito pela sua Machine fica salvo até você excluir o que ele se refere, protegido no disco da mesma forma.

## Nível de um Fleet de Trabalho

O proprietário do Fleet ou um admin escolhe o nível nas configurações do Fleet: acesse **Configurações** › **Conta** e toque em **Fleet**. Todo mundo no Fleet vê o nível. Quando o modo Cuidadoso está ativado:

- As respostas para colegas de equipe aguardam sua aprovação, sem nomes e só sobre pessoas das suas contas de trabalho.
- As apresentações e os repasses também aguardam sua aprovação.
- O Graph da equipe compartilha e-mails de clientes sem os anexos.
- As notificações de tarefas de trabalho não mostram o texto.
- Os contatos de trabalho não são buscados.
- Sua Machine não verifica seus contatos na Network nem permite que encontrem você pelo e-mail, a menos que você tenha ativado essa opção.
- Todo mundo precisa iniciar sessão novamente a cada 7 dias.
- Um link de convite só funciona com o endereço de e-mail para o qual foi enviado.

As pessoas podem escolher configurações mais restritivas que as do Fleet, mas não menos restritivas. As escolhas individuais são mantidas e voltam a valer se o Fleet retornar ao modo Padrão.

## O que não muda

Nada é enviado sem sua aprovação: você vê cada rascunho e toca em **Enviar**. **Fazer** e os agentes de programação funcionam da mesma forma. Para iniciar sessão, sempre é necessário um código de autenticador ou uma chave de acesso.

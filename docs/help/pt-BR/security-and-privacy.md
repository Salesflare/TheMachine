---
title: Segurança e privacidade
area: security
summary: Sua própria Machine, e-mails armazenados com criptografia e nada enviado sem sua autorização. O resumo, com links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 62cc22a181888392
---
## Em resumo

- Sua própria Machine: se hospedada, ela roda na nuvem da UE, só para você, nunca é compartilhada. Ou você pode rodá-la no seu próprio computador.
- Não lemos seus e-mails: as mensagens são armazenadas com criptografia, e nossas ferramentas de suporte não conseguem abri-las.
- Nada é enviado sem sua autorização: ela lê e cria rascunhos, e você decide o que é enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não treinamos modelos de IA. Seu provedor trabalha na sua conta e segue os termos dele. Se você escolher a IA incluída, ela roda no Microsoft Azure OpenAI,. As solicitações também podem ser processadas fora da UE.
- Aprendizados para a equipe, a menos que você desative o compartilhamento: de vez em quando, algumas dicas gerais, nada pessoal, são verificadas antes de serem enviadas. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você desative o envio: quando algo dá errado, eles informam o tipo de erro e onde ele ocorreu no código. Nunca incluem suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Contagens de uso em uma Machine hospedada: contagens diárias do que você fez, como tarefas abertas ou e-mails enviados, nunca o conteúdo; a hora em que você usou The Machine pela última vez e concluiu uma tarefa pela última vez; e a velocidade de abertura do painel, apenas os tempos de carregamento, no celular ou computador, no app ou no navegador.
- Leve seus dados com você ou exclua tudo: exporte tudo em **Configurações** › **Geral** ou exclua sua Machine e os backups dela com um botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso fica registrado: todas as vezes que alguém da nossa equipe lê o relatório ou os registros da sua Machine hospedada. Donos do Fleet e administradores veem isso em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. O backup é criptografado na sua Machine antes de sair dela e armazenado no Microsoft Azure, na Holanda (UE). São mantidos os 7 backups diários, 4 semanais e 3 mensais mais recentes, ou seja, cerca de 3 meses. Eles são excluídos quando sua Machine é excluída.

Conseguimos abri-los? Sim, para restaurar uma Machine com falha: mantemos a chave separada dos backups. As mensagens em um backup são criptografadas mais uma vez, com uma segunda chave que também mantemos, guardada em segurança e nunca incluída no backup.

Para ter também sua própria chave, use **Criar chave de recuperação** em **Backup**, em **Configurações** › **Geral** › **Exportar**. Ela é criada na sua Machine e exibida uma única vez, então nunca a vemos. A partir daquela noite, ela permite abrir seu backup e as mensagens sem nossa ajuda.

Ao restaurar uma Machine hospedada, também são mantidas as exclusões e desativações feitas depois do backup. Sua Machine mantém um breve registro dessas alterações, sem o conteúdo, junto aos backups. A restauração aplica esse registro antes de iniciar sua Machine.

Esse registro não cobre os últimos 30 minutos antes de um servidor ser perdido, uma restauração restrita, escolhida pelo suporte quando não é possível usar o registro por completo, nem as conexões removidas depois de uma troca de chave.

Backups são uma rede de segurança, então mantenha sua própria cópia do que não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Transferir para outro computador](moving.md).

No seu próprio computador, ative **Backup** em **Configurações** › **Geral** › **Exportar**. Todas as noites, uma cópia criptografada é enviada para outro disco ou servidor que você escolher. Nós não ficamos com uma cópia. Uma chave de recuperação será exibida uma única vez: imprima-a ou salve-a fora deste computador. Sem ela, não é possível abrir o backup.

Se uma tentativa noturna falhar, por exemplo, porque o disco está desconectado, ela será repetida algumas horas depois. Depois de três dias sem backup, você receberá uma tarefa chamada **Seu backup precisa de atenção**, com o motivo.

As novas chaves de recuperação têm 14 grupos de quatro caracteres. As chaves existentes, com nove grupos, continuam funcionando.

Uma restauração nunca recupera algo que você excluiu ou desativou depois do backup. Se não for possível saber o que mudou desde o backup, ela para, informa o motivo e não altera nada. Se falhar ou for interrompida no meio, desfaz tudo o que já aplicou. Depois de uma falha ou queda de energia, a restauração informa o que houve: mova a pasta de dados para outro lugar e tente restaurar novamente.

Para restaurar mesmo assim, adicione `--restricted`. O que ainda for possível confirmar será aplicado, mas alguns itens excluídos desde então podem voltar. Por isso, as IAs conectadas ficam desativadas, os follow-ups e aprendizados ficam aguardando você, e a opção **Sempre** de um Fleet pergunta antes de agir (informações breves vão para **Nunca**).

O compartilhamento do que é seu também fica desativado: o compartilhamento no Graph da equipe, na Network, o trabalho no segundo cérebro, o que outras Machines podem perguntar, a busca por contatos de trabalho e o compartilhamento do que é perguntado à Ajuda. Nada é excluído, e Fazer continua como você configurou. O que foi mantido ou desativado aparece pelo nome em **Backup**: **Manter** ou **Restaurar**.

Também é possível restaurar importando uma exportação de **Tudo** protegida por uma frase secreta. Guarde-a em outro disco e importe-a para restaurar. Veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as configurações padrão atuais. **Cuidadoso** não mostra texto nas notificações, não salva dados de acesso e compartilha menos. Todo o seu histórico é mantido, como em Padrão. O administrador de um Fleet de Trabalho pode deixar o Fleet no modo Cuidadoso. Veja [Níveis de segurança](security-levels.md).

## Acesso

Para abrir o painel de uma Machine hospedada, você precisa de uma chave de acesso ou entrar com Google ou Microsoft e usar um código de autenticação.

Novo dispositivo e chave de acesso no celular? Toque em **Usar sua chave de acesso**, escolha seu celular na janela que abrir e escaneie o código. Depois, você pode adicionar uma chave de acesso para o novo dispositivo.

Está sem o celular? Abra **Está sem o celular? Receber um link por e-mail** e toque em **Enviar link por e-mail**. Abra o link no novo dispositivo para adicionar uma chave de acesso nele. O link só pode ser usado uma vez, vale por 15 minutos e só funciona depois que você entra com Google ou Microsoft nesse dispositivo. Você pode receber no máximo 3 por hora, e recebe um e-mail sempre que uma chave de acesso é adicionada dessa forma.

## Conexões

O artigo de cada conexão explica o que ela lê e o que pode enviar. Você pode desconectar qualquer uma a qualquer momento. Veja [Conexões](connections.md).

## Ajuda

A Ajuda roda na sua própria Machine e não consegue ver seus dados. Só o assunto de cada pergunta é enviado à equipe da The Machine, nunca o que você escreveu. Veja [Peça ajuda](help-chat.md#what-the-team-sees).

## Mais informações

- [Segurança](/security): como ela é criada, o que nossa equipe pode ou não ver e como procuramos problemas.
- [Aviso de privacidade](/privacy) e [termos de processamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

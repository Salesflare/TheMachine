---
title: Segurança e privacidade
area: security
summary: Sua Machine privada, e-mails armazenados com criptografia e nada é enviado sem sua autorização. Um resumo com links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 6d80872ee32156bc
---
## Em resumo

- Sua própria Machine: uma hospedada funciona na nuvem da UE, só para você, nunca é compartilhada. Ou use a sua no próprio computador.
- Não lemos seus e-mails: as mensagens são armazenadas com criptografia, e nossas ferramentas de suporte não conseguem abri-las.
- Nada é enviado sem sua autorização: ela lê e cria rascunhos; você decide o que é enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não temos uma IA própria. Seu provedor funciona na sua conta e segue os termos dele.
- Aprendizados para a equipe, a menos que você desative essa opção: de vez em quando, algumas dicas gerais, nada pessoal, são revisadas antes de serem compartilhadas. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você desative essa opção: quando algo dá errado, eles incluem o tipo de erro e o local no código. Nunca incluem suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Contagens de uso em uma Machine hospedada: contagens diárias do que você fez, como tarefas abertas ou e-mails enviados, nunca o conteúdo; o horário em que você usou a The Machine pela última vez e cuidou de uma tarefa pela última vez; e a velocidade de abertura do seu painel (somente tempos de carregamento, por celular ou computador, app ou navegador).
- Leve seus dados com você ou exclua tudo: exporte tudo em **Configurações** › **Geral** ou exclua sua Machine e os backups dela com um botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso é registrado: sempre que alguém da nossa equipe lê o relatório ou os registros da sua Machine hospedada. Os proprietários e admins de Fleet veem isso em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. O backup é criptografado na sua Machine antes de sair dela e armazenado no Microsoft Azure, na Holanda (UE). Guardamos os últimos 7 backups diários, 4 semanais e 3 mensais, ou seja, cerca de 3 meses. Eles são excluídos quando sua Machine é excluída.

Podemos abri-los? Sim, para restaurar uma Machine com falha: mantemos a chave separada dos backups. As mensagens de um backup são criptografadas mais uma vez com uma segunda chave, que também mantemos separada e protegida. Ela nunca fica no backup.

Para também ter sua própria chave, use **Criar chave de recuperação** em **Backup**, em **Configurações** › **Geral** › **Exportar**. Ela é criada na sua Machine e mostrada uma única vez, então nunca a vemos. A partir daquela noite, você pode usá-la para abrir o backup e as mensagens sem nós.

A restauração de uma Machine hospedada também mantém excluído ou desativado tudo o que você excluiu ou desativou depois do backup. Sua Machine mantém um registro breve disso, sem conteúdo, junto dos backups, e a restauração aplica o registro antes de iniciar sua Machine.

Esse registro não cobre os últimos 30 minutos antes de um servidor ser perdido, uma restauração restrita (escolhida pelo suporte quando não é possível usar o registro por completo) nem as conexões removidas depois de uma alteração de chave.

Backups são uma rede de segurança, então mantenha sua própria cópia do que não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Transferir para outro computador](moving.md).

No seu próprio computador, ative **Backup** em **Configurações** › **Geral** › **Exportar**. Todas as noites, uma cópia criptografada é enviada para outro disco ou servidor que você escolher. Nós não temos uma cópia. Uma chave de recuperação será mostrada uma única vez: imprima-a ou salve-a longe deste computador. Sem ela, não é possível abrir o backup.

As novas chaves de recuperação têm 14 grupos de quatro. As chaves existentes, com nove grupos, continuam funcionando.

Uma restauração nunca recupera o que você excluiu ou desativou depois do backup. Se não for possível saber o que mudou depois do backup, ela para, explica o motivo e não altera nada. Se falhar ou for interrompida no meio, desfaz tudo o que aplicou. Depois de uma falha ou queda de energia, a restauração avisa: mova a pasta de dados para outro local e tente restaurar novamente.

Para restaurar mesmo assim, adicione `--restricted`. O que ainda for possível confirmar será aplicado, mas alguns itens que você excluiu desde então podem voltar. Por isso, as IAs conectadas ficam desativadas, os follow-ups e aprendizados ficam aguardando você, e **Sempre** pergunta antes para um Fleet (fatos breves vão para **Nunca**).

O que é compartilhado em seu nome também fica desativado: compartilhamento do Graph da equipe, da Network, do trabalho no segundo cérebro, do que outras Machines podem perguntar, da busca por contatos de trabalho e do compartilhamento do que é perguntado ao Help. Nada é excluído, e Fazer continua como você definiu. O que foi mantido ou desativado aparece em **Backup**, pelo nome: **Manter** ou **Restaurar** cada item.

Uma exportação de **Tudo** com uma frase secreta também funciona: mantenha-a em outro disco e importe-a para restaurar. Veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as opções padrão de hoje. **Cuidadoso** não mostra texto nas notificações, não salva logins e compartilha menos. Ele mantém todo o seu histórico, como **Padrão**. O admin de um Fleet de Trabalho pode colocar o Fleet no modo **Cuidadoso**. Veja [Níveis de segurança](security-levels.md).

## Login

Para acessar um painel hospedado, é preciso usar uma chave de acesso ou iniciar sessão com Google ou Microsoft e um código de autenticação.

Dispositivo novo e chave de acesso no celular? Toque em **Usar sua chave de acesso**, escolha seu celular na janela que abrir e escaneie o código. Depois, você pode adicionar uma chave de acesso para o novo dispositivo.

Está sem o celular? Abra **Está sem o celular? Receba um link por e-mail** e toque em **Enviar um link por e-mail**. Abra o link no novo dispositivo para adicionar uma chave de acesso nele. O link só funciona uma vez, por 15 minutos, e somente depois de iniciar sessão com Google ou Microsoft nesse dispositivo. Você pode receber no máximo 3 por hora e receberá um e-mail sempre que uma chave de acesso for adicionada dessa forma.

## Conexões

O artigo de cada conexão explica o que ela lê e o que pode enviar. Você pode desconectar qualquer uma delas a qualquer momento. Veja [Conexões](connections.md).

## Ajuda

A Ajuda funciona na sua própria Machine e não consegue ver seus dados. Somente o assunto de cada pergunta é enviado para a equipe da The Machine, nunca o que você escreveu. Veja [Pergunte à Ajuda](help-chat.md#what-the-team-sees).

## Mais informações

- [Segurança](/security): como ela foi criada, o que nossa equipe pode e não pode ver e como verificamos se há problemas.
- [Aviso de privacidade](/privacy) e [termos de tratamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

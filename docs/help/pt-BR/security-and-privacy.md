---
title: Segurança e privacidade
area: security
summary: Sua Machine privada, e-mails armazenados com criptografia e nada enviado sem sua aprovação. Um resumo com links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 22b1bb1dad73d878
---
## Em resumo

- Sua própria Machine: uma hospedada funciona na nuvem da UE, só para você, nunca é compartilhada. Ou use-a no seu próprio computador.
- Não lemos seus e-mails: as mensagens são armazenadas com criptografia, e nossas ferramentas de suporte não conseguem abri-las.
- Nada é enviado sem sua aprovação: ela lê e cria rascunhos, e você decide o que é enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não temos uma IA própria. Seu provedor trabalha na sua conta e segue os termos dele.
- Aprendizados para a equipe, a menos que você desative esse recurso: de vez em quando, algumas dicas gerais, nada pessoal, são revisadas antes de serem compartilhadas. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você desative esse recurso: quando algo dá errado, são enviados o tipo de erro e o local no código. Nunca suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Contagens de uso em uma Machine hospedada: contagens diárias do que você fez, como tarefas abertas ou e-mails enviados, nunca o conteúdo deles, e a velocidade de abertura do painel, apenas os tempos de carregamento, no celular ou computador, pelo app ou navegador.
- Leve seus dados com você ou exclua-os: exporte tudo em **Configurações** › **Geral** ou exclua sua Machine e os backups dela com um botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso fica registrado: sempre que alguém da equipe lê o relatório ou os registros da sua Machine hospedada. Proprietários e administradores do Fleet veem isso em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. O backup é criptografado na sua Machine antes de sair dela e armazenado no Microsoft Azure, na Holanda (UE). Os últimos 7 backups diários, 4 semanais e 3 mensais são mantidos, cerca de 3 meses ao todo. Eles são excluídos quando sua Machine é excluída.

Podemos abri-los? Sim, para restaurar uma Machine que falhou: mantemos a chave separada dos backups. As mensagens em um backup são criptografadas mais uma vez, com uma segunda chave que também mantemos, selada e nunca incluída no backup.

Para também ter uma chave sua, use **Criar chave de recuperação** em **Backup**, em **Configurações** › **Geral** › **Exportar**. Ela é criada na sua Machine e exibida uma única vez, por isso nunca a vemos. A partir daquela noite, ela permite abrir seu backup e as mensagens nele sem nossa ajuda.

A restauração de uma Machine hospedada também mantém excluído ou desativado o que você excluiu ou desativou depois do backup. Sua Machine mantém um breve registro disso, sem conteúdo, junto dos backups, e a restauração aplica essas alterações antes de iniciar sua Machine.

Esse registro não inclui os últimos 30 minutos antes da perda de um servidor, uma restauração restrita, opção do suporte quando não é possível usar o registro por completo, nem conexões removidas depois de uma troca de chave.

Os backups são uma rede de segurança, então mantenha uma cópia própria do que não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Mudar para outro computador](moving.md).

No seu próprio computador, ative **Backup** em **Configurações** › **Geral** › **Exportar**. Todas as noites, uma cópia criptografada é enviada para outro disco ou servidor escolhido por você, e não mantemos uma cópia. Uma chave de recuperação é exibida uma única vez: imprima-a ou salve-a longe deste computador. Sem ela, não é possível abrir o backup.

Uma restauração nunca recupera o que você excluiu ou desativou depois do backup. Se não for possível saber o que mudou desde o backup, ela para, explica o motivo e não altera nada. Se falhar ou for interrompida no meio, desfaz tudo o que já restaurou. Depois de uma falha ou queda de energia, a restauração avisa: mova a pasta de dados para outro local e tente restaurar novamente.

Para restaurar mesmo assim, adicione `--restricted`. As alterações em que ainda é possível confiar são aplicadas, mas alguns itens excluídos desde então podem voltar. Por isso, as IAs conectadas ficam desativadas, os follow-ups e aprendizados ficam aguardando sua ação, e a opção **Sempre** de um Fleet pede sua confirmação primeiro. Fatos breves vão para **Nunca**.

Os recursos que compartilham informações em seu nome também ficam desativados: o compartilhamento do Graph da equipe, a Network, o Trabalho no segundo cérebro, o que outras Machines podem perguntar, a busca por contatos de trabalho e o compartilhamento do que é perguntado à Ajuda. Nada é excluído, e **Fazer** continua como você configurou. O que foi mantido ou desativado aparece em **Backup**, com o nome: **Manter** ou **Restaurar** para cada item.

Uma exportação de **Tudo** com uma frase secreta também funciona: mantenha-a em outro disco e importe-a para restaurar. Veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as configurações padrão de hoje. **Cuidadoso** não mostra texto nas notificações, não salva dados de acesso e compartilha menos. Ele mantém todo o seu histórico, como Padrão. O administrador de um Fleet de Trabalho pode definir o Fleet como Cuidadoso. Veja [Níveis de segurança](security-levels.md).

## Acesso

Para acessar um painel hospedado, você precisa de uma chave de acesso ou entrar com Google ou Microsoft e usar um código de autenticador.

## Conexões

O artigo de cada conexão explica o que ela lê e o que pode enviar. Você pode desconectar qualquer uma delas a qualquer momento: veja [Conexões](connections.md).

## Ajuda

A Ajuda funciona na sua própria Machine e não consegue ver seus dados. Só o assunto de cada pergunta é enviado à equipe da The Machine, nunca o que você escreveu. Veja [Pergunte à Ajuda](help-chat.md#what-the-team-sees).

## Mais informações

- [Segurança](/security): como ela é construída, o que nossa equipe pode ou não ver e como procuramos problemas.
- [Aviso de privacidade](/privacy) e [termos de processamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

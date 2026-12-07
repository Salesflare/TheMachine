---
title: Segurança e privacidade
area: security
summary: Uma Machine só sua, e-mails armazenados de forma criptografada e nada é enviado sem sua aprovação. Veja o resumo e os links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 10533321a0215d3b
---
## Em resumo

- Sua Machine, só sua: uma Machine hospedada fica na nuvem da UE, só para você, sem ser compartilhada. Ou você pode executá-la no seu próprio computador.
- Não lemos seus e-mails: as mensagens são armazenadas de forma criptografada, e nossas ferramentas de suporte não conseguem acessá-las.
- Nada é enviado sem sua aprovação: a assistente lê e prepara rascunhos, mas você decide o que é enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não temos uma IA própria. Seu provedor funciona na sua conta e segue os termos dele.
- Aprendizados para a equipe, a menos que você desative essa opção: de vez em quando, compartilhamos algumas dicas gerais, sem informações pessoais, depois de verificar o conteúdo. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você desative essa opção: quando algo dá errado, enviamos o tipo de erro e o local no código. Nunca enviamos suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Contagens de uso em uma Machine hospedada: registramos diariamente o que você fez, como tarefas abertas ou e-mails enviados, mas nunca o conteúdo. Também medimos a velocidade de abertura do painel, apenas o tempo de carregamento, no celular ou computador, pelo app ou navegador.
- Leve seus dados com você ou exclua tudo: exporte tudo em **Configurações** › **Geral** ou exclua sua Machine e os backups dela com um botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso fica registrado: sempre que alguém da equipe lê o relatório ou os registros da sua Machine hospedada. Proprietários e admins de um Fleet podem ver isso em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. Antes de sair da sua Machine, o backup é criptografado e armazenado no Microsoft Azure, nos Países Baixos (UE). Mantemos os últimos 7 backups diários, 4 semanais e 3 mensais, ou seja, cerca de 3 meses. Eles são excluídos quando sua Machine é excluída.

É possível abrir os backups? Sim, para restaurar uma Machine que apresentou falha: guardamos a chave separada dos backups. As mensagens no backup são criptografadas mais uma vez com uma segunda chave, que também guardamos lacrada e nunca fica no backup.

Para guardar também uma chave sua, use **Criar chave de recuperação**, em **Backup**, em **Configurações** › **Geral** › **Exportar**. Ela é criada na sua Machine e mostrada uma única vez, então nunca a vemos. A partir daquela noite, ela permite abrir seu backup e as mensagens nele sem a nossa ajuda.

A restauração de uma Machine hospedada também preserva o que você excluiu ou desativou depois do backup. Sua Machine mantém um registro breve dessas alterações, sem conteúdo, junto aos backups, e aplica o registro antes de iniciar.

Esse registro não inclui os últimos 30 minutos antes de um servidor ser perdido, uma restauração restrita, escolhida pelo suporte quando não é possível usar o registro por completo, nem as Conexões removidas depois de uma mudança de chave.

Os backups são uma rede de segurança. Por isso, guarde uma cópia do que não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Mudar para outro computador](moving.md).

No seu próprio computador, ative **Backup** em **Configurações** › **Geral** › **Exportar**. Todas as noites, uma cópia criptografada é enviada para outro disco ou servidor que você escolher. Nós não guardamos nenhuma cópia. Uma chave de recuperação será mostrada uma única vez: imprima-a ou guarde-a longe deste computador. Sem ela, não será possível abrir o backup.

A restauração nunca recupera o que você excluiu ou desativou depois do backup. Se não for possível identificar o que mudou desde o backup, ela para, explica o motivo e não altera nada. Se falhar ou for interrompida no meio, desfaz tudo o que foi aplicado. Depois de uma falha ou queda de energia, a restauração avisa: mova a pasta de dados para outro local e tente restaurar novamente.

Para restaurar mesmo assim, adicione `--restricted`. As alterações em que ainda for possível confiar serão aplicadas, mas algumas coisas que você excluiu desde então podem voltar. Por isso, as IAs conectadas ficam desativadas, os follow-ups e aprendizados ficam aguardando você, e a opção **Sempre** de um Fleet pergunta antes de agir. Fatos breves vão para **Nunca**.

As opções de compartilhamento também ficam desativadas: compartilhamento do Graph da equipe, da Network, de tarefas do segundo cérebro, do que outras Machines podem perguntar, da busca por contatos de trabalho e do que é perguntado à Ajuda. Nada é excluído, e Fazer continua como você configurou. O que foi mantido ou restaurado fica listado por nome em **Backup**, como **Manter** ou **Restaurar**.

Uma exportação de **Tudo** com uma frase-senha também funciona: guarde-a em outro disco e importe-a para restaurar. Veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as configurações padrão atuais. **Cuidadoso** não mostra texto nas notificações, não salva logins e compartilha menos. Ele mantém todo o seu histórico, assim como o Padrão. O admin de um Fleet de Trabalho pode definir o Fleet como Cuidadoso. Veja [Níveis de segurança](security-levels.md).

## Acesso

Para acessar um painel hospedado, você precisa de uma chave de acesso ou de fazer login com o Google ou Microsoft e usar um código do app autenticador.

Está usando um dispositivo novo e tem uma chave de acesso no celular? Pressione **Usar sua chave de acesso**, escolha seu celular na janela que abrir e escaneie o código. Depois, você poderá adicionar uma chave de acesso para o novo dispositivo.

Está sem o celular? Abra **Está sem o celular? Receba um link por e-mail** e pressione **Enviar um link por e-mail**. Abra o link no novo dispositivo para adicionar uma chave de acesso. O link só pode ser usado uma vez, por 15 minutos, e apenas depois de fazer login com o Google ou Microsoft nesse dispositivo. Você pode receber no máximo 3 por hora e receberá um e-mail sempre que uma chave de acesso for adicionada dessa forma.

## Conexões

O artigo de cada conexão explica o que ela lê e o que pode enviar. Você pode desconectar qualquer uma delas a qualquer momento. Veja [Conexões](connections.md).

## Ajuda

A Ajuda funciona na sua própria Machine e não consegue ver seus dados. Apenas o assunto de cada pergunta é enviado à equipe da The Machine, nunca o que você escreveu. Veja [Pergunte à Ajuda](help-chat.md#what-the-team-sees).

## Mais

- [Segurança](/security): como ela foi criada, o que nossa equipe pode ou não ver e como verificamos se há problemas.
- [Aviso de privacidade](/privacy) e [termos de tratamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

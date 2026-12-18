---
title: Segurança e privacidade
area: security
summary: Uma Machine só sua, e-mails armazenados com criptografia e nada enviado sem sua autorização. Um resumo com links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 3a29681b14f71494
---
## Em resumo

- Sua Machine: se for hospedada, ela fica na nuvem da UE, só para você, nunca é compartilhada. Ou você pode executá-la no seu próprio computador.
- Não lemos seus e-mails: as mensagens são armazenadas com criptografia, e nossas ferramentas de suporte não conseguem abri-las.
- Nada é enviado sem sua autorização: ela lê e cria rascunhos, e você decide o que é enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não treinamos modelos de IA. Seu provedor funciona na sua conta e segue os termos dele. Se você escolher a IA incluída, ela será executada no Microsoft Azure OpenAI na UE.
- Aprendizados para a equipe, a menos que você desative o compartilhamento: de vez em quando, algumas dicas gerais, nada pessoal, são verificadas antes de serem enviadas. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você desative o envio: quando algo dá errado, eles incluem o tipo de erro e onde ele ocorreu no código. Nunca incluem suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Contagens de uso em uma Machine hospedada: contagens diárias do que você fez, como tarefas abertas ou e-mails enviados, nunca do conteúdo; o horário em que você usou a The Machine pela última vez e resolveu uma tarefa pela última vez; e a velocidade de abertura do painel, apenas o tempo de carregamento, por telefone ou computador, app ou navegador.
- Leve seus dados com você ou exclua-os: exporte tudo em **Configurações** › **Geral** ou exclua sua Machine e os backups dela com um botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso fica registrado: sempre que alguém da nossa equipe lê o relatório da sua Machine hospedada ou os registros dela. Proprietários e administradores do Fleet veem essas informações em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. O backup é criptografado na sua Machine antes de sair dela e fica armazenado no Microsoft Azure, nos Países Baixos (UE). São mantidos os últimos 7 backups diários, 4 semanais e 3 mensais, ou seja, cerca de 3 meses. Eles são excluídos quando sua Machine é excluída.

Podemos abri-los? Sim, para restaurar uma Machine que parou de funcionar: nós guardamos a chave separada dos backups. As mensagens em um backup são criptografadas mais uma vez, com uma segunda chave que também guardamos, lacrada e que nunca fica no backup.

Para guardar também uma chave sua, use **Criar chave de recuperação** em **Backup**, em **Configurações** › **Geral** › **Exportar**. Ela é criada na sua Machine e mostrada uma única vez, então nunca a vemos. A partir daquela noite, ela permite abrir seu backup e as mensagens sem a nossa ajuda.

Ao restaurar uma Machine hospedada, também são mantidos os itens que você excluiu ou desativou depois do backup. Sua Machine guarda um registro breve desses itens, sem o conteúdo, junto dos backups, e a restauração aplica o registro antes de iniciar sua Machine.

Esse registro não inclui os últimos 30 minutos antes da perda de um servidor, uma restauração restrita, que o suporte escolhe quando não é possível usar o registro por completo, nem as Conexões removidas depois de uma troca de chave.

Os backups são uma rede de segurança, então guarde uma cópia própria do que você não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Transferir para outro computador](moving.md).

No seu próprio computador, ative **Backup** em **Configurações** › **Geral** › **Exportar**. Todas as noites, uma cópia criptografada é enviada para outro disco ou servidor que você escolher, e nós não guardamos nenhuma cópia. Você verá uma chave de recuperação uma única vez: imprima-a ou salve-a longe deste computador. Sem ela, não será possível abrir o backup.

As novas chaves de recuperação têm 14 grupos de quatro. As chaves existentes com nove grupos continuam funcionando.

Uma restauração nunca recupera o que você excluiu ou desativou depois do backup. Se não for possível saber o que mudou desde o backup, ela para, explica o motivo e não altera nada. Se falhar ou for interrompida no meio, desfaz tudo o que aplicou. Depois de uma falha ou queda de energia, a restauração avisa: mova a pasta de dados para outro local e tente restaurar novamente.

Para restaurar mesmo assim, adicione `--restricted`. Os dados em que ainda for possível confiar serão aplicados, mas alguns itens que você excluiu desde então podem voltar. Por isso, as IAs conectadas ficam desativadas, os follow-ups e aprendizados aguardam você, e a opção **Sempre** de um Fleet pergunta antes (fatos breves vão para **Nunca**).

O compartilhamento em seu nome também fica desativado: compartilhamento do Graph da equipe, da Network, do Trabalho no segundo cérebro, do que outras Machines podem perguntar, da busca por contatos de trabalho e do que é perguntado ao Help. Nada é excluído, e Fazer continua como você configurou. Os itens mantidos ou desativados aparecem em **Backup**, pelo nome: **Manter** ou **Restaurar** para cada um.

Uma exportação de **Tudo** com uma senha também funciona: guarde-a em outro disco e importe-a para restaurar. Veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as configurações padrão de hoje. **Cuidadoso** não mostra texto nas notificações, não salva logins e compartilha menos. Ele mantém todo o seu histórico, assim como Padrão. O administrador de um Fleet de Trabalho pode colocar o Fleet no modo Cuidadoso. Veja [Níveis de segurança](security-levels.md).

## Login

Para acessar um painel hospedado, você precisa de uma passkey ou entrar com Google ou Microsoft e usar um código de autenticação.

Dispositivo novo e passkey no celular? Toque em **Usar sua passkey**, escolha seu celular na janela que abrir e escaneie o código. Depois, você pode adicionar uma passkey para o novo dispositivo.

Está sem o celular? Abra **Está sem o celular? Receber um link por e-mail** e toque em **Enviar um link por e-mail**. Abra o link no novo dispositivo para adicionar uma passkey nele. O link só funciona uma vez, por 15 minutos, e apenas depois de você entrar com Google ou Microsoft nesse dispositivo. Você pode receber no máximo 3 por hora, e recebe um e-mail sempre que uma passkey é adicionada dessa forma.

## Conexões

O artigo de cada conexão explica o que ela lê e o que pode enviar. Você pode desconectar qualquer uma a qualquer momento: veja [Conexões](connections.md).

## Ajuda

A Ajuda funciona na sua própria Machine e não consegue ver seus dados. A equipe da The Machine recebe apenas o assunto de cada pergunta, nunca o que você escreveu. Veja [Pergunte à Ajuda](help-chat.md#what-the-team-sees).

## Mais

- [Segurança](/security): como tudo é construído, o que nossa equipe pode ou não ver e como verificamos se há problemas.
- [Aviso de privacidade](/privacy) e [termos de processamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

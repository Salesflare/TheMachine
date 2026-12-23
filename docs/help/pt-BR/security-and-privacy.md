---
title: Segurança e privacidade
area: security
summary: Uma Machine só sua e privada, e-mails armazenados com criptografia e nada é enviado sem sua autorização. Resumo com links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: e86d26184149753c
---
## Resumo

- Uma Machine só sua: se estiver hospedada, ela roda na nuvem da UE, só para você e nunca é compartilhada. Ou você pode executá-la no seu próprio computador.
- Não lemos seus e-mails: as mensagens são armazenadas com criptografia, e nossas ferramentas de suporte não conseguem abri-las.
- Nada é enviado sem sua autorização: ela lê e prepara rascunhos, mas você decide o que é enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não treinamos modelos de IA. Seu provedor funciona com sua conta e segue os termos dele. Se você escolher a IA incluída, ela será executada no Microsoft Azure OpenAI. As solicitações também podem ser processadas fora da UE.
- Aprendizados para a equipe, a menos que você desative o compartilhamento: de vez em quando, algumas dicas gerais, sem nada pessoal, revisadas antes de serem enviadas. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você os desative: quando algo dá errado, registramos o tipo de erro e onde ele ocorreu no código. Nunca registramos suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Contagens de uso em uma Machine hospedada: contagens diárias do que você fez, como tarefas abertas ou e-mails enviados, nunca o conteúdo; o horário em que você usou a The Machine pela última vez e concluiu uma tarefa; a velocidade de abertura do seu painel (somente tempos de carregamento, por celular ou computador, app ou navegador); e a velocidade do trabalho realizado pela sua Machine (alguns números por dia: com que frequência e por quanto tempo, e apenas uma estimativa de se ela tem poucas ou muitas mensagens).
- Leve seus dados com você ou exclua-os: exporte tudo em **Configurações** › **Geral** ou exclua sua Machine e os backups dela com um botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso fica registrado: sempre que alguém da nossa equipe lê o relatório da sua Machine hospedada ou os registros dela. Proprietários e administradores do Fleet veem isso em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. O backup é criptografado na sua Machine antes de sair dela e armazenado no Microsoft Azure, na Holanda (UE). Mantemos os últimos 7 backups diários, 4 semanais e 3 mensais, ou seja, cerca de 3 meses. Eles são excluídos quando sua Machine é excluída.

Conseguimos abri-los? Sim, para restaurar uma Machine com falha: guardamos a chave separada dos backups. As mensagens em um backup recebem outra camada de criptografia, com uma segunda chave que também guardamos, lacrada e nunca incluída no backup.

Para guardar também uma chave sua, use **Criar chave de recuperação** em **Backup**, em **Configurações** › **Geral** › **Exportar**. Ela é criada na sua Machine e aparece uma única vez, então nunca a vemos. A partir daquela noite, ela permite abrir seu backup e as mensagens nele sem nossa ajuda.

A restauração de uma Machine hospedada também mantém excluído o que você apagou ou desativou depois do backup. Sua Machine mantém um breve registro dessas alterações, sem conteúdo, junto aos backups, e a restauração o aplica antes de iniciar sua Machine.

Esse registro não inclui os últimos 30 minutos antes da perda de um servidor, uma restauração restrita (opção do suporte quando não é possível usar o registro por completo) nem conexões removidas após uma troca de chave.

Os backups são uma rede de segurança, então mantenha sua própria cópia do que não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Transferir para outro computador](moving.md).

No seu próprio computador, ative **Backup** em **Configurações** › **Geral** › **Exportar**. Todas as noites, uma cópia criptografada é enviada para outro disco ou servidor que você escolher. Nós não guardamos nenhuma cópia. Você verá uma chave de recuperação uma única vez: imprima-a ou salve-a longe deste computador. Sem ela, não será possível abrir o backup.

Se uma tentativa de backup falhar, por exemplo, porque o disco está desconectado, ela será repetida algumas horas depois. Depois de três dias sem um backup, você receberá uma tarefa chamada **Seu backup precisa de atenção**, com o motivo.

As novas chaves de recuperação têm 14 grupos de quatro caracteres. As chaves existentes com nove grupos continuam funcionando.

Uma restauração nunca recupera o que você excluiu ou desativou depois do backup. Se não for possível saber o que mudou desde o backup, ela para, informa o motivo e não altera nada. Se falhar ou for interrompida no meio, desfaz tudo o que aplicou. Depois de uma falha ou queda de energia, a restauração avisa: mova a pasta de dados para outro local e tente restaurar novamente.

Para restaurar mesmo assim, adicione `--restricted`. O que ainda for possível confirmar será aplicado, mas alguns itens excluídos desde então poderão voltar. Por isso, as IAs conectadas ficarão desativadas, os follow-ups e aprendizados ficarão aguardando sua ação, e a opção **Sempre** de um Fleet pedirá sua confirmação primeiro (fatos breves vão para **Nunca**).

O compartilhamento também fica desativado: compartilhamento do Graph da equipe, da Network, de trabalho no segundo cérebro, do que outras Machines podem perguntar, da busca por contatos de trabalho e do compartilhamento do que é perguntado ao Help. Nada é excluído, e Fazer continua como você configurou. O que foi mantido ou desativado aparece em **Backup**, pelo nome: cada item marcado como **Manter** ou **Restaurar**.

Uma exportação de **Tudo** com uma frase secreta também funciona: mantenha-a em outro disco e importe-a para restaurar. Veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as opções padrão atuais. **Cuidadoso** não mostra texto nas notificações, não salva logins e compartilha menos. Ele mantém todo o seu histórico, assim como o Padrão. O administrador de um Fleet de Trabalho pode deixar o Fleet no modo Cuidadoso. Veja [Níveis de segurança](security-levels.md).

## Login

Para acessar um painel hospedado, você precisa de uma chave de acesso ou fazer login com o Google ou a Microsoft e usar um código de autenticação.

Novo dispositivo e chave de acesso no celular? Pressione **Usar sua chave de acesso**, escolha seu celular na janela que abrir e escaneie o código. Depois, você poderá adicionar uma chave de acesso para o novo dispositivo.

Está sem o celular? Abra **Está sem o celular? Receba um link por e-mail** e pressione **Enviar um link por e-mail**. Abra o link no novo dispositivo para adicionar uma chave de acesso nele. O link pode ser usado uma vez, por 15 minutos, e só funciona depois que você fizer login com sua conta do Google ou da Microsoft nesse dispositivo. Você pode receber no máximo 3 por hora e receberá um e-mail sempre que uma chave de acesso for adicionada dessa forma.

## Conexões

O artigo de cada conexão informa o que ela lê e o que pode enviar. Você pode desconectar qualquer uma delas quando quiser: veja [Conexões](connections.md).

## Ajuda

A Ajuda funciona na sua própria Machine e não consegue ver seus dados. Só o assunto de cada pergunta é enviado para a equipe da The Machine, nunca o que você escreveu. Veja [Peça ajuda](help-chat.md#what-the-team-sees).

## Mais

- [Segurança](/security): como ela foi desenvolvida, o que nossa equipe pode ou não ver e como procuramos problemas.
- [Aviso de privacidade](/privacy) e [termos de tratamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

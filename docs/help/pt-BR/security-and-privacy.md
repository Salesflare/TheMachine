---
title: Segurança e privacidade
area: security
summary: Sua Machine é só sua, os e-mails ficam armazenados com criptografia e nada é enviado sem sua autorização. Um resumo com links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 27660a1192017cc5
---
## Em resumo

- Sua própria Machine: se estiver hospedada, ela roda na nuvem da UE, só para você, nunca é compartilhada. Ou você pode executá-la no seu computador.
- Não lemos seus e-mails: as mensagens ficam armazenadas com criptografia, e nossas ferramentas de suporte não conseguem abri-las.
- Nada é enviado sem sua autorização: ela lê e cria rascunhos, mas você decide o que é enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não treinamos modelos de IA. Seu provedor trabalha na sua conta e de acordo com os termos dele. Se você escolher IA incluída, ela será executada no Microsoft Azure OpenAI. As solicitações também podem ser processadas fora da UE.
- Aprendizados para a equipe, a menos que você desative o compartilhamento: de vez em quando, algumas dicas gerais, nada pessoal, são verificadas antes de serem enviadas. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você os desative: quando algo dá errado, eles informam o tipo de erro e onde ele ocorreu no código. Nunca incluem suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Contagens de uso em uma Machine hospedada: contagens diárias do que você fez, como tarefas abertas ou e-mails enviados, nunca do conteúdo; a hora em que você usou a The Machine pela última vez e a hora da última tarefa que você tratou; a velocidade com que o painel abre (somente tempos de carregamento, por telefone ou computador, app ou navegador); e a velocidade do trabalho feito pela sua Machine (alguns números por dia: com que frequência e por quanto tempo, e apenas uma estimativa de se ela lida com poucas ou muitas mensagens).
- Leve seus dados com você ou exclua-os: exporte tudo em **Configurações** › **Geral** ou exclua sua Machine e os backups dela com um botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso fica registrado: sempre que alguém da equipe acessa o relatório ou os registros da sua Machine hospedada. Proprietários e administradores do Fleet podem ver isso em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. O backup é criptografado na sua Machine antes de sair dela e fica armazenado no Microsoft Azure, nos Países Baixos (UE). Mantemos os últimos 7 backups diários, 4 semanais e 3 mensais, ou seja, cerca de 3 meses. Eles são excluídos quando sua Machine é excluída.

É possível abrir os backups? Sim, para restaurar uma Machine que apresentou falha: guardamos a chave separada dos backups. As mensagens em um backup são criptografadas mais uma vez com uma segunda chave, que também guardamos, lacrada e nunca incluída no backup.

Para guardar também uma chave sua, use **Criar chave de recuperação** em **Backup**, em **Configurações** › **Geral** › **Exportar**. Ela é criada na sua Machine e mostrada uma única vez, então nunca a vemos. A partir daquela noite, ela permite abrir seu backup e as mensagens sem nossa ajuda.

A restauração de uma Machine hospedada também mantém excluído ou desativado tudo o que você excluiu ou desativou depois do backup. Sua Machine mantém um registro curto dessas alterações, sem conteúdo, junto dos backups. A restauração aplica essas alterações antes de iniciar sua Machine.

Esse registro não inclui os últimos 30 minutos antes da perda de um servidor, uma restauração restrita (escolhida pelo suporte quando não é possível usar o registro por completo) nem conexões removidas após uma alteração de chave.

Os backups são uma rede de segurança, então mantenha uma cópia própria do que não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Mudar para outro computador](moving.md).

No seu próprio computador, ative **Backup** em **Configurações** › **Geral** › **Exportar**. Todas as noites, uma cópia criptografada é enviada para outro disco ou servidor que você escolher. Não guardamos nenhuma cópia. Uma chave de recuperação será mostrada uma única vez: imprima-a ou salve-a longe deste computador. Sem ela, não é possível abrir o backup.

Se o backup não for concluído, por exemplo, porque o disco está desconectado, haverá uma nova tentativa algumas horas depois. Após três dias sem backup, você receberá uma tarefa chamada **Seu backup precisa de atenção**, com o motivo.

As novas chaves de recuperação têm 14 grupos de quatro caracteres. As chaves existentes com nove grupos continuam funcionando.

Uma restauração nunca recupera o que você excluiu ou desativou depois do backup. Se não for possível identificar o que mudou depois do backup, ela será interrompida, explicará o motivo e não alterará nada. Se falhar ou for interrompida no meio, tudo o que tiver sido restaurado será removido. Após uma falha ou queda de energia, a restauração avisa: mova a pasta de dados para outro lugar e tente restaurar novamente.

Para restaurar mesmo assim, adicione `--restricted`. O que ainda for possível confirmar será aplicado, mas alguns itens excluídos desde então podem voltar. Por isso, as IAs conectadas serão desativadas, os follow-ups e aprendizados ficarão aguardando sua aprovação, e a opção **Sempre** de um Fleet perguntará antes (fatos breves vão para **Nunca**).

O compartilhamento também será desativado para: compartilhamento do Graph da equipe, a Network, o trabalho no segundo cérebro, o que outras Machines podem perguntar, a busca por contatos de trabalho e o compartilhamento do que é perguntado à Ajuda. Nada é excluído, e Fazer continua como você configurou. O que foi mantido ou desativado aparece em **Backup**, com o nome de cada item: **Manter** ou **Restaurar**.

Uma exportação de **Tudo** com uma frase-senha também funciona: mantenha-a em outro disco e importe-a para restaurar. Veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as configurações padrão atuais. **Cuidadoso** não mostra texto nas notificações, não salva logins e compartilha menos. Ele mantém todo o seu histórico, assim como Padrão. O administrador de um Fleet de Trabalho pode definir o Fleet como Cuidadoso. Veja [Níveis de segurança](security-levels.md).

## Entrar

Para acessar um painel hospedado, é necessário usar uma chave de acesso ou entrar com Google ou Microsoft e um código de autenticação.

Novo dispositivo e chave de acesso no seu telefone? Pressione **Usar sua chave de acesso**, escolha seu telefone na janela que abrir e escaneie o código. Depois, você pode adicionar uma chave de acesso para o novo dispositivo.

Está sem o telefone? Abra **Está sem o telefone? Receber um link por e-mail** e pressione **Enviar um link por e-mail**. Abra o link no novo dispositivo para adicionar uma chave de acesso nele. O link só pode ser usado uma vez, durante 15 minutos, e apenas depois que você entrar com Google ou Microsoft nesse dispositivo. Você pode receber no máximo 3 por hora e receberá um e-mail sempre que uma chave de acesso for adicionada dessa forma.

Perdeu o acesso ao app autenticador? Entre com Google ou Microsoft. Na página que pedir o código, abra **Perdeu o acesso ao app autenticador?** e pressione **Enviar um link por e-mail**. O processo é o mesmo. Seu app autenticador antigo continua funcionando até você pressionar **Remover app autenticador** na página da sua conta, em **Segurança**.

## Conexões

O artigo de cada conexão explica o que ela lê e o que pode enviar. Você pode desconectá-las a qualquer momento: veja [Conexões](connections.md).

## Ajuda

A Ajuda funciona na sua própria Machine e não consegue ver seus dados. Só o assunto de cada pergunta é enviado à equipe da The Machine, nunca o que você escreveu. Veja [Pedir ajuda](help-chat.md#what-the-team-sees).

## Mais informações

- [Segurança](/security): como ela foi desenvolvida, o que nossa equipe pode ou não ver e como procuramos problemas.
- [Aviso de privacidade](/privacy) e [termos de processamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

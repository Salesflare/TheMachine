---
title: Segurança e privacidade
area: security
summary: Sua Machine particular, e-mails armazenados com criptografia e nada enviado sem sua autorização. Um resumo com links.
covers:
code: machine/message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 9de80724663bf7ae
---
## Em resumo

- Sua própria Machine: uma hospedada fica na nuvem da UE, só para você, nunca é compartilhada. Ou você pode executá-la no seu próprio computador.
- Não lemos seus e-mails: as mensagens são armazenadas com criptografia, e nossas ferramentas de suporte não conseguem abri-las.
- Nada é enviado sem sua autorização: a Machine lê e prepara rascunhos, mas você decide o que é enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não treinamos modelos de IA. Seu provedor trabalha na sua conta e de acordo com os termos dele. Se você escolher a IA incluída, ela será executada no Microsoft Azure OpenAI. As solicitações também podem ser processadas fora da UE.
- Aprendizados para a equipe, a menos que você desative o envio: de vez em quando, algumas dicas gerais e votos em dicas. Removemos primeiro nomes, endereços, números e datas, da melhor forma possível. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você desative o envio: quando algo dá errado, enviamos o tipo de erro e o trecho do código onde ele ocorreu. Nunca enviamos suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Dados de uso de uma Machine hospedada: contagens diárias do que você fez (como tarefas que abriu ou e-mails que enviou), nunca o conteúdo delas; o horário em que você usou a The Machine pela última vez e trabalhou em uma tarefa; a rapidez com que o painel abre (somente o tempo de carregamento, por celular ou computador, app ou navegador); e a rapidez do trabalho da sua Machine (alguns números por dia: com que frequência e por quanto tempo, e apenas uma estimativa de se ela tem poucas ou muitas mensagens). Ela também envia os nomes das configurações diferentes do padrão, nunca o que você digitou ou escolheu. Para uma opção liga/desliga, o nome indica se ela está ativada ou desativada. Mantemos apenas a lista mais recente.
- Leve seus dados com você ou apague-os: exporte tudo em **Configurações** › **Geral** ou exclua sua Machine e os backups dela com um único botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso fica registrado: sempre que alguém da nossa equipe lê o relatório ou os registros da sua Machine hospedada. Proprietários e administradores do Fleet veem isso em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. O backup é criptografado na sua Machine antes de sair dela e armazenado no Microsoft Azure, nos Países Baixos, na UE. São mantidos os últimos 7 backups diários, 4 semanais e 3 mensais, ou seja, cerca de 3 meses. Eles são excluídos quando sua Machine é apagada.

Podemos abri-los? Sim, para restaurar uma Machine que apresentou falha: guardamos a chave separada dos backups. As mensagens em um backup são criptografadas mais uma vez, com uma segunda chave que também guardamos, lacrada e nunca incluída no backup.

Para também guardar uma chave sua, use **Criar chave de recuperação** em **Backup**, em **Configurações** › **Geral** › **Exportar**. Ela é criada na sua Machine e mostrada uma única vez, por isso nunca a vemos. A partir daquela noite, ela permite abrir seu backup e as mensagens sem a nossa ajuda.

A restauração de uma Machine hospedada também mantém excluído o que você apagou ou desativou depois do backup. Sua Machine guarda um breve registro dessas alterações, sem conteúdo, junto dos backups, e a restauração o aplica antes de iniciar sua Machine.

Esse registro não inclui os últimos 30 minutos antes da perda de um servidor, uma restauração restrita, escolhida pelo suporte quando não é possível usar o registro por completo, nem conexões removidas depois de uma troca de chave.

Os backups são uma rede de segurança. Por isso, mantenha uma cópia do que você não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Mudar para outro computador](moving.md).

No seu próprio computador, ative **Backup** em **Configurações** › **Geral** › **Exportar**. Todas as noites, uma cópia criptografada é enviada para outro disco ou servidor que você escolher, e nós não guardamos nenhuma cópia. A chave de recuperação aparece uma única vez: imprima-a ou salve-a em outro lugar, fora deste computador. Sem ela, não é possível abrir o backup.

Se uma tentativa de backup falhar, por exemplo, porque o disco está desconectado, ela será repetida algumas horas depois. Depois de três dias sem um backup, você recebe uma tarefa chamada **Seu backup precisa de atenção**, com o motivo.

As novas chaves de recuperação têm 14 grupos de quatro caracteres. As chaves existentes, com nove grupos, continuam funcionando.

A restauração nunca recupera o que você apagou ou desativou depois do backup. Se não conseguir identificar o que mudou depois do backup, ela para, explica o motivo e não altera nada. Se falhar ou for interrompida no meio, desfaz tudo o que aplicou. Depois de uma falha ou queda de energia, a restauração avisa: mova a pasta de dados para outro lugar e tente restaurar novamente.

Para restaurar mesmo assim, adicione `--restricted`. O que ainda for possível confiar será aplicado, mas alguns itens que você apagou desde então podem voltar. Por isso, as IAs conectadas ficam desativadas, os follow-ups aguardam você e o **Sempre** de um Fleet pede sua autorização primeiro (fatos resumidos vão para **Nunca**).

O compartilhamento em seu nome também fica desativado: o compartilhamento do Graph da equipe, a Network, o Trabalho no segundo cérebro, o que outras Machines podem perguntar, a busca por contatos de trabalho e tudo o que **Ajudar a melhorar a The Machine** inclui. Nada é apagado, e Fazer continua como você configurou. O que foi mantido ou desativado aparece listado em **Backup**, pelo nome: **Manter** ou **Restaurar** para cada item.

Uma exportação de **Tudo** com uma frase secreta também funciona: guarde-a em outro disco e importe-a para restaurar. Veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as configurações padrão atuais. **Cuidadoso** não mostra texto nas notificações, não salva dados de acesso e compartilha menos. Ele mantém todo o seu histórico, como o Padrão. O administrador de um Fleet de Trabalho pode definir o Fleet como Cuidadoso. Veja [Níveis de segurança](security-levels.md).

## Login

Para acessar um painel hospedado, você precisa de uma chave de acesso ou entrar com o Google ou a Microsoft e usar um código de autenticação.

Está usando um dispositivo novo e tem uma chave de acesso no celular? Pressione **Usar sua chave de acesso**, escolha seu celular na janela que abrir e leia o código. Depois, você pode adicionar uma chave de acesso para o novo dispositivo.

Está sem o celular? Abra **Está sem o celular? Receba um link por e-mail** e pressione **Enviar um link por e-mail**. Abra o link no novo dispositivo para adicionar uma chave de acesso nele. O link só funciona uma vez, por 15 minutos, e somente depois que você entrar com o Google ou a Microsoft nesse dispositivo. Você pode receber no máximo 3 por hora, e recebe um e-mail sempre que uma chave de acesso é adicionada dessa forma.

Perdeu o app autenticador? Entre com o Google ou a Microsoft. Na página que pede seu código, abra **Perdeu o app autenticador?** e pressione **Enviar um link por e-mail**. O link funciona da mesma forma. Seu app autenticador antigo continua funcionando até você pressionar **Remover app autenticador** na página da sua conta, em **Segurança**.

## Conexões

O artigo de cada conexão explica o que ela lê e o que pode enviar. Você pode desconectar qualquer uma a qualquer momento. Veja [Conexões](connections.md).

## Ajuda

A Ajuda funciona na sua própria Machine e não consegue ver seus dados. Só o assunto de cada pergunta é enviado à equipe da The Machine, nunca o que você escreveu. Veja [Pedir ajuda](help-chat.md#what-the-team-sees).

## Mais

- [Segurança](/security): como ela foi desenvolvida, o que nossa equipe pode ou não ver e como procuramos problemas.
- [Aviso de privacidade](/privacy) e [termos de processamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

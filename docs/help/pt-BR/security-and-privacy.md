---
title: Segurança e privacidade
area: security
summary: Sua Machine privada, e-mails armazenados com criptografia e nada enviado sem sua autorização. Um resumo com links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 6698377d777a5338
---
## Em resumo

- Sua própria Machine: uma Machine hospedada funciona na nuvem da UE, só para você, nunca é compartilhada. Ou use-a no seu próprio computador.
- Não lemos seus e-mails: as mensagens são armazenadas com criptografia, e nossas ferramentas de suporte não conseguem acessá-las.
- Nada é enviado sem sua autorização: a Machine lê e cria rascunhos; você decide o que é enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não temos IA própria. Seu provedor trabalha na sua conta e segue os termos dele.
- Aprendizados para a equipe, a menos que você desative o recurso: de vez em quando, algumas dicas gerais, sem nada pessoal, são revisadas antes de serem compartilhadas. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você desative o recurso: quando algo dá errado, informamos o tipo de erro e onde ele ocorreu no código. Nunca incluímos suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Contagens de uso em uma Machine hospedada: contagens diárias do que você fez, como tarefas abertas ou e-mails enviados, nunca o conteúdo, além do tempo para abrir o painel, medido apenas por dispositivo, celular ou computador, e por aplicativo ou navegador.
- Leve seus dados com você ou apague-os: exporte tudo em **Configurações** › **Geral** ou exclua sua Machine e os backups dela com um botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso fica registrado: sempre que alguém da nossa equipe consulta o relatório ou os registros da sua Machine hospedada. Os proprietários e administradores do Fleet veem isso em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. O backup é criptografado na sua Machine antes de sair dela e armazenado no Microsoft Azure, nos Países Baixos (UE). Os últimos 7 backups diários, 4 semanais e 3 mensais são mantidos, ou seja, cerca de 3 meses. Eles são excluídos quando sua Machine é excluída.

É possível abrir os backups? Sim, para restaurar uma Machine que parou de funcionar: guardamos a chave separada dos backups. As mensagens incluídas em um backup são criptografadas mais uma vez, com uma segunda chave que também guardamos, lacrada e nunca incluída no backup.

Para guardar também uma chave sua, use **Criar chave de recuperação** em **Backup**, em **Configurações** › **Geral** › **Exportar**. Ela é criada na sua Machine e exibida uma única vez, por isso nunca a vemos. A partir daquela noite, ela permite abrir seu backup e as mensagens nele sem nossa ajuda.

Os backups são uma proteção, então mantenha uma cópia própria do que você não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Mudar para outro computador](moving.md).

No seu próprio computador, ative **Backup** em **Configurações** › **Geral** › **Exportar**. Todas as noites, uma cópia criptografada é enviada para outro disco ou servidor que você escolher. Nós não ficamos com nenhuma cópia. Uma chave de recuperação é exibida uma única vez: imprima-a ou salve-a longe deste computador. Sem ela, não é possível abrir o backup.

Uma restauração nunca reativa o que foi desativado depois do backup. Se não for possível saber o que mudou depois do backup, as IAs conectadas ficam desativadas, os follow-ups e aprendizados ficam aguardando você, e a opção **Sempre** de um Fleet pergunta antes (fatos breves vão para **Nunca**).

Os recursos que compartilham informações em seu nome também ficam desativados: compartilhamento do Graph da equipe, da Network, de Trabalho no segundo cérebro, do que outras Machines podem perguntar, da busca por contatos de trabalho e das perguntas feitas à Ajuda. Nada é excluído, e Fazer continua como você configurou. O que foi mantido ou desativado aparece em **Backup**, com o nome de cada item: **Manter** ou **Restaurar**.

Também é possível exportar **Tudo** com uma frase secreta: guarde o arquivo em outro disco e importe-o para restaurar. Veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as configurações padrão atuais. **Cuidadoso** não mostra texto nas notificações, não salva dados de login e compartilha menos. Ele mantém todo o seu histórico, assim como o Padrão. O administrador de um Fleet de Trabalho pode definir o Fleet como Cuidadoso. Veja [Níveis de segurança](security-levels.md).

## Login

Para acessar o painel de uma Machine hospedada, é necessária uma chave de acesso ou uma conta do Google ou Microsoft, além de um código de autenticador.

## Conexões

O artigo de cada conexão explica o que ela lê e o que pode enviar. Você pode desconectar qualquer uma delas a qualquer momento: veja [Conexões](connections.md).

## Ajuda

A Ajuda funciona na sua própria Machine e não pode ver seus dados. Só o assunto de cada pergunta é enviado à equipe da The Machine, nunca o que você escreveu. Veja [Pergunte à Ajuda](help-chat.md#what-the-team-sees).

## Mais informações

- [Segurança](/security): como ela é desenvolvida, o que nossa equipe pode ou não ver e como procuramos problemas.
- [Aviso de privacidade](/privacy) e [termos de processamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

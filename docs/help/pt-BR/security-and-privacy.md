---
title: Segurança e privacidade
area: security
summary: Sua Machine particular, e-mails armazenados com criptografia e nada enviado sem sua autorização. Aqui vai um resumo com links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 87c49f7da0fd43db
---
## Em resumo

- Sua própria Machine: se for hospedada, ela fica na nuvem da UE, só para você e nunca é compartilhada. Ou você pode executá-la no seu próprio computador.
- Não lemos seus e-mails: as mensagens são armazenadas com criptografia, e nossas ferramentas de suporte não conseguem acessá-las.
- Nada é enviado sem sua autorização: ela lê e cria rascunhos; você decide o que será enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não temos IA própria. Seu provedor opera na sua conta e segue os termos dele.
- Aprendizados para a equipe, a menos que você desative o compartilhamento: de vez em quando, algumas dicas gerais, nada pessoal, são verificadas antes de serem enviadas. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você desative o envio: quando algo dá errado, enviamos o tipo de erro e o local no código. Nunca enviamos suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Contagens de uso em uma Machine hospedada: contagens diárias do que você fez, como tarefas abertas ou e-mails enviados, nunca o conteúdo, além do tempo que o painel leva para abrir (somente os tempos de carregamento, no celular ou computador, no app ou no navegador).
- Leve seus dados com você ou exclua tudo: exporte tudo em **Configurações** › **Geral** › **Exportar** ou exclua sua Machine e os backups dela com um botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso é registrado: sempre que alguém da nossa equipe lê o relatório da sua Machine hospedada ou os registros dela. Quem é dono do Fleet e os administradores veem isso em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. O backup é criptografado na sua Machine antes de sair dela e armazenado no Microsoft Azure, nos Países Baixos (UE). Mantemos os últimos 7 backups diários, 4 semanais e 3 mensais, ou seja, cerca de 3 meses. Eles são excluídos quando sua Machine é excluída.

Conseguimos acessá-los? Sim, para restaurar uma Machine que falhou: guardamos a chave separada dos backups. As mensagens incluídas em um backup são criptografadas mais uma vez, com uma segunda chave que também guardamos, mantida em segurança e nunca incluída no backup.

Os backups são uma proteção extra. Por isso, mantenha sua própria cópia do que você não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Mudar para outro computador](moving.md).

No seu próprio computador, nada é copiado automaticamente e não temos nenhuma cópia. Seu backup é uma exportação de **Tudo** protegida por uma frase-senha: guarde-a em outro disco e importe-a para restaurar seus dados. Um backup criptografado todas as noites da sua pasta home também funciona: veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as configurações padrão atuais. **Cuidadoso** não mostra texto nas notificações, não salva logins e compartilha menos informações. Ele mantém todo o seu histórico, como o modo Padrão. O admin de uma Fleet de Trabalho pode deixar o Fleet no modo Cuidadoso. Veja [Níveis de segurança](security-levels.md).

## Login

Para acessar um painel hospedado, você precisa de uma chave de acesso ou fazer login com Google ou Microsoft e usar um código de um app autenticador.

## Conexões

O artigo de cada conexão explica o que ela lê e o que pode enviar. Você pode desconectar qualquer uma delas a qualquer momento: veja [Conexões](connections.md).

## Ajuda

A Ajuda funciona na sua própria Machine e não consegue ver seus dados. Só o tema de cada pergunta é enviado à equipe da The Machine, nunca o que você escreveu. Veja [Pergunte à Ajuda](help-chat.md#what-the-team-sees).

## Mais informações

- [Segurança](/security): como ela é feita, o que nossa equipe pode ou não ver e como procuramos problemas.
- [Aviso de privacidade](/privacy) e [termos de tratamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

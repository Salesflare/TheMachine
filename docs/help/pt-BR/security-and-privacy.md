---
title: Segurança e privacidade
area: security
summary: Uma Machine privada só sua, e-mails armazenados com criptografia e nada enviado sem sua autorização. O resumo, com links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: d9b5b42e4b951fdb
---
## Em resumo

- Sua Machine: se estiver hospedada, ela roda na nuvem da UE, só para você, nunca é compartilhada. Ou você pode rodá-la no seu próprio computador.
- Não lemos seus e-mails: as mensagens são armazenadas com criptografia, e nossas ferramentas de suporte não conseguem acessá-las.
- Nada é enviado sem sua autorização: ela lê e cria rascunhos, mas você decide o que será enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não temos IA própria. Seu provedor funciona na sua conta e segue os termos dele.
- Aprendizados para a equipe, a menos que você desative: de vez em quando, algumas dicas gerais, nada pessoal, revisadas antes de serem enviadas. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você desative: quando algo dá errado, eles mostram o tipo de erro e onde ele ocorreu no código. Nunca incluem suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Contagens de uso em uma Machine hospedada: contagens diárias do que você fez, como tarefas abertas ou e-mails enviados, nunca o conteúdo, e a velocidade de abertura do seu painel (somente tempos de carregamento, no celular ou computador, no app ou navegador).
- Leve seus dados com você ou apague tudo: exporte tudo em **Configurações** › **Geral** ou apague sua Machine e os backups dela com um botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso fica registrado: sempre que alguém da equipe lê o relatório da sua Machine hospedada ou os registros dela. Proprietários do Fleet e administradores veem essas informações em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. O backup é criptografado na sua Machine antes de ser enviado e armazenado no Microsoft Azure, nos Países Baixos (UE). Mantemos os últimos 7 backups diários, 4 semanais e 3 mensais, ou seja, cerca de 3 meses. Eles são apagados quando sua Machine é excluída.

Podemos abri-los? Sim, para restaurar uma Machine que parou de funcionar: ficamos com a chave, separada dos backups. As mensagens em um backup são criptografadas mais uma vez, com uma segunda chave que também fica conosco, guardada em segurança e nunca incluída no backup.

Para ter uma chave sua também, use **Criar chave de recuperação** em **Backup**, em **Configurações** › **Geral** › **Exportar**. Ela é criada na sua Machine e exibida uma única vez, então nunca a vemos. A partir daquela noite, ela permite abrir seu backup e as mensagens sem precisar da nossa ajuda.

Os backups são uma rede de segurança, então mantenha sua própria cópia do que você não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Mudar para outro computador](moving.md).

No seu próprio computador, ative **Backup** em **Configurações** › **Geral** › **Exportar**. Todas as noites, uma cópia criptografada é enviada para outro disco ou servidor escolhido por você, e nós não guardamos nenhuma cópia. Você verá uma chave de recuperação uma única vez: imprima-a ou salve-a longe deste computador. Sem ela, não será possível abrir o backup.

Você também pode exportar **Tudo** usando uma frase secreta: guarde o arquivo em outro disco e importe-o para restaurar seus dados. Veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as configurações padrão atuais. **Cuidadoso** não mostra texto nas notificações, não salva dados de login e compartilha menos. Ele mantém todo o seu histórico, assim como o Padrão. O administrador de um Fleet de Trabalho pode definir o Fleet como Cuidadoso. Veja [Níveis de segurança](security-levels.md).

## Login

Para acessar um painel hospedado, é preciso usar uma chave de acesso ou fazer login com Google ou Microsoft e inserir um código de autenticação.

## Conexões

O artigo de cada conexão informa o que ela lê e o que pode enviar. Você pode desconectar qualquer uma delas quando quiser. Veja [Conexões](connections.md).

## Ajuda

A Ajuda funciona na sua própria Machine e não pode ver seus dados. Só o assunto de cada pergunta é enviado para a equipe da The Machine, nunca o que você escreveu. Veja [Pergunte à Ajuda](help-chat.md#what-the-team-sees).

## Mais

- [Segurança](/security): como ela foi criada, o que nossa equipe pode ou não ver e como verificamos se há problemas.
- [Aviso de privacidade](/privacy) e [termos de processamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

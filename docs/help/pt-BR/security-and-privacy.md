---
title: Segurança e privacidade
area: security
summary: Sua Machine privada, e-mails armazenados com criptografia e nada enviado sem sua autorização. O essencial, com links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 05bbc8a2f16d036d
---
## Em resumo

- Sua própria Machine: uma hospedada fica na nuvem da UE, só para você, nunca é compartilhada. Ou use-a no seu próprio computador.
- Não lemos seus e-mails: as mensagens são armazenadas com criptografia, e nossas ferramentas de suporte não conseguem abri-las.
- Nada é enviado sem sua autorização: ela lê e cria rascunhos, mas você decide o que será enviado. Veja [Fazer](do-it.md).
- Seus dados não são usados para treinar IA: não temos IA própria. Seu provedor funciona na sua conta e segue os termos dele.
- Aprendizados para a equipe, a menos que você desative o compartilhamento: de vez em quando, algumas dicas gerais, nada pessoal, são verificadas antes de serem enviadas. Veja [Compartilhar aprendizados](share-learnings.md).
- Relatórios de erro, a menos que você desative o envio: quando algo dá errado, registramos o tipo de erro e onde ele ocorreu no código. Nunca suas mensagens, nomes ou endereços. Veja [Relatórios de erro](error-reports.md).
- Contagens de uso em uma Machine hospedada: contagens diárias do que você fez (como tarefas abertas ou e-mails enviados), nunca o conteúdo, e a velocidade com que o painel abre (só os tempos de carregamento, no celular ou computador, no app ou navegador).
- Leve seus dados com você ou exclua-os: exporte tudo em **Configurações** › **Geral** ou exclua sua Machine e os backups dela com um botão. Veja [Cancelar ou excluir](cancel-and-delete.md).
- Nosso acesso fica registrado: sempre que alguém da nossa equipe lê o relatório ou os registros da sua Machine hospedada. Quem é dono ou administra o Fleet pode ver isso em **Atividade**. Veja [Fleets](fleet.md).

## Backups

Uma Machine hospedada faz backup dos seus dados todas as noites. O backup é criptografado na sua Machine antes de sair dela e fica armazenado no Microsoft Azure, nos Países Baixos (UE). Mantemos os últimos 7 backups diários, 4 semanais e 3 mensais, ou seja, cerca de 3 meses. Eles são excluídos quando sua Machine é excluída.

Podemos abri-los? Sim, para restaurar uma Machine que parou de funcionar: guardamos a chave separada dos backups. As mensagens em um backup são criptografadas novamente com uma segunda chave, que também guardamos, mantemos lacrada e nunca incluímos no backup.

Para também ter uma chave sua, use **Criar chave de recuperação** em **Backup**, em **Configurações** › **Geral** › **Exportar**. Ela é criada na sua Machine e aparece uma única vez, então nunca a vemos. A partir dessa noite, ela permite abrir seu backup e as mensagens nele sem nós.

Os backups são uma rede de segurança, então mantenha uma cópia própria do que você não pode perder: **Tudo**, em **Configurações** › **Geral** › **Exportar**. Veja [Mudar para outro computador](moving.md).

No seu próprio computador, ative **Backup** em **Configurações** › **Geral** › **Exportar**. Todas as noites, uma cópia criptografada é enviada para outro disco ou servidor que você escolher, e nós não ficamos com nenhuma cópia. Você verá uma chave de recuperação uma única vez: imprima-a ou salve-a longe deste computador. Sem ela, não será possível abrir o backup.

Uma restauração nunca reativa o que foi desativado depois do backup. O que foi mantido como estava no backup aparece em **Backup**, pelo nome: escolha **Manter** ou **Restaurar** para cada item.

Uma exportação de **Tudo** com uma frase-senha também funciona: mantenha-a em outro disco e importe-a para restaurar. Veja [Primeiros passos](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Níveis de segurança

**Padrão** mantém as configurações padrão atuais. **Cuidadoso** não mostra texto nas notificações, não salva logins e compartilha menos. Ele mantém todo o seu histórico, como o Padrão. Quem administra um Fleet de Trabalho pode definir o Fleet como Cuidadoso. Veja [Níveis de segurança](security-levels.md).

## Acesso

Para acessar um painel hospedado, é preciso usar uma chave de acesso ou entrar com Google ou Microsoft e informar um código de autenticação.

## Conexões

O artigo de cada conexão informa o que ela lê e o que pode enviar. Você pode desconectar qualquer uma a qualquer momento: veja [Conexões](connections.md).

## Ajuda

A Ajuda funciona na sua própria Machine e não consegue ver seus dados. Só o tema de cada pergunta é enviado para a equipe da The Machine, nunca o que você escreveu. Veja [Pergunte à Ajuda](help-chat.md#what-the-team-sees).

## Mais informações

- [Segurança](/security): como ela é desenvolvida, o que nossa equipe pode ou não ver e como verificamos se há problemas.
- [Aviso de privacidade](/privacy) e [termos de processamento de dados](/dpa).
- Encontrou um problema de segurança? Veja a [política de segurança](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).

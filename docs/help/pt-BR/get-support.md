---
title: Fale com o suporte
area: troubleshooting
summary: Relate um bug pelo painel, escreva para a gente ou permita que nossa equipe consulte sua Machine por um dia.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 3ecee5046f94d791
---
## Escreva para a gente

Envie um e-mail para support@themachine.computer. Uma pessoa vai responder.

## Relatar um bug

Abra **Ajuda** e toque em **Relatar um bug**. Uma mensagem de erro também tem um botão **Relatar um bug**.

1. Conte o que deu errado.
2. Adicione uma captura de tela, se ajudar: toque em **Tirar uma captura de tela** do painel ou em **Anexar uma imagem**.
3. Deixe **Incluir um relatório de suporte** ativado, se puder. O relatório inclui versões, verificações e erros recentes, mas não inclui mensagens, chaves nem endereços. Ele também permite que nossa equipe consulte os registros e as configurações da sua Machine por 24 horas. Consulte [Acesso de suporte](get-support.md#support-access). Se você desmarcar a opção, só enviaremos o que escreveu e a captura de tela.
4. Toque em **Enviar**. O formulário fecha na hora, e o relatório de suporte é enviado automaticamente em seguida.

A partir daí, cuidamos de tudo. Uma Machine auto-hospedada pode enviar um relatório quando está na Network. Caso contrário, escreva para a gente.

Você também pode simplesmente contar à sua Machine no chat que algo está errado. Ela abre **Relatar um bug** para você, com suas palavras e um breve resumo preenchidos. Nada é enviado até você tocar em **Enviar**.

Quando corrigimos um bug que você relatou e sua Machine instala a correção, avisamos uma vez: com uma mensagem curta no painel e um e-mail breve. Uma Machine auto-hospedada recebe o aviso quando está na Network. Nesse caso, o e-mail chega assim que a versão com a correção é lançada e explica como atualizar agora e se sua Machine vai se atualizar sozinha esta noite. A mensagem no painel aparece depois que ela instala a correção.

A mensagem pergunta se agora está tudo certo. Toque em **Funciona agora** ou em **Ainda não está certo** para contar o que ainda não está funcionando. Se ajudar, anexe uma imagem. Isso é enviado para a gente como um novo relatório, vinculado ao primeiro. Toque em **×** para fechar a mensagem sem responder.

Se estiver offline ou enviar vários relatórios seguidos, não se preocupe: seu relatório não se perde. Sua Machine o guarda e envia mais tarde, automaticamente. Até lá, ele aparece em **Aguardando envio**.

## Acesso de suporte

Nossa equipe pode consultar sua Machine por você, mas só depois que você permitir. Se você relatar um bug com **Incluir um relatório de suporte** ativado, o acesso é liberado quando você toca em **Enviar**. No seu próprio computador, sua Machine precisa estar [pareada à sua conta](friends.md).

- Acesso somente para leitura: registros, configurações, versões, como cada conexão sincroniza e erros recentes, com os dados removidos como no relatório de suporte. Nunca inclui suas mensagens, chaves, senhas nem quem são seus contatos.
- O acesso só é liberado depois que sua conta confirma e é desativado imediatamente na sua Machine. Ele termina sozinho após 24 horas. Enquanto estiver ativo, você pode conferir em **Configurações**, **Segurança**. Toque em **Desativar** para encerrar o acesso na hora.
- Cada consulta aparece em **Configurações**, **Atividade**, com o horário. Consulte [Atividade](activity.md).

## No seu próprio computador

Execute `assistant support-bundle`. O comando salva um arquivo com versões, as verificações de `assistant doctor`, registros recentes e suas configurações, sem chaves, tokens, senhas nem endereços. Confira o arquivo e envie para quem estiver ajudando você.

Para relatar um bug no app de código aberto, abra uma issue no [GitHub](https://github.com/Salesflare/TheMachine/issues), usando apenas dados fictícios.

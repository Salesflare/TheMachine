---
title: Fale com o suporte
area: troubleshooting
summary: Relate um bug pelo painel, escreva para a gente ou deixe nossa equipe analisar sua Machine por um dia.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 8cb27bcdaf480788
---
## Fale com a gente

Envie um e-mail para support@themachine.computer. Uma pessoa responde.

## Relatar um bug

Abra **Ajuda** e toque em **Relatar um bug**. Uma mensagem de erro também tem um botão **Relatar um bug**.

1. Conte o que deu errado.
2. Adicione uma captura de tela, se ajudar: toque em **Tirar uma captura de tela** no painel ou em **Anexar uma imagem**.
3. Se puder, deixe **Incluir um relatório de suporte** ativado. Ele inclui versões, verificações e erros recentes, sem mensagens, chaves ou endereços, e permite que nossa equipe leia os logs e as configurações da sua Machine por 24 horas. Consulte [Acesso do suporte](get-support.md#support-access). Se desmarcar essa opção, só serão enviados o que você escreveu e a captura de tela.
4. Toque em **Enviar**. O formulário fecha na hora, e o relatório de suporte é enviado em seguida, automaticamente.

A partir daí, cuidamos do resto. Uma Machine auto-hospedada pode enviar um relatório quando está na Network. Caso contrário, escreva para a gente.

Ou conte para sua Machine no chat que algo está errado. Ela abre **Relatar um bug** para você, com suas palavras e um breve resumo já preenchidos. Nada é enviado até você tocar em **Enviar**.

Quando corrigimos um bug que você relatou e sua Machine aplica a correção, avisamos você uma vez: com uma mensagem curta no painel e um e-mail breve. Uma Machine auto-hospedada fica sabendo quando está na Network. Nesse caso, o e-mail chega assim que a versão com a correção é lançada, com instruções para atualizar agora e informações sobre se sua Machine vai atualizar sozinha hoje à noite. A mensagem no painel aparece depois que ela aplica a correção.

A mensagem pergunta se agora está tudo certo. Toque em **Funciona agora** ou em **Ainda não está certo** para contar o que ainda está errado, e adicione uma imagem se ajudar. Isso é enviado para a gente como um novo relatório, vinculado ao primeiro. **×** fecha a mensagem sem enviar uma resposta.

Se estiver offline ou enviar vários relatórios em sequência, nada será perdido. Sua Machine os guarda e envia depois, automaticamente. Até lá, eles aparecem em **Aguardando envio**.

## Acesso do suporte

Nossa equipe pode analisar sua Machine, mas só depois que você autorizar. Quando você relata um bug com **Incluir um relatório de suporte** ativado, o acesso é ativado quando toca em **Enviar**. No seu próprio computador, sua Machine precisa estar [pareada à sua conta](friends.md).

- Somente leitura: logs, configurações, versões, como cada conexão sincroniza e erros recentes, com os dados sensíveis removidos como no relatório de suporte. Nunca inclui suas mensagens, chaves, senhas ou quem são seus contatos.
- O acesso só é ativado depois da confirmação da sua conta e pode ser desativado na sua Machine a qualquer momento. Ele termina automaticamente após 24 horas. Enquanto estiver ativo, você pode ver isso em **Configurações**, **Segurança**. Toque em **Desativar** para encerrar o acesso na hora.
- Cada acesso fica listado em **Configurações**, **Atividade**, com a data e a hora. Consulte [Atividade](activity.md).

## No seu próprio computador

Execute `assistant support-bundle`. Ele salva um arquivo com versões, as verificações de `assistant doctor`, logs recentes e suas configurações, sem chaves, tokens, senhas ou endereços. Confira o arquivo e envie para quem estiver ajudando você.

Para relatar um bug no app de código aberto, abra uma issue no [GitHub](https://github.com/Salesflare/TheMachine/issues), usando apenas dados fictícios.

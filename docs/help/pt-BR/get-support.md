---
title: Fale com o suporte
area: troubleshooting
summary: Relate um bug pelo painel, escreva para nós ou deixe nossa equipe acessar sua Machine por um dia.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
order: 9
translated: a044791932ae3291
---
## Escreva para nós

Envie um e-mail para support@themachine.computer. Uma pessoa responde.

## Relatar um bug

Abra **Ajuda** e toque em **Relatar um bug**. Uma mensagem de erro também tem um botão **Relatar um bug**.

1. Conte o que deu errado.
2. Adicione uma captura de tela, se ajudar: toque em **Tirar uma captura de tela** do painel ou em **Anexar uma imagem**.
3. Deixe **Incluir um relatório de suporte** ativado, se puder. Isso inclui versões, verificações e erros recentes, sem mensagens, chaves ou endereços, e permite que nossa equipe leia os registros e as configurações da sua Machine por 24 horas. Consulte [Acesso de suporte](get-support.md#support-access). Se desmarcar, só serão enviados o que você escreveu e a captura de tela.
4. Toque em **Enviar**. O formulário fecha na hora, e o relatório de suporte é enviado automaticamente em seguida.

Depois, cuidamos de tudo. Uma Machine hospedada por você pode enviar um relatório quando estiver na Network. Caso contrário, escreva para nós.

Ou simplesmente conte à sua Machine pelo chat que algo está errado. Ela abre **Relatar um bug** para você, com suas palavras e um breve resumo preenchidos. Nada é enviado até você tocar em **Enviar**.

Quando corrigimos um bug que você relatou e sua Machine recebe a correção, avisamos uma vez: com uma frase curta no painel e um e-mail breve. Uma Machine hospedada por você fica sabendo quando está na Network. Nesse caso, o e-mail chega assim que a versão com a correção é lançada, com instruções para atualizar agora e informações sobre se sua Machine vai se atualizar sozinha esta noite. A mensagem no painel aparece quando ela recebe a correção.

A mensagem pergunta se agora está tudo certo. Toque em **Funciona agora** ou em **Ainda não está certo** para contar o que ainda está errado. Se ajudar, inclua uma imagem. Isso será enviado para nós como um novo relatório, vinculado ao primeiro. **×** fecha a mensagem sem enviar uma resposta.

Está sem conexão ou enviou vários relatórios seguidos? Seu relatório não se perde. Sua Machine guarda o relatório e o envia automaticamente mais tarde. Até lá, ele aparece em **Aguardando envio**.

## Acesso de suporte

Nossa equipe pode acessar sua Machine para ajudar, mas só depois que você autorizar. Ao relatar um bug com **Incluir um relatório de suporte** ativado, o acesso é ativado quando você toca em **Enviar**. No seu próprio computador, sua Machine precisa estar [conectada à sua conta](friends.md).

- Somente para leitura: registros, configurações, versões, como cada conexão sincroniza e erros recentes, com dados removidos como no relatório de suporte. Nunca suas mensagens, chaves, senhas ou a identidade dos seus contatos.
- O acesso só é ativado depois que sua conta confirma, e pode ser desativado imediatamente na sua Machine. Ele termina automaticamente após 24 horas. Enquanto estiver ativado, você pode ver isso em **Configurações**, **Segurança**. Toque em **Desativar** para encerrar o acesso na hora.
- Cada acesso fica registrado em **Configurações**, **Atividade**, com a data e a hora. Consulte [Atividade](activity.md).

## No seu próprio computador

Execute `assistant support-bundle`. O comando salva um arquivo com versões, as verificações de `assistant doctor`, registros recentes e suas configurações, sem chaves, tokens, senhas ou endereços. Confira o arquivo e envie para quem estiver ajudando você.

Para relatar um bug no app de código aberto, abra uma issue no [GitHub](https://github.com/Salesflare/TheMachine/issues), usando apenas dados fictícios.

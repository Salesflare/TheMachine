---
title: Fale com o suporte
area: troubleshooting
summary: Relate um bug pelo painel, escreva para a gente ou deixe nossa equipe analisar sua Machine por um dia.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 06b58e830789e37b
---
## Escreva para a gente

Envie um e-mail para support@themachine.computer. Uma pessoa vai responder.

## Relate um bug

Abra **Ajuda** e toque em **Relatar um bug**. Uma mensagem de erro também tem um botão **Relatar um bug**.

1. Conte o que deu errado.
2. Se ajudar, adicione uma captura de tela: toque em **Tirar uma captura de tela** do painel ou em **Anexar uma imagem**.
3. Se puder, deixe **Incluir um relatório de suporte** ativado. Ele adiciona versões, verificações e erros recentes, sem mensagens, chaves ou endereços, e permite que nossa equipe leia os registros e as configurações da sua Machine por 24 horas. Consulte [Acesso do suporte](get-support.md#support-access). Se você desmarcar a opção, só serão enviados o que escreveu e a captura de tela.
4. Toque em **Enviar**. O formulário fecha na hora, e o relatório de suporte é enviado automaticamente.

A partir daí, cuidamos do resto. Uma Machine auto-hospedada pode enviar o relatório quando está na Network. Caso contrário, o formulário avisa, e **Escrever um e-mail** abre um e-mail para a gente com o que você escreveu.

Ou simplesmente conte à sua Machine no chat que algo está errado. Ela abre **Relatar um bug** para você, com suas palavras e um breve resumo preenchidos. Nada é enviado até você tocar em **Enviar**.

Quando corrigirmos um bug que você relatou e sua Machine executar a correção, avisaremos uma vez: com uma mensagem curta no painel e um e-mail breve. Uma Machine auto-hospedada fica sabendo quando está na Network. Nesse caso, o e-mail chega assim que a versão com a correção é lançada e informa como atualizar agora e se sua Machine vai atualizar sozinha esta noite. A mensagem no painel aparece quando ela executar a correção.

A mensagem pergunta se agora está tudo funcionando. Toque em **Funciona agora** ou em **Ainda não está certo** para contar o que continua errado, com uma imagem se ajudar. Isso será enviado para a gente como um novo relato, vinculado ao primeiro. **×** fecha a mensagem sem enviar uma resposta.

Se estiver offline ou tiver enviado vários relatos seguidos, o seu não será perdido. Sua Machine guarda o relato e envia mais tarde, automaticamente. Até lá, ele aparece em **Aguardando envio**.

## Acesso do suporte

Nossa equipe pode analisar sua Machine, mas só depois que você autorizar. Ao relatar um bug com **Incluir um relatório de suporte** ativado, o acesso é habilitado quando você toca em **Enviar**. No seu próprio computador, sua Machine precisa estar [conectada à sua conta](friends.md).

- Somente para leitura: registros, configurações, versões, como cada conexão sincroniza e erros recentes, com dados sensíveis removidos, como no relatório de suporte. Nunca suas mensagens, chaves, senhas ou a identidade dos seus contatos.
- O acesso só é habilitado depois que sua conta confirma, e pode ser desativado na sua Machine a qualquer momento. Ele termina automaticamente depois de 24 horas. Enquanto estiver ativo, você pode vê-lo em **Configurações**, **Segurança**. Toque em **Desativar** para encerrá-lo agora.
- Cada acesso aparece em **Configurações**, **Atividade**, com a data e a hora. Consulte [Atividade](activity.md).

## No seu próprio computador

Execute `assistant support-bundle`. O comando salva um arquivo com versões, as verificações de `assistant doctor`, registros recentes e suas configurações, sem chaves, tokens, senhas ou endereços. Confira o arquivo e envie para quem estiver ajudando você.

Para relatar um bug no app de código aberto, abra uma issue no [GitHub](https://github.com/Salesflare/TheMachine/issues), usando apenas dados fictícios.

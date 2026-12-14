---
title: Fale com o suporte
area: troubleshooting
summary: Relate um bug pelo painel, escreva para nós ou deixe nossa equipe analisar sua Machine por um dia.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: f1bd4eb2de1b8794
---
## Escreva para nós

Envie um e-mail para support@themachine.computer. Uma pessoa responde.

Em uma Machine hospedada, o rodapé do painel tem a opção "Algo deu errado?", que abre o formulário **Relatar um problema** da sua conta.

## Relatar um bug

Abra **Ajuda** e toque em **Relatar um bug**. Uma mensagem de erro também tem um botão **Relatar um bug**.

1. Conte o que aconteceu.
2. Adicione uma captura de tela, se ajudar: **Tirar uma captura de tela** do painel ou **Anexar uma imagem**.
3. Se puder, deixe **Incluir um relatório de suporte** ativado. Ele inclui versões, verificações e erros recentes, sem mensagens, chaves ou endereços, e permite que nossa equipe veja os registros e as configurações da sua Machine por 24 horas. Consulte [Acesso de suporte](get-support.md#support-access). Se a opção estiver desmarcada, só serão enviados o que você escreveu e a captura de tela.
4. Toque em **Enviar**. O formulário fecha na hora, e o relatório de suporte é enviado automaticamente.

Depois disso, cuidamos do assunto. Uma Machine auto-hospedada pode enviar um relatório quando está na Network. Caso contrário, escreva para nós.

Ou simplesmente conte à sua Machine no chat que algo está errado. Ela abre **Relatar um bug** para você, com o que escreveu e um breve resumo já preenchidos. Nada é enviado até você tocar em **Enviar**.

Quando corrigirmos um bug que você relatou e sua Machine aplicar a correção, avisaremos uma vez: com uma mensagem curta no painel e um e-mail breve. Uma Machine auto-hospedada recebe o aviso quando está na Network. Nesse caso, o e-mail chega assim que a versão com a correção é lançada, com instruções para atualizar agora e informações sobre se sua Machine será atualizada automaticamente esta noite. A mensagem no painel aparece depois que ela aplicar a correção.

A mensagem pergunta se agora está tudo funcionando. Toque em **Funciona agora** ou em **Ainda não está certo** para contar o que ainda não está certo. Se ajudar, inclua uma imagem. Isso será enviado para nós como um novo relatório, vinculado ao primeiro. **×** fecha a mensagem sem enviar uma resposta.

Está sem conexão ou enviou vários relatórios seguidos? Seu relatório não será perdido. Sua Machine vai guardá-lo e enviá-lo automaticamente mais tarde. Até lá, ele aparece em **Aguardando envio**.

## Acesso de suporte

Nossa equipe pode analisar sua Machine, mas só com sua autorização. Ao relatar um bug com **Incluir um relatório de suporte** ativado, o acesso é habilitado quando você toca em **Enviar**. No seu próprio computador, sua Machine precisa estar [pareada com sua conta](friends.md).

- Somente leitura: registros, configurações, versões, como cada conexão sincroniza e erros recentes, com dados removidos como no relatório de suporte. Nunca inclui suas mensagens, chaves, senhas ou quem são seus contatos.
- O acesso só é habilitado depois que sua conta confirma a autorização e é desativado imediatamente na sua Machine. Ele termina automaticamente após 24 horas. Enquanto estiver ativo, você pode vê-lo em **Configurações**, **Segurança**. Toque em **Desativar** para encerrar o acesso na hora.
- Cada acesso aparece em **Configurações**, **Atividade**, com a data e a hora. Consulte [Atividade](activity.md).

## No seu próprio computador

Execute `assistant support-bundle`. Ele salva um arquivo com versões, as verificações de `assistant doctor`, registros recentes e suas configurações, sem chaves, tokens, senhas ou endereços. Confira o arquivo e envie para quem estiver ajudando você.

Para relatar um bug no app de código aberto, abra uma issue no [GitHub](https://github.com/Salesflare/TheMachine/issues) usando apenas dados fictícios.

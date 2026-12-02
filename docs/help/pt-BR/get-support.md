---
title: Fale com o suporte
area: troubleshooting
summary: Relate um bug pelo painel, escreva para a gente ou permita que nossa equipe veja sua Machine por um dia.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: 7b7407ccd97daf31
---
## Escreva para a gente

Envie um e-mail para support@themachine.computer. Uma pessoa vai responder.

Em uma Machine hospedada, o rodapé do painel tem a opção "Algo está errado?", que abre o formulário **Relatar um problema** da sua conta.

## Relatar um bug

Abra **Ajuda** e toque em **Relatar um bug**. Uma mensagem de erro também tem um botão **Relatar um bug**.

1. Conte o que deu errado.
2. Se ajudar, adicione uma captura de tela: **Tirar uma captura de tela** do painel ou **Anexar uma imagem**.
3. Se puder, deixe **Incluir um relatório de suporte** ativado. Ele inclui versões, verificações e erros recentes, sem mensagens, chaves ou endereços, e permite que nossa equipe leia os registros e as configurações da sua Machine por 24 horas. Consulte [Acesso do suporte](get-support.md#support-access). Se desmarcar essa opção, só serão enviados o que você escreveu e a captura de tela.
4. Toque em **Enviar**. O formulário fecha na hora, e o relatório de suporte é enviado automaticamente.

A partir daí, cuidamos do resto. Uma Machine auto-hospedada pode enviar um relatório quando estiver na Network. Caso contrário, escreva para a gente.

Ou conte à sua Machine pelo chat que algo está errado. Ela abre **Relatar um bug** para você, preenchido com suas palavras e um breve resumo. Nada é enviado até você tocar em **Enviar**.

Quando corrigimos um bug que você relatou e sua Machine aplica a correção, avisamos você uma vez: com uma mensagem curta no painel e um e-mail curto. Uma Machine auto-hospedada fica sabendo quando está na Network.

A mensagem pergunta se agora está funcionando mesmo. Toque em **Funciona agora** ou em **Ainda não está certo** para contar o que ainda não está certo. Se ajudar, inclua uma imagem. Isso é enviado para a gente como um novo relatório, vinculado ao primeiro. **×** fecha a mensagem sem enviar uma resposta.

Sua Machine está offline ou você enviou vários relatórios em sequência? Seu relatório não será perdido. Sua Machine o mantém e envia mais tarde automaticamente. Até lá, ele aparece em **Aguardando envio**.

## Acesso do suporte

Nossa equipe pode verificar sua Machine, mas só depois que você permitir. Quando você relata um bug com **Incluir um relatório de suporte** ativado, o acesso é liberado ao tocar em **Enviar**. No seu próprio computador, sua Machine precisa estar [conectada à sua conta](friends.md).

- Somente leitura: registros, configurações, versões, como cada conexão sincroniza e erros recentes, com os mesmos dados removidos que no relatório de suporte. Nunca suas mensagens, chaves, senhas ou quem são seus contatos.
- O acesso é ativado somente depois que sua conta confirma e desativado imediatamente na sua Machine. Ele termina automaticamente após 24 horas. Enquanto estiver ativo, aparece em **Configurações**, **Segurança**. Toque em **Desativar** para encerrá-lo agora.
- Cada acesso aparece em **Configurações**, **Atividade**, com o horário. Consulte [Atividade](activity.md).

## No seu próprio computador

Execute `assistant support-bundle`. O comando salva um arquivo com versões, as verificações de `assistant doctor`, registros recentes e suas configurações, sem chaves, tokens, senhas ou endereços. Confira o arquivo e envie para quem estiver ajudando você.

Para relatar um bug no app de código aberto, abra um issue no [GitHub](https://github.com/Salesflare/TheMachine/issues), usando apenas dados fictícios.

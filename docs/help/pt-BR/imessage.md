---
title: iMessage
area: connections
summary: Seus chats de iMessage e SMS do app Mensagens no Mac. As respostas só são enviadas depois da sua aprovação.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, machine/sending/imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 1d22eee6bb1ec0bf
---
## O que ela lê

Seus chats e grupos no app Mensagens do Mac, tanto iMessage quanto SMS. O app Mensagens mantém as conversas no Mac, e sua Machine as lê por lá, sem fazer alterações. Ela começa pela semana anterior à conexão e, depois, lê as mensagens novas assim que chegam.

Cada conversa é identificada pelo nome: o nome do grupo ou de seus participantes, o nome da pessoa nos seus Contatos ou, se não houver, o número ou endereço dela. Os grupos e os chats privados são identificados como tal.

Na [Caixa de entrada](inbox.md), as marcas ao lado do horário mostram quando uma mensagem que você enviou foi entregue e lida.

Fotos, mensagens de voz e arquivos aparecem identificados pelo tipo, como "Enviou uma foto", nunca com o conteúdo. Nenhum arquivo sai do Mac. As reações Tapback aparecem na mensagem correspondente. Códigos de uso único não são recebidos. Nenhuma mensagem é marcada como lida.

## O que ela pode enviar

Enviar uma mensagem de texto em uma conversa existente, pelo app Mensagens no Mac. Cada mensagem aguarda sua aprovação, com o mesmo prazo para cancelar que nos outros chats. Ela nunca inicia uma conversa nova nem envia reações Tapback.

Na primeira vez, o macOS pergunta se a The Machine pode controlar o app Mensagens. Selecione **OK**.

iMessage fica em **Pessoal** até você mudar para **Trabalho** no cartão. Um chat sobre trabalho também conta como Trabalho depois que sua Machine avalia o assunto.

## Conectar

Em **Conexões**, selecione **+ Adicionar** e depois **iMessage (Mac)**.

### O app para computador

Para uma Machine hospedada ou que roda no Linux ou Windows.

1. Instale o [app para computador da The Machine](desktop-app.md) no Mac e entre na sua Machine.
2. Abra **Configurações** e ative **iMessage**.
3. Conceda Acesso Total ao Disco, conforme as instruções na tela.

O app lê as mensagens novas a cada 30 segundos enquanto o Mac está ligado. A versão do app para computador da Mac App Store não consegue ler o app Mensagens. Use a versão do site.

### Uma Machine neste Mac

Quando sua Machine roda no próprio Mac, **+ Adicionar** mostra **Este Mac**. Conceda Acesso Total ao Disco ao programa em que sua Machine roda e selecione **Configurar**. Ou execute `assistant connect imessage` no terminal.

## Acesso Total ao Disco

O macOS protege o app Mensagens com o Acesso Total ao Disco. Abra Ajustes do Sistema, **Privacidade e Segurança**, **Acesso Total ao Disco** e ative a The Machine (ou o programa em que sua Machine roda). Depois, volte ao app ou selecione **Configurar** novamente.

## Substitui seu próprio conector

Se você criou seu próprio conector de iMessage, este vai substituí-lo. Os dados que o conector anterior trouxe continuam disponíveis, e nada é importado duas vezes: este começa pela mensagem mais recente.

## Seu Mac não está conectado

Quando o Mac está em repouso, desligado ou com o app fechado, o cartão mostra **Seu Mac não está conectado**. Nada se perde: quando o Mac voltar a ficar disponível, o app lê o que chegou nesse meio-tempo. Uma resposta que você aprovar enquanto o Mac estiver indisponível não será enviada. Envie-a novamente quando o Mac voltar.

## Remover

Em **Conexões**, abra o iMessage, selecione **Detalhes** e depois **Desconectar**. Em seguida, desative **iMessage** em **Configurações** no app para computador.

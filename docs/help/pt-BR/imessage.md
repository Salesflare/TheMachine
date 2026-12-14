---
title: iMessage
area: connections
summary: Seus chats do iMessage e SMS no Messages do Mac. As respostas só são enviadas depois da sua aprovação.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 1f4b11e800021c15
---
## O que a conexão lê

Seus chats e grupos no Messages do Mac, tanto do iMessage quanto por SMS. O Messages mantém as conversas no Mac, então a leitura é feita lá e não altera nada. A conexão começa pela semana anterior à configuração e, depois, lê as novas mensagens conforme elas chegam.

Cada conversa é identificada pelo nome do grupo ou de seus participantes, pelo nome da pessoa nos Contatos ou, se não houver, pelo número ou endereço. As conversas em grupo e privadas são identificadas como tal.

Na [Caixa de entrada](inbox.md), as marcas de seleção ao lado do horário mostram quando uma mensagem que você enviou foi entregue e lida.

Fotos, mensagens de voz e arquivos aparecem identificados pelo tipo ("Enviou uma foto"), sem mostrar o conteúdo. Nenhum arquivo sai do Mac. As reações Tapback aparecem na mensagem correspondente. Códigos de uso único não são recebidos. Nada é marcado como lido.

## O que a conexão pode enviar

A conexão pode enviar uma mensagem de texto em uma conversa existente pelo Messages do Mac. Cada mensagem aguarda sua aprovação, com o mesmo prazo para cancelar que nos outros chats. Ela nunca inicia uma conversa nova e não pode enviar reações Tapback.

Na primeira vez, o macOS pergunta se a The Machine pode controlar o Messages. Selecione **OK**.

iMessage é Pessoal até você mudar para Trabalho no cartão da conexão. Um chat sobre trabalho também conta como Trabalho depois que sua Machine identifica o assunto.

## Conectar

Em **Conexões**, selecione **+ Adicionar** e depois **iMessage (Mac)**.

### O app para desktop

Para uma Machine hospedada ou que funciona no Linux ou Windows.

1. Instale o [app para desktop da The Machine](desktop-app.md) no Mac e entre na sua Machine.
2. Abra **Configurações** e ative **iMessage**.
3. Conceda Acesso Total ao Disco, conforme indicado.

O app lê as novas mensagens a cada 30 segundos enquanto o Mac está ligado. O app para Mac da Mac App Store não consegue ler o Messages. Use o app do site.

### Uma Machine neste Mac

Quando sua Machine funciona no próprio Mac, **+ Adicionar** mostra **Este Mac**. Conceda Acesso Total ao Disco ao programa usado pela sua Machine e selecione **Configurar**. Ou execute `assistant connect imessage` no terminal.

## Acesso Total ao Disco

O macOS protege o Messages com o Acesso Total ao Disco. Abra Ajustes do Sistema, **Privacidade e Segurança**, **Acesso Total ao Disco** e ative a The Machine (ou o programa usado pela sua Machine). Depois, volte ao app ou selecione **Configurar** novamente.

## Substituir uma conexão própria

Se você criou sua própria conexão do iMessage, esta vai substituí-la. O conteúdo que a conexão anterior trouxe continua disponível, e nada será importado duas vezes: esta começa pela mensagem mais recente.

## Seu Mac não está conectado

Quando o Mac está em repouso, desligado ou com o app fechado, o cartão mostra **Seu Mac não está conectado**. Nada se perde: quando o Mac voltar a ficar disponível, o app lê o que chegou nesse meio-tempo. Uma resposta aprovada enquanto o Mac está indisponível não é enviada. Envie-a novamente quando o Mac voltar.

## Remover a conexão

Acesse **Conexões**, abra iMessage e selecione **Detalhes** e depois **Desconectar**. Em seguida, desative **iMessage** em **Configurações** no app para desktop.

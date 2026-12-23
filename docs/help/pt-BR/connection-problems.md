---
title: Uma conexão precisa de ajuda
area: troubleshooting
summary: Uma fonte indica que precisa da sua ajuda ou parou de trazer informações. Veja o que fazer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: af9a2cc691f572ce
---
## Confira o status

Abra **Conexões**. Cada fonte mostra como está:

- **Reconectando automaticamente**: uma falha rápida. A fonte tenta de novo sozinha.
- **Aguardando a primeira sincronização**: acabou de conectar. Aguarde alguns minutos.
- **Lê novamente às** 07:00: X e LinkedIn só leem dados durante o dia. Não é preciso fazer nada.
- **Ainda não configurado**: ninguém entrou nessa conta por aqui ainda. Toque em **Conectar**. A conexão começa em até um minuto.
- **Precisa da sua ajuda**: abra **Detalhes**. Lá você encontra o que deu errado e o que fazer.
- **Bloqueado pela sua organização**: as regras da Microsoft da sua empresa impedem o acesso da The Machine. Fale com o administrador. Veja [Se sua organização bloquear o acesso](microsoft.md#if-your-organization-blocks-it).
- **Celular desconectado**: seu celular Android não está se conectando à sua Machine. Abra o app da The Machine nele ou o app OpenClaw, se você conectou por esse app.

Uma fonte que não traz informações por mais tempo que o normal mostra **Aguardando uma nova sincronização**. Esse status desaparece sozinho quando uma sincronização é concluída.

O número em **Conexões** conta apenas as fontes que precisam da sua ajuda.

## Soluções comuns

- "Entre novamente no Google" (ou na Microsoft): uma **Reconectar** restabelece todas as fontes dessa conta, como Gmail e Calendário.
- "precisa que você entre novamente": toque em **Reconectar** e entre na conta.
- "precisa de um programa que não está neste computador": execute o comando no cartão da fonte em um terminal nesse computador. Ele informa o que instalar ou encontra um programa que mudou de lugar.
- A Microsoft ainda está configurando o acesso: a fonte tenta de novo sozinha.
- "Conecte o Microsoft To Do novamente" (ou outra fonte): toque em **Reconectar** e entre na conta.
- "recusou uma solicitação", "Não foi possível ler" ou "Não foi possível acessar": a fonte tenta de novo sozinha. Se a mensagem continuar aparecendo, envie um relatório em **Ajuda**, **Relatar um bug**.
- Slack ou Zoom: toque em **Reconectar**. Se a conexão for antiga, toque em **Entrar com Slack** ou **Entrar com Zoom** e use a mesma conta.
- Android: abra o app OpenClaw no celular e permita o acesso às notificações.

No seu próprio computador, `assistant doctor` verifica todas as fontes e informa como corrigir cada problema.

Ainda não conseguiu resolver? Veja [Fale com o suporte](get-support.md).

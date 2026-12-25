---
title: Uma conexão precisa de ajuda
area: troubleshooting
summary: Uma fonte mostra **Precisa da sua ajuda** ou para de receber dados. Veja o que fazer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 5ebf56b2b34eb999
---
## Confira o status

Abra **Conexões**. Cada fonte mostra como está:

- **Reconectando automaticamente**: uma falha rápida. Ela tenta novamente sozinha.
- **Aguardando a primeira sincronização**: acabou de conectar. Aguarde alguns minutos.
- **Lê novamente às** 07:00: X e LinkedIn só fazem leituras durante o dia. Não é preciso fazer nada.
- **Ainda não configurado**: ninguém fez login nessa fonte por aqui ainda. Clique em **Conectar**. Ela começa em até um minuto.
- **Precisa da sua ajuda**: abra **Detalhes**. Lá você encontra o que deu errado e o que fazer.
- **Bloqueado pela sua organização**: as regras da Microsoft da sua empresa impedem a The Machine de acessar sua conta. Fale com o administrador. Consulte [Se sua organização bloquear](microsoft.md#if-your-organization-blocks-it).
- **Celular desconectado**: seu celular Android não está se comunicando com sua Machine. Abra o app da The Machine nele ou, se você conectou dessa forma, o app do OpenClaw.

Uma fonte que não recebe dados há mais tempo que o normal mostra **Aguardando uma nova sincronização**. A mensagem desaparece sozinha quando uma sincronização é concluída.

O número em **Conexões** conta apenas as fontes que precisam da sua ajuda.

## Soluções comuns

- "Entre novamente no Google" (ou na Microsoft): clique uma vez em **Reconectar** para restabelecer todas as fontes dessa conta, como Gmail e Calendário. Essa mensagem aparece quando o login expira ou quando você remove o acesso da The Machine na sua conta do Google ou da Microsoft.
- "precisa que você entre novamente": clique em **Reconectar** e faça login.
- "precisa de um programa que não está neste computador": execute o comando exibido no cartão da fonte em um terminal nesse computador. Ele informa o que instalar ou encontra um programa que mudou de lugar.
- Microsoft ainda está configurando o acesso: ela tenta novamente sozinha.
- "Conecte o Microsoft To Do novamente" (ou outra fonte): clique em **Reconectar** e faça login.
- "recusou uma solicitação", "Não foi possível ler" ou "Não foi possível acessar": a fonte tenta novamente sozinha. Se a mensagem continuar aparecendo, envie um relatório em **Ajuda** > **Relatar um bug**.
- Slack ou Zoom: clique em **Reconectar**. Se a conexão for antiga, clique em **Entrar com Slack** ou **Entrar com Zoom** e use a mesma conta.
- Android: abra o app da The Machine no celular e permita o acesso às notificações. Se você conectou pelo app do OpenClaw, faça o mesmo nele.

No seu próprio computador, `assistant doctor` verifica todas as fontes e informa como corrigir cada problema.

Ainda não resolveu? Consulte [Fale com o suporte](get-support.md).

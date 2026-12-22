---
title: Uma conexão precisa de ajuda
area: troubleshooting
summary: Uma fonte mostra **Precisa da sua ajuda** ou para de trazer dados. Veja o que fazer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: cab0fbfc3fefde71
---
## Confira o status

Abra **Conexões**. Cada fonte mostra como está:

- **Reconectando automaticamente**: uma falha rápida. A fonte tenta se reconectar sozinha.
- **Aguardando a primeira sincronização**: acabou de conectar. Aguarde alguns minutos.
- **Lê novamente às** 07:00: X e LinkedIn só fazem leituras durante o dia. Não é preciso fazer nada.
- **Ainda não configurado**: ninguém entrou nessa fonte por aqui ainda. Selecione **Conectar**. A conexão começa em até um minuto.
- **Precisa da sua ajuda**: abra **Detalhes**. Lá você encontra o que deu errado e o que fazer.
- **Bloqueado pela sua organização**: as regras da Microsoft da sua empresa impedem que a The Machine acesse essa fonte. Fale com a pessoa administradora. Consulte [Se sua organização bloquear o acesso](microsoft.md#if-your-organization-blocks-it).
- **Celular desconectado**: seu celular Android não está se comunicando com sua Machine. Abra o app OpenClaw nele.

Se uma fonte não trouxer nada por mais tempo que o normal, ela mostrará **Aguardando uma nova sincronização**. O aviso desaparece sozinho quando uma sincronização é concluída.

O número em **Conexões** conta apenas as fontes que precisam da sua ajuda.

## Soluções comuns

- "Entre novamente no Google" (ou na Microsoft): uma vez em **Reconectar** basta para reativar todas as fontes dessa conta, como Gmail e Agenda.
- "precisa que você entre novamente": selecione **Reconectar** e entre na conta.
- "precisa de um programa que não está neste computador": execute o comando do cartão da fonte em um terminal nesse computador. Ele informa o que instalar ou encontra um programa que mudou de lugar.
- A Microsoft ainda está configurando o acesso: ela tenta novamente sozinha.
- "Conecte o Microsoft To Do novamente" (ou outra fonte): selecione **Reconectar** e entre na conta.
- "recusou uma solicitação", "Não foi possível ler" ou "Não foi possível acessar": a fonte tenta novamente sozinha. Se a mensagem continuar aparecendo, envie um relatório em **Ajuda** > **Relatar um bug**.
- Slack ou Zoom: selecione **Reconectar**. Se a conexão for antiga, selecione **Entrar com Slack** ou **Entrar com Zoom** e use a mesma conta.
- Android: abra o app OpenClaw no celular e permita o acesso às notificações.

No seu próprio computador, `assistant doctor` verifica todas as fontes e indica como corrigir cada problema.

Ainda não conseguiu resolver? Consulte [Fale com o suporte](get-support.md).

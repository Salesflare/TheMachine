---
title: Uma conexão precisa de ajuda
area: troubleshooting
summary: Uma fonte mostra Precisa da sua ajuda ou parou de importar dados. Veja o que fazer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: c5792be7ad320c1c
---
## Confira o status

Abra **Conexões**. Cada fonte mostra como está:

- **Reconectando automaticamente**: uma falha rápida. Ela tenta novamente sozinha.
- **Aguardando a primeira sincronização**: acabou de conectar. Aguarde alguns minutos.
- **Lê novamente às** 07:00: X e LinkedIn só fazem leituras durante o dia. Não é preciso fazer nada.
- **Ainda não configurado**: ninguém entrou nessa fonte por aqui ainda. Selecione **Conectar**. Ela começa a funcionar em até um minuto.
- **Precisa da sua ajuda**: abra **Detalhes**. Lá você encontra o que deu errado e como resolver.
- **Celular desconectado**: seu celular Android não está conseguindo se conectar à sua Machine. Abra o app OpenClaw nele.

Uma fonte que fica mais tempo do que o normal sem importar nada mostra **Aguardando uma nova sincronização**. A mensagem desaparece sozinha quando uma sincronização é concluída.

O número em **Conexões** conta apenas as fontes que precisam da sua ajuda.

## Soluções comuns

- "Entre no Google novamente" (ou na Microsoft): selecione **Reconectar** uma vez para restabelecer todas as fontes dessa conta, como Gmail e Calendário.
- "precisa que você entre novamente": selecione **Reconectar** e entre na conta.
- "precisa de um programa que não está neste computador": execute o comando do cartão da fonte em um terminal nesse computador. Ele informa o que instalar ou encontra um programa que mudou de lugar.
- A Microsoft ainda está configurando o acesso: ela tenta novamente sozinha.
- "Conecte o Microsoft To Do novamente" (ou outra fonte): selecione **Reconectar** e entre na conta.
- "recusou uma solicitação", "Não foi possível ler" ou "Não foi possível conectar": a fonte tenta novamente sozinha. Se a mensagem continuar aparecendo, envie um relatório em **Algo errado?**.
- Slack ou Zoom: selecione **Reconectar**. Se a conexão for antiga, selecione **Entrar com Slack** ou **Entrar com Zoom** e use a mesma conta.
- Android: abra o app OpenClaw no celular e permita o acesso às notificações.

No seu computador, `assistant doctor` verifica cada fonte e informa como resolver cada problema.

Ainda não resolveu? Acesse [Fale com o suporte](get-support.md).

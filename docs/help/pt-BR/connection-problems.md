---
title: Uma conexão precisa de ajuda
area: troubleshooting
summary: Uma fonte mostra "Precisa da sua ajuda" ou parou de trazer dados. Veja o que fazer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 8ebecc90a678034d
---
## Confira o status

Abra **Conexões**. Cada fonte mostra como está:

- **Reconectando automaticamente**: uma falha rápida. A fonte tenta de novo sozinha.
- **Aguardando a primeira sincronização**: acabou de conectar. Aguarde alguns minutos.
- **Lê novamente às** 07:00: X e LinkedIn só leem dados durante o dia. Não é preciso fazer nada.
- **Ainda não configurado**: ninguém entrou nessa conta por aqui ainda. Clique em **Conectar**. A conexão começa em até um minuto.
- **Precisa da sua ajuda**: abra **Detalhes**. Lá você vê o que deu errado e o que fazer.
- **Celular desconectado**: seu celular Android não está conseguindo se conectar à sua Machine. Abra o app OpenClaw nele.

Uma fonte que passa mais tempo que o normal sem trazer dados mostra **Aguardando uma nova sincronização**. O aviso desaparece sozinho quando uma sincronização é concluída.

O número em **Conexões** só conta as fontes que precisam da sua ajuda.

## Soluções comuns

- "Entre novamente no Google" (ou na Microsoft): basta **Reconectar** para restaurar todas as fontes dessa conta, como Gmail e Calendar.
- "é preciso entrar novamente": clique em **Reconectar** e entre na conta.
- "precisa de um programa que não está neste computador": execute o comando no cartão da fonte em um terminal nesse computador. Ele informa o que instalar ou encontra um programa que mudou de lugar.
- A Microsoft ainda está configurando o acesso: ela tenta novamente sozinha.
- "Conecte o Microsoft To Do novamente" (ou outra fonte): clique em **Reconectar** e entre na conta.
- "recusou uma solicitação", "Não foi possível ler" ou "Não foi possível acessar": a fonte tenta novamente sozinha. Se a mensagem continuar aparecendo, envie um relatório em **Ajuda** > **Relatar um bug**.
- Slack ou Zoom: clique em **Reconectar**. Se a conexão for antiga, clique em **Entrar com Slack** ou **Entrar com Zoom** e use a mesma conta.
- Android: abra o app OpenClaw no celular e permita o acesso às notificações.

No seu computador, `assistant doctor` verifica todas as fontes e informa como corrigir cada problema.

Ainda não conseguiu resolver? Veja [Fale com o suporte](get-support.md).

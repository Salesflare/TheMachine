---
title: Uma conexão precisa da sua ajuda
area: troubleshooting
summary: Uma fonte está como Precisa da sua ajuda ou parou de trazer informações. Veja o que fazer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 19541a85c00787a2
---
## Confira o status

Abra **Conexões**. Cada fonte mostra como está:

- **Reconectando automaticamente**: uma instabilidade passageira. A fonte tenta se reconectar sozinha.
- **Aguardando a primeira sincronização**: acabou de ser conectada. Aguarde alguns minutos.
- **Lê novamente às** 07:00: X e LinkedIn só fazem leituras durante o dia. Não é preciso fazer nada.
- **Ainda não configurado**: ninguém entrou nessa conta por aqui ainda. Pressione **Conectar**. A sincronização começa em até um minuto.
- **Precisa da sua ajuda**: abra **Detalhes**. Lá você encontra o que deu errado e o que fazer.
- **Bloqueado pela sua organização**: as regras da Microsoft da sua empresa impedem o acesso da The Machine. Peça ajuda ao admin. Consulte [Se a sua organização bloquear o acesso](microsoft.md#if-your-organization-blocks-it).
- **Celular desconectado**: seu celular Android não está se conectando à sua Machine. Abra o app da The Machine nele ou o app do OpenClaw, se você conectou por lá.

Uma fonte que fica mais tempo do que o normal sem trazer informações aparece como **Aguardando uma nova sincronização**. O aviso desaparece sozinho quando uma sincronização é concluída.

O número em **Conexões** só conta as fontes que precisam da sua ajuda.

## Soluções comuns

- "Entre novamente no Google" (ou na Microsoft): basta **Reconectar** para restaurar todas as fontes dessa conta, como Gmail e Calendar.
- "precisa que você entre novamente": pressione **Reconectar** e entre na conta.
- "precisa de um programa que não está neste computador": execute o comando indicado no cartão da fonte em um terminal nesse computador. Ele informa o que instalar ou encontra um programa que mudou de lugar.
- A Microsoft ainda está configurando o acesso: a tentativa é refeita automaticamente.
- "Conecte o Microsoft To Do novamente" (ou outra fonte): pressione **Reconectar** e entre na conta.
- "recusou uma solicitação", "Não foi possível ler" ou "Não foi possível acessar": a tentativa é refeita automaticamente. Se a mensagem continuar aparecendo, envie um relatório em **Ajuda**, **Relatar um bug**.
- Slack ou Zoom: pressione **Reconectar**. Se a conexão for antiga, pressione **Entrar com Slack** ou **Entrar com Zoom** e use a mesma conta.
- Android: abra o app da The Machine no celular e permita o acesso às notificações. Se você conectou pelo app do OpenClaw, faça isso por lá.

No seu próprio computador, `assistant doctor` verifica todas as fontes e explica como resolver cada problema.

Ainda com problemas? Consulte [Fale com o suporte](get-support.md).

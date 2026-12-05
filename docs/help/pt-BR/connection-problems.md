---
title: Uma conexão precisa de ajuda
area: troubleshooting
summary: Uma fonte mostra Precisa da sua ajuda ou parou de trazer informações. Veja o que fazer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: beb27938b59d4bf1
---
## Confira o status

Abra **Conexões**. Cada fonte mostra como está:

- **Reconectando automaticamente**: uma falha rápida. Ela tenta de novo sozinha.
- **Aguardando a primeira sincronização**: acabou de conectar. Aguarde alguns minutos.
- **Lê novamente às** 07:00: X e LinkedIn só fazem leituras durante o dia. Não é preciso fazer nada.
- **Ainda não configurado**: ninguém entrou nessa conta por aqui ainda. Toque em **Conectar**. A conexão começa em até um minuto.
- **Precisa da sua ajuda**: abra **Detalhes**. Lá você encontra o que deu errado e o que fazer.
- **Celular desconectado**: seu celular Android não está se conectando à sua Machine. Abra o app OpenClaw nele.

Uma fonte que não traz nada por mais tempo que o normal mostra **Aguardando uma nova sincronização**. A mensagem desaparece sozinha quando uma sincronização é concluída.

O número em **Conexões** conta apenas as fontes que precisam da sua ajuda.

## Soluções comuns

- "Entre na sua conta do Google novamente" (ou da Microsoft): toque uma vez em **Reconectar** para restabelecer todas as fontes dessa conta, como Gmail e Calendário.
- "precisa que você entre novamente": toque em **Reconectar** e entre na conta.
- "precisa de um programa que não está neste computador": execute o comando exibido no cartão da fonte em um terminal desse computador. Ele informa o que instalar ou encontra um programa que mudou de lugar.
- A Microsoft ainda está configurando o acesso: ela tenta novamente sozinha.
- "Conecte o Microsoft To Do novamente" (ou outra fonte): toque em **Reconectar** e entre na conta.
- "recusou uma solicitação", "Não foi possível ler" ou "Não foi possível acessar": ela tenta novamente sozinha. Se a mensagem continuar aparecendo, envie um relatório em **Algo errado?**.
- Slack: toque em **Reconectar**. Conectou com uma chave Maton? Confira a chave e a conexão do Slack no Maton.
- Android: abra o app OpenClaw no celular e permita o acesso às notificações.

No seu próprio computador, `assistant doctor` verifica todas as fontes e informa como resolver cada problema.

Ainda não conseguiu resolver? Consulte [Fale com o suporte](get-support.md).

---
title: Proton Calendar e links de calendário (ICS)
area: connections
summary: Reuniões de links de compartilhamento de calendário: Proton Calendar, calendários publicados, da escola ou de esportes. Somente leitura.
covers: connector:proton_calendar, connector:ics
code: machine/sources/ics_feed.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 15
translated: 4d06005da669f706
---
## O que é lido

Os eventos do calendário vinculado, incluindo eventos recorrentes e fusos horários: a semana anterior e o mês seguinte, além de todas as alterações. Eles aparecem no Calendário e na preparação para reuniões.

O link é somente para leitura, então nunca altera uma reunião. Ele é verificado no máximo a cada 15 minutos. Segundo a Proton, as alterações podem levar algumas horas para aparecer no link.

## Conectar o Proton Calendar

O Proton Calendar não oferece outro jeito de conectar apps, então é necessário usar um link de compartilhamento.

1. Abra o Proton Calendar na Web, em calendar.proton.me. Não é possível criar links de compartilhamento nos apps para celular.
2. Acesse **Configurações**, **Todas as configurações**, **Calendários** e escolha o calendário.
3. Em **Compartilhar com qualquer pessoa**, toque em **Criar link** e escolha **Visualização completa**. A visualização limitada só mostra quando sua agenda está ocupada.
4. Toque em **Copiar link**.
5. No painel, abra **Conexões**, depois **Calendário**, escolha **Proton Calendar**, cole o link e toque em **Conectar**.

## Conectar outro link de calendário

Escolha **Link de calendário (ICS)** e cole o link: um endereço https ou webcal terminado em .ics, como um calendário público do iCloud, um calendário publicado do Outlook ou o calendário escolar do seu filho.

## Mantenha o link privado

Qualquer pessoa com o link pode ler o calendário. A The Machine guarda o link como uma senha: ele nunca aparece em registros nem na tela. Para interromper o acesso, exclua o link no lugar onde o criou e depois toque em **Desconectar** aqui.

## Quando o link para de funcionar

- **O link do calendário parou de funcionar**: o link foi excluído ou alterado. Crie outro e conecte-o novamente.
- **Não foi possível alcançar o servidor de calendário**: a tentativa é feita novamente automaticamente.

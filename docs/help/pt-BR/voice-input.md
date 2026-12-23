---
title: Entrada por voz
area: cards
summary: Fale em vez de digitar. O que você disser aparece na caixa de mensagem para você conferir, e nada é enviado.
covers: voice-input
code: voice_input.py, voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: e1ae832497bfb5fc
---
## Fale em vez de digitar

Toque no microfone em uma caixa de mensagem: no chat de uma tarefa, em **Nova tarefa**, em **Ajuda** ou na caixa de edição de um rascunho. Fale e toque no sinal de confirmação. Ou mantenha o microfone pressionado enquanto fala e solte quando terminar.

Enquanto escuta, a caixa mostra um cronômetro e o que ela entendeu até o momento. Toque no X para parar sem guardar nada. A gravação para automaticamente depois de 2 minutos.

O texto aparece na caixa, onde estava o cursor. Nada é enviado: leia, faça as alterações que quiser e envie você mesma.

## Para onde vai sua voz

Escolha a opção em **Configurações**, **Geral**, em **Entrada por voz**. Uma linha logo abaixo informa qual opção está em uso.

- **Automático** (padrão): o OpenAI transcreve quando sua Machine usa o OpenAI (com uma chave do OpenAI ou um plano do ChatGPT que permita áudio). Caso contrário, sua Machine faz a transcrição e a gravação nunca sai dela.
- **Nesta Machine**: sempre na sua Machine, mesmo quando o OpenAI está configurado.
- **Com OpenAI**: sempre pelo OpenAI.

A gravação é excluída assim que o texto fica pronto.

## Preparação

Para transcrever por conta própria, sua Machine primeiro baixa um modelo de fala (150 a 500 MB) em segundo plano, quando não está sendo usada. Enquanto isso, **Configurações** mostra **Preparando (em segundo plano)**. Essa etapa é ignorada quando o OpenAI está em uso.

Até lá, **Automático** usa o reconhecimento de fala do próprio navegador, se disponível, e informa isso abaixo da caixa. Alguns navegadores enviam o áudio ao fabricante. Com **Nesta Machine** selecionada, a gravação fica aguardando, e a caixa mostra “Preparando a entrada por voz…” com o tempo restante.

## Configurações

- **Transcrito**: **Automático**, **Nesta Machine** ou **Com OpenAI**.
- **Precisão** (somente na sua Machine): **Mais preciso** funciona melhor para a maioria dos idiomas. **Mais rápido** é mais ágil, mas comete mais erros, e é a opção padrão em uma Machine padrão.
- **Idioma**: **Detectar** funciona em todos os idiomas do app. Escolher o seu idioma é um pouco mais rápido.
- **Sua voz** (somente com o experimento de rótulos de voz ativado para [Ouvir o dia todo](wear-os.md#listen-all-day)): o que sua Machine aprendeu com seus clipes, para que as anotações dela identifiquem o que você disse. **Excluir** apaga esse aprendizado.

Para conversar com a The Machine em voz alta, veja [Conversar ao vivo](talk-live.md).

## Quando não funciona

Se nada acontecer ao tocar no microfone, comece pelos dois primeiros itens.

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador. No app para celular, essa opção fica nas permissões do app.
- **O microfone está desativado para a The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Nenhum microfone encontrado**: conecte um microfone e tente de novo.
- **Não foi possível iniciar o microfone**: outro app pode estar usando o microfone. Feche esse app e tente de novo.
- **Não foi possível conectar à sua Machine**: sua gravação será mantida e transcrita quando sua Machine voltar. Para tentar antes, toque em **Tentar agora**.
- **Não consegui entender nada**: fale mais perto do microfone ou por um pouco mais de tempo.

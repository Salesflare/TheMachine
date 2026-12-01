---
title: Entrada por voz
area: cards
summary: Fale em vez de digitar. O que você disser aparece na caixa de mensagem para você conferir, e nada é enviado.
covers: voice-input
code: voice_input.py, voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 2286de272ef11d1e
---
## Fale em vez de digitar

Toque no microfone em uma caixa de mensagem: no chat de uma tarefa, em **Nova tarefa**, em **Ajuda** ou na caixa de edição de um rascunho. Fale e toque no sinal de confirmação. Ou mantenha o microfone pressionado enquanto fala e solte quando terminar.

Enquanto o microfone estiver ativo, a caixa mostra um cronômetro e o que foi reconhecido até então. Toque no X para parar sem manter nada. A gravação é interrompida automaticamente após 2 minutos.

O texto aparece na caixa, onde estava o cursor. Nada é enviado: leia, altere o que quiser e envie você mesmo.

## Para onde vai sua voz

Escolha a opção em **Configurações**, **Geral**, na seção **Entrada por voz**. Uma frase curta informa qual opção está em uso.

- **Automático** (padrão): a OpenAI transforma a gravação em texto quando sua Machine usa a OpenAI (com uma chave da OpenAI ou um plano do ChatGPT que permita áudio). Caso contrário, sua Machine faz a transcrição e a gravação não sai dela.
- **Nesta Machine**: a gravação é sempre processada na sua Machine, mesmo quando a OpenAI está configurada.
- **Com OpenAI**: sempre pela OpenAI.

A gravação é excluída assim que o texto fica pronto.

## Preparação

Para transformar a fala em texto na própria Machine, sua Machine primeiro baixa um modelo de fala (150 a 500 MB) em segundo plano, quando está ociosa. Enquanto isso, as Configurações mostram **Preparando (em segundo plano)**. Essa etapa é ignorada quando a OpenAI está em uso.

Até lá, **Automático** usa o reconhecimento de fala do próprio navegador, se houver, e informa isso abaixo da caixa. Alguns navegadores enviam a gravação ao fabricante. Se **Nesta Machine** estiver selecionada, a gravação fica aguardando, e a caixa mostra "Preparando a entrada por voz…" com o tempo restante.

## Configurações

- **Transcrito**: **Automático**, **Nesta Machine** ou **Com OpenAI**.
- **Precisão** (somente na sua Machine): **Mais preciso** funciona melhor para a maioria dos idiomas. **Mais rápido** é mais veloz, mas comete mais erros, e é a opção padrão em uma Machine padrão.
- **Idioma**: **Detectar** funciona em todos os idiomas do app. Selecionar o seu idioma é um pouco mais rápido.

Para falar em voz alta com a The Machine, consulte [Conversar ao vivo](talk-live.md).

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador. No app para celular, essa opção fica nas permissões do app.
- **O microfone está desativado para a The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Nenhum microfone encontrado**: conecte um microfone e tente novamente.
- **Não foi possível iniciar o microfone**: talvez outro app esteja usando o microfone. Feche esse app e tente novamente.
- **Não foi possível conectar à sua Machine**: sua gravação será mantida e transcrita quando sua Machine voltar. Para tentar antes, toque em **Tentar agora**.
- **Não consegui reconhecer nada**: fale mais perto do microfone ou por um pouco mais de tempo.

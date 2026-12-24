---
title: Entrada por voz
area: cards
summary: Fale em vez de digitar. O que você disser aparece na caixa de mensagem para você conferir, e nada é enviado.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 9dc9d7a919be8e9e
---
## Fale em vez de digitar

Toque no microfone em uma caixa de mensagem: no chat de uma tarefa, em **Nova tarefa**, em **Ajuda** ou na caixa para editar um rascunho. Fale e toque na marca de seleção. Ou mantenha o microfone pressionado enquanto fala e solte quando terminar.

Enquanto a gravação acontece, a caixa mostra um cronômetro e o que foi reconhecido até o momento. Toque no X para parar sem guardar nada. A gravação para automaticamente após 2 minutos.

O texto aparece na caixa, onde estava o cursor. Nada é enviado: leia, altere o que quiser e envie você mesmo.

## Para onde vai sua voz

Escolha a opção em **Configurações**, **Geral**, em **Entrada por voz**. Uma linha curta mostra qual opção está em uso.

- **Automático** (padrão): a OpenAI transcreve a gravação quando sua Machine usa a OpenAI (com uma chave da OpenAI ou um plano do ChatGPT que permite áudio). Caso contrário, sua Machine faz a transcrição e a gravação não sai dela.
- **Nesta Machine**: a gravação é sempre transcrita na sua Machine, mesmo quando a OpenAI está configurada.
- **Com OpenAI**: a gravação é sempre transcrita pela OpenAI.

A gravação é excluída assim que o texto fica pronto.

## Preparação

Para transcrever a fala na própria Machine, sua Machine primeiro baixa um modelo de fala (de 150 a 500 MB) em segundo plano, quando está ociosa. Enquanto isso, as Configurações mostram **Preparando (em segundo plano)**. Esse download não acontece quando a OpenAI está em uso.

Até lá, **Automático** usa o reconhecimento de fala do navegador, se disponível, e informa isso abaixo da caixa. Alguns navegadores enviam a gravação para a empresa responsável por eles. Com **Nesta Machine** selecionado, sua gravação fica aguardando, e a caixa mostra “Preparando o reconhecimento de voz…” com o tempo restante.

## Configurações

- **Transcrito**: **Automático**, **Nesta Machine** ou **Com OpenAI**.
- **Precisão** (somente na sua Machine): **Mais preciso** funciona melhor para a maioria dos idiomas. **Mais rápido** é mais veloz, mas comete mais erros e é a opção padrão em uma Machine padrão.
- **Idioma**: **Detectar** funciona em todos os idiomas do app. Escolher o seu idioma é um pouco mais rápido.
- **Sua voz** (somente com o experimento de identificação de voz ativado para [Ouvir o dia todo](wear-os.md#listen-all-day)): o que sua Machine aprendeu com seus clipes, para que as anotações identifiquem o que você disse. **Excluir** apaga esse aprendizado.

Para conversar com a The Machine em voz alta, veja [Converse ao vivo](talk-live.md).

## Quando não funciona

Se nada acontecer quando você tocar no microfone, comece pelos dois primeiros itens.

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador. No app para celular, acesse as permissões do app.
- **O microfone está desativado para a The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Nenhum microfone encontrado**: conecte um microfone e tente novamente.
- **Não foi possível iniciar o microfone**: outro app pode estar usando o microfone. Feche esse app e tente novamente.
- **Não foi possível conectar à sua Machine**: sua gravação será mantida e transcrita quando sua Machine voltar. Para tentar antes, toque em **Tentar agora**.
- **Não consegui reconhecer nada**: fale mais perto do microfone ou por um pouco mais de tempo.

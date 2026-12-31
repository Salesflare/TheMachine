---
title: Entrada por voz
area: cards
summary: Fale em vez de digitar. O que você disser aparece na caixa de mensagem para você conferir. Nada é enviado.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 2643a776bdb3c086
---
## Fale em vez de digitar

Toque no microfone em uma caixa de mensagem: no chat de uma tarefa, em **Nova tarefa**, em **Ajuda** ou na caixa para editar um rascunho. Fale e toque no sinal de confirmação. Ou mantenha o microfone pressionado enquanto fala e solte quando terminar.

Enquanto ouve, a caixa mostra um cronômetro e o que captou até então. Toque no X para parar sem guardar nada. A gravação para sozinha depois de 2 minutos.

O texto aparece na caixa, onde estava o cursor. Nada é enviado: leia, faça as alterações que quiser e envie você mesmo.

## Para onde vai sua voz

Escolha em **Configurações**, **Geral**, em **Entrada por voz**. Uma linha curta informa qual opção está em uso.

- **Automático** (padrão): a OpenAI transcreve quando sua Machine usa a OpenAI (uma chave da OpenAI ou um plano do ChatGPT que permite áudio). Caso contrário, sua Machine faz a transcrição, e a gravação não sai dela.
- **Com Microsoft Azure**: em uma Machine hospedada sem OpenAI, ou com sua própria chave do Azure para **Falar ao vivo**, **Automático** pode perguntar uma vez se o que você disser pode ser enviado à Microsoft Azure para virar texto. Não guardamos o áudio. Nesse caso, as mensagens de voz para seu próprio bot do Telegram e as mensagens de voz do WhatsApp também são transcritas dessa forma, até o limite de 300 minutos por mês. Depois disso, sua Machine faz a transcrição até o dia 1º. Com sua própria chave, não há esse limite. Selecione **Manter na sua Machine** para que nada seja enviado para lá. Isso nunca acontece em [Ouvir o dia todo](wear-os.md#listen-all-day).
- **Nesta Machine**: sempre na sua Machine, mesmo quando a OpenAI está configurada. Também vale para mensagens de voz enviadas ao [seu próprio bot do Telegram](telegram.md).
- **Com OpenAI**: sempre pela OpenAI.

Sem OpenClaw, primeiro é usado um modelo de fala para texto que você listou para seu próprio endereço de IA, depois que ele transcrever uma gravação de teste curta. Nesse caso, só ter um plano do ChatGPT não basta, então sua Machine faz a transcrição.

A gravação é excluída assim que o texto fica pronto.

## Preparação

Para transcrever a fala, sua Machine primeiro baixa um modelo de fala (de 40 a 500 MB) em segundo plano, quando há pouca atividade. Enquanto isso, **Configurações** mostra **Preparando (em segundo plano)**. Isso não acontece quando a OpenAI está em uso.

Até lá, **Automático** usa o reconhecimento de fala integrado ao navegador, se houver, e informa isso abaixo da caixa. Alguns navegadores enviam a gravação para a empresa que os criou. Com **Nesta Machine** selecionado, sua gravação fica aguardando, e a caixa mostra "Preparando a voz…" com o tempo restante.

## Configurações

- **Transcrito**: **Automático**, **Nesta Machine** ou **Com OpenAI**.
- **Precisão** (na sua Machine, quando há mais de um modelo): **Mais preciso** funciona melhor para a maioria dos idiomas. **Mais rápido** é mais ágil, mas comete mais erros, e é a opção padrão em uma Machine Padrão.
- **Idioma**: **Detectar** funciona em todos os idiomas do app. Selecionar o seu idioma é um pouco mais rápido.
- **Sua voz** (somente com o experimento de identificação por voz ativado para [Ouvir o dia todo](wear-os.md#listen-all-day)): o que sua Machine aprendeu com seus clipes, para que as notas identifiquem o que você disse. **Excluir** apaga essas informações.

Para falar com a The Machine em voz alta, consulte [Falar ao vivo](talk-live.md).

## Quando não funciona

Se nada acontecer quando você tocar no microfone, comece pelos dois primeiros itens.

- **O microfone está bloqueado**: permita o uso do microfone para este site nas configurações do navegador. No app para celular, essa opção fica nas permissões do app.
- **O microfone está desativado para a The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Nenhum microfone encontrado**: conecte um microfone e tente novamente.
- **Não foi possível iniciar o microfone**: outro app pode estar usando-o. Feche esse app e tente novamente.
- **Não foi possível conectar à sua Machine**: sua gravação será mantida e transcrita quando sua Machine voltar. Para tentar antes, toque em **Tentar agora**.
- **Não consegui captar nada**: fale mais perto do microfone ou por um pouco mais de tempo.

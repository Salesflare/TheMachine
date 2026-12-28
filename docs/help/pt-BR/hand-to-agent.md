---
title: Passe para Claude Code ou Codex
area: cards
summary: Envie uma tarefa de programação para Claude Code ou Codex. O resultado aparece na tarefa.
covers: hand-to-agent
code: machine/agents/jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 2eca25792460cc5d
---
## Passar uma tarefa

1. Na tarefa, abra **…**, depois **Passar…**, e escolha **Codex** ou **Claude Code**. Só aparecem as ferramentas que você configurou.
2. Confira o resumo e o que ele vai receber, adicione uma observação se quiser e pressione **Passar**. **Ver o trabalho completo** mostra o briefing inteiro.

A tarefa mostra que está em andamento e, depois, exibe o resultado, com **O que fez** e **Mostrar mudanças**. **Pedir mudanças** envia instruções sobre o que alterar. **Passar…**, em **…**, começa de novo. **Ocultar** esconde o resultado. Uma tarefa travada que você passa mostra **Processando…** em vez de **Travada** enquanto o trabalho é executado.

Um trabalho nunca envia nada por você. Quando ele deixa uma etapa de publicação ou deploy para você, **Fazer** na tarefa executa essa etapa. Uma resposta que ele escreveu continua como rascunho, para você enviar.

## No app Codex

- **Abrir no Codex** abre a conversa do trabalho no app Codex quando ele termina.
- **Pedir mudanças** continua na mesma conversa do Codex, e a tarefa acompanha as mudanças.
- Se o agente reescrever um rascunho, ele também pode atualizar uma descrição que não corresponda mais ao texto. Você ainda precisa ler e enviar o rascunho.
- Um trabalho para depois de 30 minutos sem progresso ou 6 horas no total. Reiniciar não o interrompe.

## Configurar

Em **Configurações**, **Modelo**, na seção **Codex e Claude Code**:

- **Codex**: onde ele é executado. Na sua Machine ou no seu computador, não é preciso configurar mais nada aqui. **Mudar** abre sua página de configuração.
- **Codex cloud**: o ID do ambiente, disponível no Codex, e, se quiser, uma **Branch** de origem.
- **Claude Code**: o link de uma sessão do Claude Code.

O Claude envia o resultado de volta pelo conector da The Machine. Adicione-o uma vez em claude.ai, em Settings, Connectors, Add custom connector, usando o endereço exibido abaixo da sessão.

## Onde o Codex é executado

Em uma Machine hospedada, escolha a opção na sua página de configuração, em **Adicionar mais quando quiser**, **Codex**:

- **Na sua Machine** (padrão): pressione **Conectar ao Codex** e insira o código exibido pela OpenAI. Ele usa o mesmo plano do ChatGPT que seu modelo, e os trabalhos são executados na sua Machine. Não precisa de terminal. Se você entrar na mesma conta do ChatGPT, sua Machine também poderá ver e usar as redefinições do seu limite de uso.
- **Outras opções**, **No meu computador**: o trabalho é executado no seu computador, com a sessão do Codex conectada nele. Os dados são transmitidos criptografados e só ficam disponíveis nesse computador. Instale a The Machine nele, pareie pela página da sua Conta, execute `codex login` e mantenha a The Machine em execução. O resultado aparece na tarefa. Quando o computador está desligado, os trabalhos ficam aguardando.
- **Outras opções**, **Codex cloud**: o trabalho é executado na nuvem da OpenAI. Pressione **Conectar ao Codex**. Ele usa o mesmo plano do ChatGPT que seu modelo, e a OpenAI pede mais um código, desta vez para o Codex. Depois, informe o ambiente do Codex cloud em Configurações.

Ou entre pelo seu painel: **Conexões**, **Código**, **Codex** e **Copiar o código e abrir a OpenAI**. Uma Machine auto-hospedada faz esse mesmo login por conta própria.

Em uma Machine hospedada, **Codex e Claude Code** aparece em Configurações quando o GitHub ou o Codex está conectado. Para desenvolvedores: o [guia de agentes](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).

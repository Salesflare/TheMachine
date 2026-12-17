---
title: Passar uma tarefa para Claude Code ou Codex
area: cards
summary: Envie uma tarefa de programação para Claude Code ou Codex. O resultado aparece na tarefa.
covers: hand-to-agent
code: agent_jobs.py, agent_remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 578238fcc780c161
---
## Passar uma tarefa

1. Na tarefa, abra **…**, depois **Passar…** e escolha **Codex** ou **Claude Code**. Só aparecem as ferramentas que você configurou.
2. Confira o resumo e o que será enviado, adicione uma observação se quiser e pressione **Passar**. **Ver o trabalho completo** mostra o briefing inteiro.

A tarefa mostra que está em andamento e, depois, exibe o resultado com **O que fez** e **Mostrar mudanças**. **Pedir mudanças** envia instruções sobre o que alterar. **Passar…**, em **…**, começa de novo. **Ocultar** esconde o resultado. Se você passar uma tarefa travada, ela mostra **Processando…** em vez de **Travada** enquanto o trabalho é executado.

Um trabalho nunca envia nada por você. Se ele deixar uma etapa de publicação ou implantação para você, **Fazer**, na tarefa, executa essa etapa. Uma resposta que ele escreveu continua como rascunho, para você enviar.

## No app Codex

- **Abrir no Codex** abre a conversa do trabalho no app Codex quando ele termina.
- **Pedir mudanças** continua na mesma conversa do Codex, e a tarefa acompanha as alterações.
- Se o agente reescrever um rascunho, ele também pode atualizar uma descrição que não corresponda mais a ele. Você ainda precisa ler e enviar o rascunho.
- Um trabalho para após 30 minutos sem progresso ou 6 horas no total. Reiniciar não interrompe o trabalho.

## Configurar

Em **Configurações**, em **Modelo**, na seção **Codex e Claude Code**:

- **Codex**: onde ele é executado. Na sua Machine ou no seu computador, não é preciso configurar mais nada aqui. **Mudar** abre a página de configuração.
- **Codex cloud**: o ID do ambiente, obtido no Codex, e, opcionalmente, uma **Branch** para usar como ponto de partida.
- **Claude Code**: o link de uma sessão do Claude Code.

O Claude envia o resultado de volta pelo conector da The Machine. Adicione-o uma vez em claude.ai, em Configurações, Conectores, Adicionar conector personalizado, usando o endereço mostrado abaixo da sessão.

## Onde o Codex é executado

Em uma Machine hospedada, escolha a opção na página de configuração, em **Adicionar mais a qualquer momento**, **Codex**:

- **Na sua Machine** (padrão): pressione **Conectar ao Codex** e digite o código exibido pela OpenAI. Ele usa o mesmo plano do ChatGPT que você usa para o modelo, e os trabalhos são executados na sua Machine. Não é preciso usar o terminal. Se você estiver conectado à mesma conta do ChatGPT, sua Machine também poderá ver e usar as redefinições do seu limite de uso.
- **Outras opções**, **No meu computador**: o trabalho é executado no seu computador, com o Codex conectado nele. A conexão é criptografada e funciona apenas nesse computador. Instale The Machine nele, faça o pareamento na página da sua Conta, execute `codex login` e mantenha The Machine em execução. O resultado aparece na tarefa. Quando o computador estiver desligado, os trabalhos ficam aguardando.
- **Outras opções**, **Codex cloud**: o trabalho é executado na nuvem da OpenAI. Pressione **Conectar ao Codex**. Ele usa o mesmo plano do ChatGPT que você usa para o modelo, e a OpenAI solicita mais um código, para o Codex. Depois, informe o ambiente do Codex cloud em Configurações.

Você também pode entrar pelo painel: **Conexões**, **Código**, **Codex**, **Receber um código**. Uma Machine auto-hospedada faz esse mesmo login por conta própria.

Em uma Machine hospedada, **Codex e Claude Code** aparece em Configurações quando o GitHub ou o Codex estiver conectado. Para desenvolvedores: [guia de agentes](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).

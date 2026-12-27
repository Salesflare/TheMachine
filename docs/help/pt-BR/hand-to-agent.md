---
title: Passar para Claude Code ou Codex
area: cards
summary: Envie uma tarefa de programação para Claude Code ou Codex. O resultado aparece na tarefa.
covers: hand-to-agent
code: agent_jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: bc2ecc7591ba9489
---
## Passar uma tarefa

1. Na tarefa, abra **…**, depois **Passar…** e escolha **Codex** ou **Claude Code**. Só aparecem as ferramentas que você configurou.
2. Confira o resumo e o que será enviado, adicione uma observação se quiser e pressione **Passar**. **Ver o trabalho completo** mostra as instruções completas.

A tarefa mostra **Processando…** e, depois, o resultado, com **O que fez** e **Mostrar mudanças**. **Pedir mudanças** informa o que precisa mudar. **Passar…**, em **…**, começa de novo. **Ocultar** esconde o resultado. Se você passar uma tarefa travada, ela mostra **Processando…** em vez de **Travada** enquanto o trabalho estiver em andamento.

Um trabalho nunca envia nada por você. Se ele chegar a uma etapa de publicação ou implantação que cabe a você, **Fazer** na tarefa executa essa etapa. Uma resposta que ele escrever fica como rascunho, para você enviar.

## No app Codex

- **Abrir no Codex** abre a conversa do trabalho no app Codex quando ele terminar.
- **Pedir mudanças** continua na mesma conversa do Codex, e a tarefa acompanha as mudanças.
- Se o agente reescrever um rascunho, também pode atualizar uma descrição que já não corresponda a ele. Você ainda precisa ler e enviar o rascunho.
- O trabalho para após 30 minutos sem progresso ou 6 horas no total. Reiniciar não interrompe o trabalho.

## Configurar

Em **Configurações**, **Modelo**, na seção **Codex e Claude Code**:

- **Codex**: onde ele é executado. Na sua Machine ou no seu computador, não é preciso configurar mais nada aqui. **Mudar** abre a página de configuração.
- **Codex cloud**: o ID do ambiente, disponível no Codex, e, opcionalmente, uma **Branch** para usar como ponto de partida.
- **Claude Code**: o link de uma sessão do Claude Code.

Claude envia o resultado de volta pelo conector da The Machine. Adicione-o uma vez em claude.ai, em Settings, Connectors, Add custom connector, usando o endereço exibido abaixo da sessão.

## Onde o Codex é executado

Em uma Machine hospedada, escolha a opção na página de configuração, em **Adicionar mais quando quiser**, **Codex**:

- **Na sua Machine** (padrão): pressione **Conectar Codex** e digite o código exibido pela OpenAI. Ele usa o mesmo plano do ChatGPT que seu modelo, e os trabalhos são executados na sua Machine. Não precisa de terminal. Se você estiver conectado à mesma conta do ChatGPT, sua Machine também poderá ver e usar as redefinições do seu limite de uso.
- **Outras opções**, **No meu computador**: o trabalho é executado no seu computador, usando a sessão do Codex conectada nele. A comunicação é criptografada e só funciona nesse computador. Instale The Machine nele, pareie pela página da sua conta, execute `codex login` e mantenha a The Machine em execução. O resultado aparece na tarefa. Quando o computador estiver desligado, os trabalhos ficam aguardando.
- **Outras opções**, **Codex cloud**: o trabalho é executado na nuvem da OpenAI. Pressione **Conectar Codex**. Ele usa o mesmo plano do ChatGPT que seu modelo, e a OpenAI pede mais um código, para o Codex. Depois, informe o ambiente do Codex cloud em Configurações.

Ou entre pela sua página inicial: **Conexões**, **Código**, **Codex** e **Copiar o código e abrir a OpenAI**. Uma Machine auto-hospedada faz esse mesmo login por conta própria.

Em uma Machine hospedada, **Codex e Claude Code** aparece em Configurações depois que você conecta GitHub ou Codex. Para desenvolvedores: o [guia de agentes](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).

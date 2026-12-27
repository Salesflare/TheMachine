---
title: ChatGPT
area: connections
summary: Entre com o ChatGPT para usar sua Machine no seu plano do ChatGPT e importar suas habilidades do ChatGPT.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a844a614bc968985
---
## Para que serve

Entre com o ChatGPT para sua Machine ler e criar rascunhos com ele, usando seu próprio plano do ChatGPT. Não treinamos modelos de IA: as solicitações vão direto para a OpenAI, na sua conta e sujeitas aos termos dela.

## Entrar

Em uma Machine hospedada, pressione **Entrar com ChatGPT** na página de configuração.

Saiu da conta depois? Pressione **Entrar de novo** no topo de Tarefas ou na mensagem de e-mail ou Telegram sobre isso. Tudo acontece em uma única janela: pressione **Copiar o código e abrir a OpenAI**, cole o código lá e volte. Sua Machine então faz uma pergunta rápida ao ChatGPT e informa se funcionou. Se o código expirar, pressione **Pedir um novo código**. A sessão anterior continua ativa até a nova ser aprovada.

Se você escolheu a IA incluída, ela continua fazendo o trabalho. Toque em **Use sua ChatGPT** para trocar.

Na primeira vez:

**Etapa 1.** Abra as [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). No fim da página, ative "Permitir login com código do dispositivo para Codex, Excel, PowerPoint e Word". Se a opção já estiver ativada, vá para a etapa 2. Não encontrou a opção? Você está em um plano de trabalho: veja abaixo.

**Etapa 2.** Pressione **Copiar o código e abrir a OpenAI** e cole o código lá. Se a OpenAI recusar o código depois, **A OpenAI recusa o código?** mostra as mesmas opções. Prefere não usar o ChatGPT? Pressione **Usar outra opção**.

Ainda está esperando depois de cerca de um minuto? Confira a opção novamente nas [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). Se o código expirar, pressione **Novo código**.

Se a página oferecer **Use a IA incluída**, pressione essa opção para começar sem entrar em uma conta. A IA incluída funciona com o Microsoft Azure OpenAI. As solicitações também podem ser processadas fora da UE. O código continua disponível em **Conectar também ao ChatGPT**: aprove-o para o ChatGPT assumir. Se ele expirar, a IA incluída continua funcionando e você pode pedir um novo código.

No seu próprio computador, pressione **Continuar com o ChatGPT** em **Configurações**, **Modelo**. Se sua Machine funcionar com OpenClaw, execute `openclaw models auth login` em um terminal.

## Planos de trabalho

Nos planos ChatGPT Business, Enterprise ou Edu, o espaço de trabalho decide se os membros podem entrar com um código. Até que isso seja permitido, a página da OpenAI pede que você fale com o administrador do espaço de trabalho, e o código da página de configuração expira.

O proprietário ou administrador do espaço de trabalho ativa a opção no ChatGPT:

1. Abra [Configurações do espaço de trabalho, Permissões e funções](https://chatgpt.com/admin/permissions).
2. Encontre "Codex Local" (em alguns espaços de trabalho, "Codex and Work Local").
3. Ative "Permitir que membros usem o Codex localmente" (ou "Permitir que membros usem o Codex e o Work localmente") e "Ativar autenticação por código do dispositivo para o Codex CLI".

Depois, insira o código ou pressione **Novo código** se ele tiver expirado. Você não é administrador? Envie estas etapas para a pessoa responsável. Enquanto isso, **Use a IA incluída** permite começar sem entrar em uma conta, se essa opção estiver disponível na página de configuração.

## Limites de uso

Um plano do ChatGPT tem um limite de 5 horas e outro semanal. **Configurações**, **Modelo** mostra quanto de cada limite foi usado e quando ele será renovado. O trabalho em segundo plano é pausado bem antes de um limite, para deixar espaço para seus próprios chats. Quando um limite é atingido, o topo do painel informa quando ele será renovado. Consulte [Modelo](model.md).

## Importar suas habilidades do ChatGPT

Em **Aprendizado**, **Habilidades**, pressione **Importar**, escolha **Do ChatGPT** e pressione **Encontrar minhas habilidades**. Só as instruções delas são importadas. Consulte [Habilidades](skills.md).

## Remover

Escolha outro modelo na página de configuração (ou, no seu próprio computador, entre em outro provedor da mesma forma). Para revogar o acesso pelo lado da OpenAI, saia da sessão nas configurações de segurança do ChatGPT.

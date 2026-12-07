---
title: ChatGPT
area: connections
summary: Entre com o ChatGPT para usar sua Machine com seu plano do ChatGPT e importar suas habilidades do ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Try again, Use Included AI, Use Included AI instead
translated: 145ac64088278c43
---
## Para que serve

Entre com o ChatGPT e sua Machine vai ler e criar rascunhos usando o ChatGPT, no seu próprio plano do ChatGPT. A The Machine não tem IA própria: as solicitações vão direto para a OpenAI, na sua conta e sujeitas aos termos da OpenAI.

## Entrar

Em uma Machine hospedada, pressione **Entrar com o ChatGPT** na página de configuração e digite o código exibido no ChatGPT. Saiu da conta depois? Pressione **Reconectar ao ChatGPT**.

O código expirou antes de você digitá-lo ou a entrada expirou? Na etapa de IA, você pode escolher **Use a IA incluída**, sem precisar entrar, ou **Tentar de novo** para gerar outro código.

A OpenAI rejeitou o código? Abra suas [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security), role até o final e ative a opção "Enable device code sign-in for Codex, Excel, PowerPoint, and Word". Depois, digite o código novamente.

Não encontrou essa opção? Você está em um plano de trabalho. Veja abaixo.

No seu próprio computador, execute `openclaw models auth login` em um terminal.

## Planos de trabalho

Nos planos ChatGPT Business, Enterprise ou Edu, o workspace decide se os membros podem entrar com um código. Até que isso seja permitido, a página da OpenAI pede que você fale com o administrador do workspace, e o código na página de configuração expira.

Um proprietário ou administrador do workspace pode ativar essa opção no ChatGPT:

1. Abra [Configurações do workspace, Permissões e funções](https://chatgpt.com/admin/permissions).
2. Encontre "Codex Local" (em alguns workspaces, "Codex and Work Local").
3. Ative "Allow members to use Codex locally" (ou "Allow members to use Codex and Work Locally") e "Enable device code authentication for Codex CLI".

Depois, pressione **Gerar novo código** na página de configuração. Não é administrador? Envie estas etapas para quem administra o workspace. Enquanto isso, pressione **Use a IA incluída** abaixo do código (ou **Use a IA incluída** depois que ele expirar) para começar sem entrar e mudar para o ChatGPT mais tarde.

## Limites de uso

Um plano do ChatGPT tem um limite de 5 horas e um limite semanal. Em **Configurações**, **Modelo** mostra quanto você usou de cada limite e quando ele é redefinido. O trabalho em segundo plano é pausado bem antes de atingir um limite, para deixar espaço para seus próprios chats. Quando um limite é atingido, o topo do painel informa quando ele será redefinido. Veja [Modelo](model.md).

## Importar suas habilidades do ChatGPT

Em **Configurações**, **Habilidades**, pressione **Importar**, escolha **Do ChatGPT** e pressione **Encontrar minhas habilidades**. Só as instruções são importadas. Veja [Habilidades](skills.md).

## Remover

Escolha outro modelo na página de configuração (ou, no seu próprio computador, entre em outro provedor da mesma forma). Para revogar o acesso na OpenAI, encerre a sessão nas configurações de segurança do ChatGPT.

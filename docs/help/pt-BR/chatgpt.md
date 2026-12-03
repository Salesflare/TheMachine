---
title: ChatGPT
area: connections
summary: Entre com o ChatGPT para usar sua Machine com seu plano do ChatGPT e importar suas habilidades do ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI, Use Included AI instead
translated: e2543466fdd11104
---
## Para que serve

Entre com o ChatGPT e sua Machine usa o ChatGPT para ler e criar rascunhos com seu próprio plano do ChatGPT. A The Machine não tem IA própria: as solicitações vão direto para a OpenAI, na sua conta e sujeitas aos termos dela.

## Entrar

Em uma Machine hospedada, pressione **Entrar com o ChatGPT** na página de configuração e digite no ChatGPT o código exibido. Saiu da conta depois? Pressione **Conectar ao ChatGPT novamente**.

Se a OpenAI rejeitar o código, abra as [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security), role até o fim e ative a opção "Ativar login com código de dispositivo para Codex, Excel, PowerPoint e Word". Depois, digite o código novamente.

Não encontrou essa opção? Você está em um plano de trabalho. Veja abaixo.

No seu próprio computador, execute `openclaw models auth login` em um terminal.

## Planos de trabalho

Nos planos ChatGPT Business, Enterprise ou Edu, o workspace decide se os membros podem entrar com um código. Até permitir isso, a página da OpenAI pede que você entre em contato com o administrador do workspace, e o código na página de configuração expira.

O proprietário ou administrador do workspace pode ativar essa opção no ChatGPT:

1. Abra [Configurações do workspace, Permissões e funções](https://chatgpt.com/admin/permissions).
2. Encontre "Codex Local" (em alguns workspaces, "Codex and Work Local").
3. Ative "Permitir que membros usem o Codex localmente" (ou "Permitir que membros usem o Codex e o Work localmente") e "Ativar autenticação por código de dispositivo para Codex CLI".

Depois, pressione **Gerar novo código** na página de configuração. Você não é administrador? Envie estas etapas para a pessoa responsável. Enquanto isso, pressione **Usar a IA incluída** abaixo do código (ou **Use a IA incluída** depois que ele expirar) para começar sem entrar em uma conta. Você pode mudar para o ChatGPT mais tarde.

## Limites de uso

Os planos do ChatGPT têm um limite de 5 horas e um limite semanal. Em **Configurações**, **Modelo** mostra quanto de cada limite foi usado e quando ele é renovado. As tarefas em segundo plano são pausadas bem antes de atingir um limite, para deixar espaço para seus próprios chats. Quando um limite é atingido, o topo do painel informa quando ele será renovado. Veja [Modelo](model.md).

## Importar suas habilidades do ChatGPT

Em **Configurações**, **Habilidades**, pressione **Importar**, escolha **Do ChatGPT** e pressione **Encontrar minhas habilidades**. Só as instruções são importadas. Veja [Habilidades](skills.md).

## Remover

Escolha outro modelo na página de configuração (ou, no seu próprio computador, entre em outro provedor da mesma forma). Para remover o acesso pelo lado da OpenAI, encerre a sessão nas configurações de segurança do ChatGPT.

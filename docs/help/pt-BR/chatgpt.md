---
title: ChatGPT
area: connections
summary: Faça login no ChatGPT para usar sua Machine no seu plano do ChatGPT e importar suas habilidades do ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI
translated: 91ad22266718bf77
---
## Para que serve

Faça login no ChatGPT para que sua Machine leia e crie rascunhos com ele, usando seu próprio plano do ChatGPT. A The Machine não tem IA própria: as solicitações vão direto para a OpenAI, na sua conta e sujeitas aos termos dela.

## Fazer login

Em uma Machine hospedada, clique em **Entrar com ChatGPT** na página de configuração e insira no ChatGPT o código exibido. Saiu da conta depois? Clique em **Reconectar ao ChatGPT**.

A OpenAI recusou o código? Acesse as [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security), role até o fim e ative a opção "Ativar login com código de dispositivo para Codex, Excel, PowerPoint e Word". Depois, insira o código novamente.

Não encontrou essa opção? Você está em um plano de trabalho. Veja abaixo.

No seu próprio computador, execute `openclaw models auth login` em um terminal.

## Planos de trabalho

No ChatGPT Business, Enterprise ou Edu, o workspace decide se os membros podem fazer login com um código. Até que isso seja permitido, a página da OpenAI pede que você entre em contato com a pessoa administradora do workspace, e o código na página de configuração expira.

A pessoa proprietária ou administradora do workspace pode ativar essa opção no ChatGPT:

1. Acesse [Configurações do workspace, Permissões e funções](https://chatgpt.com/admin/permissions).
2. Encontre "Codex Local" (em alguns workspaces, "Codex and Work Local").
3. Ative "Permitir que os membros usem o Codex localmente" (ou "Permitir que os membros usem o Codex e o Work localmente") e "Ativar autenticação por código de dispositivo para Codex CLI".

Depois, clique em **Gerar novo código** na página de configuração. Não é uma pessoa administradora? Envie estas instruções para ela. Enquanto isso, clique em **Usar IA incluída** na mesma etapa para começar sem fazer login. Você pode mudar para o ChatGPT depois.

## Limites de uso

Um plano do ChatGPT tem um limite de 5 horas e um limite semanal. Em **Configurações**, **Modelo**, você vê quanto já usou de cada limite e quando ele será redefinido. As tarefas em segundo plano são pausadas bem antes de atingir um limite, para deixar espaço para seus próprios chats. Quando um limite é atingido, o topo do painel mostra quando ele será redefinido. Veja [Modelo](model.md).

## Importar suas habilidades do ChatGPT

Em **Configurações**, **Habilidades**, clique em **Importar**, escolha **Do ChatGPT** e clique em **Encontrar minhas habilidades**. Só as instruções delas são importadas. Veja [Habilidades](skills.md).

## Remover

Escolha outro modelo na página de configuração ou, no seu próprio computador, faça login em outro provedor da mesma forma. Para cortar o acesso pelo lado da OpenAI, saia da sessão nas configurações de segurança do ChatGPT.

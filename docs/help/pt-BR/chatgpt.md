---
title: ChatGPT
area: connections
summary: Entre no ChatGPT para usar sua Machine com seu plano do ChatGPT e importar suas habilidades do ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 7c5c7de48c449a5b
---
## Para que serve

Entre no ChatGPT para que sua Machine leia e crie rascunhos com ele, usando seu próprio plano do ChatGPT. A Machine não tem IA própria: as solicitações vão direto para a OpenAI, na sua conta e sujeitas aos termos dela.

## Entrar

Em uma Machine hospedada, clique em **Entrar com o ChatGPT** na página de configuração. Saiu da conta depois? Clique em **Conectar novamente ao ChatGPT**.

**Etapa 1.** Abra as [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). Na parte inferior, ative "Ativar login com código de dispositivo para Codex, Excel, PowerPoint e Word". Se a opção já estiver ativada, vá para a etapa 2. Não encontrou essa opção? Você está usando um plano de trabalho. Veja abaixo.

**Etapa 2.** Clique em **Copiar código e abrir a OpenAI** e cole o código nessa página. Prefere não usar o ChatGPT? Clique em **Usar outra opção**.

Ainda está esperando depois de cerca de um minuto? Confira novamente a opção em [Configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). Se o código expirar, clique em **Gerar novo código**.

Se a página oferecer **Use a IA incluída**, clique nessa opção para começar sem entrar na conta. O código continua disponível em **Conectar o ChatGPT também**: autorize-o para que o ChatGPT assuma. Se o código expirar, a IA incluída continuará funcionando e você poderá gerar outro código.

No seu próprio computador, execute `openclaw models auth login` em um terminal.

## Planos de trabalho

Nos planos ChatGPT Business, Enterprise ou Edu, o espaço de trabalho decide se os membros podem entrar com um código. Até que isso seja permitido, a página da OpenAI pede que você entre em contato com o administrador do espaço de trabalho, e o código na página de configuração expira.

O proprietário ou administrador do espaço de trabalho precisa ativar essa opção no ChatGPT:

1. Abra [Configurações do espaço de trabalho, Permissões e funções](https://chatgpt.com/admin/permissions).
2. Encontre "Codex Local" (em alguns espaços de trabalho, "Codex e Work Local").
3. Ative "Permitir que os membros usem o Codex localmente" (ou "Permitir que os membros usem o Codex e o Work localmente") e "Ativar autenticação por código de dispositivo para Codex CLI".

Depois, digite o código ou clique em **Gerar novo código** se ele tiver expirado. Não é administrador? Envie estas etapas para essa pessoa. Enquanto isso, **Use a IA incluída** permite começar sem entrar na conta, se essa opção aparecer na página de configuração.

## Limites de uso

Um plano do ChatGPT tem um limite de 5 horas e um limite semanal. **Configurações**, **Modelo** mostra quanto de cada limite foi usado e quando ele será renovado. O trabalho em segundo plano é pausado bem antes de você atingir um limite, para deixar espaço para seus próprios chats. Quando um limite é atingido, a parte superior do painel mostra quando ele será renovado. Veja [Modelo](model.md).

## Importar suas habilidades do ChatGPT

Em **Configurações**, **Habilidades**, clique em **Importar**, escolha **Do ChatGPT** e clique em **Encontrar minhas habilidades**. Só as instruções são importadas. Veja [Habilidades](skills.md).

## Remover o ChatGPT

Escolha outro modelo na página de configuração (ou, no seu próprio computador, entre em outro provedor do mesmo jeito). Para revogar o acesso na OpenAI, saia da sessão nas configurações de segurança do ChatGPT.

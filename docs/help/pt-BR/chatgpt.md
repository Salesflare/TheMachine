---
title: ChatGPT
area: connections
summary: Entre com o ChatGPT para usar sua Machine no seu plano do ChatGPT e importar suas habilidades do ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 93a2ee5fe628f599
---
## Para que serve

Entre com o ChatGPT para que sua Machine leia e crie rascunhos usando seu próprio plano do ChatGPT. Não treinamos modelos de IA: as solicitações vão direto para a OpenAI, na sua conta e de acordo com os termos dela.

## Entrar

Em uma Machine hospedada, pressione **Entrar com o ChatGPT** na página de configuração. Se você sair da conta depois, pressione **Reconectar ao ChatGPT**.

**Etapa 1.** Abra as [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). No fim da página, ative “Enable device code sign-in for Codex, Excel, PowerPoint, and Word”. Se a opção já estiver ativada, vá para a etapa 2. Não encontrou a opção? Você está em um plano de trabalho. Veja abaixo.

**Etapa 2.** Pressione **Copiar código e abrir OpenAI** e cole o código na página que abrir. Prefere não usar o ChatGPT? Pressione **Usar outra opção**.

Ainda está aguardando depois de cerca de um minuto? Confira novamente a opção nas [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). Se o código expirar, pressione **Novo código**.

Se a página mostrar **Use a IA incluída**, pressione essa opção para começar sem entrar na conta. A IA incluída funciona com o Microsoft Azure OpenAI. As solicitações também podem ser processadas fora da UE. O código continua disponível em **Conectar o ChatGPT também**: autorize-o para que o ChatGPT assuma. Se ele expirar, a IA incluída continuará funcionando e você poderá gerar outro código.

No seu próprio computador, pressione **Continuar com o ChatGPT** em **Configurações**, **Modelo**. Se sua Machine usar OpenClaw nesse computador, execute `openclaw models auth login` em um terminal.

## Planos de trabalho

Nos planos ChatGPT Business, Enterprise ou Edu, o espaço de trabalho decide se os membros podem entrar com um código. Enquanto isso não for permitido, a página da OpenAI pedirá que você entre em contato com o administrador do espaço de trabalho, e o código na página de configuração expirará.

O proprietário ou administrador do espaço de trabalho pode ativar essa opção no ChatGPT:

1. Abra [Configurações do espaço de trabalho, Permissões e funções](https://chatgpt.com/admin/permissions).
2. Encontre “Codex Local” (em alguns espaços de trabalho, “Codex and Work Local”).
3. Ative “Allow members to use Codex locally” (ou “Allow members to use Codex and Work Locally”) e “Enable device code authentication for Codex CLI”.

Depois, digite o código ou pressione **Novo código** se ele tiver expirado. Você não é administrador? Envie estas etapas para a pessoa responsável. Enquanto isso, **Use a IA incluída** permite começar sem entrar na conta, se essa opção aparecer na página de configuração.

## Limites de uso

Os planos do ChatGPT têm um limite de 5 horas e um limite semanal. Em **Configurações**, **Modelo**, você pode ver quanto já usou de cada limite e quando ele será redefinido. O trabalho em segundo plano é pausado bem antes de atingir o limite, para deixar espaço para seus próprios chats. Quando um limite é atingido, a parte superior do painel mostra quando ele será redefinido. Consulte [Modelo](model.md).

## Importar suas habilidades do ChatGPT

Em **Aprendizado**, **Habilidades**, pressione **Importar**, escolha **Do ChatGPT** e pressione **Encontrar minhas habilidades**. A importação inclui apenas as instruções das habilidades. Consulte [Habilidades](skills.md).

## Remover o ChatGPT

Escolha outro modelo na página de configuração. No seu próprio computador, entre em outro provedor da mesma forma. Para revogar o acesso pelo lado da OpenAI, saia da sessão nas configurações de segurança do ChatGPT.

---
title: ChatGPT
area: connections
summary: Entre com o ChatGPT para usar sua Machine no seu plano do ChatGPT e importar suas habilidades do ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f4047f1564407303
---
## Para que serve

Entre com o ChatGPT para sua Machine ler e criar rascunhos com ele, usando seu próprio plano do ChatGPT. Não treinamos modelos de IA: as solicitações vão direto para a OpenAI, na sua conta e de acordo com os termos dela.

## Entrar

Em uma Machine hospedada, pressione **Entrar com o ChatGPT** na página de configuração. Saiu da conta depois? Pressione **Conectar ao ChatGPT novamente**.

**Etapa 1.** Abra as [Configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). Na parte inferior, ative "Permitir login com código de dispositivo para Codex, Excel, PowerPoint e Word". Se já estiver ativado, vá para a etapa 2. Não encontrou essa opção? Você está em um plano de trabalho. Veja abaixo.

**Etapa 2.** Pressione **Copiar código e abrir a OpenAI** e cole o código na página que abrir. Prefere não usar o ChatGPT? Pressione **Usar outra opção**.

Ainda está esperando depois de cerca de um minuto? Confira a opção novamente nas [Configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). Se o código expirar, pressione **Gerar novo código**.

Se a página mostrar **Use a IA incluída**, pressione essa opção para começar sem entrar em uma conta. A IA incluída funciona no Microsoft Azure OpenAI na União Europeia. O código continua disponível em **Conectar o ChatGPT também**: aprove-o para passar a usar o ChatGPT. Se ele expirar, a IA incluída continua funcionando e você pode gerar um novo código.

No seu próprio computador, execute `openclaw models auth login` em um terminal.

## Planos de trabalho

Nos planos ChatGPT Business, Enterprise ou Edu, o espaço de trabalho decide se os membros podem entrar com um código. Enquanto isso não for permitido, a página da OpenAI pede que você fale com o administrador do espaço de trabalho, e o código na página de configuração expira.

O proprietário ou administrador do espaço de trabalho pode ativar essa opção no ChatGPT:

1. Abra [Configurações do espaço de trabalho, Permissões e funções](https://chatgpt.com/admin/permissions).
2. Encontre "Codex Local" (em alguns espaços de trabalho, "Codex and Work Local").
3. Ative "Permitir que os membros usem o Codex localmente" (ou "Permitir que os membros usem o Codex e o Work localmente") e "Ativar autenticação por código de dispositivo para Codex CLI".

Depois, insira o código ou pressione **Gerar novo código** se ele tiver expirado. Não é administrador? Envie estas etapas para o administrador. Enquanto isso, **Use a IA incluída** permite começar sem entrar em uma conta, se essa opção aparecer na página de configuração.

## Limites de uso

Os planos do ChatGPT têm um limite de 5 horas e um limite semanal. Em **Configurações**, **Modelo** mostra quanto de cada limite foi usado e quando ele será redefinido. As tarefas em segundo plano são pausadas bem antes de atingir um limite, para deixar espaço para seus próprios chats. Quando um limite é atingido, a parte superior do painel mostra quando ele será redefinido. Consulte [Modelo](model.md).

## Importar suas habilidades do ChatGPT

Em **Configurações**, **Habilidades**, pressione **Importar**, escolha **Do ChatGPT** e pressione **Encontrar minhas habilidades**. Apenas as instruções delas são importadas. Consulte [Habilidades](skills.md).

## Remover

Escolha outro modelo na página de configuração (ou, no seu próprio computador, entre em outro provedor da mesma forma). Para revogar o acesso pela OpenAI, saia da sessão nas configurações de segurança do ChatGPT.

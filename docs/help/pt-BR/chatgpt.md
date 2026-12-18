---
title: ChatGPT
area: connections
summary: Entre com o ChatGPT para usar sua Machine com seu plano do ChatGPT e importar suas habilidades do ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a56db07b587304f6
---
## Para que serve

Entre com o ChatGPT para que sua Machine use o serviço para ler e criar rascunhos, tudo no seu próprio plano do ChatGPT. Não treinamos modelos de IA: as solicitações vão direto para a OpenAI, vinculadas à sua conta e sujeitas aos termos da empresa.

## Entrar

Em uma Machine hospedada, pressione **Entrar com o ChatGPT** na página de configuração. Se você sair da conta depois, pressione **Reconectar ao ChatGPT**.

**Etapa 1.** Abra as [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). No fim da página, ative "Ativar login com código de dispositivo para Codex, Excel, PowerPoint e Word". Se já estiver ativado, vá para a etapa 2. Não encontrou essa opção? Você está em um plano de trabalho. Veja abaixo.

**Etapa 2.** Pressione **Copiar código e abrir OpenAI** e cole o código na página. Prefere não usar o ChatGPT? Pressione **Usar outra opção**.

Ainda está esperando depois de cerca de um minuto? Confira novamente a opção nas [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). Se o código expirar, pressione **Novo código**.

Se a página mostrar **Use a IA incluída**, pressione essa opção para começar sem entrar na conta. A IA incluída funciona no Microsoft Azure OpenAI na UE. O código continua disponível em **Conectar ao ChatGPT também**: aprove-o para que o ChatGPT assuma. Se ele expirar, a IA incluída continuará funcionando e você poderá gerar um novo código.

No seu próprio computador, execute `openclaw models auth login` em um terminal.

## Planos de trabalho

Nos planos ChatGPT Business, Enterprise ou Edu, o workspace decide se os membros podem entrar com um código. Enquanto isso não for permitido, a página da OpenAI pede que você entre em contato com o administrador do workspace, e o código na página de configuração expira.

Um proprietário ou administrador do workspace pode ativar essa opção no ChatGPT:

1. Abra [Configurações do workspace, Permissões e funções](https://chatgpt.com/admin/permissions).
2. Encontre "Codex Local" (em alguns workspaces, "Codex e Work Local").
3. Ative "Permitir que os membros usem o Codex localmente" (ou "Permitir que os membros usem o Codex e o Work localmente") e "Ativar autenticação por código de dispositivo para o Codex CLI".

Depois, insira o código ou pressione **Novo código** se ele tiver expirado. Não é administrador? Envie estas etapas para o administrador. Enquanto isso, **Use a IA incluída** permite começar sem entrar na conta, se essa opção aparecer na página de configuração.

## Limites de uso

Um plano do ChatGPT tem um limite de 5 horas e outro semanal. Em **Configurações** > **Modelo**, você vê quanto já usou de cada limite e quando eles são redefinidos. As tarefas em segundo plano são pausadas bem antes de atingir um limite, para deixar espaço para seus próprios chats. Quando um limite é atingido, a parte de cima do painel informa quando ele será redefinido. Consulte [Modelo](model.md).

## Importar suas habilidades do ChatGPT

Em **Aprendizado** > **Habilidades**, pressione **Importar**, escolha **Do ChatGPT** e pressione **Encontrar minhas habilidades**. A importação inclui apenas as instruções. Consulte [Habilidades](skills.md).

## Remover

Escolha outro modelo na página de configuração ou, no seu próprio computador, entre em outro provedor da mesma forma. Para revogar o acesso pela OpenAI, saia da sessão nas configurações de segurança do ChatGPT.

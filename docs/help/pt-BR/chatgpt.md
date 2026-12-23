---
title: ChatGPT
area: connections
summary: Faça login com o ChatGPT para usar sua Machine com seu plano do ChatGPT e importar suas habilidades do ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 4fcf2949e0d3a5d2
---
## Para que serve

Faça login com o ChatGPT para que sua Machine use o ChatGPT para ler e criar rascunhos, usando seu próprio plano do ChatGPT. Não treinamos modelos de IA: as solicitações vão direto para a OpenAI, de acordo com sua conta e os termos da OpenAI.

## Fazer login

Em uma Machine hospedada, clique em **Entrar com ChatGPT** na página de configuração. Saiu da conta depois? Clique em **Reconectar ao ChatGPT**.

**Etapa 1.** Abra as [Configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). No fim da página, ative "Permitir login com código de dispositivo para Codex, Excel, PowerPoint e Word". Se a opção já estiver ativada, vá para a etapa 2. Não encontrou a opção? Você está em um plano de trabalho. Veja abaixo.

**Etapa 2.** Clique em **Copiar código e abrir a OpenAI** e cole o código na página que abrir. Prefere não usar o ChatGPT? Clique em **Usar outra opção**.

Ainda está aguardando depois de cerca de um minuto? Confira novamente a opção nas [Configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). Se o código expirar, clique em **Novo código**.

Se a página mostrar **Use a IA incluída**, clique nessa opção para começar sem fazer login. A IA incluída funciona com o Microsoft Azure OpenAI. As solicitações também podem ser processadas fora da UE. O código continua disponível em **Conectar ChatGPT também**: aprove-o para que o ChatGPT assuma. Se ele expirar, a IA incluída continuará funcionando e você poderá gerar um novo código.

No seu próprio computador, execute `openclaw models auth login` em um terminal.

## Planos de trabalho

Nos planos ChatGPT Business, Enterprise ou Edu, o espaço de trabalho decide se os membros podem fazer login com um código. Até que essa opção seja ativada, a página da OpenAI pedirá que você entre em contato com o administrador do espaço de trabalho, e o código na página de configuração expirará.

O proprietário ou administrador do espaço de trabalho ativa essa opção no ChatGPT:

1. Abra [Configurações do espaço de trabalho, Permissões e funções](https://chatgpt.com/admin/permissions).
2. Encontre "Codex Local" (em alguns espaços de trabalho, "Codex and Work Local").
3. Ative "Permitir que os membros usem o Codex localmente" (ou "Permitir que os membros usem o Codex e o Work localmente") e "Ativar autenticação por código de dispositivo para o Codex CLI".

Depois, insira o código ou clique em **Novo código** se ele tiver expirado. Não é administrador? Envie essas etapas para o administrador. Enquanto isso, **Use a IA incluída** permite começar sem fazer login, se essa opção aparecer na página de configuração.

## Limites de uso

Um plano do ChatGPT tem um limite de 5 horas e um limite semanal. Em **Configurações**, **Modelo**, você pode ver quanto usou de cada limite e quando ele será renovado. As tarefas em segundo plano são pausadas bem antes de atingir um limite, para deixar espaço para seus próprios chats. Quando um limite é atingido, a parte superior do painel informa quando ele será renovado. Veja [Modelo](model.md).

## Importar suas habilidades do ChatGPT

Em **Aprendizado**, **Habilidades**, clique em **Importar**, escolha **Do ChatGPT** e clique em **Encontrar minhas habilidades**. Só as instruções delas são importadas. Veja [Habilidades](skills.md).

## Remover

Escolha outro modelo na página de configuração (ou, no seu próprio computador, faça login em outro provedor da mesma forma). Para remover o acesso pela OpenAI, encerre a sessão nas configurações de segurança do ChatGPT.

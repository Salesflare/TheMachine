---
title: ChatGPT
area: connections
summary: Entre com o ChatGPT para usar sua Machine no seu plano do ChatGPT e importar suas habilidades do ChatGPT.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f2f2781293fd906b
---
## Para que serve

Entre com o ChatGPT para que sua Machine leia e escreva com ele, usando seu próprio plano do ChatGPT. Não treinamos modelos de IA: as solicitações vão diretamente para a OpenAI, na sua conta e de acordo com os termos dela.

## Entrar

Em uma Machine hospedada, clique em **Entrar com ChatGPT** na página de configuração.

A sessão foi encerrada depois? Clique em **Entrar de novo** no topo de Tarefas ou na mensagem de e-mail ou do Telegram sobre isso. Tudo acontece em uma janela: clique em **Copiar o código e abrir a OpenAI**, cole o código na página da OpenAI e volte. Sua Machine fará uma pergunta rápida ao ChatGPT e informará se funcionou. Se o código expirar, clique em **Pedir um novo código**. Você continuará conectado até que o novo acesso seja aprovado.

Um cartão no topo de Tarefas pede para você clicar em **Entrar com ChatGPT**? Esse método não usa código. No app da The Machine, confirme na página do ChatGPT e volte. No navegador, você vai parar em uma página que não abre: copie o endereço dela, volte e clique em **Cole o endereço**. É necessário ter um plano pago.

Se você escolheu a IA incluída, ela continuará trabalhando. Clique em **Usar seu ChatGPT** para mudar.

Na primeira vez:

**Etapa 1.** Abra as [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). Na parte de baixo, ative “Permitir login com código do dispositivo para Codex, Excel, PowerPoint e Word”. Se a opção já estiver ativada, vá para a etapa 2. Não encontrou? Você está em um plano de trabalho. Veja abaixo.

**Etapa 2.** Clique em **Copiar o código e abrir a OpenAI** e cole o código na página da OpenAI. Se a OpenAI recusar o código mais tarde, **A OpenAI recusa o código?** tem as mesmas opções. Prefere não usar o ChatGPT? Clique em **Usar outra opção**.

Ainda esperando depois de cerca de um minuto? Confira a opção de novo nas [configurações de segurança do ChatGPT](https://chatgpt.com/settings/security). Se o código expirar, clique em **Novo código**.

Se a página mostrar **Usar a IA incluída**, clique nessa opção para começar sem entrar em uma conta. A IA incluída funciona com o Microsoft Azure OpenAI. As solicitações também podem ser processadas fora da UE. O código continua disponível em **Conectar o ChatGPT também**: aprove o acesso para o ChatGPT assumir. Se o código expirar, a IA incluída continuará funcionando, e você poderá pedir um novo código.

No seu próprio computador, clique em **Continuar com o ChatGPT** em **Configurações**, **Modelo**. Se sua Machine funcionar com o OpenClaw, execute `openclaw models auth login` em um terminal.

## Planos de trabalho

Nos planos ChatGPT Business, Enterprise ou Edu, o espaço de trabalho decide se os membros podem entrar com um código. Enquanto isso não for permitido, a página da OpenAI pedirá que você entre em contato com o administrador do espaço de trabalho, e o código da página de configuração expirará.

Um proprietário ou administrador do espaço de trabalho pode ativar essa opção no ChatGPT:

1. Abra [Configurações do espaço de trabalho, Permissões e funções](https://chatgpt.com/admin/permissions).
2. Encontre “Codex Local” (em alguns espaços de trabalho, “Codex and Work Local”).
3. Ative “Permitir que os membros usem o Codex localmente” (ou “Permitir que os membros usem o Codex e o Work localmente”) e “Ativar autenticação com código do dispositivo para a CLI do Codex”.

Depois, digite o código ou clique em **Novo código** se ele tiver expirado. Não é administrador? Envie estas etapas para a pessoa responsável. Enquanto isso, **Usar a IA incluída** permite começar sem entrar em uma conta, se essa opção aparecer na página de configuração.

## Limites de uso

Os planos do ChatGPT têm limites de 5 horas e semanais. **Configurações**, **Modelo** mostra quanto você usou de cada limite e quando ele será redefinido. O trabalho em segundo plano é pausado bem antes de atingir um limite, para deixar espaço para suas próprias conversas. Quando um limite é atingido, o topo do painel informa quando ele será redefinido. Veja [Modelo](model.md).

## Importar suas habilidades do ChatGPT

Em **Aprendizado**, **Habilidades**, clique em **Importar**, escolha **Do ChatGPT** e clique em **Encontrar minhas habilidades**. Só as instruções serão importadas. Veja [Habilidades](skills.md).

## Remover

Escolha outro modelo na página de configuração ou, no seu próprio computador, entre em outro provedor da mesma forma. Para remover o acesso pelo lado da OpenAI, saia da sessão nas configurações de segurança do ChatGPT.

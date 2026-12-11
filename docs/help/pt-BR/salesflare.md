---
title: Salesflare CRM
area: connections
summary: Contas, contatos e oportunidades, para ela saber quem importa. Ela lê os dados usando sua chave de API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: ebad7aa388906369
---
## O que ela lê

Suas contas, seus contatos e suas oportunidades no Salesflare, além do histórico de cada conta: e-mails de colegas dos quais você não participou e reuniões com anotações.

Na [Caixa de entrada](inbox.md), uma conversa por e-mail do Salesflare aparece com o nome do cliente e mostra o assunto, como no Gmail. Abra a conversa para ler o que foi enviado.

## O que ela pode alterar

Nada. (No seu próprio computador, a configuração `join_pipelines` pode adicionar você a contas em pipelines escolhidos. Ela vem desativada por padrão.)

## Conectar

1. No Salesflare, abra [Configurações, chaves de API](https://app.salesflare.com/#/settings/apikeys) e crie uma chave.
2. Em uma Machine hospedada: abra sua página de configuração em app.themachine.computer/setup, acesse **Mais fontes**, abra Salesflare CRM, cole a chave e pressione **Conectar**.
3. No painel: **Conexões**, **Clientes**, Salesflare CRM, cole a chave e pressione **Conectar**. O cartão mostra o andamento da sincronização.

## Detalhes da sincronização

Em **Conexões**, **Clientes**, o Salesflare mostra o andamento: as contas verificadas nesta rodada, as que foram ignoradas porque o Salesflare estava lento demais e as que sua chave de API não consegue abrir (**sem acesso**). Se uma rodada levar horas, pode ser que ela tenha travado.

Os cartões mostram quantas contas ela leu nesta semana e quantos e-mails e reuniões importou.

Não é preciso fazer nada se algumas contas estiverem sem acesso: o restante chega normalmente. Se sua chave de API não conseguir abrir nenhuma conta, o cartão mostra **Precisa da sua ajuda**: use a chave de um usuário que consiga visualizá-las. Uma nova chave recomeça do início e lê a última semana novamente. Se o Salesflare continuar atingindo o tempo limite, mas cada nova tentativa funcionar, o status indica que o Salesflare está **lento às vezes**.

Se o Salesflare não tiver ativado o acesso ao histórico pelas chaves de API da sua equipe, o cartão informa isso. Nenhum e-mail ou reunião será importado até o suporte do Salesflare ativar o acesso. A verificação é feita novamente a cada 10 minutos no primeiro dia e, depois, aproximadamente a cada hora. A sincronização é retomada automaticamente quando o acesso funciona.

- **Parar**: nada novo será importado até você pressionar **Começar**. A sincronização continua de onde parou.
- **Reiniciar sincronização**: recomeça a sincronização e lê a última semana novamente. Nada do que já foi importado será perdido.
- **Chaves de API**: abre a página de chaves de API do Salesflare para criar uma nova chave.

## Remover

- No painel: **Conexões**, abra Salesflare, **Detalhes** e depois **Desconectar**. O que já foi importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado de Salesflare na página de configuração.

## Revogar o acesso no Salesflare

Exclua a chave de API no Salesflare, em Configurações, chaves de API.

---
title: Salesflare CRM
area: connections
summary: Contas, contatos e negócios para saber quem é importante. Lê os dados usando sua chave de API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 901dec186142b216
---
## O que ela lê

Suas contas, contatos e negócios no Salesflare, além do feed de cada conta: e-mails de colegas dos quais você não participou e reuniões com anotações.

Na [Caixa de entrada](inbox.md), uma conversa por e-mail do Salesflare aparece com o nome do cliente e mostra o assunto, como no Gmail. Abra a conversa para ler o que foi enviado. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha mantém esse link. Tarefas que terminam com o status **Parece feito** não aparecem na linha da Caixa de entrada.

## O que ela pode alterar

Nada. (No seu próprio computador, a configuração `join_pipelines` pode adicionar você a contas em pipelines escolhidos. Ela vem desativada por padrão.)

## Conectar

1. No Salesflare, abra [Configurações, chaves de API](https://app.salesflare.com/#/settings/apikeys) e crie uma chave.
2. Em uma Machine hospedada: abra sua página de configuração em app.themachine.computer/setup, acesse **Mais fontes**, abra Salesflare CRM, cole a chave e pressione **Conectar**.
3. No painel: acesse **Conexões**, **Clientes**, Salesflare CRM, cole a chave e pressione **Conectar**. O cartão mostra o andamento da sincronização.

## Detalhes da sincronização

Em **Conexões**, **Clientes**, o Salesflare mostra o andamento: contas verificadas nesta rodada, as que foram ignoradas porque o Salesflare estava lento e as que sua chave de API não consegue abrir (**sem acesso**). Se uma rodada durar horas, o cartão avisa que ela pode estar travada.

Os indicadores mostram quantas contas foram lidas nesta semana e quantos e-mails e reuniões foram importados.

Não é preciso fazer nada se algumas contas estiverem sem acesso: o restante é importado normalmente. Se sua chave de API não conseguir abrir nenhuma conta, o cartão mostra **Precisa da sua ajuda**: use a chave de um usuário que tenha acesso a elas. Uma nova chave começa do início e lê novamente a última semana. Se o Salesflare continuar excedendo o tempo limite, mas cada nova tentativa conseguir concluir, o cartão informa que o Salesflare está **lento às vezes**.

Se o Salesflare não tiver ativado o acesso ao feed por chaves de API para sua equipe, o cartão avisa: nenhum e-mail ou reunião será importado até o suporte do Salesflare ativar o acesso. A verificação é feita a cada 10 minutos no primeiro dia e, depois, aproximadamente a cada hora. A sincronização continua automaticamente assim que o acesso funcionar.

- **Parar**: nada novo será importado até você pressionar **Começar**. A sincronização continua de onde parou.
- **Reiniciar sincronização**: recomeça e lê novamente a última semana. Nada do que já foi importado será perdido.
- **Chaves de API**: abre a página de chaves de API do Salesflare para criar uma nova chave.

## Remover

- No painel: acesse **Conexões**, abra Salesflare, selecione **Detalhes** e depois **Desconectar**. O que já foi importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado de Salesflare na página de configuração.

## Revogar o acesso no Salesflare

Exclua a chave de API no Salesflare, em Configurações, Chaves de API.

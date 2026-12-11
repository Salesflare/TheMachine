---
title: Salesflare CRM
area: connections
summary: Contas, contatos e oportunidades para saber quem importa. A leitura é feita com sua chave de API.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 364dc0cd354a00f2
---
## O que a integração lê

Suas contas, contatos e oportunidades no Salesflare, além do feed de cada conta: e-mails de colegas dos quais você não participou e reuniões com anotações.

Na [Caixa de entrada](inbox.md), uma conversa de e-mail do Salesflare aparece com o nome do cliente e mostra o assunto, como no Gmail. Abra a conversa para ler o que foi enviado. Se o e-mail mais recente gerou uma tarefa marcada como feita ou como não necessária, a linha mantém esse link. Tarefas marcadas como **Parece feito** não aparecem na linha da Caixa de entrada.

Os e-mails mantêm o espaçamento entre parágrafos e as quebras de linha simples, com uma linha em branco entre a assinatura e a mensagem citada abaixo. E-mails mais antigos recuperam o espaçamento quando chegam por uma sincronização normal.

## O que a integração pode alterar

Nada. (No seu próprio computador, a configuração `join_pipelines` pode fazer com que ela adicione você a contas nos pipelines escolhidos. Essa opção vem desativada por padrão.)

## Conectar

1. No Salesflare, abra [Configurações, chaves de API](https://app.salesflare.com/#/settings/apikeys) e crie uma chave.
2. Em uma Machine hospedada: abra sua página de configuração em app.themachine.computer/setup, acesse **Mais fontes**, abra Salesflare CRM, cole a chave e pressione **Conectar**.
3. No painel: **Conexões**, **Clientes**, Salesflare CRM, cole a chave e pressione **Conectar**. O cartão mostrará o andamento.

## Detalhes da sincronização

Em **Conexões**, **Clientes**, o Salesflare mostra o andamento: quantas contas foram verificadas nesta rodada, quantas foram ignoradas porque o Salesflare estava lento e quantas não podem ser abertas com sua chave de API (**sem acesso**). Se uma rodada durar horas, a integração avisa que ela pode estar travada.

Os cartões mostram quantas contas foram lidas nesta semana e quantos e-mails e reuniões foram importados.

Não é preciso corrigir algumas contas sem acesso: as demais são importadas normalmente. Se sua chave de API não puder abrir nenhuma conta, o cartão mostrará **Precisa da sua ajuda**: use a chave de um usuário que possa acessá-las. Uma nova chave começa do zero e lê novamente a última semana. Se o Salesflare continuar excedendo o tempo limite, mas cada nova tentativa funcionar, a integração avisará que o Salesflare está **lento às vezes**.

Se o Salesflare não tiver ativado o acesso ao feed para chaves de API da sua equipe, o cartão avisará: nenhum e-mail ou reunião será importado até o suporte do Salesflare ativar o acesso. A integração verifica novamente a cada 10 minutos no primeiro dia e, depois, aproximadamente a cada hora. Assim que funcionar, ela continua sozinha.

- **Parar**: nada novo será importado até você pressionar **Começar**. A sincronização continua de onde parou.
- **Reiniciar sincronização**: começa novamente e lê a última semana outra vez. Nada do que já foi importado será perdido.
- **Chaves de API**: abre a página de chaves de API do Salesflare para criar uma nova chave.

## Remover a integração

- No painel: **Conexões**, abra Salesflare, **Detalhes** e, em seguida, **Desconectar**. O que já foi importado permanece.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da integração na página de configuração.

## Revogar o acesso no Salesflare

Exclua a chave de API no Salesflare, em Configurações, Chaves de API.

---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine com a sua sessão iniciada. Ela só responde depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 39e672638573ec11
---
## O que ela lê

Suas mensagens do LinkedIn. Ela as lê de vez em quando, enquanto você está acordado, no navegador da sua Machine com a sua sessão iniciada. Não marca nenhuma mensagem como lida. Mensagens em conversas que você arquivou e solicitações de mensagem também são incluídas. Spam fica de fora.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões no LinkedIn que já estão no seu Graph, usando sua lista de Conexões. Ela não abre os perfis dessas pessoas nem adiciona novas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo seja exclusivo entre as pessoas do seu Graph. A página da pessoa também mostra há quanto tempo vocês estão conectados.

Ela lê bem devagar: uma página por vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam aproximadamente quatro dias. Se o LinkedIn impedir o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta a uma mensagem ou uma nova mensagem para um perfil que você indicar, mas somente depois que você aprovar a tarefa. Até lá, ela apenas prepara rascunhos. A única exceção são as boas-vindas do LinkedIn abaixo, depois que você aprovar os textos.

O LinkedIn não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada por você causem problemas. O envio em massa ou automatizado pode bloquear uma conta.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá boas-vindas às pessoas que uma das suas conexões adiciona, como uma etapa de inscrição no Zapier: um convite de conexão com uma nota, depois uma mensagem 2 horas após a aceitação e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Use chaves em volta de first_name no lugar do primeiro nome da pessoa. Nada mais será alterado.
3. Escolha quantos convites enviar por dia e a chave que adiciona pessoas (**Configurações**, **Apps**, **Adicionar uma chave**, com permissão de leitura e edição).
4. Pressione **Aprove e ative**.

A partir daí, ela envia essas mensagens sozinha, durante seu horário de trabalho. Ela ignora quem já está conectado a você ou já recebeu um convite e para de enviar para uma pessoa quando ela escreve para você ou quando o nome no perfil muda. Cada convite e mensagem aparece em Atividade.

Alterar um texto pausa o envio até você aprovar de novo. O modo Careful também pausa o envio. O mesmo acontece se o LinkedIn desconectar sua Machine ou pedir uma verificação de segurança. O cartão informa o motivo. **Pausar** e **Parar** ficam no cartão.

A chave inicia o processo para alguém que usa a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url` dessa pessoa.

## Conectar

1. No painel, abra **Conexões**, depois **Chat** e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal** e pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre no navegador da sua Machine. A conexão é feita automaticamente quando você entra.

Em uma Machine hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra LinkedIn, entre quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo em um terminal.

Uma segunda conta do LinkedIn usa um navegador próprio. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

O LinkedIn costuma enviar um código por e-mail na primeira vez que sua Machine entra. Digite-o na janela de entrada, em **Código**, e pressione **Entrar**. A página continua aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer em dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação de robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, selecione LinkedIn, pressione **Detalhes** e depois **Desconectar**. Ela para de ler. O que já foi importado continua lá.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Sair do LinkedIn

No LinkedIn, abra Configurações, Segurança e acesso à conta, Onde você está conectado e encerre a sessão do navegador da sua Machine.

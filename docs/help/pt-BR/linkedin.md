---
title: LinkedIn
area: connections
summary: Leia suas mensagens do LinkedIn no navegador da sua Machine, conectado à sua conta. As respostas só são enviadas depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: fadbdf30eeb5ae97
---
## O que ela lê

Suas mensagens do LinkedIn. Ela as lê de vez em quando, durante o período em que você está acordado, no navegador da sua Machine, conectado à sua conta. Ela não marca nada como lido. Também entram conversas arquivadas e solicitações de mensagem. Spam fica de fora.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no Graph, usando sua lista de Conexões. Ela não abre os perfis delas nem adiciona novas pessoas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, como em "Agora Head of Sales na Acme, antes Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que apenas uma pessoa no Graph tenha aquele nome completo. A página da pessoa também mostra há quanto tempo vocês estão conectados.

Ela lê bem devagar: uma página por vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam uns quatro dias. Se o LinkedIn bloquear o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md), quando você pressiona **Enviar**, ou uma mensagem que você aprova em uma tarefa. As respostas da Caixa de entrada são enviadas em ordem, usando o navegador da sua Machine conectado à sua conta. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada sem enviá-la de novo.

As boas-vindas do LinkedIn abaixo seguem o próprio cronograma depois que você aprova os textos.

O LinkedIn não oferece uma maneira oficial de fazer isso. Ler mensagens e enviar de vez em quando uma mensagem que você aprovou dificilmente vai causar problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá boas-vindas às pessoas que uma das suas conexões adiciona, como uma etapa de cadastro no Zapier: um convite para se conectar com uma nota, uma mensagem 2 horas depois que a pessoa aceita e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Use chaves para indicar onde deve aparecer o primeiro nome, assim: first_name. Nenhuma outra alteração será feita.
3. Escolha quantos convites enviar por dia e a chave que adiciona pessoas (**Configurações**, **Apps**, **Adicionar uma chave**, com permissão de leitura e edição).
4. Pressione **Aprove e ative**.

A partir daí, ela envia as mensagens automaticamente durante seu horário de trabalho. Ela ignora as pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar mensagens para alguém quando essa pessoa escreve para você ou muda o nome no perfil. Cada convite e mensagem aparece em Atividade.

Alterar um texto pausa o envio até você aprovar de novo. A opção Cuidadoso também pausa o envio. O mesmo acontece se o LinkedIn desconectar sua Machine ou pedir uma verificação de segurança: o cartão explica o motivo. **Pausar** e **Parar** ficam no cartão.

A chave inicia o processo para alguém com a ferramenta `start_linkedin_welcome`, usando `name` e `linkedin_url` dessa pessoa.

## Conectar

1. No painel, abra **Conexões**, depois **Chat** e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal** e pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre na sua conta pelo navegador da sua Machine. Depois de entrar, a conexão é feita automaticamente.

Se sua Machine estiver hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra LinkedIn, entre na sua conta quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz a mesma coisa no terminal.

Uma segunda conta do LinkedIn usa um navegador próprio. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que sua Machine entrar, o LinkedIn costuma enviar um código por e-mail. Digite o código na janela de entrada, em **Código**, e pressione **Entrar**. A página continua aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, escolha LinkedIn, pressione **Detalhes** e depois **Desconectar**. Ela para de ler as mensagens. O que já foi importado continua lá.
- Se sua Machine estiver hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Sair do LinkedIn

No LinkedIn, abra Settings, Sign in and security, Where you're signed in e encerre a sessão do navegador da sua Machine.

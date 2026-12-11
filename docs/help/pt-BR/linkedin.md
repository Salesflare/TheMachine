---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine com a sessão iniciada. As respostas só são enviadas depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 3584d889370abf25
---
## O que ela lê

Suas mensagens do LinkedIn. A sua Machine as lê de vez em quando, durante o dia, no próprio navegador, com a sessão iniciada como você. Ela não marca nenhuma mensagem como lida. Também chegam mensagens de conversas que você arquivou e solicitações de mensagem. Spam fica de fora.

Na [Caixa de entrada](inbox.md), **Lida** indica a mensagem mais recente que o LinkedIn informa como lida. A The Machine usa apenas os recibos de leitura que o LinkedIn fornece durante a sincronização habitual. Se o LinkedIn não compartilhar um recibo, não haverá indicação de **Lida**.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, usando sua lista de Conexões. Ela não abre os perfis dessas pessoas nem adiciona novas pessoas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra essas pessoas pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo apareça para apenas uma pessoa no seu Graph. A página dessa pessoa também mostra há quanto tempo vocês estão conectados.

A leitura é bem lenta: uma página por vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e apenas durante o dia. Cerca de 3.000 conexões levam uns quatro dias. Se o LinkedIn bloquear o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) quando você toca em **Enviar**, ou uma mensagem que você aprova em uma tarefa. As respostas da Caixa de entrada são enviadas em ordem pelo navegador da sua Machine, com a sessão iniciada. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada sem enviá-la de novo.

A saudação do LinkedIn abaixo segue o próprio cronograma depois que você aprova os textos.

O LinkedIn não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada por você causem problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

## Saudação do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá as boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de cadastro no Zapier: um convite de conexão com uma nota, depois uma mensagem 2 horas após a aceitação e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, toque em **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque first_name entre chaves no lugar do primeiro nome da pessoa. Nada mais será alterado.
3. Escolha quantos convites enviar por dia e a chave que adiciona pessoas (**Configurações**, **Apps**, **Adicionar uma chave**, com as permissões Read & edit).
4. Toque em **Aprove e ative**.

A partir daí, ela envia as mensagens automaticamente durante seu horário de trabalho. Ela ignora quem já é sua conexão ou já recebeu um convite, e para de enviar mensagens para alguém quando essa pessoa escreve para você ou o perfil dela mostra outro nome. Cada convite e mensagem aparece em Atividade.

Se você mudar um texto, o envio será pausado até você aprová-lo de novo. O modo de cautela também pausa o envio. O mesmo acontece se o LinkedIn encerrar a sessão da sua Machine ou pedir uma verificação de segurança. O cartão informa o motivo. **Pausar** e **Parar** ficam no cartão.

A chave inicia o processo para alguém que usa a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url` dessa pessoa.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal**, depois toque em **Conectar**.
3. Toque em **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão acontece automaticamente depois que você entra.

Em uma Machine hospedada, a página de configuração em app.themachine.computer/setup também funciona: acesse **Mais fontes**, abra LinkedIn e entre quando solicitado. Depois, toque em **Conectar**. No seu próprio computador, `assistant connect linkedin` faz a mesma coisa no terminal.

Uma segunda conta do LinkedIn ganha um navegador próprio. Se o LinkedIn encerrar a sessão da sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

O LinkedIn costuma enviar um código por e-mail na primeira vez que sua Machine entra. Digite o código na janela de entrada, em **Código**, e toque em **Entrar**. A página continua aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e toque em **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, escolha LinkedIn, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler as mensagens. O que já foi importado continua disponível.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do LinkedIn na página de configuração.

## Encerrar a sessão no LinkedIn

No LinkedIn, abra Configurações, Acesso e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.

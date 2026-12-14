---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine com sua sessão iniciada. As respostas só são enviadas depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 4b79ce58bc211945
---
## O que ela lê

Suas mensagens do LinkedIn. Ela as lê de vez em quando, durante o período em que você está acordado, no navegador da sua Machine, com sua sessão iniciada. Ela não marca nada como lido. Também chegam respostas em conversas que você arquivou e solicitações de mensagem. O spam fica de fora.

Na [Caixa de entrada](inbox.md), **Lida** indica a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, o marcador **Lida** não aparece.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, usando sua lista de Conexões. Ela não abre os perfis dessas pessoas nem adiciona pessoas novas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela identifica as pessoas pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que só uma pessoa no seu Graph tenha aquele nome completo. A página da pessoa também mostra desde quando vocês estão conectados.

Ela lê bem devagar: uma página por vez, com alguns minutos de intervalo, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam aproximadamente quatro dias. Se o LinkedIn impedir o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) ou uma mensagem que você aprova em uma tarefa. O envio de uma resposta começa quando você toca em **Enviar**, tanto na Caixa de entrada quanto em uma tarefa, e as respostas são enviadas em ordem usando o navegador da sua Machine com sua sessão iniciada. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar o envio de uma resposta, sua Machine verifica se ela foi enviada sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia do envio inclui um link para o nome de usuário público do destinatário ou mostra **Perfil do LinkedIn** se o nome de usuário for desconhecido.

A mensagem de boas-vindas do LinkedIn abaixo segue seu próprio cronograma depois que você aprova os textos.

O LinkedIn não oferece uma forma oficial de fazer isso. Ler mensagens e enviar ocasionalmente uma mensagem aprovada por você dificilmente causará problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

As reações aparecem na mensagem correspondente. Use o próprio LinkedIn para reagir a uma mensagem. Esta conexão não pode enviar reações.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá boas-vindas às pessoas adicionadas por uma conexão sua, como uma etapa de inscrição no Zapier: primeiro, envia uma solicitação de conexão com uma nota; depois, envia uma mensagem duas horas após a aceitação e outra três dias depois.

1. No cartão do LinkedIn em **Conexões**, toque em **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho do texto considerando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga **Adicionar uma chave** em **Configurações**, **Apps**.
4. Toque em **Aprove e ative**.

A partir daí, ela envia as mensagens automaticamente durante seu horário de trabalho. Ela ignora pessoas com quem você já está conectado ou para quem já enviou um convite. Também para de enviar mensagens para uma pessoa quando ela escreve para você ou quando o perfil dela passa a mostrar outro nome. Cada convite e mensagem aparece em Atividade.

Se você alterar um texto, o envio será pausado até você aprová-lo de novo. O modo cuidadoso também pausa o envio, assim como quando o LinkedIn encerra a sessão da sua Machine ou pede uma verificação de segurança. O cartão informa o motivo. **Pausar** e **Parar** ficam no cartão.

A chave inicia esse processo para alguém com a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url` dessa pessoa.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal**, depois toque em **Conectar**.
3. Toque em **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão é feita automaticamente quando você entra.

Em uma Machine hospedada, a página de configuração em app.themachine.computer/setup também funciona: acesse **Mais fontes**, abra o LinkedIn, entre quando solicitado e toque em **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo pelo terminal.

Uma segunda conta do LinkedIn terá seu próprio navegador. Se o LinkedIn encerrar a sessão da sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

O LinkedIn costuma enviar um código por e-mail na primeira vez que sua Machine entra. Digite o código na janela de entrada, em **Código**, e toque em **Entrar**. A página permanece aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e toque em **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, abra o LinkedIn, toque em **Detalhes** e depois em **Desconectar**. Ela para de ler mensagens. O que já foi importado permanece.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do LinkedIn na página de configuração.

## Encerrar a sessão no LinkedIn

No LinkedIn, abra Configurações, Acesso e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.

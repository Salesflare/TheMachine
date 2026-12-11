---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine com sua sessão aberta. As respostas só são enviadas depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: f8232df6843b2bc8
---
## O que ela lê

Suas mensagens do LinkedIn. Ela as lê de vez em quando, durante o dia, no navegador da sua Machine, com sua sessão aberta. Não marca nada como lido. Ela também lê conversas arquivadas e solicitações de mensagem; spam fica de fora.

Na [Caixa de entrada](inbox.md), **Lida** indica a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, o marcador **Lida** não aparece.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, usando sua lista de Conexões. Não abre os perfis dessas pessoas nem adiciona novas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que só uma pessoa no seu Graph tenha aquele nome completo. A página da pessoa também mostra há quanto tempo vocês estão conectados.

A leitura é bem lenta: uma página por vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam uns quatro dias. Se o LinkedIn bloquear o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) quando você pressiona **Enviar**, ou uma mensagem que você aprova em uma tarefa. As respostas da Caixa de entrada são enviadas em ordem pelo navegador da sua Machine com sua sessão aberta. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada sem enviá-la de novo.

As boas-vindas do LinkedIn abaixo seguem o próprio cronograma depois que você aprova as mensagens.

O LinkedIn não oferece uma forma oficial de fazer isso. Ler mensagens e enviar de vez em quando uma mensagem aprovada por você dificilmente causa problemas; envios em massa ou automatizados podem levar ao bloqueio da conta.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá as boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de inscrição no Zapier: um convite para se conectar com uma nota, seguido de uma mensagem 2 horas depois que a pessoa aceitar e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer uma das três caixas para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho usando um primeiro nome comprido.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga **Adicionar uma chave** em **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

A partir daí, ela envia essas mensagens automaticamente durante seu horário de trabalho. Ela ignora quem já está conectado com você ou já recebeu um convite, e para de enviar mensagens para uma pessoa se ela escrever para você ou se o nome no perfil mudar. Cada convite e mensagem aparece em Atividade.

Se você alterar uma mensagem, o envio é pausado até você aprová-la novamente. O modo Cuidadoso também pausa o envio, assim como quando o LinkedIn desconecta sua Machine ou pede uma verificação de segurança. O cartão informa o motivo. **Pausar** e **Parar** ficam no cartão.

A chave inicia o envio para alguém com a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url`.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal** e pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão é feita automaticamente assim que você entrar.

Em uma Machine hospedada, você também pode usar sua página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra o LinkedIn, entre quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo pelo terminal.

Uma segunda conta do LinkedIn terá seu próprio navegador. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que sua Machine entrar, o LinkedIn costuma enviar um código por e-mail. Digite-o na janela de entrada, em **Código**, e pressione **Entrar**. A página continua aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, escolha LinkedIn, **Detalhes** e depois **Desconectar**. A leitura é interrompida. O que já foi importado continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Encerrar a sessão no LinkedIn

No LinkedIn, abra Configurações, Acesso e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.

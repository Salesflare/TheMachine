---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine, conectado à sua conta. Respostas só são enviadas depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: ada624dcd6942f0d
---
## O que ela lê

Suas mensagens do LinkedIn. Ela lê as mensagens no navegador da sua Machine, conectado à sua conta, de vez em quando enquanto você está acordada. Não marca nada como lida. Mensagens de conversas arquivadas e solicitações de mensagem também são incluídas. Spam fica de fora.

Na [Caixa de entrada](inbox.md), **Lida** marca a última mensagem que o LinkedIn informa como lida. A Machine só usa as confirmações de leitura que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, não haverá marcador de **Lida**.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, com base na sua lista de Conexões. Não abre os perfis dessas pessoas nem adiciona pessoas novas. Quando o cargo ou a empresa de alguém muda, a linha do tempo informa, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela identifica as pessoas pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo pertença a uma única pessoa no seu Graph. A página dessa pessoa também mostra desde quando vocês estão conectados.

A leitura é bem lenta: uma página por vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam aproximadamente quatro dias. Se o LinkedIn bloquear o acesso, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) quando você pressiona **Enviar**, ou uma mensagem que você aprova em uma tarefa. As respostas na Caixa de entrada são enviadas em ordem pelo navegador da sua Machine, conectado à sua conta. As respostas podem reutilizar uma guia em segundo plano enquanto sua Machine lê mensagens antigas. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada, sem enviá-la de novo.

As boas-vindas do LinkedIn abaixo seguem o próprio cronograma depois que você aprova os textos.

O LinkedIn não oferece uma forma oficial de fazer isso. A leitura e o envio ocasional de uma mensagem aprovada por você provavelmente não causarão problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá as boas-vindas às pessoas adicionadas por uma conexão sua, como uma etapa de inscrição no Zapier: um convite para se conectar com uma nota, depois uma mensagem 2 horas após a pessoa aceitar e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho considerando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, selecione a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga as instruções de **Adicionar uma chave** em **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

A partir daí, ela envia essas mensagens automaticamente durante seu horário de trabalho. Ignora as pessoas com quem você já está conectada ou para quem já enviou um convite. Também para de enviar mensagens para alguém quando essa pessoa escreve para você ou quando o perfil dela passa a mostrar outro nome. Cada convite e mensagem aparece em Atividade.

Se você mudar um texto, o envio será pausado até você aprová-lo de novo. O modo cuidadoso também pausa o envio. O mesmo acontece se o LinkedIn desconectar sua Machine ou pedir uma verificação de segurança. O cartão informa o motivo. **Pausar** e **Parar** ficam no cartão.

A chave inicia o processo para alguém com a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url`.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e selecione LinkedIn.
2. Selecione **Trabalho** (com a empresa) ou **Pessoal**, depois pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre no LinkedIn pelo navegador da sua Machine. A conexão é feita automaticamente quando você entra.

Se sua Machine estiver hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: acesse **Mais fontes**, abra o LinkedIn, entre quando solicitado e pressione **Conectar**. No seu computador, `assistant connect linkedin` faz o mesmo pelo terminal.

Uma segunda conta do LinkedIn terá seu próprio navegador. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

O LinkedIn costuma enviar um código por e-mail na primeira vez que sua Machine entra. Digite o código na janela de entrada, em **Código**, e pressione **Entrar**. A página não muda enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação de robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, selecione LinkedIn, pressione **Detalhes** e depois **Desconectar**. Ela para de ler as mensagens. O que já foi importado continua disponível.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Sair da conta no LinkedIn

No LinkedIn, abra Configurações, Acesso e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.

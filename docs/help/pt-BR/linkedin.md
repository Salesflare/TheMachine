---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine. Ela só responde depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 85753d5501fe6ba0
---
## O que ela lê

Suas mensagens do LinkedIn. Ela as lê de vez em quando, durante o dia, no navegador da sua Machine, com a sua sessão aberta. Não marca nada como lido. Respostas em conversas arquivadas e solicitações de mensagem também aparecem; spam fica de fora.

Na [Caixa de entrada](inbox.md), **Lida** marca a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização normal. Se o LinkedIn não compartilhar uma confirmação, o marcador **Lida** não aparece.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, usando sua lista de Conexões. Ela não abre os perfis nem adiciona pessoas. Quando o cargo ou a empresa de alguém muda, isso aparece na linha do tempo, por exemplo: "Agora é Head of Sales na Acme, antes era Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra a pessoa pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo apareça para uma única pessoa no seu Graph. A página dessa pessoa também mostra desde quando vocês estão conectados.

A leitura é bem lenta: uma página por vez, com intervalos de alguns minutos, algumas dezenas de páginas por dia e somente durante o dia. Cerca de 3.000 conexões levam aproximadamente quatro dias. Se o LinkedIn se opuser, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) quando você pressiona **Enviar**, ou uma mensagem que você aprova em uma tarefa. As respostas da Caixa de entrada são enviadas em ordem, usando o navegador da sua Machine com a sessão aberta. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens mais antigas. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia do envio inclui um link para o nome de usuário público do destinatário ou mostra **Perfil do LinkedIn** se o nome de usuário for desconhecido.

As boas-vindas do LinkedIn abaixo seguem o próprio cronograma depois que você aprova os textos.

O LinkedIn não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada por você causem problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

Use o próprio LinkedIn para reagir a uma mensagem. Essa conexão não pode enviar reações.

## Boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá as boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de cadastro no Zapier: um convite para se conectar com uma nota, depois uma mensagem 2 horas após a pessoa aceitar e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Coloque `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho usando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga **Adicionar uma chave** em **Configurações** > **Apps**.
4. Pressione **Aprove e ative**.

A partir daí, ela envia essas mensagens automaticamente durante seu horário de trabalho. Ela ignora pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar mensagens para alguém quando essa pessoa escreve para você ou quando o perfil dela tem outro nome. Cada convite e mensagem aparece em Atividade.

Se você alterar um texto, o envio pausa até você aprovar de novo. O modo cauteloso também pausa o envio, assim como quando o LinkedIn desconecta sua Machine ou solicita uma verificação de segurança. O cartão informa o motivo. **Pausar** e **Parar** ficam no cartão.

A chave inicia o processo para alguém que tenha a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url`.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal**, depois pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre no LinkedIn pelo navegador da sua Machine. A conexão é feita automaticamente depois que você entra.

Se sua Machine estiver hospedada, você também pode usar a página de configuração em app.themachine.computer/setup: vá para **Mais fontes**, abra o LinkedIn, entre quando solicitado e pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo em um terminal.

Uma segunda conta do LinkedIn terá seu próprio navegador. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

Na primeira vez que sua Machine entrar, o LinkedIn costuma enviar um código por e-mail. Digite-o na janela de entrada, em **Código**, e pressione **Entrar**. A página fica aberta enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação de robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, selecione LinkedIn, pressione **Detalhes** e depois **Desconectar**. Ela para de ler. O que já foi importado permanece.
- Se sua Machine estiver hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Encerrar a sessão no LinkedIn

No LinkedIn, abra Configurações, Entrar e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.

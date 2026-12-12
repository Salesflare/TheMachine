---
title: LinkedIn
area: connections
summary: Suas mensagens do LinkedIn, lidas no navegador da sua Machine, com sua sessão iniciada. As respostas só são enviadas depois da sua aprovação.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 53b043f7998fb2b5
---
## O que ela lê

Suas mensagens do LinkedIn. Sua Machine as lê no próprio navegador, com sua sessão iniciada, de vez em quando durante o horário em que você está acordado. Ela não marca nada como lido. As respostas em conversas arquivadas e as solicitações de mensagem também são incluídas. O spam fica de fora.

Na [Caixa de entrada](inbox.md), **Lida** marca a última mensagem que o LinkedIn informa como lida. A Machine usa apenas as confirmações que o LinkedIn fornece durante a sincronização habitual. Se o LinkedIn não compartilhar uma confirmação, o marcador **Lida** não aparece.

## Cargos e empresas

Ela também mantém atualizados os cargos e as empresas das suas conexões do LinkedIn que já estão no seu Graph, usando sua lista de Conexões. Ela não abre os perfis dessas pessoas nem adiciona novas pessoas. Quando o cargo ou a empresa de alguém muda, a linha do tempo registra a mudança, como em "Agora Head of Sales na Acme, antes Sales Lead na Acme".

O cargo vem do título do perfil, como "Head of Sales na Acme" ou "VP Sales and Strategy", nunca de um slogan. Ela encontra as pessoas pelo link do perfil ou pelo nome e pela empresa. Se não houver uma empresa para comparar, basta que o nome completo apareça para uma única pessoa no seu Graph. A página da pessoa também mostra há quanto tempo vocês estão conectados.

Ela lê bem devagar: uma página por vez, com alguns minutos de intervalo, algumas dezenas de páginas por dia e apenas durante o dia. Cerca de 3.000 conexões levam uns quatro dias. Se o LinkedIn impuser limites, ela para até o dia seguinte.

## O que ela pode enviar

Uma resposta na [Caixa de entrada](inbox.md) quando você pressiona **Enviar**, ou uma mensagem que você aprova em uma tarefa. As respostas da Caixa de entrada são enviadas em ordem pelo navegador da sua Machine, com sua sessão iniciada. As respostas podem reutilizar uma aba em segundo plano enquanto sua Machine lê mensagens antigas. Se o LinkedIn não confirmar uma resposta, sua Machine verifica se ela foi enviada sem enviá-la de novo.

Quando um rascunho é endereçado a um perfil, a prévia de envio inclui um link para o identificador público da pessoa ou mostra **Perfil do LinkedIn** se o identificador for desconhecido.

A mensagem de boas-vindas do LinkedIn abaixo segue o próprio cronograma depois que você aprova os textos.

O LinkedIn não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma mensagem aprovada por você causem problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

## Mensagem de boas-vindas do LinkedIn

Ainda não está disponível em todas as Machines. Ela dá as boas-vindas às pessoas adicionadas por uma das suas conexões, como uma etapa de inscrição no Zapier: um convite para se conectar com uma nota, depois uma mensagem 2 horas após a aceitação e outra 3 dias depois.

1. No cartão do LinkedIn em **Conexões**, pressione **Configurar**.
2. Escreva a nota e as duas mensagens. Inclua `first_name` entre chaves em qualquer um dos três campos para inserir o primeiro nome da pessoa. O contador da nota estima o tamanho usando um primeiro nome longo.
3. Defina o limite diário de convites. Em **Adiciona pessoas**, escolha a chave que adiciona pessoas. Se você não tiver uma chave de leitura e edição, siga **Adicionar uma chave** em **Configurações**, **Apps**.
4. Pressione **Aprove e ative**.

A partir daí, ela envia essas mensagens automaticamente durante seu horário de trabalho. Ela ignora pessoas com quem você já está conectado ou para quem já enviou um convite, e para de enviar mensagens para alguém se essa pessoa escrever para você ou se o perfil tiver outro nome. Cada convite e mensagem aparece em Atividade.

Se você alterar um texto, o envio fica pausado até que você aprove de novo. A opção de cuidado também pausa o envio. O mesmo acontece se o LinkedIn desconectar sua Machine ou pedir uma verificação de segurança: o cartão informa o motivo. **Pausar** e **Parar** ficam no cartão.

A chave inicia o envio para alguém usando a ferramenta `start_linkedin_welcome`, fornecendo `name` e `linkedin_url`.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha LinkedIn.
2. Escolha **Trabalho** (com a empresa) ou **Pessoal**, depois pressione **Conectar**.
3. Pressione **Entrar no LinkedIn** e entre pelo navegador da sua Machine. A conexão é feita automaticamente depois que você entra.

Em uma Machine hospedada, você também pode usar sua página de configuração em app.themachine.computer/setup: vá para **Mais fontes**, abra o LinkedIn e entre quando solicitado, depois pressione **Conectar**. No seu próprio computador, `assistant connect linkedin` faz o mesmo pelo terminal.

Uma segunda conta do LinkedIn usa um navegador próprio. Se o LinkedIn desconectar sua Machine, consulte [Um site desconectou sua Machine](signed-out.md).

## Se o LinkedIn pedir um código

O LinkedIn costuma enviar um código por e-mail na primeira vez que sua Machine entra. Digite-o na janela de entrada, em **Código**, e pressione **Entrar**. A página não muda enquanto você digita.

Se o LinkedIn voltar ao início ou nada acontecer por dois minutos, espere um minuto e pressione **Tentar de novo**. Se o LinkedIn mostrar uma verificação para confirmar que você não é um robô, conclua-a no navegador da sua Machine.

## Remover

- No painel: abra **Conexões**, escolha LinkedIn, pressione **Detalhes** e depois **Desconectar**. Ela para de ler. O que já foi importado continua lá.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do LinkedIn na página de configuração.

## Encerrar a sessão no LinkedIn

No LinkedIn, abra Configurações, Entrar e segurança, Onde você está conectado e encerre a sessão do navegador da sua Machine.

---
title: Mistral
area: connections
summary: Use sua Machine com os modelos da Mistral usando uma chave de API da Mistral. O Le Chat Pro inclui créditos de API.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 5535b38238c8c890
---
## Para que serve

A Mistral é uma provedora europeia de IA. Com uma chave de API da Mistral, sua Machine lê e cria rascunhos com os modelos da Mistral. Não treinamos modelos de IA: as solicitações vão direto para a Mistral, na sua conta e de acordo com os termos da empresa. Se você escolher a opção IA incluída, ela será executada no Microsoft Azure OpenAI. As solicitações também podem ser processadas fora da UE.

## Criar uma chave

A Mistral não oferece login para outros apps, então é preciso usar uma chave de API. No [console da Mistral](https://console.mistral.ai/), acesse as chaves de API e crie uma. O Le Chat Pro inclui créditos mensais de API. Quando eles acabarem, a Mistral cobrará por uso.

## Conectar

Em uma Machine hospedada, abra a página de configuração, acesse Sua IA e abra **Outros serviços de IA**. Escolha Mistral como provedor, cole a chave e pressione **Salvar chave**. Primeiro, a chave é validada com a Mistral, e sua Machine faz um teste com uma solicitação mínima. Se a chave estiver incorreta, você verá um aviso ali, e nada será salvo.

O Mistral Large se torna o modelo principal. O Mistral Small também fica disponível, como uma opção mais barata para chats ou como alternativa.

No seu próprio computador, consulte o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Uso

Em **Configurações**, **Modelo** mostra "Usa sua chave de API da Mistral". Uma chave de API não tem limites de uso, então o trabalho em segundo plano nunca é interrompido por causa disso. Consulte [Modelo](model.md).

## Remover

Na página de configuração, em Sua IA, pressione **Remover** ao lado de Mistral em **Chaves**. A chave será excluída da sua Machine e, se a Mistral estiver executando seu modelo principal, outro modelo conectado assumirá essa função. Para revogar a chave, exclua-a no console da Mistral. Até fazer isso, ela continuará funcionando, e backups criptografados mais antigos da sua Machine poderão mantê-la até expirarem.

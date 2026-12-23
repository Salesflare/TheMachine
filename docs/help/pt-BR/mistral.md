---
title: Mistral
area: connections
summary: Use os modelos da Mistral na sua Machine com uma chave de API da Mistral. O Le Chat Pro inclui créditos de API.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 0479f4cb460cb2a1
---
## Para que serve

A Mistral é uma fornecedora europeia de IA. Com uma chave de API da Mistral, sua Machine lê e cria rascunhos com os modelos da Mistral. Não treinamos modelos de IA: as solicitações vão direto para a Mistral, na sua conta e de acordo com os termos dela. Se você escolher a IA incluída, ela será executada no Microsoft Azure OpenAI. As solicitações também podem ser processadas fora da UE.

## Gerar uma chave

A Mistral não oferece login para outros apps, então é preciso usar uma chave de API. No [console da Mistral](https://console.mistral.ai/), abra as chaves de API e crie uma. O Le Chat Pro inclui créditos mensais de API. Depois que eles acabarem, a Mistral cobra por uso.

## Conectar

Em uma Machine hospedada, abra a página de configuração, acesse Sua IA e abra **Outros serviços de IA**. Escolha Mistral como provedora, cole a chave e pressione **Salvar chave**. Primeiro, a chave é verificada pela Mistral, e sua Machine faz um teste com uma solicitação bem pequena. Se a chave estiver incorreta, você verá um aviso ali mesmo, e nada será salvo.

O Mistral Large se torna o modelo principal. O Mistral Small também fica disponível como uma opção mais barata para chats ou como alternativa.

No seu computador, consulte o [guia de modelos](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Uso

Em **Configurações**, **Modelo** mostra "Usa sua chave de API da Mistral". As chaves de API não têm limite de uso, então o trabalho em segundo plano nunca é interrompido por esse motivo. Consulte [Modelo](model.md).

## Remover

Na página de configuração, em Sua IA, pressione **Remover** ao lado de Mistral em **Chaves**. A chave é excluída da sua Machine e, se a Mistral estiver usando o modelo principal, outro modelo conectado assume. Para cancelar a própria chave, exclua-a no console da Mistral.

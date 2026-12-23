---
title: Remetentes com endereços parecidos
area: security
summary: E-mails de endereços que imitam alguém com quem você se relaciona são sinalizados na tarefa, e os rascunhos nunca são enviados para eles.
covers: lookalike-senders
code: machine/people/lookalike.py, dashboard/todos-cards.js
order: 5
keywords: phishing, fake address, spoof, scam, impersonation, lookalike domain, fraud
translated: ba66ff211a6befc6
---
## O que é identificado

Alguns golpes vêm de um endereço parecido com um que você conhece: `examp1e.com` no lugar de `example.com`, `example-billing.com`, com uma letra diferente ou com duas letras trocadas. The Machine compara o domínio de cada remetente com os domínios com os quais você já se relaciona.

Quando dois endereços são parecidos, o endereço para o qual você já escreveu, que você conheceu pessoalmente ou que cadastrou por conta própria é o verdadeiro, mesmo que o outro tenha escrito primeiro. Quando nenhum se destaca dessa forma, o mais recente é considerado o endereço parecido.

O mesmo nome com outra terminação, como `example.nl` ao lado de `example.com`, é a mesma organização, não um endereço parecido. Endereços de e-mail gratuitos, como gmail.com, nunca são considerados parecidos.

## Em uma tarefa

Uma tarefa sobre uma mensagem assim deixa isso claro, por exemplo: "Esta não é a Alex. A mensagem veio de examp1e.com, não de example.com." O remetente aparece apenas com o endereço, sem foto nem link para a pessoa que está imitando.

## O que a The Machine não faz

- Nunca atribui ao remetente parecido um papel no seu Graph nem define o domínio dele como a organização de um projeto.
- Nunca mescla esse remetente com a pessoa que ele imita, nem mesmo quando escreve na mesma conversa usando o mesmo nome, e nunca o sugere em **Mesma pessoa?**.
- Uma resposta que prepara é enviada ao endereço cadastrado, não ao do remetente parecido.

Sua escolha sempre prevalece: você ainda pode atribuir um papel a esse remetente, mesclá-lo com outra pessoa ou escrever para qualquer endereço.

---
title: Papelada
area: graph
summary: O que você comprou, o que ainda pode devolver, suas assinaturas e contratos e todas as compras do seu e-mail.
covers: tab:admin
code: machine/admin/whose.py, machine/admin/pace.py, machine/admin/cost.py, machine/admin/currencies.py, machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/subs.py, machine/admin/payers.py, machine/admin/manuals.py, machine/admin/own.py, machine/admin/documents.py, machine/admin/by_hand.py, machine/admin/same.py, machine/admin/rows.py, machine/admin/payments.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: df2dc22d5b7c25f7
---
**Papelada** aparece na barra lateral depois que uma caixa de e-mail é conectada. Ela é privada: nada é compartilhado com uma equipe ou um Fleet.

Sua Machine encontra pedidos, faturas, recibos, encomendas e garantias no seu e-mail e reúne o que está relacionado em uma única linha. Você não precisa preencher nada.

Um pedido corresponde a uma linha, não importa quem escreveu: o marketplace, a loja que vende por lá, o serviço de pagamento ou a transportadora. A linha mostra primeiro o marketplace e depois a loja.

A transportadora muitas vezes informa apenas o nome da loja. A encomenda fica vinculada ao pedido cujo número aparece ao lado do número de rastreamento em um dos seus e-mails, ou ao único pedido daquela loja ao qual ela pode pertencer. Se puder ser de dois pedidos, fica separada. Depois que chega, ou quando ninguém escreve sobre ela por um tempo, você só a encontra pelo número ou pela transportadora.

## O que aparece na página

Cada tipo tem sua própria aba, e as abas vazias não aparecem. A busca no topo procura em todas as suas compras.

- **A caminho**: encomendas que ainda não chegaram, com o que precisa de atenção no topo, a data informada pela loja e um link para acompanhar a encomenda, quando a transportadora oferece um. O que já deveria ter chegado aparece separado, em **Já era para ter chegado**.
- **Devoluções**: o que chegou e ainda pode ser devolvido, até que dia, com o prazo que termina primeiro no topo. O que você devolveu ou já recebeu reembolso não aparece. Quando um e-mail diz apenas “30 dias a partir da entrega”, a data é calculada e aparece na linha.
Uma garantia mencionada em um e-mail aparece na compra aberta.
- **Assinaturas**: o que você paga regularmente, com a próxima cobrança e o preço. O que exige sua atenção primeiro aparece no topo: um período de teste que está acabando, o último dia para cancelar ou um aumento de preço.
- **Comprovantes**: inclui também inspeções e certificados. Cartões-presente e créditos na loja mostram o saldo; revisões do carro ou da caldeira, licenças e certificados aparecem com o que vence primeiro no topo. Toque em **Já usei** quando gastar um comprovante. Códigos promocionais de anúncios não aparecem aqui.
- **Todos**: todas as compras, das mais recentes às mais antigas. Busque pelo item, pela loja, pelo número do pedido ou pelo número de série.

Toque em uma linha para ver o que se sabe sobre ela e qual e-mail traz essas informações. Os arquivos também podem ser abertos por ali.

Quando uma atualização ensina algo novo, como identificar comprovantes e inspeções, sua Machine analisa mais uma vez os e-mails que já leu, apenas para isso e enquanto você não estiver usando o app.

No início, sua Machine lê o último ano aos poucos, começando pelos últimos dois meses. A leitura começa depois das primeiras tarefas. Com a IA incluída ou seu próprio plano do ChatGPT, leva um ou dois dias. Com um plano do Claude ou uma chave de API, pode levar até duas semanas. A página mostra até onde a leitura chegou e quando o restante estará disponível.

A leitura só continua enquanto você não tiver usado mais da metade da sua cota mensal de IA incluída. Depois disso, apenas os novos e-mails são lidos. O restante fica para quando o próximo mês começar.

Com uma chave de API própria, a leitura usa um modelo pequeno e barato e custa cerca de um dólar no total. Se o provedor não tiver um modelo bom o suficiente, nada será lido até você tocar em **Começar a ler**. Primeiro, a página informa o custo da leitura do último ano e dos novos e-mails a partir de então. Se você escolher outro modelo principal, ela perguntará novamente.

Os pedidos dos seus próprios clientes não aparecem. As faturas dos clientes cuja contabilidade você faz também não aparecem. Uma fatura para uma empresa que você não conhece só é considerada sua quando há poucas empresas desse tipo.

## Quando uma encomenda chega

Sua Machine marca uma encomenda como recebida quando a loja ou a transportadora informa que ela chegou, ou quando você começa a devolvê-la. Muitas encomendas não têm essa confirmação, então toque na opção da linha: **Chegou**. A contagem começa na data prevista, e é nessa data que começa o prazo de devolução ou de garantia, quando ele depende da entrega. **Marcar todos como recebidos** faz isso com todas as encomendas que já deveriam ter chegado.

Uma semana depois da data prevista, se ninguém tiver escrito sobre algum problema, a encomenda passa para **Provavelmente chegou**, mais abaixo na mesma aba, por um mês. Toque na opção de confirmação se ela chegou ou em **Ainda está a caminho** se não chegou. Nesse caso, ela volta para cima por mais um mês. Um novo e-mail sobre a encomenda também faz com que ela volte. Uma encomenda danificada, perdida ou devolvida à loja permanece na lista até outra ser enviada ou você receber o reembolso, por no máximo quatro meses.

## O que você adiciona

**Adicionar uma compra**, ao lado da busca, serve para compras sem informações por e-mail, como algo comprado em uma loja do bairro ou um recibo de papel. Digite os dados ou escolha uma foto ou um PDF do recibo: sua Machine lê o arquivo e preenche o formulário. Confira e salve. O recibo fica anexado à compra.

Abra uma compra para adicionar informações que não aparecem nos e-mails:

- **Adicionar garantia ou número de série**: informe a data de validade da garantia e o número de série, e anexe a garantia ou o recibo em PDF ou como foto. O arquivo fica anexado à compra.
- **Adicionar a uma compra**: associe uma encomenda ou garantia que aparece separada à compra correspondente, feita na mesma época.
- **Separar**: um e-mail sobre outro assunto passa a ter uma linha própria.
- **É o mesmo pedido?**: quando um marketplace e uma loja podem ter escrito sobre o mesmo pedido, mas não há confirmação, a linha pergunta. Abra-a para ver o outro item e responda sim ou não.

**Desfazer** reverte cada uma dessas ações.

## Manuais

Abra uma compra e toque em **Encontrar o manual**. Sua Machine faz uma busca na web, uma única vez, usando apenas o nome do item. Se encontrar o manual no site do fabricante, adiciona o link à compra. Quando não tem certeza, ela avisa. Nunca busca manuais por conta própria e só oferece essa opção para itens cujo e-mail informa o nome do modelo.

## Assinaturas

A lista reúne o que sua Machine encontrou nos seus e-mails e o que a rotina **Assinaturas e testes** identificou, uma vez cada, com o nome pelo qual as pessoas conhecem cada serviço. Para aparecer em uma linha, é preciso haver indícios de que a cobrança é recorrente: o e-mail diz isso ou os pagamentos acontecem em intervalos regulares. Uma fatura avulsa aparece em **Outras contas**; uma recarga ou um pacote de dados para uma viagem aparece em **Todos**.

O que não pode ser cancelado também aparece em **Outras contas**: impostos, contribuição para a previdência social ou contribuição obrigatória por lei para um plano de saúde. O mesmo vale para os valores que um serviço de pagamento retém dos pagamentos dos seus clientes e para uma fatura anual que informa apenas o nome da empresa. Um pagamento feito a você não é um custo e não aparece na página.

Um produto que aparece com dois nomes, o da marca e o da empresa por trás dela, fica em uma única linha. O mesmo acontece quando o serviço de pagamento envia os recibos do produto junto com os próprios: o que você escolher ou alterar na linha vale para os dois. Algo pago por uma loja de aplicativos aparece com o próprio nome, sem o nome da loja.

Depois de uma atualização que organiza tudo novamente, a página mostra **Organizando suas assinaturas novamente**. Os totais podem mudar até essa mensagem desaparecer.

Um pagamento só é associado à empresa mencionada no e-mail, não ao portal ou ao contador que o enviou. Um pagamento muito acima do valor habitual daquela linha não é incluído nela: aparece em **Todos** como **Não tenho certeza**.

Quando o valor aparece apenas em um PDF anexado, ele é incluído assim que o PDF é lido. **Valor não encontrado** significa que não há nada legível informando o valor: abra o e-mail para conferir. Uma fatura de 0.00 é identificada e não aparece nas listas até que haja uma cobrança.

Uma linha sem pagamentos nos últimos 13 meses só continua aparecendo enquanto tiver uma data futura, como o fim de um período de teste ou uma renovação, enquanto houver um contrato em vigor ou enquanto a empresa continuar enviando faturas. Se nada disso se aplicar, ela aparece em **Todos** e volta sozinha quando houver um novo pagamento. Uma linha que você marcou com **Manter** ou editou continua aparecendo.

E-mails na pasta Spam ou Lixeira, e e-mails cujo remetente não pode ser da empresa mencionada, ficam de fora. Contratos de energia, água, internet e celular também aparecem, com os dados de consumo quando a fatura anual os informa.

Quando um e-mail informa apenas as condições, como “12 meses, aviso prévio de dois meses”, a data de término e o último dia para cancelar são calculados, e isso aparece na linha. Para seguros e outros contratos com renovação automática, as datas avançam para o período seguinte.

Abra uma assinatura e toque em **Manter**, **Encerrar** ou **Já cancelada**. Essa decisão também vale para a tarefa da rotina: o que você mantém aqui não é perguntado lá, a menos que o preço mude.

**Encerrar** abre a página de cancelamento da empresa ou cria um rascunho pedindo o cancelamento. A mensagem só é enviada quando você a envia. Toque em **Já cancelada** quando o cancelamento for concluído.

**Já cancelada** remove a próxima cobrança e, a partir daí, deixa de incluir a linha nos totais. Ela continua em Assinaturas até o fim do período pago, por exemplo, “Termina em 4 de jan.”. Depois, aparece em **Todos**. Toque em **Desfazer** na linha para restaurá-la. Uma tarefa em aberto sobre ela é encerrada.

Se a empresa cobrar depois disso, a linha volta para o topo com **Cobrança após você cancelar** e o pagamento. A última cobrança pelo período em que você ainda usou o serviço não conta.

Se você tem uma ou mais empresas, a lista é separada por quem paga: cada empresa e **Pessoal**. A identificação é feita pelo nome na nota fiscal ou, se não houver, pela caixa de e-mail que recebeu a mensagem. Abra uma linha e escolha outra opção em **Pago por** para movê-la. A partir daí, esse fornecedor permanece nessa opção.

Cada grupo mostra o custo aproximado por mês e por ano, na moeda em que você mais compra. Com um **Graph**, você vê o que foi pago: a média dos meses completos desde o primeiro pagamento e o total do último ano.

Faturas com valores que mudam são contabilizadas pela média. Quando uma empresa envia várias faturas por mês, a linha mostra o total delas no último mês completo. Se houver dois números de cliente, são duas linhas. **Antes** mostra quanto uma linha custava antes do aumento, em outra cor quando ele foi de 5% ou mais.

Outras moedas são convertidas pelas taxas diárias do Banco Central Europeu. Uma linha sem período, preço ou moeda definidos fica fora do total. Faturas que você envia para clientes não aparecem na lista. Uma fatura de uma empresa sua para outra é um custo da empresa que a recebe.

**Pago por mês** mostra quanto custou cada um dos últimos doze meses, contando cada fatura e seu recibo uma única vez. Uma fatura paga semanas depois entra no mês da fatura, não no mês do pagamento. Toque em uma barra para ver o valor. O mês que ainda não terminou aparece com uma barra tracejada. Um grupo com pagamentos em menos de seis meses não tem gráfico.

Uma assinatura encerrada sai da lista automaticamente. O mesmo acontece com uma que não gera cobrança há um período e meio.

## Outras contas

Cobranças de empresas que não são assinaturas: um contador, impostos, previdência social, um profissional autônomo ou uma escola. Há uma linha por empresa, separada por quem paga, com o total das faturas do último ano, a quantidade de faturas e a data da mais recente. Toque em uma linha para ver as faturas. As faturas de uma empresa que aparece em Assinaturas ficam na linha dela, ao abri-la nessa seção.

Se você tem uma empresa, abra uma linha e escolha outra opção em **Pago por** para mover essa empresa com todas as faturas. As próximas faturas também serão incluídas nela.

O total de cada grupo inclui apenas os valores que sua Machine conhece, na sua moeda, e informa quantas faturas ficaram de fora. Uma compra pontual, como uma diária de hotel, uma corrida de táxi ou algo comprado em uma loja, aparece em **Todos**. Um pagamento feito a você, uma cobrança recusada ou um extrato não são faturas. Não há nada para atualizar aqui: sua Machine não acessa sua conta bancária, então não informa o que ainda falta pagar.

## Quando algo não está certo

Se o nome, o valor, a data ou **Trabalho** ou **Pessoal** estiverem incorretos, abra a linha e toque em **…** e depois em **Editar**. As informações que você preencher permanecem, mesmo quando chegam mais e-mails.

Toque em ✕ na linha ou abra a linha e toque em **…** e depois em **Remover**. Nas outras abas, isso remove a linha apenas daquela lista. Em **Todos**, remove a compra inteira. Ela continua removida, mesmo quando chegam mais e-mails. Toque em **Desfazer** para restaurá-la.

**Não tenho certeza** mostra o que você pode resolver por conta própria. Abra a linha:

- Nenhum e-mail diz que chegou: informe até que dia dá para devolver.
- Só há uma fatura, de um remetente que nunca enviou mais nada: toque em **Isso é meu** ou em **…** e depois em **Remover**.
- Um pagamento muito acima do normal para essa empresa: faça o mesmo.

Quando o valor não deixa clara a moeda, o sinal que aparece no e-mail é mantido, como em $24.00, e o valor é considerado em dólares americanos. A exceção é quando outros pedidos feitos na loja indicam qual dólar é usado ou quando a loja fica no seu país.

Valores em outra moeda só são considerados quando o e-mail informa isso junto com o valor. Um valor sem moeda aparece como número e fica fora dos totais, a menos que o endereço da loja, a conta bancária para pagamento ou outros e-mails dela indiquem a moeda.

## Encomendas atrasadas

Quando uma encomenda está três dias ou mais atrasada em relação à data informada pela loja, e a loja não envia notícias desde então, você recebe uma tarefa para perguntar onde ela está. A tarefa é encerrada automaticamente quando a encomenda chega ou a loja escreve.

Uma fatura nunca aparece como paga sem um recibo ou outra comprovação. Quando você exclui um e-mail, as informações que vieram dele também são excluídas.

O recurso Perguntar também responde com base nessas informações, por exemplo: “onde comprei meu celular e quanto custou?”. Claude, ChatGPT e outras IAs conectadas com **Mensagens** também podem usá-las. Veja [Conectar outras IAs](ai-connections.md).

---
title: Pessoas
area: graph
summary: Todas as pessoas com quem você mantém contato: a página delas, o resumo e a linha do tempo, além de como adicionar, editar, mesclar ou excluir alguém.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 56a6a50ed393d32e
---
Todas as pessoas com quem você mantém contato, começando pelas mais próximas, a partir das suas mensagens e reuniões. Newsletters, recibos e outros e-mails não adicionam ninguém até você responder. Eles ficam em Remetentes ocultos, abaixo da lista: **Mostrar como pessoa** adiciona alguém à lista. Campos, tags e importação funcionam da mesma forma nas três listas, e cada uma tem seus próprios filtros: confira [O Graph](graph.md).

Uma caixa de entrada compartilhada (info@, atendimento ao cliente, o nome de uma loja) conta para a organização, não como uma pessoa, mesmo depois que você escreve para ela.

## Página de alguém

No início, aparecem a foto, o nome, o cargo, a organização e a localização da pessoa, além de uma linha sobre como vocês mantêm contato ("Conversa diária · último contato ontem · próxima reunião ter., 27 de out."). O contato recente aparece como "agora mesmo", "há 3 horas", "ontem" ou "há 3 dias"; contatos mais antigos aparecem como uma data. Passe o cursor sobre ela para ver a data exata. Abaixo, você encontra:

- **Contato**: telefones e e-mails da pessoa. Toque em um deles para ligar ou escrever, ou **Copiar**. O **Aniversário** também aparece aqui, junto com a fonte (Google Contacts, Google Calendar, Facebook, suas notas ou você): confira [O Graph](graph.md#birthday).
- **Com você**: o que essa pessoa representa para você, se é um contato de Trabalho ou Pessoal e se faz parte da sua Família ou do Fleet, com **Ver no Fleet**.
- **Também em**: outros lugares onde vocês conversam. **Slack** abre a pessoa no Slack ou a conversa mais recente de vocês no Slack.
- **Pessoas** e **Projetos** dos quais ela faz parte, **Em aberto entre vocês** (promessas dos dois lados, com **Marcar como feito** e **Descartar**) e a **Linha do tempo** dela.

Os endereços e chats de alguém são associados automaticamente quando fica claro que pertencem à mesma pessoa, como um e-mail de trabalho com o endereço pessoal dela em cópia. Isso também acontece quando alguém com quem você conversa marca uma chamada pelo link que você enviou e o sobrenome ou a empresa correspondem.

Se aparecer **Não foi possível carregar esta página.**, toque em **Tentar de novo**. Se a mensagem continuar aparecendo, use **Algo errado?** na parte inferior da página.

## Resumo

Algumas linhas curtas no início da página de uma pessoa: o que foi decidido, pedido, planejado ou prometido, com os nomes de todos os envolvidos. The Machine reescreve o resumo quando há novidades, apenas para pessoas com quem você realmente mantém contato, e verifica cada linha antes. Geralmente, isso acontece uma vez por dia; quando algo muda, como um novo prazo ou um pedido retirado, o resumo é atualizado em algumas horas.

Linhas vagas ficam de fora. Se não houver nada específico para dizer, não há resumo. Cada linha tem um link para a fonte: mensagens do mesmo dia compartilham uma data com a quantidade de mensagens e são abertas juntas.

**Editar** o resumo para deixá-lo do seu jeito. Quando há novidades, The Machine mostra uma **Atualização sugerida**, com as opções **Usar** e **Manter a minha**. **Deixar The Machine escrever** devolve o resumo para ela.

A preparação para reuniões usa esse resumo, apenas com as linhas do tipo de tarefa correspondente, Trabalho ou Pessoal. Ele fica na sua Machine; sua equipe nunca o vê.

## Linha do tempo

Toda página de pessoa e organização tem uma linha do tempo, da mais recente para a mais antiga: e-mails, reuniões e resumos do Zoom, conversas do Intercom (com **Abrir no Intercom**), chats do WhatsApp, Telegram, Slack, LinkedIn e X, tarefas, promessas e mudanças em projetos. Os filtros no topo mostram uma fonte por vez. **Mostrar mais** carrega itens mais antigos.

As próximas reuniões aparecem no topo, em **Em breve**, começando pela mais próxima. **Mostrar todos os próximos** mostra as demais. Uma reunião mostra quem participou, cada pessoa uma vez. Se houver notas ou transcrição, aparece **Notas** ou **Transcrição**; clique para ler.

Suas linhas do tempo são só suas: o Graph da equipe mostra apenas o que suas regras de compartilhamento permitem. Na página, **Equipe**, acima da Linha do tempo, adiciona o que colegas compartilharam, com a indicação de quem compartilhou cada item; **Meus** mostra apenas o que é seu.

### Responder pela linha do tempo

Clique em uma mensagem para ler. **Responder**, na parte inferior, abre uma janela de resposta ali mesmo. A resposta a um e-mail fica na mesma conversa, com **Para** e **Assunto** preenchidos. A resposta a um chat vai para a mesma conversa no LinkedIn, WhatsApp, Slack e outros. Na sua própria mensagem, a opção é **Fazer follow-up**.

Escreva sua resposta na caixa ou pressione **Criar rascunho para mim** para gerar um rascunho que você pode editar. Nada é enviado até você pressionar **Enviar agora** ou **Enviar mais tarde**. A resposta aparece em Atividade como qualquer mensagem que você enviar. Se não puder ser enviada, ela fica em uma tarefa para você enviar por lá.

**Responder** aparece apenas quando The Machine pode enviar a resposta. Reuniões, notificações e mensagens compartilhadas por colegas não têm essa opção.

## Trabalho e Pessoal

As abas **Trabalho** e **Pessoal** listam as pessoas pelo Tipo indicado na página delas. Sua escolha (**Editar**) tem prioridade. Caso contrário, sua Família e seus Amigos, além de familiares ou amigos para você (como uma esposa ou um pai), ficam em Pessoal, independentemente do endereço de onde escrevem. Sua equipe nunca vê contatos Pessoais.

## Adicionar alguém

Use **Nova pessoa** no topo de Pessoas ou **+** na barra superior do celular. Informe um nome e, se tiver, um e-mail e uma organização. Se alguém parecido já estiver no seu Graph, o formulário mostra essa pessoa primeiro, para você abrir a página existente. **Adicionar** abre a nova página.

A pessoa que você adicionar continuará lá, mesmo sem mensagens. A primeira mensagem associa a pessoa às conversas.

## Editar alguém

**Editar**, no topo da página, permite alterar o nome, o cargo, a organização, a localização, o LinkedIn, os telefones e e-mails, o que a pessoa representa para você e se é um contato de Trabalho ou Pessoal. O campo **Notas** serve para anotar o que você quiser lembrar; as notas são mantidas ao mesclar pessoas. **Salvar** guarda as alterações; **Cancelar** as descarta.

Suas alterações são mantidas quando os dados da pessoa são consultados novamente, e também ao usar **Mesclar** e **Desfazer**. Apague o conteúdo de um campo para voltar a usar o valor consultado. Se apagar o nome, o nome das mensagens da pessoa volta a aparecer.

Para alterar a foto, clique nela e escolha **Enviar uma imagem**, uma das fotos encontradas para a pessoa ou **Remover foto**. A foto fica na sua Machine.

## Mesclar duas pessoas

Quando duas pessoas podem ser a mesma, a página delas pergunta se são a mesma pessoa e, no topo de Pessoas, aparece a quantidade de possíveis duplicatas. **Revisar** mostra as pessoas em **Mesma pessoa?**. **Mesclar** combina os registros, incluindo todas as mensagens, notas, funções e projetos. **Não é a mesma** mantém as pessoas separadas. Sua resposta aparece por um momento no par, que depois sai da lista. A lista desaparece quando não houver mais nada para confirmar.

Alguém com um endereço que apenas se parece com um que você conhece, como acme-corp.example e acmecorp.example, nunca é sugerido como a mesma pessoa. Só você pode atribuir uma função a essa pessoa.

Um nome sozinho nunca basta para associar pessoas de domínios diferentes, porque qualquer pessoa pode usá-lo. Dois endereços em domínios diferentes só são sugeridos quando algo mais os conecta, como as mesmas pessoas ou um projeto pequeno. Para associar apenas pelo primeiro nome ("Sam" e "Sam Lee"), é preciso mais: a mesma empresa, o mesmo número de telefone ou o mesmo perfil do LinkedIn.

Alguém que usa seu nome em um endereço que não é seu nunca é sugerido. Adicione seus outros endereços em Configurações, [Seus endereços](settings.md#your-addresses).

Quando apenas o primeiro nome corresponde em domínios diferentes, como "Sam" e "Sam Lee", as pessoas só são sugeridas se tiverem o mesmo número de telefone ou perfil do LinkedIn.

Quando apenas o primeiro nome corresponde a uma reunião marcada a partir de um chat, ou quando o endereço pertence a alguém que você já conhecia e só a pessoa no chat diz que é dela, você precisa confirmar. The Machine nunca abre um link para descobrir.

Um endereço compartilhado, como info@ ou uma lista de e-mails, nunca é associado às pessoas que escrevem por ele. Um contato de trabalho de fora da sua empresa e um chat pessoal que só têm um nome em comum não são associados automaticamente: aparecem para você confirmar.

**Mesclar todos** combina de uma só vez todos os pares da lista, exceto os que você marcou como **Não é a mesma**. **Desfazer** logo depois separa todos novamente.

Para associar duas pessoas por conta própria, abra uma delas, toque em **⋯**, escolha **Mesma pessoa que…** e selecione a outra. Na página da pessoa mesclada, o motivo aparece em **Mesclada de**, com a opção **Desfazer** para separá-las novamente.

## Excluir alguém permanentemente

Na página da pessoa, abra o menu ⋯ e escolha **Excluir permanentemente…**, depois **Excluir**. Isso remove a pessoa e o que sua Machine sabe sobre ela: o registro, os endereços, os dados consultados, as mensagens trocadas apenas entre vocês e as notas sobre ela.

As tarefas que envolvem essa pessoa continuam, mas sem o nome dela. Ela não será adicionada novamente, nem por uma importação ou por uma tarefa de aniversário do Facebook com o nome ou endereço dela. Não é possível desfazer essa ação.

## E-mail devolvido

Quando um e-mail enviado para alguém volta, o endereço aparece como **Devolvido**, com a data, e outro endereço da pessoa passa a aparecer primeiro. Novos rascunhos nunca são enviados para esse endereço quando outro endereço é conhecido. Se for o único endereço, uma mensagem avisa na tela de envio, mas você ainda pode enviar.

Um e-mail conta como devolvido quando o servidor de e-mail informa que o endereço não existe ou após 3 falhas temporárias ao longo de uma semana. O aviso é removido quando a pessoa escreve novamente desse endereço ou quando um e-mail enviado para ele é entregue.

## Cargo e foto

Pessoas com um endereço da empresa têm cargo, foto, LinkedIn e cidade consultados, como acontece com os [dados da organização](organization-data.md). Em uma Machine hospedada, a consulta recebe apenas o nome da pessoa e o domínio da empresa. Para encontrar uma foto, o Gravatar recebe um hash do endereço de trabalho, nunca o endereço em si. Desative esse recurso em **Configurações**, na seção Segurança: **Buscar contatos de trabalho**.

Isso também desativa a [pesquisa na Web antes da primeira reunião](calendar.md#ready-for-your-meetings).

Essa opção também desativa a leitura de sites antes da primeira reunião e a pesquisa na Web (confira [Preparação para suas reuniões](calendar.md#ready-for-your-meetings)).

Quando encontra informações, a página da pessoa também mostra a descrição, há quanto tempo ela está no cargo atual e os dois cargos anteriores. As preparações também usam essas informações; a descrição só é usada quando a pessoa não tem uma biografia própria.

Suas Conexões ficam mais completas com informações que elas já leram: cargo, telefone e fuso horário do Slack; biografia e localização do X; título profissional e foto do LinkedIn; cargos do Google Contacts e Salesflare; e a foto de um contato do Salesflare quando ele mesmo a mantém. Passe o cursor sobre a linha abaixo do nome para ver a fonte.

O Outlook adiciona fotos de colegas da sua organização e dos seus contatos do Outlook, além dos cargos e das empresas dos seus contatos ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

As fotos do WhatsApp e do Telegram são adicionadas pela sincronização do WhatsApp e pela conexão com os chats do Telegram: até 50 por dia em cada serviço, apenas para pessoas que já estão no seu Graph. Nada é enviado a elas. Uma importação de aniversários do Facebook adiciona a foto do perfil de alguém que não tenha foto quando você a salva ([Rotinas](routines.md)). Tudo fica na sua Machine.

No [Graph da equipe](team-graph.md) de um Fleet de Trabalho, uma cópia pequena da foto profissional acompanha o registro compartilhado da pessoa. Fotos do Google Contacts, WhatsApp, Telegram ou Facebook, além de fotos que você alterou ou removeu, nunca são compartilhadas.

## Sobre você

Seus endereços e números, inclusive aliases, são sempre seus, nunca de alguém no seu Graph. Se você buscar por si mesmo ou adicionar alguém usando um dos seus endereços, **Sobre você** será aberto. Uma importação também ignora seu próprio registro.

Sobre você lista seus endereços e mostra a origem de cada um. Altere-os em **Configurações**, na seção Conta. Para enviar seus dados de contato a um colega ou amigo, escolha **Compartilhar meu contato**. Confira [Compartilhar um contato](share-contact.md).

## O que essa pessoa representa para você

As funções que sua Machine identifica nas mensagens aparecem na página da pessoa, em **Para você**, apenas com as palavras que indicam a função, como um cargo. Alguém dizer que é seu contador ou cliente não basta: isso também precisa aparecer do seu lado, por exemplo, nas suas mensagens ou reuniões com essa pessoa. Você não precisa confirmar nada. Se estiver errado, **Editar** na página corrige a informação, ou use **⋯** na linha correspondente em **Mudanças recentes**. A Machine aprende com suas edições.

## O que ela sabe sobre alguém

As informações sobre a pessoa ficam na página dela, em **Informações conhecidas**; o Aprendizado mantém as informações gerais. **Adicionar** inclui mais uma informação com suas próprias palavras. Cada informação tem um menu:

- **Editar** altera a informação ali mesmo.
- **Não é sobre essa pessoa** torna a informação geral novamente, em **Aprendizado**, na seção **Fatos**.
- **Remover** exclui a informação de todos os lugares.

## Mudanças recentes

**Mudanças recentes**, recolhido logo acima da linha do tempo de uma pessoa, organização ou projeto, lista o que sua Machine alterou ou aprendeu sobre ela: uma função, o local de trabalho, a relação entre duas pessoas, um fato ou uma mudança de projeto. Cada linha mostra a data e a fonte. Toque na fonte para ler a mensagem.

Se uma informação estiver errada, o menu **⋯** permite corrigi-la ali mesmo: **Editar**, **Remover**, **Não é sobre essa pessoa** ou **Desfazer** para devolver um projeto ao lugar anterior. São exibidas três linhas; **Mostrar mais** exibe as restantes.

Uma pessoa atualizada hoje pela sua Machine aparece com um pequeno ponto na lista de Pessoas, e **4 pessoas atualizadas hoje** no topo da lista mostra quem são. Confira [O Graph](graph.md).

## Uma tarefa sobre alguém

**Nova tarefa**, no menu **⋯** de uma pessoa, organização ou projeto, inicia uma tarefa sobre ela.

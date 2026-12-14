---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam sua aprovação.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 5f45b6d995af478e
---
## O que ela lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, em uma Machine hospedada ou no seu próprio computador. Não é necessário conectar o Outlook. Para Google Docs, veja abaixo. Ela importa:

- Comentários e respostas nos seus arquivos do Word, além de comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.
- O texto dos arquivos do Word no seu próprio OneDrive, que fica salvo como conhecimento (veja abaixo).

A primeira sincronização inclui os últimos 7 dias. Cada item tem um link para as pessoas e os projetos no seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## O que ela mantém

Sua Machine mantém o texto dos seus documentos para saber o que eles contêm quando trabalha em uma tarefa. Você não precisa ativar nada.

- Do Microsoft OneDrive: arquivos do Word, PDFs e arquivos de texto, Markdown e CSV no seu próprio OneDrive.
- Do Google Docs: os documentos que você escolheu para sua Machine e os documentos que ela criou. Ela não vê o restante do seu Drive. Se tiver acesso ao seu Drive inteiro, também inclui suas planilhas (a primeira aba) e apresentações.

Ela mantém tudo atualizado: uma edição é importada depois que o documento fica sem alterações por cerca de 15 minutos. Documentos mais antigos também são importados, alguns de cada vez, depois da primeira sincronização.

Ela mantém documentos longos na íntegra, divididos em partes, e sabe onde cada parte fica: no título da seção, na página de um PDF ou nas células de uma planilha. Uma pergunta, o trabalho de uma tarefa e uma IA conectada com **Mensagens** ativadas recebem a parte que responde, não só o início do documento.

A Busca encontra esses documentos. O trabalho de uma tarefa usa apenas documentos da própria área, Trabalho ou Pessoal. Um documento nunca vira uma tarefa por conta própria.

Quando um documento é excluído, enviado para a lixeira, deixa de ser compartilhado com você ou sai do seu OneDrive, o texto e os comentários são removidos da sua Machine. Uma falha na verificação de login do Google não remove uma cópia salva.

Arquivos que outras pessoas compartilham com você no OneDrive, arquivos em drives compartilhados, PDFs digitalizados e outros tipos de arquivo não ficam salvos. Sua Machine só os lê quando uma tarefa precisa deles.

## Arquivos que outras pessoas compartilham com você

A Microsoft vai parar de listar esses arquivos em novembro de 2026. A partir daí, compartilhamentos e menções em arquivos de outras pessoas só chegam à sua Machine por e-mails enviados pela própria Microsoft. Conecte também o [Outlook](microsoft.md) e mantenha esses e-mails ativados. Uma tarefa criada a partir de um deles abre o e-mail, e o botão abre o arquivo. Compartilhamentos ou menções sem um e-mail não são detectados.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê esse documento só enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDFs e arquivos de texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e fornece o link. Não pesquisa sites do SharePoint nem arquivos compartilhados com você. Ela não consegue ler o texto de um PDF digitalizado.

Ela pode criar um rascunho de resposta a um comentário. Como o Word não permite publicar respostas de fora dele, você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo ou altera um documento sem sua aprovação.

Para usar a integração apenas para realizar tarefas, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Ela cria um documento na hora quando a tarefa ou uma habilidade pede. O documento é privado, no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. O compartilhamento do documento ou o envio do link aguarda sua aprovação.
- Uma alteração em um documento existente é apenas preparada. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Uma alteração que você pedir no chat da tarefa é feita na hora.
- Ela só escreve no documento como você o viu. Se alguém o alterou nesse meio-tempo, nada é escrito e a tarefa avisa. Peça um novo rascunho.
- No Talk, ela lê a alteração inteira em voz alta e aguarda uma confirmação clara.
- Se a Microsoft ou o Google não permitir criar um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar de novo.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode formatar: usar negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebra de página e espaçamento após parágrafos. Um novo documento do Google já vem com esse espaçamento. **Revisar alterações** mostra cada alteração.

Quando escreve em uma página de outra pessoa, como um item de uma lista ou um artigo, ela primeiro lê o que já está na página e segue os títulos, partes, extensão e tom existentes. Ela não pode criar tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho vai para a conta da empresa, nunca para uma conta pessoal. No seu próprio computador, uma conta do Google conectada para o Gmail com acesso ao Drive também pode receber novos documentos do Google. Se nenhuma conta for adequada, a tarefa informa o que conectar para Trabalho: Microsoft OneDrive ou Google Docs, quando sua Machine puder usá-lo.

Quando o documento não for a última etapa, como no caso de uma resposta com o link do documento, a tarefa continua aberta e prepara essa etapa para sua aprovação.

A conexão inclui a possibilidade de editar. Uma conexão antiga que só permite leitura mostra **Permitir edições** em **Conexões**. Pressione uma vez e aceite.

## O que ela pede

A Microsoft pede sua aprovação para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda sua aprovação na tarefa correspondente. O acesso ao seu e-mail e calendário não muda.

Se você retirar essa aprovação depois, Microsoft OneDrive mostrará **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Em uma Machine hospedada ou no seu próprio computador conectado à sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita que ela leia e edite seus arquivos.

Se a Microsoft não permitir a leitura, a integração não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir edições, ela avisará.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pede sua permissão para ver e editar os documentos que você indicar e criar novos. Não é necessário conectar o Gmail, e o acesso ao Gmail não muda.

Depois, sua Machine:

- Lê um documento do Google vinculado às mensagens de uma tarefa ou colado no chat dela, só enquanto trabalha na tarefa.
- Prepara alterações nesse documento. Cada uma aguarda sua aprovação, como explicado acima.
- Cria documentos privados no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera um arquivo por meio de uma conexão que consiga abri-lo e talvez alterá-lo.

Ela mantém o texto dos documentos que você escolheu e dos que criou, como explicado acima. Não pesquisa o restante do seu Drive. Só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para acessar outros documentos, precisaria ter acesso ao seu Drive inteiro, algo que ela não solicita.

## Google Sheets e Slides

Se o Google Docs em **Conexões** mostrar **Permitir acesso ao Sheets e ao Slides**, pressione essa opção e permita o acesso aos dois. O Google pede permissão para que sua Machine veja seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois, sua Machine também lê uma planilha ou apresentação do Google vinculada às mensagens de uma tarefa ou colada no chat dela, só enquanto trabalha na tarefa:

- De uma planilha, ela lê primeiro a aba ou as células vinculadas e, depois, as outras abas, até um total de 2.000 células. Uma fórmula aparece como o valor dela. Abas ocultas só são lidas quando há um link para elas ou quando alguém pede.
- De apresentações, ela lê o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois que sua Machine lê esses arquivos, ela também pode alterar uma planilha ou apresentação vinculada a uma tarefa ou colada no chat dela, da mesma forma que altera um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o que mudou e nada é escrito até você pressionar **Salvar**.

O Google só permite que ela altere os arquivos que você escolher. Na primeira vez, a tarefa mostra **Conceder acesso**. Pressione, escolha o arquivo na janela do Google, volte e pressione **Salvar**. Você precisa fazer isso uma vez para cada arquivo.

- Em uma planilha: novos valores para células de uma aba, linhas adicionadas abaixo da última linha ou uma nova aba. Cada célula mostra o antes e o depois. Os valores são inseridos como texto; uma fórmula só é inserida como fórmula quando a tarefa pedir.
- Em apresentações: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo como você o viu. Se alguém alterou essas células ou slides nesse meio-tempo, nada é escrito e a tarefa avisa.

A formatação, os gráficos, as imagens e os arquivos do Excel ou do PowerPoint permanecem como estão.

Em arquivos grandes, peça no chat a aba, as células ou os slides específicos. Se o arquivo for privado de outra pessoa, tiver sido excluído ou for um arquivo do Excel ou do PowerPoint, a tarefa avisa. Um link do Google Drive funciona da mesma forma quando leva a um documento, uma planilha ou uma apresentação do Google.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um documento do Google em uma conta do Gmail que já esteja conectada e tenha acesso ao Drive. Ela não lê seus outros documentos do Google nem os comentários deles. **Documentos e arquivos** mostra essa conexão como Google Docs, na conta correspondente. Ela também pode alterar um documento que criou nessa conta para uma tarefa.

Ela também lê uma planilha ou apresentação do Google vinculada a uma tarefa ou colada no chat dela, se essa conta do Google já tiver acesso ao Drive, ao Sheets ou ao Slides. Ela nunca pede mais acesso ao Google e não altera esses arquivos. Se o Google não permitir o acesso, ative a API do Google Sheets ou do Slides no projeto do Google dessa conta.

## Pessoas e projetos

Cada documento que ela mantém também mostra a que está relacionado:

- Na página da pessoa que é dona do documento ou fez a última edição e na página da organização dela. Sua Machine lê esses nomes no próprio arquivo, nunca com base em quem tem acesso compartilhado.
- Na página de um projeto, quando as mensagens do projeto incluem um link para o documento do Google ou quando o título do documento é o nome do projeto. Arquivos do Word só são associados a um projeto pelo título.
- Na preparação de uma tarefa, quando ela é sobre essas pessoas ou esse projeto.

A página de um registro lista os documentos em **Documentos**, começando pela edição mais recente. Cada documento abre no Google Docs ou no Word.

Um documento Pessoal nunca aparece em uma página de Trabalho nem chega a uma tarefa de Trabalho. Um documento de Trabalho nunca aparece em uma página Pessoal. Os documentos não aparecem no Graph da sua equipe.

## Trabalho ou Pessoal

A integração segue a classificação Trabalho ou Pessoal, assim como acontece com o e-mail. Documentos de Trabalho podem aparecer no Graph da sua equipe, de acordo com suas [regras de compartilhamento](sharing-rules.md). Documentos Pessoais nunca aparecem nele.

## Remover

Abra **Conexões**, depois Microsoft OneDrive ou Google Docs, **Detalhes** e **Desconectar**. A integração para de ler. O que ela já importou permanece. Em uma Machine hospedada, **Desconectar ↗** abre a página de configuração, onde fica o login.

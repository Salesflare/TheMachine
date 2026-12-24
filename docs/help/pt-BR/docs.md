---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e edições aguardam sua aprovação.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 77eac7638ae7410b
---
## O que ela lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, tanto em uma Machine hospedada quanto no seu próprio computador. Não é necessário conectar o Outlook. Para saber mais sobre o Google Docs, veja abaixo. Ela importa:

- Comentários e respostas nos seus arquivos do Word, além de comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.
- O texto dos arquivos do Word no seu próprio OneDrive, mantido como conhecimento (veja abaixo).

A primeira sincronização abrange os últimos 7 dias. Cada item é vinculado às pessoas e aos projetos no seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## O que ela mantém

Sua Machine mantém o texto dos seus documentos para saber o que eles contêm quando trabalha em uma tarefa. Você não precisa ativar nada.

- Do Microsoft OneDrive: os arquivos do Word, PDFs e arquivos de texto, Markdown e CSV no seu próprio OneDrive.
- Do Google Docs: os documentos que você escolheu para sua Machine e os documentos que ela criou. Ela não vê o restante do seu Drive. Se tiver acesso ao seu Drive inteiro, também mantém suas planilhas (a primeira guia) e apresentações.

Ela mantém os documentos atualizados: uma edição é importada quando o documento fica sem alterações por cerca de 15 minutos. Depois da primeira sincronização, documentos mais antigos também são importados, alguns de cada vez.

Ela mantém documentos longos na íntegra, divididos em partes, e sabe onde cada parte fica: pelo título, pela página de um PDF ou pelas células de uma planilha. Uma pergunta, o trabalho de uma tarefa e uma IA conectada com **Mensagens** ativadas recebem a parte que responde à pergunta, não apenas o início do documento.

A Busca encontra esses documentos. O trabalho de uma tarefa usa apenas documentos da própria área, Trabalho ou Pessoal. Um documento nunca vira uma tarefa por conta própria.

Quando um documento é excluído, vai para a lixeira, deixa de ser compartilhado com você ou sai do seu OneDrive, o texto e os comentários são removidos da sua Machine. Se uma verificação de login do Google falhar, uma cópia salva não será removida.

Arquivos que outras pessoas compartilham com você no OneDrive, arquivos em drives compartilhados, PDFs digitalizados e outros tipos de arquivo não são mantidos. Sua Machine só os lê quando uma tarefa precisa deles.

## Arquivos compartilhados por outras pessoas

A Microsoft deixará de listar esses arquivos em novembro de 2026. A partir daí, compartilhamentos e menções em arquivos de outras pessoas só chegarão à sua Machine por e-mails enviados pela própria Microsoft. Conecte também o [Outlook](microsoft.md) e mantenha esses e-mails ativados. Uma tarefa criada a partir de um desses e-mails abre a mensagem, e o botão dela abre o arquivo. Compartilhamentos ou menções sem e-mail não aparecem.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê apenas esse documento, e somente enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDFs e arquivos de texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e mostra o link. Não pesquisa sites do SharePoint nem arquivos compartilhados com você. Ela não consegue ler o texto de PDFs digitalizados.

Ela pode criar um rascunho de resposta a um comentário. Como o Word não permite publicar respostas de fora do aplicativo, você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo ou altera um documento sem sua aprovação.

Para usar a conexão apenas para executar tarefas, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Ela cria um documento na hora quando a tarefa ou uma habilidade pede. O documento é privado e fica no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. Compartilhar o documento ou enviar o link aguarda sua aprovação.
- Ela apenas prepara alterações em um documento existente. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Uma alteração que você pedir no chat da tarefa é feita na hora.
- Ela só escreve no documento do jeito que você o viu. Se alguém tiver alterado o documento nesse meio-tempo, nada será escrito e a tarefa avisará. Peça um novo rascunho.
- No modo de conversa por voz, ela lê toda a alteração em voz alta e aguarda uma confirmação clara.
- Se a Microsoft ou o Google não permitir criar um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar de novo.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode aplicar formatação: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebra de página e espaço após os parágrafos. Um novo documento do Google recebe esse espaço automaticamente. **Revisar alterações** mostra cada alteração.

Quando escreve em uma página de outra pessoa, como um item de uma lista ou um artigo, ela primeiro lê os itens existentes e segue os títulos, a estrutura, o tamanho e o tom deles. Ela não pode criar tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho fica na conta daquela empresa, nunca em uma conta pessoal. No seu próprio computador, uma conta do Google conectada ao Gmail com acesso ao Drive também pode receber novos documentos do Google. Se nenhuma conta for adequada, a tarefa informa o que conectar para Trabalho: Microsoft OneDrive ou Google Docs, quando sua Machine puder usá-lo.

Quando o documento não é a última etapa, como no caso de uma resposta com o link para ele, a tarefa continua aberta e prepara essa etapa para sua aprovação.

A edição é incluída quando você conecta a conta. Uma conexão antiga que só permite leitura mostra **Permitir edições** em **Conexões**. Pressione essa opção uma vez e aceite.

## O que ela solicita

A Microsoft pede uma única aprovação: para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda sua aprovação na tarefa correspondente. O acesso ao seu e-mail e calendário não muda.

Se você retirar essa aprovação mais tarde, Microsoft OneDrive mostrará **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Em uma Machine hospedada ou no seu próprio computador pareado com sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e escolha **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita a leitura e a edição dos seus arquivos.

Se a Microsoft não permitir a leitura, a conexão não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir edições, ela avisará.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e escolha **Google Docs**. O Google pede permissão para ver e editar os documentos que você indicar e criar novos. Não é necessário conectar o Gmail, e o acesso ao seu Gmail não muda.

Depois disso, sua Machine:

- Lê um documento do Google vinculado às mensagens de uma tarefa ou colado no chat dela, somente enquanto trabalha na tarefa.
- Prepara alterações nesse documento. Cada alteração aguarda sua aprovação, como explicado acima.
- Cria novos documentos privados no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera um arquivo por meio de uma conexão que consiga abri-lo e tenha permissão para alterá-lo.

Ela mantém o texto dos documentos que você escolheu e dos que criou, como explicado acima. Não pesquisa o restante do seu Drive. Só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para acessar outros documentos, seria necessário acesso ao seu Drive inteiro, que ela não solicita.

## Google Sheets e Slides

Se o Google Docs em **Conexões** mostrar **Permitir acesso ao Sheets e ao Slides**, pressione a opção e permita o acesso a ambos. O Google pede permissão para sua Machine ver seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois disso, sua Machine também lê uma planilha ou apresentação do Google vinculada às mensagens de uma tarefa ou colada no chat dela, somente enquanto trabalha na tarefa:

- Em uma planilha, primeiro lê a guia ou as células vinculadas e, depois, as outras guias, até o limite de 2.000 células. Uma fórmula aparece como seu valor. Guias ocultas só são lidas quando estão vinculadas ou quando você pede.
- Em apresentações, lê o texto e as anotações do apresentador na ordem em que aparecem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois que sua Machine lê esses arquivos, ela também pode alterar uma planilha ou apresentação vinculada a uma tarefa ou colada no chat dela, do mesmo jeito que altera um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o que será feito e nada é escrito até você pressionar **Salvar**.

O Google só permite que ela altere os arquivos que você escolher. Na primeira vez, a tarefa mostra **Conceder acesso**. Pressione essa opção, escolha o arquivo na janela do Google, volte e pressione **Salvar**. É preciso fazer isso uma vez para cada arquivo.

- Em uma planilha: novos valores para células de uma guia, linhas adicionadas abaixo da última linha ou uma nova guia. Cada célula mostra o antes e o depois. Os valores são inseridos como texto; uma fórmula só é inserida como fórmula quando a tarefa pede.
- Em apresentações: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela só escreve no arquivo do jeito que você o viu. Se alguém tiver alterado as células ou os slides nesse meio-tempo, nada será escrito e a tarefa avisará.

A formatação, os gráficos, as imagens e os arquivos do Excel ou PowerPoint permanecem como estão.

Se o arquivo for grande, diga no chat qual guia, quais células ou quais slides você quer. Se o arquivo for privado de outra pessoa, tiver sido excluído ou for um arquivo do Excel ou PowerPoint, a tarefa avisará. Um link do Google Drive funciona da mesma forma quando leva a um documento, uma planilha ou uma apresentação do Google.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um novo documento do Google em uma conta do Gmail conectada ali que já tenha acesso ao Drive. Ela não lê seus outros documentos do Google nem os comentários deles. **Documentos e arquivos** mostra essa conexão como Google Docs, na conta correspondente. Ela também pode alterar um documento que criou ali para uma tarefa.

Ela também lê uma planilha ou apresentação do Google vinculada a uma tarefa ou colada no chat dela, se esse login do Google já tiver acesso ao Drive, ao Sheets ou ao Slides. Ela nunca solicita mais acesso ao Google nem altera esses arquivos ali. Se o Google não permitir o acesso, ative a API do Google Sheets ou do Slides no próprio projeto do Google desse login.

## Pessoas e projetos

Cada documento que ela mantém também mostra a quem pertence:

- Na página da pessoa que é proprietária do documento ou foi a última a editá-lo, e na página da organização dela. Sua Machine lê esses nomes no próprio arquivo, nunca na lista de pessoas com quem ele é compartilhado.
- Na página de um projeto quando as mensagens do projeto incluem um link para o documento do Google ou quando o título do documento é o nome do projeto. Os arquivos do Word só são associados a um projeto pelo título.
- Na preparação de uma tarefa relacionada a essas pessoas ou a esse projeto.

A página de um registro lista os documentos em **Documentos**, começando pela edição mais recente. Cada documento abre no Google Docs ou no Word.

Um documento Pessoal nunca aparece em uma página de Trabalho nem chega a uma tarefa de Trabalho. Da mesma forma, um documento de Trabalho nunca aparece em uma página Pessoal. Os documentos não aparecem no Graph da sua equipe.

## Trabalho ou pessoal

A classificação Trabalho ou Pessoal da conexão também se aplica aos documentos, como acontece com o e-mail. Documentos de Trabalho podem aparecer no Graph da sua equipe, conforme suas [regras de compartilhamento](sharing-rules.md). Documentos Pessoais nunca aparecem lá.

## Desconectar

Abra **Conexões**, selecione Microsoft OneDrive ou Google Docs, depois **Detalhes** e **Desconectar**. A conexão para de ler os documentos. O conteúdo que ela já importou permanece. Em uma Machine hospedada, **Desconectar ↗** abre sua página de configuração, onde fica salvo o login.

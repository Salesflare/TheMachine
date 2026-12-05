---
title: Microsoft OneDrive
area: connections
summary: Comentários, menções e alterações controladas nos seus arquivos do Word no OneDrive. Novos documentos e alterações aguardam sua autorização.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 2b9015c35aff0818
---
## O que ela lê

**Microsoft OneDrive** lê seus arquivos do Word no OneDrive, em uma Machine hospedada e no seu próprio computador. Não é necessário conectar o Outlook. Para Google Docs, veja abaixo. Ela importa:

- Comentários e respostas nos seus arquivos do Word, além dos comentários que mencionam você.
- Alterações controladas nos seus arquivos do Word.

A primeira sincronização cobre os últimos 7 dias. Cada item tem links para as pessoas e os projetos no seu [Graph](graph.md). Um comentário que precisa da sua atenção vira uma tarefa.

## Arquivos que outras pessoas compartilham com você

A Microsoft vai parar de listar esses arquivos em novembro de 2026. A partir daí, compartilhamentos e menções em arquivos de outras pessoas só chegam à sua Machine como e-mails da própria Microsoft. Conecte também o [Outlook](microsoft.md) e mantenha esses e-mails. Uma tarefa criada a partir de um e-mail abre a mensagem, e o botão dela abre o arquivo. Compartilhamentos ou menções sem um e-mail não são detectados.

## O que ela pode fazer

Quando uma tarefa precisa do texto de um documento, sua Machine lê esse documento apenas enquanto trabalha na tarefa. Ela pode ler arquivos do Word, PDF e texto.

Ela também procura arquivos de qualquer tipo no seu próprio OneDrive e mostra o link. Não pesquisa em sites do SharePoint nem em arquivos compartilhados com você. Não consegue ler o texto de um PDF digitalizado.

Ela pode criar um rascunho de resposta a um comentário. O Word não permite publicar respostas de fora do aplicativo, então você precisa copiar o rascunho para o Word.

Ela nunca aceita uma sugestão, resolve um comentário, compartilha um arquivo ou altera um documento sem sua autorização.

Para usar a assistente apenas para executar tarefas, desative **Ler comentários e compartilhamentos** em **Detalhes**. Assim, ela só encontra e lê os arquivos necessários para suas tarefas e cria novos arquivos.

## Criar e editar documentos

Sua Machine pode criar um documento ou alterar um documento relacionado a uma tarefa:

- Ela cria um documento na hora quando a tarefa ou uma habilidade pede. O documento é privado e fica no seu próprio OneDrive ou Google Drive. A tarefa mostra **Abrir o documento**. Compartilhar o documento ou enviar o link dele aguarda sua autorização.
- Uma alteração em um documento existente é apenas preparada. Pressione **Revisar alterações** para ver cada parágrafo antes e depois e, em seguida, **Salvar**. Se você pedir uma alteração no chat da tarefa, ela será feita na hora.
- Ela escreve apenas no documento que você viu. Se alguém tiver alterado o documento nesse meio-tempo, nada será escrito e a tarefa avisará. Peça um novo rascunho.
- No Talk, ela lê a alteração inteira em voz alta e aguarda uma confirmação clara.
- Se a Microsoft ou o Google não permitir a criação de um documento, a tarefa explica o motivo e mostra **Revisar e criar** para tentar de novo.

Ela pode substituir e adicionar texto, parágrafos e títulos. No Google Docs, também pode aplicar formatação: negrito, itálico, sublinhado, links, títulos, listas com marcadores e numeradas, quebra de página e espaço após os parágrafos. Um novo documento do Google já vem com esse espaço. **Revisar alterações** mostra cada alteração.

Quando escreve texto para a página de outra pessoa, como uma entrada em uma lista ou um artigo, ela primeiro lê as entradas que já estão lá e segue os títulos, as seções, o tamanho e o tom. Ela não pode criar tabelas, e imagens, alterações controladas e campos permanecem como estão.

O documento de uma tarefa de Trabalho vai para a conta da empresa, nunca para uma conta pessoal. No seu próprio computador, uma conta do Google conectada para o Gmail com acesso ao Drive também pode criar novos Google Docs. Se nenhuma conta for adequada, a tarefa informa o que conectar para Trabalho: Microsoft OneDrive ou Google Docs, quando sua Machine puder usá-lo.

Quando o documento não é a última etapa, como no caso de uma resposta com o link dele, a tarefa continua aberta e prepara essa etapa para sua autorização.

A edição vem incluída na conexão. Uma conexão antiga que só permite leitura mostra **Permitir edições** em **Conexões**. Pressione uma vez e aceite.

## O que ela solicita

A Microsoft pede uma autorização para ler e alterar seus arquivos, inclusive os compartilhados com você. Cada alteração ainda aguarda sua autorização na tarefa. O acesso ao seu e-mail e calendário não muda.

Se você retirar essa autorização depois, Microsoft OneDrive mostrará **Aguardando seu OK para ler documentos** em **Conexões**.

## Conectar

Em uma Machine hospedada ou no seu próprio computador pareado com sua conta:

- Abra **Conexões**, depois **Documentos e arquivos**, e selecione **Microsoft OneDrive**.
- Pressione **Entrar com a Microsoft** e permita que ela leia e edite seus arquivos.

Se a Microsoft não permitir a leitura, a conexão não será adicionada. Se você pressionar **Permitir edições** e a Microsoft não permitir a edição, ela avisará.

## Google Docs

Em uma Machine hospedada, abra **Conexões**, depois **Documentos e arquivos**, e selecione **Google Docs**. O Google pede sua autorização para ver e editar os documentos que você indicar e criar novos. Não é necessário conectar o Gmail, e o acesso ao Gmail não muda.

Depois disso, sua Machine:

- Lê um Google Doc vinculado às mensagens de uma tarefa ou colado no chat dela, apenas enquanto trabalha nessa tarefa.
- Prepara alterações nesse documento. Cada alteração aguarda sua autorização, como explicado acima.
- Cria novos documentos privados no seu Google Drive.

Se houver mais de uma conexão do Google Docs na área de uma tarefa, ela lê e altera um arquivo usando uma conexão que consiga abri-lo e que possa alterá-lo.

Ela não pesquisa no seu Drive. Só vê comentários, compartilhamentos e sugestões nos documentos que criou. Para acessar outros documentos, ela precisaria ter acesso ao seu Drive inteiro, mas não solicita isso.

## Google Sheets e Slides

Se Google Docs em **Conexões** mostrar **Permitir acesso ao Sheets e ao Slides**, pressione essa opção e permita o acesso a ambos. O Google pede autorização para que sua Machine veja seus arquivos do Sheets e do Slides. Ela não pode alterá-los.

Depois disso, sua Machine também lê um arquivo do Sheets ou do Slides vinculado às mensagens de uma tarefa ou colado no chat dela, apenas enquanto trabalha nessa tarefa:

- Em uma planilha, primeiro a guia ou as células vinculadas e, depois, as outras guias, até o limite de 2.000 células. Uma fórmula aparece como o valor dela. As guias ocultas só são lidas quando são vinculadas ou solicitadas.
- Em apresentações, o texto e as notas do apresentador, na ordem. Imagens e gráficos não são lidos.

### Editar Sheets e Slides

Depois que sua Machine tiver acesso para ler esses arquivos, Google Docs também poderá mostrar **Permitir edições em Sheets e Slides**. Pressione essa opção e permita o acesso a ambos. Sua Machine poderá alterar um arquivo do Sheets ou do Slides vinculado a uma tarefa ou colado no chat dela, da mesma forma que altera um documento: ela apenas prepara a alteração, **Revisar alterações** mostra o que será feito e nada é escrito até você pressionar **Salvar**.

- Em uma planilha: novos valores para células de uma guia, linhas adicionadas abaixo da última linha ou uma nova guia. Cada célula mostra o antes e o depois. Os valores são inseridos como texto; uma fórmula só é inserida como fórmula quando a tarefa pedir.
- Em apresentações: texto substituído em um slide, com o antes e o depois, ou um novo slide com título e texto.
- Ela escreve apenas no arquivo que você viu. Se alguém tiver alterado essas células ou os slides nesse meio-tempo, nada será escrito e a tarefa avisará.

A formatação, os gráficos, as imagens e os arquivos do Excel ou do PowerPoint permanecem como estão.

Se o arquivo for grande, especifique no chat a guia, as células ou os slides a que se refere. Se o arquivo for privado de outra pessoa, tiver sido excluído ou for um arquivo do Excel ou do PowerPoint, a tarefa avisará. Um link do Google Drive funciona da mesma forma quando aponta para um arquivo do Google Docs, Sheets ou Slides.

## Google Docs no seu próprio computador

No seu próprio computador, sua Machine pode criar um Google Doc em uma conta do Gmail que esteja conectada no computador e já tenha acesso ao Drive. Ela não lê seus outros Google Docs nem os comentários deles. **Documentos e arquivos** mostra a conexão como Google Docs, nessa conta. Ela também pode alterar um documento que criou ali para uma tarefa.

Ela também lê um arquivo do Sheets ou do Slides vinculado a uma tarefa ou colado no chat dela, se essa conta do Google já tiver acesso ao Drive, Sheets ou Slides. Ela nunca solicita mais acesso ao Google e não altera esses arquivos. Se o Google não permitir, ative a API do Google Sheets ou do Slides no próprio projeto do Google dessa conta.

## Trabalho ou pessoal

Ela segue a classificação Trabalho ou Pessoal da conexão, assim como no e-mail. Documentos de Trabalho podem chegar ao Graph da sua equipe, de acordo com suas [regras de compartilhamento](sharing-rules.md). Documentos pessoais nunca chegam.

## Remover a conexão

Abra **Conexões**, selecione Microsoft OneDrive ou Google Docs, escolha **Detalhes** e pressione **Desconectar**. Ela para de ler. O que já importou permanece. Em uma Machine hospedada, **Desconectar ↗** abre a página de configuração, onde fica o acesso à conta.
